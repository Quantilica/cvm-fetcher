"""Descoberta de diretórios e arquivos novos da CVM frente ao catálogo.

Só lê e relata: não baixa dado, não altera o catálogo e não grava nada em disco.

O portal de dados abertos (``https://dados.cvm.gov.br/dados/``) é um índice de
diretório Nginx. Esta rotina desce pela árvore que o catálogo conhece, um GET por
diretório (raiz, cada nível até as pastas ``DADOS``), e relata:

- ``new_dirs``: diretório da fonte que o catálogo não conhece (domínio novo na
  raiz, produto novo dentro de ``DOC/`` ou ``CAD/``, subpasta ``HIST``...). Não
  desce neles. As pastas ``META`` (dicionários de dados) e ``Temp`` (rascunho da
  CVM) são ignoradas por desenho;
- ``new_files``: arquivo de uma pasta ``DADOS`` do catálogo que nenhuma entrada
  cobre (período fora da janela do catálogo, arquivo de nome novo);
- ``staged_files``: CSV solto na pasta que parece membro de um ZIP do catálogo
  listado na mesma pasta (``inf_mensal_fidc_tab_I_202611.csv`` ao lado de
  ``inf_mensal_fidc_202611.zip``: mesmo prefixo, mesmo período). A CVM deixa esses
  CSV na pasta por alguns minutos enquanto regera o ZIP do período. Só são
  registrados: não contam como mudança, porque o conteúdo já chega pelo ZIP. A
  regra olha só os nomes (uma tabela nova com o mesmo prefixo e período também
  cai aqui) e não vale sem o ZIP do período na listagem;
- ``missing_files``: entrada do catálogo que a pasta já não lista. As entradas
  ``pending_publication`` ficam de fora: o período que a CVM ainda não publicou é o
  caso esperado, não um achado;
- ``missing_dirs``: pasta que o catálogo usa e a fonte respondeu 404.

Falha de leitura nunca vira "nada novo": fonte fora do ar, bloqueio ou índice que
não parece um índice de diretório levantam :class:`DiscoverError`, com uma
``kind`` que classifica a causa.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from typing import Any
from urllib.parse import unquote

from ._catalog_base import CVM_BASE_URL
from .contracts import DatasetEntry

__all__ = ["DiscoverError", "DiscoverReport", "discover", "parse_index"]

# Subpastas que a CVM mantém ao lado dos dados e que não são conjuntos de dados.
IGNORED_DIRS = frozenset({"META", "Temp"})

_TIMEOUT = 60.0
_INDEX_RE = re.compile(r"<title>\s*Index of [^<]*</title>", re.IGNORECASE)
# ``<prefixo>_<período>``: o período é o ano (``2026``) ou o mês (``202611``) no fim.
_ZIP_STEM_RE = re.compile(r"^(?P<prefix>.+)_(?P<period>\d{4}(?:\d{2})?)$")


class DiscoverError(RuntimeError):
    """Falha ao ler a fonte, com a causa classificada em ``kind``.

    ``kind``: ``indisponivel`` (rede, tempo esgotado ou HTTP 5xx), ``bloqueado``
    (401, 403 ou 429), ``nao_encontrada`` (404 no que deveria existir: a raiz) ou
    ``layout`` (a resposta não é um índice de diretório).
    """

    def __init__(self, kind: str, message: str) -> None:
        super().__init__(f"[{kind}] {message}")
        self.kind = kind


class _Anchors(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            for name, value in attrs:
                if name == "href" and value:
                    self.hrefs.append(value.strip())


def parse_index(html: str) -> tuple[list[str], list[str]]:
    """Subdiretórios e arquivos listados em um índice Nginx.

    Args:
        html: Corpo da página ``Index of /dados/...``.

    Returns:
        ``(diretórios, arquivos)``: nomes (diretórios com a barra final), ordenados,
        sem o link para o pai, a ordenação do índice nem os links absolutos do
        tema do portal.

    Raises:
        DiscoverError: Se o texto não parece um índice de diretório.
    """
    if not _INDEX_RE.search(html):
        raise DiscoverError("layout", "a resposta não é um índice de diretório")
    parser = _Anchors()
    parser.feed(html)
    dirs: set[str] = set()
    files: set[str] = set()
    for href in parser.hrefs:
        if href.startswith(("/", "?", "#", "../", "./", "http:", "https:")):
            continue
        name = unquote(href)
        (dirs if name.endswith("/") else files).add(name)
    return sorted(dirs), sorted(files)


@dataclass
class DiscoverReport:
    """Resultado de :func:`discover`."""

    known: int = 0
    new_dirs: list[str] = field(default_factory=list)
    new_files: list[dict[str, str]] = field(default_factory=list)
    staged_files: list[dict[str, str]] = field(default_factory=list)
    missing_files: list[dict[str, str]] = field(default_factory=list)
    missing_dirs: list[str] = field(default_factory=list)

    @property
    def has_changes(self) -> bool:
        """Há diretório ou arquivo fora do catálogo, ou entrada que a fonte retirou.

        ``staged_files`` não conta: é só o registro de CSV de período que o
        catálogo já cobre pelo ZIP.
        """
        return bool(
            self.new_dirs or self.new_files or self.missing_files or self.missing_dirs
        )

    def to_dict(self) -> dict[str, Any]:
        """Converte o relatório em dict serializável."""
        data = asdict(self)
        data["has_changes"] = self.has_changes
        return data


def _default_client() -> Any:
    """Cliente padrão do host (``QUANTILICA_HTTP_*``, SSL, CA), com plano B do core."""
    try:
        from quantilica.cli.sdk import default_client
    except ImportError:  # CLI autônoma, sem o host instalado
        from quantilica.core.http import HttpClient, resolve_verify_from_env

        return HttpClient(
            timeout=_TIMEOUT, verify=resolve_verify_from_env(), emulate_browser=True
        )
    return default_client()


def _fetch_index(client: Any, url: str) -> str | None:
    """GET do índice; ``None`` no 404; outra falha vira :class:`DiscoverError`."""
    from quantilica.core.http import HttpStatusError

    try:
        return client.get_text(url)
    except HttpStatusError as exc:
        status = exc.status_code
        if status == 404:
            return None
        kind = "bloqueado" if status in (401, 403, 429) else "indisponivel"
        raise DiscoverError(kind, f"HTTP {status} em {url}") from exc
    except Exception as exc:
        raise DiscoverError(
            "indisponivel", f"{type(exc).__name__} ao ler {url}: {exc}"
        ) from exc


def _is_staged_member(
    name: str, catalog: dict[str, DatasetEntry], listed: Iterable[str]
) -> bool:
    """O arquivo parece um CSV solto de um período cujo ZIP está na pasta?

    O ZIP ``inf_mensal_fidc_202611.zip`` traz ``inf_mensal_fidc_tab_I_202611.csv``;
    ``inf_mensal_fii_2026.zip`` traz ``inf_mensal_fii_geral_2026.csv``. Vale quando
    o ZIP do mesmo período está **na listagem atual** da pasta, é do catálogo e não
    está marcado como ``pending_publication``, e o nome do CSV começa pelo prefixo
    inteiro do ZIP (``inf_mensal_fidc``; sem exigir ``_`` depois, há membros como
    ``cda_fie`` num ZIP ``cda_fi``) e termina em ``_<período>.csv``. Sem o ZIP na
    listagem (período pendente, ZIP ausente), o CSV é arquivo novo: pode ser mudança
    de layout.

    A regra olha só os nomes: uma tabela nova do mesmo produto e período
    (``tab_XI``) é indistinguível de um membro do ZIP sem baixá-lo, e também fica
    em ``staged_files``.
    """
    if not name.lower().endswith(".csv"):
        return False
    stem = name[: -len(".csv")].lower()
    present = set(listed)
    for zip_name, entry in catalog.items():
        if (
            not zip_name.lower().endswith(".zip")
            or entry.pending_publication
            or zip_name not in present
        ):
            continue
        match = _ZIP_STEM_RE.match(zip_name[: -len(".zip")])
        if (
            match
            and stem.endswith(f"_{match['period']}")
            and stem.startswith(match["prefix"].lower())
        ):
            return True
    return False


def _catalog_tree(
    entries: Iterable[DatasetEntry],
) -> tuple[dict[str, dict[str, DatasetEntry]], dict[str, set[str]]]:
    """Arquivos por pasta e subpastas conhecidas, a partir das URLs do catálogo."""
    prefix = CVM_BASE_URL + "/"
    files: dict[str, dict[str, DatasetEntry]] = defaultdict(dict)
    children: dict[str, set[str]] = defaultdict(set)
    for entry in entries:
        if not entry.url.startswith(prefix):
            continue
        path = entry.url[len(prefix) :]
        folder, _, name = path.rpartition("/")
        files[f"{folder}/"][name] = entry
        parts = folder.split("/")
        for depth in range(len(parts)):
            parent = "/".join(parts[:depth])
            children[f"{parent}/" if parent else ""].add(f"{parts[depth]}/")
    return dict(files), dict(children)


def discover(
    entries: Iterable[DatasetEntry] | None = None,
    *,
    client: Any | None = None,
    fetch: Callable[[str], str | None] | None = None,
) -> DiscoverReport:
    """Compara o índice da CVM com o catálogo.

    Args:
        entries: Entradas do catálogo; se ``None``, todas as do pacote.
        client: ``HttpClient`` do core; se ``None``, cria o cliente padrão do host.
        fetch: Função ``caminho relativo a dados/ -> html | None`` (``None`` = 404),
            injetável em testes; tem precedência sobre ``client``.

    Returns:
        DiscoverReport: diretórios e arquivos fora do catálogo e entradas que a
        fonte não lista mais.

    Raises:
        DiscoverError: Fonte fora do ar, bloqueada, raiz inexistente ou resposta
            que não é um índice de diretório.
    """
    if entries is None:
        from .catalog import GROUPS, list_canonical_datasets

        entries = [e for g in GROUPS for e in list_canonical_datasets(g)]
    files, children = _catalog_tree(entries)

    own = fetch is None and client is None
    http = None
    get: Callable[[str], str | None]
    if fetch is None:
        http = client or _default_client()
        page_client = http

        def _get(path: str) -> str | None:
            return _fetch_index(page_client, f"{CVM_BASE_URL}/{path}")

        get = _get
    else:
        get = fetch

    report = DiscoverReport()
    try:
        _walk("", get, files, children, report)
    finally:
        if own and http is not None:
            http.close()
    report.new_dirs.sort()
    report.new_files.sort(key=lambda i: (i["dir"], i["file"]))
    report.staged_files.sort(key=lambda i: (i["dir"], i["file"]))
    report.missing_files.sort(key=lambda i: (i["dir"], i["file"]))
    report.missing_dirs.sort()
    return report


def _walk(
    path: str,
    get: Callable[[str], str | None],
    files: dict[str, dict[str, DatasetEntry]],
    children: dict[str, set[str]],
    report: DiscoverReport,
) -> None:
    html = get(path)
    if html is None:
        if not path:
            raise DiscoverError("nao_encontrada", "raiz dos dados abertos da CVM")
        report.missing_dirs.append(path)
        return
    try:
        dirs, names = parse_index(html)
    except DiscoverError as exc:
        raise DiscoverError(exc.kind, f"{CVM_BASE_URL}/{path}: {exc.args[0]}") from exc
    if not path and not dirs:
        raise DiscoverError("layout", "a raiz não lista nenhum diretório")

    if path in files:
        catalog = files[path]
        for name in names:
            if name in catalog:
                report.known += 1
            elif _is_staged_member(name, catalog, names):
                report.staged_files.append({"dir": path, "file": name})
            else:
                report.new_files.append({"dir": path, "file": name})
        for name, entry in catalog.items():
            if name not in names and not entry.pending_publication:
                report.missing_files.append(
                    {"dir": path, "file": name, "group": entry.group, "id": entry.id}
                )
    known_children = children.get(path, set())
    for name in dirs:
        if name.rstrip("/") in IGNORED_DIRS:
            continue
        if name in known_children:
            _walk(f"{path}{name}", get, files, children, report)
        else:
            report.new_dirs.append(f"{path}{name}")
    for name in sorted(known_children - set(dirs)):
        # Pasta do catálogo que a listagem do pai não traz: o 404 dela é o achado.
        report.missing_dirs.append(f"{path}{name}")
