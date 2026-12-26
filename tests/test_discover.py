"""Descoberta da CVM (sem rede: índices Nginx sintéticos e quatro páginas gravadas)."""

from __future__ import annotations

import dataclasses
import json
from collections import defaultdict
from collections.abc import Callable
from pathlib import Path

import pytest
from quantilica.core.http import HttpStatusError
from typer.testing import CliRunner

from cvm_fetcher import discover as d
from cvm_fetcher import plugin
from cvm_fetcher.catalog import GROUPS, list_canonical_datasets
from cvm_fetcher.discover import (
    CVM_BASE_URL,
    DiscoverError,
    discover,
    parse_index,
)

FIXTURES = Path(__file__).parent / "fixtures" / "discover"


def _lido(nome: str) -> str:
    return (FIXTURES / nome).read_text(encoding="utf-8")


def _index(path: str, dirs: list[str], files: list[str]) -> str:
    links = "".join(
        f'<a href="{n}">{n}</a>   01-Jan-2026 00:00   1M\n' for n in dirs + files
    )
    return (
        f"<html><head><title>Index of /dados/{path}</title></head><body>"
        f'<h1>Index of /dados/{path}</h1><hr><pre><a href="../">../</a>\n{links}'
        '</pre><hr><a href="/dataset">conjunto</a></body></html>'
    )


@pytest.fixture(scope="module")
def entradas():
    return [e for g in GROUPS for e in list_canonical_datasets(g)]


def _arvore(entradas) -> dict[str, str]:
    """A fonte "em dia": cada pasta lista exatamente os arquivos do catálogo."""
    prefix = CVM_BASE_URL + "/"
    arquivos: dict[str, set[str]] = defaultdict(set)
    filhos: dict[str, set[str]] = defaultdict(set)
    for e in entradas:
        if e.pending_publication:
            continue  # a CVM ainda não publicou
        pasta, _, nome = e.url[len(prefix) :].rpartition("/")
        arquivos[f"{pasta}/"].add(nome)
    for e in entradas:  # as pastas existem mesmo se só têm entradas pendentes
        partes = e.url[len(prefix) :].rpartition("/")[0].split("/")
        for i in range(len(partes)):
            pai = "/".join(partes[:i])
            filhos[f"{pai}/" if pai else ""].add(f"{partes[i]}/")
    paginas = {}
    for pasta in set(arquivos) | set(filhos):
        paginas[pasta] = _index(
            pasta, sorted(filhos.get(pasta, ())), sorted(arquivos.get(pasta, ()))
        )
    return paginas


@pytest.fixture
def fonte(entradas) -> dict[str, str]:
    return _arvore(entradas)


def _fetch(paginas: dict[str, str]) -> Callable[[str], str | None]:
    return lambda path: paginas.get(path)


def test_fonte_em_dia_nao_acha_nada(entradas, fonte) -> None:
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.has_changes is False
    assert (r.new_dirs, r.new_files, r.missing_files, r.missing_dirs) == (
        [],
        [],
        [],
        [],
    )
    assert r.known > 500  # o ``known`` > 0 é a guarda do job contra resposta vazia


def test_arquivo_novo_numa_pasta_do_catalogo(entradas, fonte) -> None:
    pasta = "FI/DOC/EXTRATO/DADOS/"
    fonte[pasta] = fonte[pasta].replace(
        "</pre>", '<a href="extrato_fi_prelim.csv">x</a></pre>'
    )
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_files == [{"dir": pasta, "file": "extrato_fi_prelim.csv"}]
    assert r.has_changes is True


FIDC = "FIDC/DOC/INF_MENSAL/DADOS/"


def _com_csv_soltos(fonte, pasta: str, nomes: list[str]) -> None:
    links = "".join(f'<a href="{n}">{n}</a>\n' for n in nomes)
    fonte[pasta] = fonte[pasta].replace("</pre>", f"{links}</pre>")


def test_csv_solto_de_periodo_que_o_catalogo_cobre_com_zip_e_so_registrado(
    entradas, fonte
) -> None:
    # Ao regerar o ZIP mensal, a CVM deixa por alguns minutos os CSV do período
    # soltos na pasta, com os nomes dos membros do ZIP (``<zip>_tab_I_202611.csv``).
    soltos = [f"inf_mensal_fidc_tab_{t}_202611.csv" for t in ("I", "II", "VII")]
    _com_csv_soltos(fonte, FIDC, soltos)
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_files == []
    assert r.has_changes is False
    assert r.staged_files == [{"dir": FIDC, "file": n} for n in sorted(soltos)]
    assert r.to_dict()["staged_files"] == r.staged_files


def test_csv_solto_de_outro_periodo_ou_sem_zip_continua_arquivo_novo(
    entradas, fonte
) -> None:
    outro_periodo = "inf_mensal_fidc_tab_I_203001.csv"  # o catálogo não tem o ZIP
    outro_produto = "relatorio_fidc_tab_I_202611.csv"  # não é membro do ZIP da pasta
    _com_csv_soltos(fonte, FIDC, [outro_periodo, outro_produto])
    r = discover(entradas, fetch=_fetch(fonte))
    assert [i["file"] for i in r.new_files] == sorted([outro_periodo, outro_produto])
    assert r.staged_files == []
    assert r.has_changes is True


def _sem_zip_na_listagem(entradas, fonte, zip_name: str):
    """O ZIP vira ``pending_publication`` no catálogo e some da listagem."""
    fonte[FIDC] = fonte[FIDC].replace(f'<a href="{zip_name}">{zip_name}</a>', "")
    assert zip_name not in fonte[FIDC]
    return [
        dataclasses.replace(e, pending_publication=True)
        if e.url.endswith(zip_name)
        else e
        for e in entradas
    ]


def test_csv_solto_de_periodo_pendente_sem_zip_na_listagem_e_arquivo_novo(
    entradas, fonte
) -> None:
    # Mudança de layout: o período passa a sair como CSV e o ZIP não é gerado.
    # O ZIP pendente não é "sumido", então só o arquivo novo avisa.
    entradas = _sem_zip_na_listagem(entradas, fonte, "inf_mensal_fidc_202611.zip")
    soltos = ["inf_mensal_fidc_tab_I_202611.csv", "inf_mensal_fidc_202611.csv"]
    _com_csv_soltos(fonte, FIDC, soltos)
    r = discover(entradas, fetch=_fetch(fonte))
    assert [i["file"] for i in r.new_files] == sorted(soltos)
    assert r.staged_files == []
    assert r.missing_files == []
    assert r.has_changes is True


def test_csv_solto_com_zip_do_catalogo_ausente_da_listagem_e_arquivo_novo(
    entradas, fonte
) -> None:
    zip_name = "inf_mensal_fidc_202611.zip"
    fonte[FIDC] = fonte[FIDC].replace(f'<a href="{zip_name}">{zip_name}</a>', "")
    _com_csv_soltos(fonte, FIDC, ["inf_mensal_fidc_tab_I_202611.csv"])
    r = discover(entradas, fetch=_fetch(fonte))
    assert [i["file"] for i in r.new_files] == ["inf_mensal_fidc_tab_I_202611.csv"]
    assert [i["file"] for i in r.missing_files] == [zip_name]
    assert r.staged_files == []


def test_csv_solto_com_o_nome_do_zip_e_registrado_se_o_zip_esta_listado(
    entradas, fonte
) -> None:
    _com_csv_soltos(fonte, FIDC, ["inf_mensal_fidc_202611.csv"])
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_files == []
    assert [i["file"] for i in r.staged_files] == ["inf_mensal_fidc_202611.csv"]


def test_prefixo_inteiro_do_zip_e_exigido(entradas, fonte) -> None:
    pasta = "CIA_ABERTA/DOC/DFP/DADOS/"
    dfp = "dfp_novo_produto_2026.csv"
    _com_csv_soltos(fonte, pasta, [dfp])
    _com_csv_soltos(
        fonte, FIDC, ["inf_trimestral_fidc_202611.csv", "inf_qualquer_coisa_202611.csv"]
    )
    r = discover(entradas, fetch=_fetch(fonte))
    assert sorted(i["file"] for i in r.new_files) == [
        dfp,
        "inf_qualquer_coisa_202611.csv",
        "inf_trimestral_fidc_202611.csv",
    ]
    assert r.staged_files == []


def test_so_csv_conta_como_solto_e_a_extensao_nao_diferencia_caixa(
    entradas, fonte
) -> None:
    _com_csv_soltos(
        fonte,
        FIDC,
        [
            "inf_mensal_fidc_tab_I_202611.txt",
            "inf_mensal_fidc_tab_I_202611.xlsx",
            "inf_mensal_fidc_tab_II_202611.CSV",
        ],
    )
    r = discover(entradas, fetch=_fetch(fonte))
    assert [i["file"] for i in r.new_files] == [
        "inf_mensal_fidc_tab_I_202611.txt",
        "inf_mensal_fidc_tab_I_202611.xlsx",
    ]
    assert [i["file"] for i in r.staged_files] == ["inf_mensal_fidc_tab_II_202611.CSV"]


def test_prefixo_do_zip_sem_underscore_depois_e_aceito(entradas, fonte) -> None:
    pasta = "FI/DOC/CDA/DADOS/"  # ZIP ``cda_fi_202611.zip`` traz ``cda_fie_202611.csv``
    assert "cda_fi_202611.zip" in fonte[pasta]
    _com_csv_soltos(fonte, pasta, ["cda_fie_202611.csv"])
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_files == []
    assert [i["file"] for i in r.staged_files] == ["cda_fie_202611.csv"]


def test_csv_solto_numa_pasta_sem_zip_do_catalogo_continua_arquivo_novo(
    entradas, fonte
) -> None:
    pasta = "FIP/DOC/INF_QUADRIMESTRAL/DADOS/"  # só CSV anuais no catálogo
    _com_csv_soltos(fonte, pasta, ["inf_quadrimestral_fip_geral_2026.csv"])
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_files == [
        {"dir": pasta, "file": "inf_quadrimestral_fip_geral_2026.csv"}
    ]
    assert r.staged_files == []


def test_csv_solto_do_zip_anual_tambem_e_registrado(entradas, fonte) -> None:
    pasta = "FII/DOC/INF_MENSAL/DADOS/"  # ZIP anual: ``inf_mensal_fii_2026.zip``
    _com_csv_soltos(fonte, pasta, ["inf_mensal_fii_geral_2026.csv"])
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_files == []
    assert r.staged_files == [{"dir": pasta, "file": "inf_mensal_fii_geral_2026.csv"}]


def test_diretorio_novo_na_raiz_e_dentro_de_um_produto(entradas, fonte) -> None:
    fonte[""] = fonte[""].replace("</pre>", '<a href="DOMINIO_NOVO/">x</a></pre>')
    fonte["FI/DOC/"] = fonte["FI/DOC/"].replace(
        "</pre>", '<a href="PRODUTO_NOVO/">x</a></pre>'
    )
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.new_dirs == ["DOMINIO_NOVO/", "FI/DOC/PRODUTO_NOVO/"]
    assert r.has_changes is True


def test_meta_e_temp_sao_ignorados(entradas, fonte) -> None:
    for pasta in ("FI/DOC/CDA/", "CIA_ABERTA/DOC/FRE/"):
        fonte[pasta] = fonte[pasta].replace(
            "</pre>", '<a href="META/">x</a><a href="Temp/">x</a></pre>'
        )
    assert discover(entradas, fetch=_fetch(fonte)).has_changes is False


def test_entrada_pendente_ausente_da_fonte_nao_e_achado(entradas, fonte) -> None:
    pendentes = [e for e in entradas if e.pending_publication]
    assert pendentes  # o catálogo de hoje gera o período corrente antes da CVM
    assert discover(entradas, fetch=_fetch(fonte)).missing_files == []


def test_entrada_firme_que_a_pasta_deixou_de_listar(entradas, fonte) -> None:
    alvo = next(e for e in entradas if not e.pending_publication and e.year)
    pasta, _, nome = alvo.url[len(CVM_BASE_URL) + 1 :].rpartition("/")
    fonte[f"{pasta}/"] = fonte[f"{pasta}/"].replace(f'<a href="{nome}">{nome}</a>', "")
    r = discover(entradas, fetch=_fetch(fonte))
    assert [(i["dir"], i["file"]) for i in r.missing_files] == [(f"{pasta}/", nome)]
    assert r.has_changes is True


def test_pasta_do_catalogo_que_some_do_pai_e_a_que_responde_404(
    entradas, fonte
) -> None:
    fonte["FI/DOC/"] = fonte["FI/DOC/"].replace('<a href="LAMINA/">LAMINA/</a>', "")
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.missing_dirs == ["FI/DOC/LAMINA/"]

    fonte["FI/DOC/"] = _arvore(entradas)["FI/DOC/"]
    del fonte["FI/DOC/PERFIL_MENSAL/DADOS/"]  # listada pelo pai, mas responde 404
    r = discover(entradas, fetch=_fetch(fonte))
    assert r.missing_dirs == ["FI/DOC/PERFIL_MENSAL/DADOS/"]
    assert r.has_changes is True


def test_raiz_inexistente_e_erro(entradas, fonte) -> None:
    del fonte[""]
    with pytest.raises(DiscoverError) as exc:
        discover(entradas, fetch=_fetch(fonte))
    assert exc.value.kind == "nao_encontrada"


def test_resposta_que_nao_e_indice_e_layout(entradas, fonte) -> None:
    fonte["FI/"] = "<html><body>Acesso negado pelo firewall</body></html>"
    with pytest.raises(DiscoverError) as exc:
        discover(entradas, fetch=_fetch(fonte))
    assert exc.value.kind == "layout"
    assert "FI/" in str(exc.value)


def test_raiz_sem_diretorios_e_layout(entradas) -> None:
    with pytest.raises(DiscoverError) as exc:
        discover(entradas, fetch=lambda path: _index("", [], []))
    assert exc.value.kind == "layout"


@pytest.mark.parametrize(
    ("status", "kind"), [(403, "bloqueado"), (429, "bloqueado"), (503, "indisponivel")]
)
def test_http_com_erro_e_erro_classificado(entradas, status, kind) -> None:
    class Cliente:
        def get_text(self, url: str) -> str:
            raise HttpStatusError(url, status)

    with pytest.raises(DiscoverError) as exc:
        discover(entradas, client=Cliente())
    assert exc.value.kind == kind


def test_rede_fora_do_ar_e_erro_nao_nada_novo(entradas) -> None:
    class Cliente:
        def get_text(self, url: str) -> str:
            raise TimeoutError("lento demais")

    with pytest.raises(DiscoverError) as exc:
        discover(entradas, client=Cliente())
    assert exc.value.kind == "indisponivel"
    assert "lento demais" in str(exc.value)


def test_404_de_pasta_filha_pelo_cliente_vira_pasta_sumida(entradas, fonte) -> None:
    class Cliente:
        def get_text(self, url: str) -> str:
            path = url[len(CVM_BASE_URL) + 1 :]
            if path == "FI/DOC/LAMINA/DADOS/":
                raise HttpStatusError(url, 404)
            return fonte[path]

    r = discover(entradas, client=Cliente())
    assert r.missing_dirs == ["FI/DOC/LAMINA/DADOS/"]


def test_cliente_recebido_le_cada_pasta_uma_vez_e_nao_e_fechado(
    entradas, fonte
) -> None:
    lidas: list[str] = []

    class Cliente:
        closed = False

        def get_text(self, url: str) -> str:
            lidas.append(url)
            return fonte[url[len(CVM_BASE_URL) + 1 :]]

        def close(self) -> None:
            self.closed = True

    c = Cliente()
    discover(entradas, client=c)
    assert len(lidas) == len(set(lidas)) == len(fonte)
    assert c.closed is False


def test_parser_contra_paginas_gravadas_da_fonte_real() -> None:
    dirs, arquivos = parse_index(_lido("indice_raiz.html"))
    assert "CIA_ABERTA/" in dirs and "FI/" in dirs and "PROCESSO/" in dirs
    assert arquivos == []  # sem o ``../``, o tema do portal nem o link do dataset

    dirs, arquivos = parse_index(_lido("indice_cda.html"))
    assert "DADOS/" in dirs and "META/" in dirs

    dirs, arquivos = parse_index(_lido("indice_hist_cda.html"))
    assert dirs == []
    assert arquivos[0] == "cda_fi_2005.zip" and arquivos[-1] == "cda_fi_2022.zip"
    assert len(arquivos) == 18

    _, arquivos = parse_index(_lido("indice_extrato.html"))
    assert "extrato_fi.csv" in arquivos


def test_paginas_gravadas_no_lugar_das_sinteticas(entradas, fonte) -> None:
    """O catálogo cobre o que as páginas reais listam (CDA ``HIST`` e extrato).

    Antes da extensão de 25/12/2026 estas duas páginas rendiam 16 arquivos novos do CDA
    (2005 a 2020) e o ``extrato_fi.csv``; agora não sobra nada.
    """
    fonte["FI/DOC/CDA/DADOS/HIST/"] = _lido("indice_hist_cda.html")
    fonte["FI/DOC/EXTRATO/DADOS/"] = _lido("indice_extrato.html")
    r = discover(entradas, fetch=_fetch(fonte))
    assert [i for i in r.new_files if i["dir"].startswith("FI/DOC/CDA/")] == []
    assert [i for i in r.new_files if i["dir"] == "FI/DOC/EXTRATO/DADOS/"] == []
    assert r.missing_files == []


def _cli(monkeypatch, resultado, *args: str):
    if isinstance(resultado, Exception):

        def falha(client, url):
            raise resultado

        monkeypatch.setattr(d, "_fetch_index", falha)
    else:
        monkeypatch.setattr(
            d,
            "_fetch_index",
            lambda client, url: resultado.get(url[len(CVM_BASE_URL) + 1 :]),
        )
    monkeypatch.setattr(
        d, "_default_client", lambda: type("C", (), {"close": lambda s: None})()
    )
    return CliRunner().invoke(plugin.app, ["discover", *args])


def test_comando_sem_novidade_e_json(monkeypatch, fonte) -> None:
    r = _cli(monkeypatch, fonte)
    assert r.exit_code == 0, r.output
    assert "Sem novidades em relação ao catálogo." in r.output
    r = _cli(monkeypatch, fonte, "--json", "--fail-on-change")
    assert r.exit_code == 0, r.output
    dados = json.loads(r.output)
    assert dados["has_changes"] is False
    assert isinstance(dados["known"], int) and dados["known"] > 0


def test_comando_com_novidade(monkeypatch, fonte) -> None:
    fonte[""] = fonte[""].replace("</pre>", '<a href="DOMINIO_NOVO/">x</a></pre>')
    r = _cli(monkeypatch, fonte)
    assert r.exit_code == 0, r.output
    assert "DIRETÓRIO NOVO DOMINIO_NOVO/" in r.output
    assert _cli(monkeypatch, fonte, "--fail-on-change").exit_code == 1
    assert json.loads(_cli(monkeypatch, fonte, "--json").output)["new_dirs"] == [
        "DOMINIO_NOVO/"
    ]


def test_comando_fonte_fora_do_ar_sai_2_com_a_causa(monkeypatch) -> None:
    r = _cli(monkeypatch, DiscoverError("bloqueado", "HTTP 403 em https://x"))
    assert r.exit_code == 2
    assert "bloqueado" in r.output
    r = _cli(monkeypatch, OSError("fora do ar"))
    assert r.exit_code == 2
    assert "fora do ar" in r.output


def test_comando_com_csv_solto_mostra_e_nao_falha(monkeypatch, fonte) -> None:
    _com_csv_soltos(fonte, FIDC, ["inf_mensal_fidc_tab_I_202611.csv"])
    r = _cli(monkeypatch, fonte, "--fail-on-change")
    assert r.exit_code == 0, r.output
    assert "CSV SOLTO" in r.output
    assert "Sem novidades em relação ao catálogo." in r.output
    dados = json.loads(_cli(monkeypatch, fonte, "--json").output)
    assert dados["has_changes"] is False
    assert dados["staged_files"] == [
        {"dir": FIDC, "file": "inf_mensal_fidc_tab_I_202611.csv"}
    ]
