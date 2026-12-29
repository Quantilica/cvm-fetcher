"""Typer plugin for quantilica-cli integration."""

from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import zipfile
from pathlib import Path
from typing import Any

import typer
from quantilica.cli.sdk import FetcherApp, make_resolve_groups
from quantilica.cli.ui import get_console
from quantilica.core.exceptions import EmptyPayloadError
from quantilica.core.lake import file_key
from quantilica.core.registry import FetcherInfo
from quantilica.core.sync import FreshnessPolicy

from .catalog import GROUP_ALIASES as CATALOG_GROUP_ALIASES
from .catalog import GROUPS, MACRO_ALIASES, list_canonical_datasets
from .contracts import DatasetEntry
from .storage import DataRepository
from .zips import zip_sem_arquivos

__all__ = ["app", "fetcher", "path_builder", "resolve_groups"]

console = get_console()


def _out(text: str) -> None:
    """Imprime texto literal no console Rich compartilhado (sem markup/quebra)."""
    console.print(text, markup=False, highlight=False, emoji=False, soft_wrap=True)


# Resolver canônico — make_resolve_groups espera alias -> lista de ids canônicos.
resolve_groups = make_resolve_groups(
    {gid: info.to_dict() for gid, info in GROUPS.items()},
    MACRO_ALIASES,
)


def sdk_list_datasets(group: str) -> list[dict[str, Any]]:
    """Hook de catálogo exigido pelo ``FetcherApp``.

    Recebe sempre um id canônico (o ``FetcherApp`` resolve alias → grupos),
    então consulta o catálogo sem expansão de macro-alias — expandir aqui
    duplicaria entradas de grupos que também são macro (``ofertas``).

    Args:
        group: Grupo canônico (id já resolvido pelo SDK).

    Returns:
        list[dict[str, Any]]: Entradas no schema canônico do SDK.
    """
    entries: list[DatasetEntry] = list_canonical_datasets(group)
    return [entry.to_dict() for entry in entries]


def path_builder(
    output_dir: Path, entry: dict[str, Any], last_modified: dt.date | None
) -> Path:
    """Construir o caminho de destino de uma entrada.

    Args:
        output_dir: Diretório raiz de saída.
        entry: Entrada de dataset no schema do SDK.
        last_modified: Data de modificação remota (carimbo).

    Returns:
        Path: Caminho destino ``{output}/{grupo}/{arquivo carimbado}``.
    """
    return DataRepository(output_dir).path_for_entry(entry, last_modified=last_modified)


class _CvmFetcherApp(FetcherApp):
    """``FetcherApp`` da CVM: carimbo pelo arquivo baixado e ZIP sem arquivos recusado.

    ``stamp_from_response``: o nome do bruto (``@AAAAMMDD``) leva a data do
    ``Last-Modified`` do arquivo que veio no GET, não a da consulta anterior, e uma
    edição que cai num nome já ocupado por outro conteúdo (a CVM regrava o ZIP do
    mês por cima, várias vezes) é gravada ao lado, com carimbo de hora
    (``@AAAAMMDDTHHMMSS``), em vez de sobrescrever a anterior. Isso depende do
    ``quantilica-core`` e do ``quantilica-cli`` que trazem o carimbo pelo download;
    com versões anteriores a opção é ignorada e o cliente grava no nome pedido.

    A CVM chegou a publicar o ZIP de ofertas vazio (22 bytes, só o registro de
    fim). O cliente HTTP aceita essa assinatura, então o download gravava uma
    versão nova vazia, que passava a ser a vigente do bruto. Aqui o ZIP recém
    baixado é aberto; sem nenhum membro, a versão e o manifesto são removidos e o
    download falha (falha transitória: a próxima rodada tenta de novo, e a versão
    anterior segue vigente). Um ZIP que já estava no disco e foi dado como em dia
    (ou já tinha o mesmo conteúdo) não é tocado.

    Antes do download, cada versão do mesmo arquivo na pasta (e o manifesto dela)
    ganha uma cópia lateral oculta (hard link ``.<nome>.antes``). Com o carimbo pelo
    download o cliente já não troca o conteúdo de um bruto íntegro, mas a guarda não
    sabe qual cliente está instalado (um ``quantilica-core`` ou um ``quantilica-cli``
    anterior grava por cima do nome pedido) nem qual nome o cliente vai escolher, e
    um arquivo que o cliente substituiu por provar-se corrompido também deve
    voltar, com o manifesto da edição boa, se o que o substituiu é um ZIP vazio. Por
    isso a cópia lateral é sempre feita: se o ZIP novo é vazio, o que foi trocado
    volta ao lugar e o que é novo é removido.
    """

    stamp_from_response = True

    def _download_file(self, url: str, output: Path, *args: Any, **kwargs: Any) -> Path:
        antes = _marcas(output)
        laterais = _guardar(output)
        try:
            path = super()._download_file(url, output, *args, **kwargs)
            if path.suffix.lower() == ".zip" and _marca(path) != antes.get(path.name):
                try:
                    vazio = zip_sem_arquivos(path)
                except (OSError, zipfile.BadZipFile):
                    return path  # corrompido é assunto da validação do cliente
                if vazio:
                    path.unlink(missing_ok=True)
                    _sidecar(path).unlink(missing_ok=True)
                    # O que o cliente trocou (o nome pedido regravado por um núcleo
                    # anterior, ou uma cópia que se provou corrompida) volta, com o
                    # manifesto; o que o ZIP vazio criou de novo fica removido.
                    for original, lateral in laterais:
                        trocado = _marca(original) != antes.get(original.name)
                        if lateral.exists() and trocado:
                            os.replace(lateral, original)
                    raise EmptyPayloadError(
                        f"{url}: a fonte publicou um ZIP sem arquivos; "
                        "versão descartada"
                    )
            return path
        finally:
            for _, lateral in laterais:
                lateral.unlink(missing_ok=True)


def _sidecar(path: Path) -> Path:
    return path.with_name(f"{path.name}.manifest.json")


def _versoes(output: Path) -> list[Path]:
    """As versões do mesmo arquivo lógico (chave e extensão) que estão na pasta.

    O destino final pode ser outro nome da mesma chave (o do dia da resposta ou o
    irmão com hora), então o "já estava lá" olha todas as versões da chave.
    """
    chave = file_key(output)
    try:
        return [
            p
            for p in output.parent.iterdir()
            if p.suffix.lower() == output.suffix.lower()
            and file_key(p) == chave
            and p.is_file()
            and not p.name.startswith(".")
        ]
    except OSError:
        return []


def _marcas(output: Path) -> dict[str, tuple[int, int] | None]:
    """A marca de cada versão da pasta e do manifesto dela, por nome."""
    marcas: dict[str, tuple[int, int] | None] = {}
    for versao in _versoes(output):
        marcas[versao.name] = _marca(versao)
        marcas[_sidecar(versao).name] = _marca(_sidecar(versao))
    return marcas


def _guardar(output: Path) -> list[tuple[Path, Path]]:
    """Cópias laterais ocultas de cada versão e do manifesto dela no disco.

    Hard link (ou cópia, se o link falhar): a troca do nome que o cliente faz
    mantém o conteúdo anterior no link.
    """
    pares = []
    for versao in _versoes(output):
        for original in (versao, _sidecar(versao)):
            if not original.is_file():
                continue
            lateral = original.with_name(f".{original.name}.antes")
            lateral.unlink(missing_ok=True)
            try:
                os.link(original, lateral)
            except OSError:
                shutil.copy2(original, lateral)
            pares.append((original, lateral))
    return pares


def _marca(path: Path) -> tuple[int, int] | None:
    """(inode, tamanho) do arquivo, ou ``None`` se não existe.

    O núcleo grava num temporário e troca o nome, então um arquivo recém-gravado
    tem inode novo; acertar o mtime de um arquivo que já guardava o mesmo
    conteúdo não o muda.
    """
    try:
        stat = path.stat()
    except OSError:
        return None
    return stat.st_ino, stat.st_size


fetcher = _CvmFetcherApp(
    name="cvm-fetcher",
    help="Dados abertos da CVM (Comissão de Valores Mobiliários).",
    info=FetcherInfo(
        id="cvm",
        nome="CVM - Dados Abertos",
        orgao="Comissão de Valores Mobiliários (CVM)",
        licenca="Open Data Commons Open Database License (ODbL)",
        homepage="https://dados.cvm.gov.br/dados/",
        cadencia="daily",
        dominio="financas",
    ),
    groups_dict={gid: info.to_dict() for gid, info in GROUPS.items()},
    aliases_dict=CATALOG_GROUP_ALIASES,
    list_datasets=sdk_list_datasets,
    path_builder=path_builder,
    default_output=Path("/data/cvm"),
    freshness_policy=FreshnessPolicy.HEAD_OR_MANIFEST,
)

app = fetcher.app


def _convert_impl(input_dir: Path, output_dir: Path) -> int:
    """Converter CSVs (diretos ou dentro de ZIPs) para Parquet.

    Args:
        input_dir: Diretório de origem com dados brutos.
        output_dir: Diretório de destino dos Parquet.

    Returns:
        int: Quantidade de Parquet gerados.
    """
    try:
        from .wrangling import convert_all
    except ImportError as exc:
        raise ImportError(
            "Conversão para Parquet requer o extra 'analysis'. "
            "Instale com: quantilica install cvm --extra analysis"
        ) from exc

    return convert_all(input_dir, output_dir)


def convert(
    input_dir: Path,
    lake_dir: Path,
    *,
    dataset: list[str] | None = None,
    force: bool = False,
) -> Any:
    """Converte arquivos brutos da CVM para o lake Hive (Parquet)."""
    try:
        from cvm_fetcher import lake
    except ImportError as exc:
        raise ImportError(
            "Conversão para o lake requer o extra 'analysis'. "
            "Instale com: quantilica install cvm --extra analysis"
        ) from exc

    return lake.converter.convert(input_dir, lake_dir, datasets=dataset, force=force)


def discover_cmd(
    as_json: bool = typer.Option(False, "--json", help="Saída em JSON"),
    fail_on_change: bool = typer.Option(
        False, "--fail-on-change", help="Sai com código 1 se houver novidade"
    ),
) -> None:
    """Detecta diretórios e arquivos novos da CVM que o catálogo não conhece."""
    from .discover import DiscoverError, discover

    try:
        report = discover()
    except DiscoverError as exc:
        _out(f"Não consegui ler o índice da CVM: {exc}")
        raise typer.Exit(2) from None
    except Exception as exc:  # noqa: BLE001 - qualquer falha é erro, nunca "sem novidades"
        _out(f"Não consegui ler o índice da CVM: {type(exc).__name__}: {exc}")
        raise typer.Exit(2) from None
    if as_json:
        _out(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
    else:
        _out(f"{report.known} arquivo(s) da fonte já estão no catálogo.")
        for path in report.new_dirs:
            _out(f"DIRETÓRIO NOVO {path}")
        for item in report.new_files:
            _out(f"ARQUIVO NOVO   {item['dir']}{item['file']}")
        for item in report.staged_files:
            _out(
                f"CSV SOLTO      {item['dir']}{item['file']} "
                "(membro de ZIP que o catálogo já tem; só registrado)"
            )
        for item in report.missing_files:
            _out(
                f"SUMIU          {item['dir']}{item['file']} "
                f"({item['group']}: o catálogo baixa e a pasta não lista)"
            )
        for path in report.missing_dirs:
            _out(f"PASTA SUMIU    {path}")
        if not report.has_changes:
            _out("Sem novidades em relação ao catálogo.")
    if fail_on_change and report.has_changes:
        raise typer.Exit(1)


fetcher.attach_command(discover_cmd, name="discover")
fetcher.command_convert(convert)
fetcher.command_pipeline(convert)
