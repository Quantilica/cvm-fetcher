"""Convert raw CVM open data into the Hive-partitioned lake.

Each raw file lands in
``<lake>/cvm/<group>/[ano=<ano>/][mes=<mes>/]<file_key>.parquet``.
Monthly datasets (e.g. Informes Diários de Fundos) are partitioned by ``ano=/mes=``;
annual reports (e.g. DFP) by ``ano=``; and static registrations (cadastros) are stored
unpartitioned.
"""

from __future__ import annotations

import logging
import re
import tempfile
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import polars as pl
    from quantilica.analytics.lake import (
        LakeError,
        LakeWriter,
        output_id,
    )
    from quantilica.core.files import decompress_archive
    from quantilica.core.lake import (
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
from cvm_fetcher.reader import read_csv_smart
from cvm_fetcher.tipos import codigo_overrides, eh_coluna_de_codigo, tipo_overrides
from cvm_fetcher.zips import zip_sem_arquivos

SOURCE_ID = "cvm"

logger = logging.getLogger(__name__)

#: Revisão do layout do lake para os ZIPs: incremente SÓ quando mudar como chaves,
#: partições ou o filtro de membros são derivados (``composite_file_key``,
#: ``resolve_partitions``, quais membros do ZIP viram saída). É gravada no rodapé
#: de cada Parquet de ZIP (``quantilica.converter``) e conferida antes do pulo:
#: com outra revisão no lake, o ZIP é reconvertido. Não é a versão do pacote, que
#: muda sem mexer no layout. A reconversão não apaga as saídas de chaves antigas.
LAKE_LAYOUT_REVISION = 1

#: Revisão do que o conversor grava, por dataset: sobe quando a mudança não toca o
#: bruto, só o tipo ou o valor das colunas (``LAKE_LAYOUT_REVISION`` não serve: ele
#: reconverte todo ZIP). O ``LakeWriter`` grava a revisão em cada Parquet e, com
#: ``if_converter_older``, reconverte sozinho no build seguinte o que foi gravado
#: com revisão menor (ausente vale 0), sem ``--force``. Dataset fora do mapa não
#: declara revisão e nada muda para ele.
#:
#: 1: CEP, DDD, telefone e CPF passam a texto; ``fip-inf`` passa a ter as colunas
#: numéricas sempre decimais (``cvm_fetcher.tipos``). Mudar de novo o tipo de uma
#: coluna de um dataset pede subir o valor dele aqui.
#:
#: Atenção: subir a revisão de um dataset pesado (``fi-cda``, ``fi-inf-diario``)
#: reconverte tudo dele no build diário, sem interruptor. Combine antes.
REVISAO_DO_CONVERSOR: dict[str, int] = {
    dataset: 1
    for dataset in (
        "adm-cart-cad",
        "agente-auton-cad",
        "agente-fiduc-cad",
        "auditor-cad",
        "cia-cad",
        "cia-fca",
        "cia-fre",
        "consultor-cad",
        "fi-lamina",
        "fii-inf-anual",
        "fip-inf",
        "intermed-cad",
    )
}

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


def _cast_code_columns(df: pl.DataFrame) -> pl.DataFrame:
    """Garante que as colunas de código permaneçam como pl.String."""
    exprs = [
        pl.col(col).cast(pl.String)
        for col in df.columns
        if eh_coluna_de_codigo(col) and df.schema[col] != pl.String
    ]
    return df.with_columns(exprs) if exprs else df


def _detect_code_overrides(path: Path, group: str | None = None) -> dict[str, Any]:
    """Detecta pelo cabeçalho as colunas de tipo fixo, para leitura direta.

    Colunas de código (CNPJ, CPF, CEP, DDD, telefone, ISIN, código CVM) saem como
    ``pl.String``; as do dataset ``group`` que têm tipo fixo em
    ``TIPOS_POR_DATASET`` saem no tipo declarado.
    """
    try:
        with open(path, "rb") as f:
            line = f.readline().decode("latin-1", errors="replace").strip()
        headers = [h.strip('" ') for h in line.split(";")]
        return {**tipo_overrides(group, headers), **codigo_overrides(headers)}
    except Exception as exc:  # noqa: BLE001 - cabeçalho ilegível não deve abortar a conversão
        logger.warning(
            "%s: cabeçalho ilegível (%s); sem override de tipo; "
            "colunas de código podem vir tipadas errado",
            path.name,
            exc,
        )
        return {}


def _read_csv_with_codes(path: Path, group: str | None = None) -> pl.DataFrame:
    """Lê um CSV da CVM com os tipos fixos (códigos como texto, esquema estável).

    Se o tipo fixo de uma coluna numérica não couber nos valores do arquivo
    (texto onde se esperava número), só essa coluna sai como texto, com um aviso
    (dado depois da segunda leitura): a conversão não falha por isso.
    """
    overrides = _detect_code_overrides(path, group)
    try:
        df = read_csv_smart(path, schema_overrides=overrides)
    except pl.exceptions.PolarsError:
        fixos = {c: t for c, t in overrides.items() if t != pl.String}
        if not fixos:
            raise
        # Só a coluna que não cabe no tipo fixo fica como texto: lê as fixas como
        # texto (se ainda falhar, o erro é de outra causa e segue) e converte
        # cada uma; as que não convertem ficam texto, com aviso.
        df = read_csv_smart(
            path,
            schema_overrides={**overrides, **{c: pl.String for c in fixos}},
        )
        falhas = []
        for coluna, tipo in fixos.items():
            try:
                # Vazio (ou só espaços) é nulo, não texto: uma coluna sem valor
                # nenhum não deve virar texto por causa disso.
                limpo = pl.col(coluna).str.strip_chars()
                limpo = pl.when(limpo == "").then(None).otherwise(limpo)
                df = df.with_columns(limpo.cast(tipo, strict=True).alias(coluna))
            except pl.exceptions.PolarsError:
                falhas.append(coluna)
        if falhas:
            logger.warning(
                "%s: tipo fixo não coube nos valores (%s); essas colunas ficam "
                "como texto",
                path.name,
                ", ".join(sorted(falhas)),
            )
    return _cast_code_columns(df)


def _novo_writer(
    dataset_dir: Path,
    descriptor: DatasetDescriptor,
    group: str,
    *,
    force: bool = False,
) -> LakeWriter:
    """``LakeWriter`` do dataset, com a revisão do conversor dele (se houver)."""
    return LakeWriter(
        dataset_dir,
        descriptor,
        force=force,
        converter_revision=REVISAO_DO_CONVERSOR.get(group),
        if_converter_older=True,
    )


def _zip_converter_tag() -> str:
    """Tag gravada nos Parquets de ZIP: só a revisão do layout, nunca a versão."""
    return f"cvm-fetcher layout-{LAKE_LAYOUT_REVISION}"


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
    writer: LakeWriter, path: Path, partitions: dict[str, str]
) -> int | None:
    """Quantas saídas do ZIP ``path`` já estão no lake, sem abrir o ZIP.

    Os nomes dos membros só se conhecem abrindo o ZIP, e abri-lo no bruto
    (montagem de rede lenta) é o que o build sem mudança deve evitar. A conversão
    declara ao lake, antes da primeira gravação, todas as saídas do ZIP
    (``origin_outputs``); aqui, ``LakeWriter.origin_complete`` confirma, só pelos
    rodapés e pelo sidecar, que todas existem com o sha256 atual e foram gravadas
    na revisão atual do layout (``LAKE_LAYOUT_REVISION``). Devolve o número de
    saídas, ou ``None`` quando o ZIP não está completo no lake (conversão
    interrompida, membro que falhou, Parquet gravado antes da declaração, outro
    sha256, outra revisão) ou quando a partição do nome não é a das saídas
    declaradas: aí o ZIP é aberto e convertido como antes. Sem ``force``, sempre a
    pré-checagem.

    Os nomes dos membros não se sabem sem abrir o ZIP, então ``expected=`` não
    cabe aqui: a conferência do prefixo de partição das saídas declaradas segue
    valendo.
    """
    if writer.force or not writer.origin_complete(path, converter=_zip_converter_tag()):
        return None
    saidas = writer.origin_outputs(path)
    prefixo = output_id(partitions, "")
    if not saidas or not all(o.startswith(prefixo) for o in saidas):
        return None
    return len(saidas)


def _revisao_do_layout_velha(writer: LakeWriter, path: Path) -> bool:
    """O ZIP está completo no lake, mas gravado em outra revisão do layout.

    Nesse caso o conteúdo antigo ainda "está em dia" para o ``is_current`` de cada
    membro (mesmo sha256, mesma declaração), que pularia a regravação e deixaria a
    revisão velha no rodapé para sempre: o ZIP seria aberto a cada build. A
    conversão regrava os membros, então, com um escritor ``force``.
    """
    if writer.force:
        return False
    return writer.origin_complete(path) and not writer.origin_complete(
        path, converter=_zip_converter_tag()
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
    for group in GROUPS:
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
                    ),
                    group,
                    force=force,
                )
            writer = writers[writer_key]

            if path.suffix.lower() == ".csv":
                try:
                    # Em dia no lake: pula antes de ler (ou detectar o cabeçalho
                    # de) o bruto, que pode estar numa montagem de rede lenta.
                    if writer.is_current(path, partitions=part_vals):
                        result.skipped += 1
                        continue
                    df = _read_csv_with_codes(path, group)
                    written = writer.write_polars(
                        df,
                        path,
                        partitions=part_vals,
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
                    message = str(exc).strip()
                    first_line = message.splitlines()[0] if message else repr(exc)
                    result.errors.append(f"{path.name}: {first_line}")
                    continue

            elif path.suffix.lower() == ".zip":
                zip_writer = writer
                try:
                    em_dia = _zip_outputs_current(writer, path, part_vals)
                    if em_dia is None and _revisao_do_layout_velha(writer, path):
                        zip_writer = _novo_writer(
                            writer.dataset_dir, writer.descriptor, group, force=True
                        )
                except Exception as exc:  # noqa: BLE001 - na dúvida, converte como antes
                    logger.warning(
                        "%s: pré-checagem do lake falhou (%s)", path.name, exc
                    )
                    em_dia = None
                if em_dia is not None:
                    outputs = (
                        writer.origin_outputs(path, converter=_zip_converter_tag())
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
                    message = str(exc).strip()
                    first_line = message.splitlines()[0] if message else repr(exc)
                    result.errors.append(f"{path.name}: {first_line}")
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
                        for member in members:
                            key = keys[member]
                            if zip_writer.is_current(
                                path,
                                partitions=part_vals,
                                file_key_name=key,
                                origin_outputs=saidas,
                            ):
                                result.skipped += 1
                                continue
                            df = _read_csv_with_codes(member, group)
                            written = zip_writer.write_polars(
                                df,
                                path,
                                partitions=part_vals,
                                file_key_name=key,
                                converter=_zip_converter_tag(),
                                origin_outputs=saidas,
                            )
                            if written.status == "skipped":
                                result.skipped += 1
                            else:
                                result.converted += 1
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
                        message = str(exc).strip()
                        first_line = message.splitlines()[0] if message else repr(exc)
                        result.errors.append(f"{path.name}: {first_line}")
                        continue

        return result


converter = LakeConverter()
