"""Fundos Estruturados (FIE) e processos da CVM (sancionador e administrativo).

Os CSV de ``tests/fixtures/fie`` são recortes do dado real (fundos, sem dado pessoal).
Os de ``tests/fixtures/processo`` têm o número, as datas e as fases reais, mas o texto
livre dos processos e **todos os nomes de acusados e de interessados são sintéticos**
(``texto sintetico n`` e ``PESSOA FICTICIA n``).
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import polars as pl  # noqa: E402
from helpers_lake import converter_grupo, fixture, gravar, linhas, zipar  # noqa: E402

FIE = "fie"
PROC = "processo"


def test_fie_balancete_mensal_usa_os_nomes_novos_da_fonte(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fie-balancete" / "fie-balancete_2024-01@20250126.zip",
        {"balancete_fie_202401.csv": fixture(FIE, "balancete_fie_202401.csv")},
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fie-balancete")
    assert not res.errors, res.errors
    pasta = ds / "ano=2024" / "mes=01"
    df = pl.read_parquet(pasta / "fie-balancete_2024-01__balancete_fie_202401.parquet")
    assert df.height == linhas(FIE, "balancete_fie_202401.csv")
    assert df.schema["data_competencia"] == pl.Date
    assert df.schema["valor_saldo_balancete"].is_decimal()
    assert df.schema["codigo_conta_balancete"] == pl.String
    assert all(len(c) == 14 for c in df["cnpj"].to_list())
    assert df["plano_conta_balancete"].unique().to_list() == ["COFI"]


def test_fie_balancete_historico_e_anual_com_os_nomes_antigos(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fie-balancete-historico" / "fie-balancete-historico_2005@20250202.zip",
        {"balancete_fie_2005.csv": fixture(FIE, "balancete_fie_2005.csv")},
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fie-balancete-historico")
    assert not res.errors, res.errors
    assert sorted(p.name for p in ds.glob("ano=*")) == ["ano=2005"]
    assert not list(ds.rglob("mes=*"))
    df = pl.read_parquet(
        ds / "ano=2005" / "fie-balancete-historico_2005__balancete_fie_2005.parquet"
    )
    assert df.height == linhas(FIE, "balancete_fie_2005.csv")
    # TP_FUNDO e CNPJ_FUNDO, os nomes anteriores à RCVM 175
    assert df["tipo_fundo_classe"].unique().to_list() == ["FAPI"]
    assert df["plano_conta_balancete"].unique().to_list() == ["COSIF"]


def test_fie_balanco_semestral(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fie-balanco" / "fie-balanco_2005@20220509.zip",
        {"balanco_fie_2005.csv": fixture(FIE, "balanco_fie_2005.csv")},
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fie-balanco")
    assert not res.errors, res.errors
    df = pl.read_parquet(ds / "ano=2005" / "fie-balanco_2005__balanco_fie_2005.parquet")
    assert df.height == linhas(FIE, "balanco_fie_2005.csv")
    assert df.schema["valor_saldo_balanco"].is_decimal()
    assert df["tipo_fundo_classe"].unique().to_list() == ["FIP"]


def test_fie_medidas_csv_mensal_com_cotistas_em_branco(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "fie-medidas"
    gravar(
        raw / "fie-medidas_2017-01@20180128.csv",
        fixture(FIE, "medidas_mes_fie_201701.csv"),
    )
    gravar(
        raw / "fie-medidas_2026-11@20261219.csv",
        fixture(FIE, "medidas_mes_fie_202611.csv"),
    )
    res, ds = converter_grupo(raw.parent, tmp_path / "lake", "fie-medidas")
    assert not res.errors, res.errors
    assert res.converted == 2
    antigo = pl.read_parquet(ds / "ano=2017" / "mes=01" / "fie-medidas_2017-01.parquet")
    novo = pl.read_parquet(ds / "ano=2026" / "mes=11" / "fie-medidas_2026-11.parquet")
    assert antigo.height == linhas(FIE, "medidas_mes_fie_201701.csv")
    assert novo.height == linhas(FIE, "medidas_mes_fie_202611.csv")
    assert antigo.schema["valor_patrimonio_liquido"].is_decimal()
    assert antigo.schema["numero_cotistas"] == pl.Int32
    # em 2017 o número de cotistas vinha em branco em parte dos fundos
    assert antigo["numero_cotistas"].null_count() == antigo.height
    assert novo["numero_cotistas"].null_count() == 0


def test_processo_sancionador_tem_duas_tabelas_e_nomes_sinteticos(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "processo-sancionador" / "processo-sancionador@20261225.zip",
        {
            "processo_sancionador.csv": fixture(PROC, "processo_sancionador.csv"),
            "processo_sancionador_acusado.csv": fixture(
                PROC, "processo_sancionador_acusado.csv"
            ),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "processo-sancionador")
    assert not res.errors, res.errors
    assert res.converted == 2 and not list(ds.glob("ano=*"))
    proc = pl.read_parquet(ds / "processo-sancionador__processo_sancionador.parquet")
    acus = pl.read_parquet(
        ds / "processo-sancionador__processo_sancionador_acusado.parquet"
    )
    assert proc.height == linhas(PROC, "processo_sancionador.csv")
    assert acus.height == linhas(PROC, "processo_sancionador_acusado.csv")
    # o número do processo tem 17 dígitos e fica texto
    assert proc.schema["numero_unico_processo"] == pl.String
    assert all(len(n) == 17 for n in proc["numero_unico_processo"].to_list())
    assert proc.schema["data_abertura"] == pl.Date
    assert acus.schema["data_situacao"] == pl.Date
    assert set(acus["numero_unico_processo"]) <= set(proc["numero_unico_processo"])
    assert all(n.startswith("PESSOA FICTICIA") for n in acus["nome_acusado"].to_list())


def test_processo_administrativo_guarda_o_numero_como_a_fonte_publica(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "processo-administrativo" / "processo-administrativo@20261222.zip",
        {
            "processo_administrativo.csv": fixture(PROC, "processo_administrativo.csv"),
            "processo_administrativo_interessado.csv": fixture(
                PROC, "processo_administrativo_interessado.csv"
            ),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "processo-administrativo")
    assert not res.errors, res.errors
    proc = pl.read_parquet(
        ds / "processo-administrativo__processo_administrativo.parquet"
    )
    assert proc.height == linhas(PROC, "processo_administrativo.csv")
    # a coluna é o número do processo, mas a fonte grava também texto livre
    numeros = proc["numero_unico_processo"].to_list()
    assert ": 00783.001713/2021-63" in numeros
    assert "0 Comunicados Crowdfunding 2020" in numeros
    assert proc.schema["data_geracao"] == pl.Date
    interessados = pl.read_parquet(
        ds / "processo-administrativo__processo_administrativo_interessado.parquet"
    )
    assert interessados.height == linhas(
        PROC, "processo_administrativo_interessado.csv"
    )
    assert all(
        n.startswith("PESSOA FICTICIA") for n in interessados["nome_interessado"]
    )
