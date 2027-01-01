"""Typer plugin for quantilica-cli integration."""

from __future__ import annotations

import datetime as dt
import json
import logging
import os
import zipfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

import typer
from quantilica.cli.sdk import (
    PENDING_PUBLICATION_REASON,
    FetcherApp,
    make_resolve_groups,
)
from quantilica.cli.ui import get_console
from quantilica.core.exceptions import EmptyPayloadError
from quantilica.core.lazy_convert import lazy_lake_convert
from quantilica.core.registry import FetcherInfo
from quantilica.core.sync import FreshnessPolicy

from .catalog import GROUP_ALIASES as CATALOG_GROUP_ALIASES
from .catalog import GROUPS, MACRO_ALIASES, list_canonical_datasets
from .contracts import DatasetEntry
from .laterais import guardar, guardar_destino, marca, marcas, sidecar, versoes
from .storage import DataRepository
from .zips import zip_sem_arquivos

__all__ = ["app", "fetcher", "path_builder", "resolve_groups"]

console = get_console()
_LOG = logging.getLogger(__name__)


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


class _ZipSemArquivosError(EmptyPayloadError):
    """A fonte publicou um ZIP sem arquivos (e a versão foi descartada)."""


class _AindaNaoPublicado(Path):
    """O destino de uma entrada que a fonte ainda não publicou: o arquivo não existe.

    O tipo leva o aviso de ``download_entry`` a ``download_skip_reason`` sem estado no
    app (os downloads correm em várias threads).
    """


def _do_mes_corrente(entry: dict[str, Any]) -> bool:
    """A entrada é mensal e do mês de hoje (anual e de outro mês: ``False``)."""
    hoje = dt.date.today()
    return (entry.get("year"), entry.get("month")) == (hoje.year, hoje.month)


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

    Antes do download, o nome pedido, as versões do dia dele e as do dia mais recente
    da chave (e o manifesto de cada uma) ganham uma cópia lateral oculta (hard link
    ``.<nome>.<pid>-<token>.antes``, nome único por chamada; ver
    :mod:`cvm_fetcher.laterais`). Com o carimbo pelo download o cliente já não troca o
    conteúdo de um bruto íntegro, mas a guarda não sabe qual cliente está instalado (um
    ``quantilica-core`` ou um ``quantilica-cli`` anterior grava por cima do nome
    pedido), e um arquivo que o cliente substituiu por provar-se corrompido também deve
    voltar, com o manifesto da edição boa, se o que o substituiu é um ZIP vazio. Por
    isso a cópia lateral é sempre feita: se o ZIP novo é vazio, o que foi trocado volta
    ao lugar e o que é novo é removido.

    Uma edição que a fonte serve com data anterior à da versão que o disco já tem (uma
    réplica defasada) não é gravada, e o cliente avisa no log; é o único caso em que uma
    republicação real da CVM, com data para trás no mesmo dia, não é guardada.

    ZIP vazio do mês corrente: na virada do mês a CVM cria o arquivo do mês novo antes
    de ele ter conteúdo. A versão vazia é descartada do mesmo jeito, mas a entrada conta
    como ainda não publicada (pulada, motivo ``pending-publication``), como o 404 de
    :mod:`cvm_fetcher._catalog_base`, e não como erro. Só vale para a entrada mensal do
    mês de hoje da qual o disco não tem nenhuma versão: se já houve uma com conteúdo, o
    ZIP vazio é um defeito da fonte; em mês anterior, também.
    """

    stamp_from_response = True

    def download_entry(
        self, entry: dict[str, Any], output_dir: Path, **kwargs: Any
    ) -> Path:
        try:
            return super().download_entry(entry, output_dir, **kwargs)
        except _ZipSemArquivosError:
            destino = self.path_builder(output_dir, entry, None)
            if not _do_mes_corrente(entry) or versoes(destino):
                raise
            _LOG.info(
                "%s: ZIP do mês corrente ainda sem arquivos na fonte; entrada pulada",
                entry.get("url"),
            )
            return _AindaNaoPublicado(destino)

    def download_skip_reason(self, entry: dict[str, Any], path: Path) -> str | None:
        if isinstance(path, _AindaNaoPublicado):
            return PENDING_PUBLICATION_REASON
        return super().download_skip_reason(entry, path)

    def _download_file(self, url: str, output: Path, *args: Any, **kwargs: Any) -> Path:
        antes = marcas(output)
        laterais = guardar(output)
        kwargs = _com_guarda_do_destino(kwargs, antes, laterais)
        try:
            path = super()._download_file(url, output, *args, **kwargs)
            if path.suffix.lower() == ".zip" and marca(path) != antes.get(path.name):
                try:
                    vazio = zip_sem_arquivos(path)
                except (OSError, zipfile.BadZipFile):
                    return path  # corrompido é assunto da validação do cliente
                if vazio:
                    path.unlink(missing_ok=True)
                    sidecar(path).unlink(missing_ok=True)
                    # O que o cliente trocou (o nome pedido regravado por um núcleo
                    # anterior, ou uma cópia que se provou corrompida) volta, com o
                    # manifesto; o que o ZIP vazio criou de novo fica removido.
                    for original, lateral in laterais:
                        # Só o que ESTA chamada trocou: outro processo pode ter
                        # consertado outra versão nesse meio tempo.
                        if original not in (path, sidecar(path)):
                            continue
                        trocado = marca(original) != antes.get(original.name)
                        if lateral.exists() and trocado:
                            os.replace(lateral, original)
                    raise _ZipSemArquivosError(
                        f"{url}: a fonte publicou um ZIP sem arquivos; "
                        "versão descartada"
                    )
            return path
        finally:
            for _, lateral in laterais:
                lateral.unlink(missing_ok=True)


def _com_guarda_do_destino(
    kwargs: dict[str, Any],
    antes: dict[str, tuple[int, int] | None],
    laterais: list[tuple[Path, Path]],
) -> dict[str, Any]:
    """Embrulha ``target_for_last_modified`` para guardar também o destino final.

    O destino que o cliente escolhe pela data da resposta pode ser um nome que a guarda
    não cobriu; ao ser calculado ele ganha lateral (sem duplicar o que já tem) e a
    marca de antes, para que um ZIP vazio o devolva com o manifesto.
    """
    destino_de: Callable[[dt.datetime], Path] | None = kwargs.get(
        "target_for_last_modified"
    )
    if not callable(destino_de):
        return kwargs

    def com_guarda(modificado: dt.datetime) -> Path:
        destino = destino_de(modificado)
        antes.setdefault(destino.name, marca(destino))
        antes.setdefault(sidecar(destino).name, marca(sidecar(destino)))
        laterais.extend(guardar_destino(destino, laterais))
        return destino

    return {**kwargs, "target_for_last_modified": com_guarda}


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


convert = lazy_lake_convert(
    "cvm_fetcher",
    install_name="cvm",
    doc="Converte arquivos brutos da CVM para o lake Hive (Parquet).",
)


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
