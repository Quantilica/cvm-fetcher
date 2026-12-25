"""Catálogos sem ano final fixo: todos os grupos na virada para 2027 (e 2028).

Congela ``date.today()`` nos módulos do catálogo (as listagens leem o dia) em
31/12/2026, 01/01/2027, 15/01/2027 e 01/02/2028 e prova, para **cada** grupo
canônico, que o período novo entra sem editar código. Os grupos sem dimensão de
tempo ou de série encerrada ficam numa lista explícita e provam que não mudam.
"""

from __future__ import annotations

import datetime as dt
import types

import pytest

from cvm_fetcher import (
    _catalog_base,
    catalog_cadastros,
    catalog_cias,
    catalog_estruturados,
    catalog_fie,
    catalog_fundos,
    catalog_mercado,
    catalog_processo,
)
from cvm_fetcher.catalog import GROUPS, list_canonical_datasets

D = dt.date

_MODULOS = (
    _catalog_base,
    catalog_cadastros,
    catalog_cias,
    catalog_estruturados,
    catalog_fundos,
    catalog_mercado,
    catalog_fie,
    catalog_processo,
)

#: Sem ano final a acompanhar: cadastros (arquivo único, regerado pela fonte), ofertas
#: (arquivo único), o extrato vigente (arquivo único) e os históricos anuais de
#: ``HIST/`` (séries encerradas: o CDA até 2022, o informe diário até 2020, as entregas
#: até 2024 e o informe mensal de FIDC até 2024; depois delas as séries mensais), o
#: formulário complementar (série encerrada em 2019-04), a recompra de ações e os
#: cadastros novos (arquivo único cada), o balancete anual dos fundos estruturados (até
#: 2023), o balanço semestral deles (série encerrada em 2020) e os dois processos
#: (arquivo único cada).
SEM_PERIODO_CORRENTE = {
    "cia-cad",
    "fi-cad",
    "intermed-cad",
    "auditor-cad",
    "agente-auton-cad",
    "consultor-cad",
    "adm-cart-cad",
    "agente-fiduc-cad",
    "ofertas",
    "fi-cda-historico",
    "fi-inf-diario-historico",
    "fi-entrega-historico",
    "fi-extrato-vigente",
    "fidc-inf-mensal-historico",
    "fi-compl",
    "cia-recompra-acoes",
    "adm-fii-cad",
    "ato-declr-intermed",
    "cadastro-registro",
    "cia-estrang-cad",
    "cia-incent-cad",
    "coord-oferta-cad",
    "crowdfunding-cad",
    "emissor-cepac-cad",
    "invnr-cad",
    "fie-balancete-historico",
    "fie-balanco",
    "processo-sancionador",
    "processo-administrativo",
}


def _congela(monkeypatch: pytest.MonkeyPatch, hoje: dt.date) -> None:
    class _Hoje(dt.date):
        @classmethod
        def today(cls) -> dt.date:
            return hoje

    falso = types.SimpleNamespace(date=_Hoje, timedelta=dt.timedelta)
    for modulo in _MODULOS:
        if hasattr(modulo, "dt"):
            monkeypatch.setattr(modulo, "dt", falso)


#: Série encerrada dentro de um grupo vivo: o FIP trimestral acabou em 2023 e o
#: quadrimestral (``inf_quadrimestral_fip``) a sucede no mesmo grupo.
SERIES_ENCERRADAS = {"inf_trimestral_fip"}


def _series(grupo: str) -> dict[str, list[tuple[int, int | None]]]:
    """Os períodos de cada série (``id`` do arquivo) de um grupo canônico."""
    series: dict[str, list[tuple[int, int | None]]] = {}
    for entrada in list_canonical_datasets(grupo):
        if entrada.year:
            series.setdefault(entrada.id, []).append((entrada.year, entrada.month))
    return series


_COM_PERIODO = sorted(set(GROUPS) - SEM_PERIODO_CORRENTE)
_DATAS = [D(2026, 12, 31), D(2027, 1, 1), D(2027, 1, 15), D(2028, 2, 1)]


def test_as_listas_de_excecao_so_tem_nomes_que_existem() -> None:
    assert SEM_PERIODO_CORRENTE <= set(GROUPS)
    assert _COM_PERIODO
    existentes = {serie for g in _COM_PERIODO for serie in _series(g)}
    assert SERIES_ENCERRADAS <= existentes


@pytest.mark.parametrize("hoje", _DATAS, ids=str)
@pytest.mark.parametrize("grupo", _COM_PERIODO)
def test_grupo_vai_ate_o_periodo_corrente(
    monkeypatch: pytest.MonkeyPatch, grupo: str, hoje: dt.date
) -> None:
    _congela(monkeypatch, hoje)
    for serie, periodos in _series(grupo).items():
        if serie in SERIES_ENCERRADAS:
            continue
        ano, mes = periodos[-1]
        assert ano == hoje.year, f"{grupo}/{serie}: o ano {hoje.year} ficou de fora"
        if mes is not None:  # série mensal: vai até o mês corrente, sem buracos
            assert mes == hoje.month, f"{grupo}/{serie}"
            indices = [a * 12 + m for a, m in periodos if m is not None]
            assert indices == list(range(indices[0], indices[-1] + 1))
        else:  # série anual: um por ano, sem buracos
            anos = [a for a, _ in periodos]
            assert anos == list(range(anos[0], hoje.year + 1)), f"{grupo}/{serie}"


@pytest.mark.parametrize("grupo", _COM_PERIODO)
def test_ano_novo_so_acrescenta_nao_reescreve(
    monkeypatch: pytest.MonkeyPatch, grupo: str
) -> None:
    _congela(monkeypatch, D(2026, 12, 31))
    antes = [e.url for e in list_canonical_datasets(grupo)]
    _congela(monkeypatch, D(2027, 1, 15))
    depois = [e.url for e in list_canonical_datasets(grupo)]
    assert set(antes) < set(depois)
    assert len(depois) == len(set(depois))


@pytest.mark.parametrize("grupo", sorted(SEM_PERIODO_CORRENTE))
def test_grupo_sem_periodo_nao_muda_com_o_ano(
    monkeypatch: pytest.MonkeyPatch, grupo: str
) -> None:
    resultados = []
    for hoje in _DATAS:
        _congela(monkeypatch, hoje)
        resultados.append([e.url for e in list_canonical_datasets(grupo)])
    assert all(r == resultados[0] for r in resultados)


def test_serie_encerrada_nao_muda_com_o_ano(monkeypatch: pytest.MonkeyPatch) -> None:
    resultados = []
    for hoje in _DATAS:
        _congela(monkeypatch, hoje)
        resultados.append(_series("fip-inf")["inf_trimestral_fip"])
    assert all(r == resultados[0] for r in resultados)
    assert resultados[0][-1] == (2023, None)


def test_urls_novas_seguem_o_padrao_do_ano_anterior(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _congela(monkeypatch, D(2027, 1, 15))
    por_ano = {e.year: e for e in list_canonical_datasets("cia-itr")}
    assert por_ano[2027].url == por_ano[2026].url.replace("2026", "2027")
    mensal = {(e.year, e.month): e for e in list_canonical_datasets("fi-inf-diario")}
    assert mensal[(2027, 1)].url == mensal[(2026, 12)].url.replace("202612", "202701")
