"""Typer plugin for quantilica-cli integration."""

from __future__ import annotations

import datetime as dt
import os
import shutil
import zipfile
from pathlib import Path
from typing import Any

from quantilica.cli.sdk import FetcherApp, make_resolve_groups
from quantilica.core.exceptions import EmptyPayloadError
from quantilica.core.registry import FetcherInfo
from quantilica.core.sync import FreshnessPolicy

from .catalog import GROUP_ALIASES as CATALOG_GROUP_ALIASES
from .catalog import GROUPS, MACRO_ALIASES, list_canonical_datasets
from .contracts import DatasetEntry
from .storage import DataRepository
from .zips import zip_sem_arquivos

__all__ = ["app", "fetcher", "path_builder", "resolve_groups"]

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
    """``FetcherApp`` que recusa o ZIP sem arquivos publicado pela fonte.

    A CVM chegou a publicar o ZIP de ofertas vazio (22 bytes, só o registro de
    fim). O cliente HTTP aceita essa assinatura, então o download gravava uma
    versão nova vazia, que passava a ser a vigente do bruto. Aqui o ZIP recém
    baixado é aberto; sem nenhum membro, a versão e o manifesto são removidos e o
    download falha (falha transitória: a próxima rodada tenta de novo, e a versão
    anterior segue vigente). Um ZIP que já estava no disco e foi dado como em dia
    não é tocado.
    """

    def _download_file(self, url: str, output: Path, *args: Any, **kwargs: Any) -> Path:
        antes = _marca(output)
        laterais = _guardar(output)
        try:
            path = super()._download_file(url, output, *args, **kwargs)
            if path.suffix.lower() == ".zip" and _marca(path) != antes:
                try:
                    vazio = zip_sem_arquivos(path)
                except (OSError, zipfile.BadZipFile):
                    return path  # corrompido é assunto da validação do cliente
                if vazio:
                    path.unlink(missing_ok=True)
                    _sidecar(path).unlink(missing_ok=True)
                    # Se o núcleo regravou o mesmo nome (uma versão legítima já no
                    # disco), a cópia lateral volta ao lugar.
                    for original, lateral in laterais:
                        if lateral.exists():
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


def _guardar(output: Path) -> list[tuple[Path, Path]]:
    """Cópias laterais ocultas do arquivo e do manifesto que já estão no disco.

    Hard link (ou cópia, se o link falhar): ``temp.replace(target)`` do núcleo
    troca o nome, e o link mantém o conteúdo anterior.
    """
    pares = []
    for original in (output, _sidecar(output)):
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
    """(mtime, tamanho) do arquivo, ou ``None`` se não existe."""
    try:
        stat = path.stat()
    except OSError:
        return None
    return stat.st_mtime_ns, stat.st_size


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


fetcher.command_convert(convert)
fetcher.command_pipeline(convert)
