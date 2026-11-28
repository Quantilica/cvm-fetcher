"""Testes da marca ``pending_publication`` do catálogo (virada de ano e de mês)."""

from __future__ import annotations

import datetime as dt
import io
import json
import types
import zipfile
from pathlib import Path
from typing import Any

import httpx2
import pytest
from quantilica.cli.sdk import EXIT_SYNC_PARTIAL, FetcherApp
from quantilica.core.http import HttpClient
from typer.testing import CliRunner

from cvm_fetcher._catalog_base import (
    ANNUAL_PENDING_GRACE_DAYS,
    ANNUAL_SLOW_PENDING_GRACE_DAYS,
    DAILY_PENDING_GRACE_DAYS,
    MONTHLY_PENDING_GRACE_DAYS,
    annual_datasets,
    monthly_datasets,
)
from cvm_fetcher.contracts import DatasetEntry
from cvm_fetcher.plugin import GROUPS

runner = CliRunner(env={"COLUMNS": "200"})

_ANNUAL = "FII/DOC/INF_MENSAL/DADOS/inf_mensal_fii_{year}.zip"
_MONTHLY = "FIDC/DOC/INF_MENSAL/DADOS/inf_mensal_fidc_{year}{month:02d}.zip"


def _annual(today: dt.date, **kw: Any) -> list[DatasetEntry]:
    return annual_datasets(
        "g", slug="x", path_pattern=_ANNUAL, start_year=2025, today=today, **kw
    )


def _monthly(today: dt.date, **kw: Any) -> list[DatasetEntry]:
    return monthly_datasets(
        "g", slug="y", path_pattern=_MONTHLY, start_year=2026, today=today, **kw
    )


def _pending_years(entries: list[DatasetEntry]) -> list[int]:
    return [e.year for e in entries if e.pending_publication and e.year]


def _pending_months(entries: list[DatasetEntry]) -> list[tuple[int, int]]:
    return [(e.year, e.month) for e in entries if e.pending_publication and e.year]


# ---------------------------------------------------------------- anual


def test_anual_em_1o_de_janeiro_marca_so_o_ano_novo() -> None:
    entries = _annual(dt.date(2027, 1, 1))
    assert [e.year for e in entries] == [2025, 2026, 2027]
    assert _pending_years(entries) == [2027]


def test_anual_a_marca_cai_quando_passa_a_folga() -> None:
    last_day = dt.date(2027, 1, 1) + dt.timedelta(days=ANNUAL_PENDING_GRACE_DAYS)
    assert _pending_years(_annual(last_day)) == [2027]
    after = last_day + dt.timedelta(days=1)
    assert _pending_years(_annual(after)) == []


def test_anual_lento_tem_folga_maior_e_tambem_acaba() -> None:
    assert ANNUAL_SLOW_PENDING_GRACE_DAYS > ANNUAL_PENDING_GRACE_DAYS
    slow = {"pending_grace_days": ANNUAL_SLOW_PENDING_GRACE_DAYS}
    just_after_default = dt.date(2027, 1, 1) + dt.timedelta(
        days=ANNUAL_PENDING_GRACE_DAYS + 1
    )
    assert _pending_years(_annual(just_after_default)) == []
    assert _pending_years(_annual(just_after_default, **slow)) == [2027]
    end = dt.date(2027, 1, 1) + dt.timedelta(days=ANNUAL_SLOW_PENDING_GRACE_DAYS + 1)
    assert _pending_years(_annual(end, **slow)) == []


def test_anual_none_desliga_a_marca() -> None:
    assert _pending_years(_annual(dt.date(2027, 1, 1), pending_grace_days=None)) == []


def test_anual_com_fim_fixo_no_passado_nunca_e_pendente() -> None:
    # série descontinuada (FIP trimestral): URLs de anos fechados não são pendentes
    entries = annual_datasets(
        "g",
        slug="x",
        path_pattern=_ANNUAL,
        start_year=2022,
        end_year=2023,
        today=dt.date(2024, 1, 1),
    )
    assert _pending_years(entries) == []


# --------------------------------------------------------------- mensal


def test_mensal_em_1o_de_janeiro_marca_dezembro_e_janeiro() -> None:
    entries = _monthly(dt.date(2027, 1, 1))
    assert _pending_months(entries) == [(2026, 12), (2027, 1)]


def test_mensal_mes_anterior_deixa_de_ser_pendente_apos_a_folga() -> None:
    last_day = dt.date(2026, 12, 31) + dt.timedelta(days=MONTHLY_PENDING_GRACE_DAYS)
    assert _pending_months(_monthly(last_day)) == [(2026, 12), (2027, 1)]
    after = last_day + dt.timedelta(days=1)
    assert _pending_months(_monthly(after)) == [(2027, 1)]


def test_mensal_so_o_mes_corrente_a_meio_do_mes() -> None:
    entries = _monthly(dt.date(2026, 11, 16))
    assert _pending_months(entries) == [(2026, 11)]
    assert entries[-1].month == 11  # nenhum mês futuro


def test_diario_ancora_no_inicio_do_mes() -> None:
    kw = {"pending_grace_days": DAILY_PENDING_GRACE_DAYS, "pending_anchor": "start"}
    day7 = dt.date(2026, 11, 1) + dt.timedelta(days=DAILY_PENDING_GRACE_DAYS)
    assert _pending_months(_monthly(day7, **kw)) == [(2026, 11)]
    assert _pending_months(_monthly(day7 + dt.timedelta(days=1), **kw)) == []
    # na virada de ano o mês de dezembro, já com arquivo, não é pendente
    assert _pending_months(_monthly(dt.date(2027, 1, 1), **kw)) == [(2027, 1)]


# ------------------------------------------------------------ contrato


def test_to_dict_so_traz_a_marca_quando_verdadeira() -> None:
    pend, ok = _annual(dt.date(2027, 1, 1))[-1], _annual(dt.date(2027, 1, 1))[0]
    assert pend.to_dict()["pending_publication"] is True
    assert "pending_publication" not in ok.to_dict()
    assert DatasetEntry.validate(pend.to_dict()).pending_publication is True
    assert DatasetEntry.validate(ok.to_dict()).pending_publication is False


def test_catalogo_real_so_marca_o_periodo_corrente() -> None:
    from cvm_fetcher.catalog import ALL_GROUP_KEYS, list_canonical_datasets

    today = dt.date.today()
    for gid in ALL_GROUP_KEYS:
        for e in list_canonical_datasets(gid):
            if e.pending_publication:
                assert e.year in (today.year, today.year - 1), (gid, e.year)
                assert e.year is not None


# ------------------------------------------- host: pendente -> confirmado


def _app(today: dt.date, transport: httpx2.MockTransport) -> FetcherApp:
    group = "cia-dfp"

    def listing(_g: str) -> list[dict[str, Any]]:
        entries = annual_datasets(
            group,
            slug="dfp_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_{year}.zip",
            start_year=2026,
            today=today,
        )
        return [e.to_dict() for e in entries]

    return FetcherApp(
        name="cvm-fetcher",
        groups_dict={group: GROUPS[group].to_dict()},
        aliases_dict={},
        list_datasets=listing,
        client=HttpClient(attempts=1, transport=transport),
    )


def _sync(app: FetcherApp, tmp_path: Path) -> tuple[int, dict[str, Any]]:
    out = tmp_path / "r.json"
    result = runner.invoke(
        app.app,
        ["sync", "cia-dfp", "-o", str(tmp_path / "raw"), "--summary-json", str(out)],
    )
    return result.exit_code, json.loads(out.read_text())


def _zip_bytes() -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("a.csv", "a;b\n1;2\n")
    return buf.getvalue()


def _transport(missing_year: int) -> httpx2.MockTransport:
    def handler(request: httpx2.Request) -> httpx2.Response:
        if f"_{missing_year}.zip" in str(request.url):
            return httpx2.Response(404)
        if request.method == "HEAD":
            return httpx2.Response(
                200, headers={"Content-Length": str(len(_zip_bytes()))}
            )
        return httpx2.Response(200, content=_zip_bytes())

    return httpx2.MockTransport(handler)


def test_sync_404_do_ano_novo_pendente_sai_0_e_depois_da_folga_vira_erro(
    tmp_path: Path,
) -> None:
    # 1º de janeiro: o arquivo de 2027 ainda não existe -> pulado, saída 0
    code, data = _sync(_app(dt.date(2027, 1, 1), _transport(2027)), tmp_path / "a")
    assert code == 0
    assert data["errors"] == []
    assert data["skipped_items"] == [
        {"id": "dfp_cia_aberta", "reason": "pending-publication"}
    ]
    # passada a folga, o mesmo 404 deixa de ser perdoado: saída 3 e erro nomeado
    late = dt.date(2027, 1, 1) + dt.timedelta(days=ANNUAL_PENDING_GRACE_DAYS + 1)
    code, data = _sync(_app(late, _transport(2027)), tmp_path / "b")
    assert code == EXIT_SYNC_PARTIAL
    assert [e["id"] for e in data["errors"]] == ["dfp_cia_aberta"]
    assert data["skipped_items"] == []


def test_sync_404_de_ano_fechado_nunca_e_perdoado(tmp_path: Path) -> None:
    code, data = _sync(_app(dt.date(2027, 1, 1), _transport(2026)), tmp_path)
    assert code == EXIT_SYNC_PARTIAL
    assert len(data["errors"]) == 1


# ------------------------------ folgas por grupo e catálogo montado na listagem


def _freeze(monkeypatch: pytest.MonkeyPatch, today: dt.date) -> None:
    """Fixa ``date.today()`` nos módulos do catálogo (as listagens leem o dia)."""
    from cvm_fetcher import (
        _catalog_base,
        catalog_cias,
        catalog_estruturados,
        catalog_fundos,
        catalog_mercado,
    )

    class _Today(dt.date):
        @classmethod
        def today(cls) -> dt.date:
            return today

    fake = types.SimpleNamespace(date=_Today, timedelta=dt.timedelta)
    for mod in (
        _catalog_base,
        catalog_cias,
        catalog_estruturados,
        catalog_fundos,
        catalog_mercado,
    ):
        monkeypatch.setattr(mod, "dt", fake)


def _marked(group: str, year: int) -> bool:
    from cvm_fetcher.catalog import list_canonical_datasets

    (entry,) = [e for e in list_canonical_datasets(group) if e.year == year]
    return entry.pending_publication


def test_folgas_por_grupo_no_catalogo_real(monkeypatch: pytest.MonkeyPatch) -> None:
    # 150 dias: FCA, FRE, CGVN e ITR já não são pendentes em 01/06
    _freeze(monkeypatch, dt.date(2027, 6, 1))
    for group in ("cia-fca", "cia-fre", "cia-cgvn", "cia-itr"):
        assert not _marked(group, 2027), group
    assert _marked("cia-dfp", 2027)  # DFP: 180 dias
    assert _marked("fii-inf-anual", 2027)  # FII anual: 260 dias
    assert _marked("fip-inf", 2027)  # FIP quadrimestral: 230 dias
    # 180 dias: DFP acaba em 30/06
    _freeze(monkeypatch, dt.date(2027, 7, 1))
    assert not _marked("cia-dfp", 2027)
    assert _marked("fii-inf-anual", 2027) and _marked("fip-inf", 2027)
    # 230 e 260 dias
    _freeze(monkeypatch, dt.date(2027, 9, 19))
    assert not _marked("fip-inf", 2027)
    assert not _marked("fii-inf-anual", 2027)
    assert not _marked("fii-inf-mensal", 2027)  # padrão


def test_catalogo_e_montado_na_listagem_e_nao_na_importacao(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Um processo que atravessa a meia-noite vê o dia novo, com marcas novas."""
    from cvm_fetcher.catalog import list_canonical_datasets

    _freeze(monkeypatch, dt.date(2026, 12, 31))
    antes = list_canonical_datasets("fi-inf-diario")
    assert antes[-1].year == 2026 and antes[-1].month == 12
    assert antes[-1].pending_publication is False  # dezembro: já passou dos 7 dias
    assert max(e.year for e in list_canonical_datasets("cia-itr")) == 2026

    _freeze(monkeypatch, dt.date(2027, 1, 1))
    depois = list_canonical_datasets("fi-inf-diario")
    assert (depois[-1].year, depois[-1].month) == (2027, 1)
    assert depois[-1].pending_publication is True
    assert max(e.year for e in list_canonical_datasets("cia-itr")) == 2027
