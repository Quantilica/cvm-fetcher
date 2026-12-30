"""Convert raw CVM open data into the Hive-partitioned lake.

Each raw file lands in
``<lake>/cvm/<group>/[ano=<ano>/][mes=<mes>/]<file_key>.parquet``.
Monthly datasets (e.g. Informes Diários de Fundos) are partitioned by ``ano=/mes=``;
annual reports (e.g. DFP) by ``ano=``; and static registrations (cadastros) are stored
unpartitioned.

O Parquet é tipado (``quantilica.schema_version`` 2). Cada dataset tem um contrato
de colunas, empacotado em ``contratos/<dataset_id>.columns.toml`` e lido por
:func:`contrato`: ele nomeia as colunas do lake (sem os prefixos crípticos da
fonte), casa cada uma com o cabeçalho do CSV (``nome_na_fonte``, com os cabeçalhos
de todas as eras) e diz como é lida (datas ``AAAA-MM-DD``, ponto decimal,
sinalizadores ``S``/``N``). Um dataset reúne várias tabelas (um CSV por tabela
dentro do ZIP), e o contrato é a união das colunas delas: a tabela que não tem uma
coluna a grava com nulos. Uma coluna do CSV que o contrato não declara é erro, e um
valor que não converte, além da tolerância do contrato, também. Os CSV são lidos
como texto (``cvm_fetcher.reader``): o contrato dá os tipos.

The annual CDA archives (``fi-cda-historico``, 600 MB of CSV in one member) are
converted one member at a time, streamed to Parquet (``GRUPOS_ZIP_EM_FLUXO``).
"""

from __future__ import annotations

import codecs
import logging
import os
import re
import tempfile
import zipfile
from dataclasses import dataclass, field
from functools import cache
from importlib import resources
from pathlib import Path
from typing import Any

try:
    import polars as pl
    from quantilica.analytics.lake import (
        LakeError,
        LakeWriter,
        output_id,
    )
    from quantilica.analytics.lake_tipos import TiposError
    from quantilica.analytics.schema import DataContract
    from quantilica.core.files import decompress_archive
    from quantilica.core.lake import (
        SCHEMA_VERSION,
        DatasetDescriptor,
        composite_file_key,
        file_key,
        partition_dir,
        partition_types_for,
        select_current,
    )
except ImportError as exc:
    raise ImportError(
        "cvm_fetcher.lake requer o extra 'analysis': "
        "uv add 'cvm-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from cvm_fetcher import __version__
from cvm_fetcher.catalog import GROUPS
from cvm_fetcher.preparo import preservar_texto_original
from cvm_fetcher.reader import read_csv_smart
from cvm_fetcher.zips import zip_sem_arquivos

SOURCE_ID = "cvm"

CONTRACTS_PACKAGE = "cvm_fetcher"
CONTRACTS_DIR = "contratos"
CONTRACT_SUFFIX = ".columns.toml"

logger = logging.getLogger(__name__)

#: Revisão do layout do lake para os ZIPs: incremente SÓ quando mudar como chaves,
#: partições ou o filtro de membros são derivados (``composite_file_key``,
#: ``resolve_partitions``, quais membros do ZIP viram saída). É gravada no rodapé
#: de cada Parquet de ZIP (``quantilica.converter``) e conferida antes do pulo:
#: com outra revisão no lake, o ZIP é reconvertido. Não é a versão do pacote, que
#: muda sem mexer no layout. A reconversão não apaga as saídas de chaves antigas.
#: Mudar nome ou tipo de coluna não pede subir esta revisão: o contrato (versão e
#: sha256) entra na conferência (``_zip_converter_tag``).
LAKE_LAYOUT_REVISION = 1

#: Grupos cujo ZIP é lido em fluxo: um membro por vez, extraído do ZIP em blocos
#: para um arquivo temporário (em UTF-8) e gravado no lake com ``scan_csv`` e
#: ``sink_parquet``, sem carregar o CSV na memória. Os ZIPs anuais do CDA trazem
#: membros de até 650 MB e os das entregas de documentos (``fi-entrega-historico``),
#: de até 380 MB (24 membros por ano); o caminho dos demais ZIPs extrai todos os
#: membros de uma vez e lê cada CSV inteiro, o que não cabe neles.
GRUPOS_ZIP_EM_FLUXO: frozenset[str] = frozenset(
    {"fi-cda-historico", "fi-entrega-historico"}
)

_BLOCO = 1024 * 1024

#: Tamanho máximo (descomprimido) de um CSV que a leitura em fluxo pode devolver à
#: leitura em memória, que reparte linhas com ``;`` a mais e carrega o arquivo
#: inteiro: num membro de 600 MB passa de 5 GB. Acima disso, o erro é do membro.
LIMITE_LEITURA_EM_MEMORIA = 200 * 1024 * 1024

#: Variável de ambiente do ``quantilica-analytics`` com a pasta de trabalho do lake
#: (extração, derramamento em disco); o temporário de cada membro vai para ela.
_SCRATCH_ENV = "QUANTILICA_LAKE_SCRATCH"

DATASET_ALIASES: dict[str, str] = {
    "securit-cri": "securitizacao_cri",
    "securit-cra": "securitizacao_cra",
    "ofertas": "ofertas_distribuicao",
    "fidc-inf-mensal": "inf_mensal_fidc",
    "fip-inf": "inf_quadrimestral_fip",
}

REVERSE_DATASET_ALIASES: dict[str, str] = {v: k for k, v in DATASET_ALIASES.items()}
REVERSE_DATASET_ALIASES.update(
    {v.replace("_", "-"): k for k, v in DATASET_ALIASES.items()}
)

_YM = re.compile(r"[-_](?P<ano>(?:19|20)\d{2})-(?P<mes>0[1-9]|1[0-2])(?:@|\.|$|\b)")
_Y = re.compile(r"[-_](?P<ano>(?:19|20)\d{2})(?:@|\.|$|\b)")


@cache
def contrato(dataset_id: str) -> DataContract:
    """Devolve o contrato de colunas empacotado de ``dataset_id`` (com cache).

    O contrato é ``contratos/<dataset_id>.columns.toml`` dentro do pacote, lido por
    :mod:`importlib.resources` para funcionar também a partir de um wheel.

    Raises:
        FileNotFoundError: O dataset não tem contrato empacotado.
        ContratoInvalido: O contrato quebra as regras de um contrato tipado.
    """
    recurso = (
        resources.files(CONTRACTS_PACKAGE)
        / CONTRACTS_DIR
        / f"{dataset_id}{CONTRACT_SUFFIX}"
    )
    if not recurso.is_file():
        raise FileNotFoundError(
            f"sem contrato de colunas empacotado para {dataset_id!r}"
        )
    return DataContract.from_toml(recurso.read_text(encoding="utf-8"))


def _uma_linha(exc: BaseException, limite: int = 600) -> str:
    """A mensagem de erro numa linha só, para que a coluna, a contagem e os exemplos
    da falha de conversão não se percam (o motor os lista depois da primeira)."""
    partes = [linha.strip() for linha in str(exc).splitlines() if linha.strip()]
    texto = " ".join(partes) if partes else repr(exc)
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


def _ler_csv_texto(path: Path) -> pl.DataFrame:
    """Lê um CSV da CVM com todas as colunas como texto.

    Nenhum tipo é inferido aqui: códigos (CNPJ, CEP, telefone, ISIN) mantêm o zero
    à esquerda e o contrato de colunas converte datas, números, sinalizadores e a
    limpeza dos identificadores (só dígitos) na gravação.
    """
    return read_csv_smart(path, texto=True)


def _novo_writer(
    dataset_dir: Path,
    descriptor: DatasetDescriptor,
    *,
    force: bool = False,
) -> LakeWriter:
    """``LakeWriter`` do dataset."""
    return LakeWriter(dataset_dir, descriptor, force=force)


def _extrair_membro_utf8(
    zf: zipfile.ZipFile, info: zipfile.ZipInfo, destino: Path
) -> str:
    """Extrai um membro do ZIP para ``destino`` em UTF-8, em blocos.

    O membro é gravado como veio se for UTF-8 válido do começo ao fim; senão é
    regravado do zero decodificado como ISO-8859-1 (a mesma ordem de tentativa de
    ``read_csv_smart``). Nunca guarda o membro inteiro na memória nem em duas
    cópias no disco.

    Returns:
        str: O encoding de origem, ``"utf-8"`` ou ``"latin-1"``.
    """
    decoder = codecs.getincrementaldecoder("utf-8")()
    try:
        with zf.open(info) as origem, open(destino, "wb") as saida:
            while bloco := origem.read(_BLOCO):
                decoder.decode(bloco)
                saida.write(bloco)
            decoder.decode(b"", final=True)
        return "utf-8"
    except UnicodeDecodeError:
        pass
    with zf.open(info) as origem, open(destino, "wb") as saida:
        while bloco := origem.read(_BLOCO):
            saida.write(bloco.decode("latin-1").encode("utf-8"))
    return "latin-1"


def _pasta_temporaria() -> tempfile.TemporaryDirectory[str]:
    """Pasta do temporário de um membro: a do lake (``QUANTILICA_LAKE_SCRATCH``)."""
    base = os.environ.get(_SCRATCH_ENV) or None
    if base:
        Path(base).mkdir(parents=True, exist_ok=True)
    return tempfile.TemporaryDirectory(prefix="quantilica_extract_", dir=base)


def _nome_temporario(nome_no_zip: str) -> str:
    """Nome do CSV temporário: o do membro, para os logs dizerem de qual se trata."""
    nome = re.sub(r"[^A-Za-z0-9._-]", "_", Path(nome_no_zip).name).lstrip(".")
    return nome or "membro.csv"


def _leitura_em_fluxo_ok(csv_path: Path, quote: str | None) -> bool:
    """Confere se todas as linhas do CSV têm o mesmo número de campos do cabeçalho.

    Só é chamada quando a leitura em fluxo já falhou: detecta linhas com ``;`` a
    mais que deslocam valores para outra coluna sem depender do motor do Polars.
    """
    import csv

    quoting = csv.QUOTE_NONE if quote is None else csv.QUOTE_MINIMAL
    kwargs: dict[str, Any] = {"delimiter": ";", "quoting": quoting}
    if quote is not None:
        kwargs["quotechar"] = quote
    try:
        with csv_path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.reader(fh, **kwargs)
            header = next(reader, None)
            if header is None:
                return True
            esperado = len(header)
            for row in reader:
                if row and len(row) != esperado:
                    return False
    except (csv.Error, OSError, UnicodeDecodeError):
        return False
    return True


def _escrever_csv_em_fluxo(
    writer: LakeWriter,
    zip_path: Path,
    csv_path: Path,
    contract: DataContract,
    **kwargs: Any,
) -> Any:
    """Grava um CSV UTF-8 no lake em fluxo (``scan_csv`` e ``sink_parquet``).

    Mesma leitura de ``_ler_csv_texto``: separador ``;``, todas as colunas como
    texto e aspas como delimitador e, se falhar, como texto. Se nenhuma das duas
    leituras em fluxo servir (linhas com ``;`` a mais), cai na leitura em memória,
    que repara o arquivo, e avisa; um arquivo acima de ``LIMITE_LEITURA_EM_MEMORIA``
    não cai nela: é erro do membro. Uma falha do contrato (coluna não declarada,
    valor que não converte) não é da leitura: sobe como veio, sem tentar de novo.
    """
    ultimo_erro: Exception | None = None
    for quote in ('"', None):
        try:
            lazy = pl.scan_csv(
                csv_path,
                separator=";",
                quote_char=quote,
                infer_schema=False,
            )
            lazy.collect_schema()
            lazy = preservar_texto_original(contract.dataset_id, lazy)
            return writer.write_polars(lazy, zip_path, contract=contract, **kwargs)
        except (pl.exceptions.PolarsError, TiposError, LakeError) as exc:
            # O motor embrulha a falha de leitura do plano em ``TiposError`` (e este
            # em ``LakeError``): só a que tem o erro do Polars na origem faz tentar o
            # outro tratamento das aspas. A falha do contrato (valor que não converte,
            # coluna não declarada) sobe, a menos que o CSV tenha linha com ``;`` a
            # mais: o Polars só confere o número de campos das colunas que a consulta
            # lê, e a contagem de falhas do contrato lê só algumas, então a linha
            # irregular vira "valor que não converte" (campos deslocados) em vez de
            # erro de leitura.
            cadeia: list[BaseException] = [exc]
            while cadeia[-1].__cause__ is not None:
                cadeia.append(cadeia[-1].__cause__)
            if any(isinstance(e, pl.exceptions.PolarsError) for e in cadeia):
                pass
            elif any(
                isinstance(e, (TiposError, LakeError)) for e in cadeia
            ) and not _leitura_em_fluxo_ok(csv_path, quote):
                pass
            else:
                raise
            ultimo_erro = exc
            logger.info("%s: leitura em fluxo falhou (%s)", csv_path.name, exc)
    tamanho = csv_path.stat().st_size
    if tamanho > LIMITE_LEITURA_EM_MEMORIA:
        motivo = str(ultimo_erro).strip().splitlines()[0] if ultimo_erro else "?"
        raise ValueError(
            f"leitura em fluxo falhou ({motivo}) e o arquivo tem "
            f"{tamanho / 1024**2:.0f} MB, acima do limite de "
            f"{LIMITE_LEITURA_EM_MEMORIA / 1024**2:.0f} MB para ler em memória"
        )
    logger.warning(
        "%s: leitura em fluxo falhou; lido inteiro na memória", csv_path.name
    )
    return writer.write_polars(
        preservar_texto_original(contract.dataset_id, _ler_csv_texto(csv_path)),
        zip_path,
        contract=contract,
        **kwargs,
    )


def _converter_zip_em_fluxo(
    writer: LakeWriter,
    path: Path,
    contract: DataContract,
    part_vals: dict[str, str],
    result: ConvertResult,
) -> None:
    """Converte um ZIP membro a membro, sem extrair o ZIP inteiro.

    Cada CSV é conferido antes de ser extraído (membro em dia no lake não é
    lido) e o temporário dele some ao fim do membro: no disco ou na memória, só
    um membro por vez. Mesmas chaves, saídas declaradas e poda do caminho dos
    demais ZIPs. O erro de um membro não impede os outros; sem erro nenhum, as
    saídas de membros que o ZIP deixou de ter são removidas.
    """
    with zipfile.ZipFile(path) as zf:
        infos = sorted(
            (
                i
                for i in zf.infolist()
                if not i.is_dir() and i.filename.lower().endswith(".csv")
            ),
            key=lambda i: i.filename,
        )
        if not infos:
            raise ValueError("o ZIP não tem nenhum CSV")
        keys = {
            i.filename: composite_file_key(path, Path(i.filename).stem) for i in infos
        }
        saidas = sorted({output_id(part_vals, k) for k in keys.values()})
        erros = 0
        for info in infos:
            key = keys[info.filename]
            try:
                if writer.is_current(
                    path,
                    partitions=part_vals,
                    file_key_name=key,
                    origin_outputs=saidas,
                    contract=contract,
                ):
                    result.skipped += 1
                    continue
                with _pasta_temporaria() as tmp:
                    csv_path = Path(tmp) / _nome_temporario(info.filename)
                    _extrair_membro_utf8(zf, info, csv_path)
                    written = _escrever_csv_em_fluxo(
                        writer,
                        path,
                        csv_path,
                        contract,
                        partitions=part_vals,
                        file_key_name=key,
                        converter=_zip_converter_tag(contract),
                        origin_outputs=saidas,
                    )
                if written.status == "skipped":
                    result.skipped += 1
                else:
                    result.converted += 1
            except Exception as exc:  # noqa: BLE001 - erro só deste membro
                erros += 1
                result.errors.append(f"{path.name}:{info.filename}: {_uma_linha(exc)}")
        if not erros:
            _prune_stale_zip_outputs(writer, path, part_vals, set(keys.values()))


def _zip_converter_tag(contract: DataContract | None = None) -> str:
    """Tag gravada nos Parquets de ZIP: revisão do layout e contrato, nunca a versão.

    O sha256 do contrato entra na tag porque ``origin_complete`` só confere a
    *versão* do contrato (``contract_version``): sem ele, editar um contrato sem
    subir a versão deixaria o ZIP "em dia" com as colunas antigas.
    """
    tag = f"cvm-fetcher layout-{LAKE_LAYOUT_REVISION}"
    if contract is not None:
        tag += f" contrato-{contract.sha256().split(':')[-1][:12]}"
    return tag


def _prune_stale_zip_outputs(
    writer: LakeWriter,
    zip_path: Path,
    partitions: dict[str, Any],
    valid_stems: set[str],
) -> None:
    """Remove Parquets órfãos de membros removidos numa retificação do ZIP."""
    if not valid_stems:
        return
    part_dir = partition_dir(writer.dataset_dir, partitions)
    if not part_dir.is_dir():
        return
    prefix = f"{file_key(zip_path)}__"
    for parquet in part_dir.glob(f"{prefix}*.parquet"):
        if parquet.stem not in valid_stems:
            parquet.unlink(missing_ok=True)


def _zip_outputs_current(
    writer: LakeWriter,
    path: Path,
    partitions: dict[str, str],
    contract: DataContract,
) -> int | None:
    """Quantas saídas do ZIP ``path`` já estão no lake, sem abrir o ZIP.

    Os nomes dos membros só se conhecem abrindo o ZIP, e abri-lo no bruto
    (montagem de rede lenta) é o que o build sem mudança deve evitar. A conversão
    declara ao lake, antes da primeira gravação, todas as saídas do ZIP
    (``origin_outputs``); aqui, ``LakeWriter.origin_complete`` confirma, só pelos
    rodapés e pelo sidecar, que todas existem com o sha256 atual e foram gravadas
    na revisão atual do layout (``LAKE_LAYOUT_REVISION``) e com a versão e o
    sha256 atuais do contrato. Devolve o número de saídas, ou ``None`` quando o ZIP
    não está completo no lake (conversão interrompida, membro que falhou, Parquet
    gravado antes da declaração, outro sha256, outra revisão, outro contrato) ou
    quando a partição do nome não é a das saídas declaradas: aí o ZIP é aberto e
    convertido como antes. Sem ``force``, sempre a pré-checagem.

    Os nomes dos membros não se sabem sem abrir o ZIP, então ``expected=`` não
    cabe aqui: a conferência do prefixo de partição das saídas declaradas segue
    valendo.
    """
    if writer.force or not writer.origin_complete(
        path,
        contract_version=contract.version,
        converter=_zip_converter_tag(contract),
    ):
        return None
    saidas = writer.origin_outputs(path, contract_version=contract.version)
    prefixo = output_id(partitions, "")
    if not saidas or not all(o.startswith(prefixo) for o in saidas):
        return None
    return len(saidas)


def _revisao_do_layout_velha(
    writer: LakeWriter, path: Path, contract: DataContract
) -> bool:
    """O ZIP está completo no lake, mas gravado em outra revisão do layout ou contrato.

    Nesse caso o conteúdo antigo ainda "está em dia" para o ``is_current`` de cada
    membro (mesmo sha256, mesma declaração), que pularia a regravação e deixaria a
    revisão velha no rodapé para sempre: o ZIP seria aberto a cada build. A
    conversão regrava os membros, então, com um escritor ``force``.
    """
    if writer.force:
        return False
    return writer.origin_complete(
        path, contract_version=contract.version
    ) and not writer.origin_complete(
        path,
        contract_version=contract.version,
        converter=_zip_converter_tag(contract),
    )


@dataclass
class ConvertResult:
    """Counts of a conversion run; ``errors`` holds one message per failure."""

    converted: int = 0
    skipped: int = 0
    errors: list[str] = field(default_factory=list)


def resolve_group(path: Path) -> str | None:
    """Infer group from parent folder or filename."""
    if path.parent.name in GROUPS:
        return path.parent.name
    if path.parent.parent.name in GROUPS:
        return path.parent.parent.name
    # O nome mais longo vence: ``fi-cda-historico_...`` também começa com ``fi-cda``.
    for group in sorted(GROUPS, key=len, reverse=True):
        if path.name.startswith(group):
            return group
    return None


def resolve_partitions(path: Path) -> tuple[list[str], dict[str, str]]:
    """Determine partition keys and values from filename or folder."""
    match_ym = _YM.search(path.name) or _YM.search(path.parent.name)
    if match_ym:
        return ["ano", "mes"], {"ano": match_ym["ano"], "mes": match_ym["mes"]}

    match_y = _Y.search(path.name) or _Y.search(path.parent.name)
    if match_y:
        return ["ano"], {"ano": match_y["ano"]}

    return [], {}


class LakeConverter:
    """Converter registered under the ``quantilica.lake`` entry point."""

    source_id = SOURCE_ID

    def datasets(self) -> list[str]:
        """Dataset ids this converter writes to the lake."""
        return sorted(GROUPS)

    def convert(
        self,
        input_dir: Path,
        lake_dir: Path,
        *,
        datasets: list[str] | None = None,
        force: bool = False,
    ) -> ConvertResult:
        """Convert raw CVM files into ``lake_dir``.

        Args:
            input_dir: Root directory containing raw CVM files.
            lake_dir: Root of the lake.
            datasets: Optional list of group names to convert.
            force: Reconvert even if sha256 already matches in the lake.

        Returns:
            ConvertResult: Files converted, skipped, and error messages.
        """
        input_dir = Path(input_dir)
        lake_dir = Path(lake_dir)
        result = ConvertResult()
        if not input_dir.is_dir():
            result.errors.append(f"diretório '{input_dir}' não existe")
            return result

        allowed: set[str] = set()
        if datasets:
            unknown: set[str] = set()
            for d in datasets:
                target = REVERSE_DATASET_ALIASES.get(d, d)
                if target in GROUPS:
                    allowed.add(target)
                else:
                    unknown.add(d)
            if unknown:
                for u in sorted(unknown):
                    result.errors.append(f"dataset desconhecido: {u}")
                return result
        else:
            allowed = set(GROUPS)

        candidates = sorted(
            p
            for p in input_dir.rglob("*")
            if p.is_file() and p.suffix.lower() in {".csv", ".zip"}
        )
        # The raw folder keeps every snapshot of a file (``x@20261027.zip``,
        # ``x@20261028.zip``...), and they all map to one lake file. Converting each
        # one in turn made them overwrite each other, so the next run found the
        # lake holding the wrong version and reconverted. Only the newest snapshot
        # is current; the older ones count as skipped.
        current = set(
            select_current(p.relative_to(input_dir).as_posix() for p in candidates)
        )
        files = []
        for path in candidates:
            if path.relative_to(input_dir).as_posix() in current:
                files.append(path)
                continue
            group = resolve_group(path)
            if group and group in allowed:
                result.skipped += 1

        writers: dict[str, LakeWriter] = {}

        for path in files:
            group = resolve_group(path)
            if not group or group not in allowed:
                continue

            try:
                contract = contrato(group)
            except Exception as exc:  # noqa: BLE001 - erro só deste arquivo
                result.errors.append(f"{path.name}: {_uma_linha(exc)}")
                continue

            part_keys, part_vals = resolve_partitions(path)
            writer_key = f"{group}:" + ",".join(part_keys)

            if writer_key not in writers:
                alias = DATASET_ALIASES.get(group, group.replace("-", "_"))
                writers[writer_key] = _novo_writer(
                    lake_dir / SOURCE_ID / group,
                    DatasetDescriptor(
                        source_id=SOURCE_ID,
                        dataset_id=group,
                        alias=alias,
                        partition_keys=part_keys,
                        partition_types=partition_types_for(part_keys),
                        schema_version=SCHEMA_VERSION,
                    ),
                    force=force,
                )
            writer = writers[writer_key]

            if path.suffix.lower() == ".csv":
                try:
                    # Em dia no lake: pula antes de ler (ou detectar o cabeçalho
                    # de) o bruto, que pode estar numa montagem de rede lenta.
                    if writer.is_current(path, partitions=part_vals, contract=contract):
                        result.skipped += 1
                        continue
                    df = preservar_texto_original(
                        contract.dataset_id, _ler_csv_texto(path)
                    )
                    written = writer.write_polars(
                        df,
                        path,
                        partitions=part_vals,
                        contract=contract,
                        converter=f"cvm-fetcher {__version__}",
                    )
                    if written.status == "skipped":
                        result.skipped += 1
                    else:
                        result.converted += 1
                except (
                    LakeError,
                    OSError,
                    pl.exceptions.PolarsError,
                    Exception,
                ) as exc:
                    result.errors.append(f"{path.name}: {_uma_linha(exc)}")
                    continue

            elif path.suffix.lower() == ".zip":
                zip_writer = writer
                try:
                    em_dia = _zip_outputs_current(writer, path, part_vals, contract)
                    if em_dia is None and _revisao_do_layout_velha(
                        writer, path, contract
                    ):
                        zip_writer = _novo_writer(
                            writer.dataset_dir, writer.descriptor, force=True
                        )
                except Exception as exc:  # noqa: BLE001 - na dúvida, converte como antes
                    logger.warning(
                        "%s: pré-checagem do lake falhou (%s)", path.name, exc
                    )
                    em_dia = None
                if em_dia is not None:
                    outputs = (
                        writer.origin_outputs(path, contract_version=contract.version)
                        or []
                    )
                    _prune_stale_zip_outputs(
                        writer,
                        path,
                        part_vals,
                        {o.rsplit("/", 1)[-1] for o in outputs},
                    )
                    result.skipped += em_dia
                    continue
                try:
                    vazio = zip_sem_arquivos(path)
                except Exception as exc:  # noqa: BLE001 - erro só deste arquivo
                    # Inclui UnicodeDecodeError (nome de membro inválido com a
                    # flag UTF-8): um ZIP ruim não derruba o convert() inteiro.
                    result.errors.append(f"{path.name}: {_uma_linha(exc)}")
                    continue
                if vazio:
                    # Retratos vazios não substituem a conversão anterior: nada é
                    # gravado nem podado, e o próximo ZIP com conteúdo reconverte.
                    logger.warning(
                        "%s: ZIP sem arquivos (a fonte publicou o arquivo vazio); "
                        "pulado, o lake mantém a conversão anterior",
                        path.name,
                    )
                    result.skipped += 1
                    continue
                if group in GRUPOS_ZIP_EM_FLUXO:
                    try:
                        _converter_zip_em_fluxo(
                            zip_writer, path, contract, part_vals, result
                        )
                    except Exception as exc:  # noqa: BLE001 - erro só deste arquivo
                        result.errors.append(f"{path.name}: {_uma_linha(exc)}")
                    continue
                with tempfile.TemporaryDirectory() as tmp:
                    try:
                        extracted = decompress_archive(path, Path(tmp))
                        # ``decompress_archive`` returns just the first data file of
                        # a multi-file archive; every CSV in the ZIP goes to the lake.
                        members = sorted(
                            m
                            for m in Path(tmp).rglob("*")
                            if m.is_file() and m.suffix.lower() == ".csv"
                        )
                        if not members and extracted.is_file():
                            members = [extracted]
                        members = [m for m in members if m.is_file()]
                        # Todas as saídas do ZIP, conhecidas antes da primeira
                        # gravação e iguais a cada execução para os mesmos bytes: o
                        # lake as registra e só dá o ZIP por completo (pulo) quando
                        # todas existem.
                        keys = {m: composite_file_key(path, m.stem) for m in members}
                        saidas = sorted(
                            {output_id(part_vals, k) for k in keys.values()}
                        )
                        erros_do_zip = 0
                        for member in members:
                            key = keys[member]
                            try:
                                if zip_writer.is_current(
                                    path,
                                    partitions=part_vals,
                                    file_key_name=key,
                                    origin_outputs=saidas,
                                    contract=contract,
                                ):
                                    result.skipped += 1
                                    continue
                                df = preservar_texto_original(
                                    contract.dataset_id, _ler_csv_texto(member)
                                )
                                written = zip_writer.write_polars(
                                    df,
                                    path,
                                    partitions=part_vals,
                                    file_key_name=key,
                                    contract=contract,
                                    converter=_zip_converter_tag(contract),
                                    origin_outputs=saidas,
                                )
                            except Exception as exc:  # noqa: BLE001 - erro só deste membro
                                erros_do_zip += 1
                                result.errors.append(
                                    f"{path.name}:{member.name}: {_uma_linha(exc)}"
                                )
                                continue
                            if written.status == "skipped":
                                result.skipped += 1
                            else:
                                result.converted += 1
                        if not erros_do_zip:
                            _prune_stale_zip_outputs(
                                zip_writer, path, part_vals, set(keys.values())
                            )
                    except (
                        LakeError,
                        OSError,
                        zipfile.BadZipFile,
                        pl.exceptions.PolarsError,
                        Exception,
                    ) as exc:
                        result.errors.append(f"{path.name}: {_uma_linha(exc)}")
                        continue

        return result


converter = LakeConverter()
