"""Revisão do conversor: lake gravado antes da mudança de tipos é reconvertido."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import polars as pl  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402

from cvm_fetcher import lake as lake_mod  # noqa: E402
from cvm_fetcher.lake import REVISAO_DO_CONVERSOR, SOURCE_ID, converter  # noqa: E402

META_REVISAO = b"quantilica.converter_revision"


def _bruto(raw: Path) -> None:
    # Dataset afetado, particionado por ano (ZIP) e sem partição (CSV).
    for ano in ("2024", "2025"):
        pasta = raw / "cia-fre"
        pasta.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(pasta / f"fre_cia_aberta_{ano}@20261201.zip", "w") as z:
            z.writestr(
                f"fre_cia_aberta_auditor_{ano}.csv",
                "CNPJ_Companhia;CPF_Auditor\n00.000.000/0001-91;01234567890\n",
            )
    cad = raw / "cia-cad"
    cad.mkdir(parents=True)
    (cad / "cad_cia_aberta@20261201.csv").write_text(
        "CNPJ_CIA;CEP\n00.000.000/0001-91;01310100\n", encoding="latin-1"
    )
    # Dataset que não mudou.
    diario = raw / "fi-inf-diario"
    diario.mkdir()
    with zipfile.ZipFile(diario / "inf_diario_fi_2024-05@20261201.zip", "w") as z:
        z.writestr(
            "inf_diario_fi_202405.csv",
            "CNPJ_FUNDO;DT_COMPTC;VL_TOTAL\n11.111.111/0001-11;2024-05-02;10.5\n",
        )


def _revisoes(lake: Path, dataset: str) -> set[bytes | None]:
    out = set()
    for p in (lake / SOURCE_ID / dataset).rglob("*.parquet"):
        meta = pq.read_metadata(p).metadata or {}
        out.add(meta.get(META_REVISAO))
    return out


def test_afetados_estao_no_mapa_e_os_outros_nao() -> None:
    assert REVISAO_DO_CONVERSOR["cia-fre"] == 1
    assert REVISAO_DO_CONVERSOR["fip-inf"] == 1
    assert len(REVISAO_DO_CONVERSOR) == 12
    assert "fi-inf-diario" not in REVISAO_DO_CONVERSOR


def test_lake_da_revisao_zero_e_reconvertido_so_nos_afetados(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _bruto(raw)

    # Lake como o da versão anterior: sem revisão do conversor gravada.
    with monkeypatch.context() as m:
        m.setattr(lake_mod, "REVISAO_DO_CONVERSOR", {})
        r0 = converter.convert(raw, lake)
    assert not r0.errors, r0.errors
    assert r0.converted == 4
    assert _revisoes(lake, "cia-fre") == {None}

    # Sem force: todas as partições dos afetados, e nenhuma do outro dataset.
    r1 = converter.convert(raw, lake)
    assert not r1.errors, r1.errors
    assert r1.converted == 3  # cia-fre 2024 e 2025, cia-cad
    assert r1.skipped == 1  # fi-inf-diario
    assert _revisoes(lake, "cia-fre") == {b"1"}
    assert _revisoes(lake, "cia-cad") == {b"1"}
    assert _revisoes(lake, "fi-inf-diario") == {None}

    # Estável: a rodada seguinte pula tudo.
    r2 = converter.convert(raw, lake)
    assert (r2.converted, r2.skipped, r2.errors) == (0, 4, [])

    for ano in ("2024", "2025"):
        df = pl.read_parquet(
            next((lake / SOURCE_ID / "cia-fre" / f"ano={ano}").glob("*.parquet"))
        )
        assert df.schema["CPF_Auditor"] == pl.String
        assert df["CPF_Auditor"].to_list() == ["01234567890"]


def test_revisao_maior_no_futuro_reconverte_de_novo(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _bruto(raw)
    assert converter.convert(raw, lake).converted == 4
    with monkeypatch.context() as m:
        m.setattr(
            lake_mod, "REVISAO_DO_CONVERSOR", {**REVISAO_DO_CONVERSOR, "cia-cad": 2}
        )
        r = converter.convert(raw, lake)
    assert (r.converted, r.skipped) == (1, 3)
    assert _revisoes(lake, "cia-cad") == {b"2"}
