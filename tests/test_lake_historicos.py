"""Extensões do domínio fundos: históricos anuais, extrato vigente e anos antigos.

Os CSV de ``tests/fixtures/historicos`` são recortes (cabeçalho e primeiras linhas) dos
arquivos da CVM, nos bytes originais.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import polars as pl  # noqa: E402
from helpers_lake import (  # noqa: E402
    converter_grupo,
    fixture,
    gravar,
    linhas,
    zipar,
)

from cvm_fetcher.lake import contrato, resolve_group  # noqa: E402

P = "historicos"


def test_inf_diario_historico_anual_com_membros_mensais(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "fi-inf-diario-historico"
    zipar(
        raw / "fi-inf-diario-historico_2010@20170917.zip",
        {"inf_diario_fi_201001.csv": fixture(P, "inf_diario_fi_201001.csv")},
    )
    zipar(
        raw / "fi-inf-diario-historico_2000@20221111.zip",
        {"inf_diario_fi_2000.csv": fixture(P, "inf_diario_fi_2000.csv")},
    )
    res, ds = converter_grupo(raw.parent, tmp_path / "lake", "fi-inf-diario-historico")
    assert not res.errors, res.errors
    assert (res.converted, res.skipped) == (2, 0)
    # só ``ano=``: o anual não vira ``mes=`` mesmo com membros mensais
    assert sorted(p.name for p in ds.glob("ano=*")) == ["ano=2000", "ano=2010"]
    assert not list(ds.rglob("mes=*"))
    de_2010 = pl.read_parquet(next((ds / "ano=2010").glob("*.parquet")))
    de_2000 = pl.read_parquet(next((ds / "ano=2000").glob("*.parquet")))
    assert de_2010.height == linhas(P, "inf_diario_fi_201001.csv")
    assert de_2000.height == linhas(P, "inf_diario_fi_2000.csv")
    # a coluna de tipo só existe nos arquivos que a têm (2000), e nunca vira nula
    assert "tipo_fundo_classe" in de_2000.columns
    assert "tipo_fundo_classe" not in de_2010.columns
    assert de_2010.schema["data_competencia"] == pl.Date
    assert de_2010.schema["valor_quota"].is_decimal()
    assert de_2010.schema["numero_cotistas"] == pl.Int32
    assert de_2010.schema["cnpj"] == pl.String
    assert all(len(c) == 14 for c in de_2010["cnpj"].to_list())
    # segunda execução não reconverte
    res2, _ = converter_grupo(raw.parent, tmp_path / "lake", "fi-inf-diario-historico")
    assert (res2.converted, res2.skipped) == (0, 2)


def test_extrato_vigente_e_sem_particao_e_nao_toca_o_fi_extrato(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    gravar(
        raw / "fi-extrato-vigente" / "fi-extrato-vigente@20261225.csv",
        fixture(P, "extrato_fi.csv"),
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-extrato-vigente")
    assert not res.errors, res.errors
    assert res.converted == 1
    assert sorted(p.name for p in ds.glob("*.parquet")) == [
        "fi-extrato-vigente.parquet"
    ]
    assert not list(ds.glob("ano=*"))
    df = pl.read_parquet(ds / "fi-extrato-vigente.parquet")
    assert df.height == linhas(P, "extrato_fi.csv")
    assert df["cnpj"].n_unique() == df.height  # um extrato por fundo ou classe
    assert df.schema["data_competencia"] == pl.Date
    # o contrato é o do fi-extrato (mesmas 117 colunas), em outro dataset
    assert [f.name for f in contrato("fi-extrato-vigente").fields] == [
        f.name for f in contrato("fi-extrato").fields
    ]
    # o grupo é resolvido pela pasta, não pelo prefixo ``fi-extrato``
    assert (
        resolve_group(raw / "fi-extrato-vigente" / "fi-extrato-vigente@20261225.csv")
        == "fi-extrato-vigente"
    )


def test_entrega_historico_vai_pelo_fluxo_e_repoe_zero_do_cnpj(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fi-entrega-historico" / "fi-entrega-historico_2021@20260109.zip",
        {
            "fi_entrega_documento_202101.csv": fixture(
                P, "fi_entrega_documento_202101.csv"
            ),
            "fi_entrega_documento_diario_202101.csv": fixture(
                P, "fi_entrega_documento_diario_202101.csv"
            ),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-entrega-historico")
    assert not res.errors, res.errors
    assert res.converted == 2
    assert sorted(p.name for p in ds.glob("ano=*")) == ["ano=2021"]
    nomes = sorted(p.name for p in (ds / "ano=2021").glob("*.parquet"))
    assert nomes == [
        "fi-entrega-historico_2021__fi_entrega_documento_202101.parquet",
        "fi-entrega-historico_2021__fi_entrega_documento_diario_202101.parquet",
    ]
    df = pl.read_parquet(ds / "ano=2021" / nomes[0])
    assert df.height == linhas(P, "fi_entrega_documento_202101.csv")
    assert df.schema["data_hora_entrega"] == pl.Datetime("us")
    assert df.schema["ativo"] == pl.Boolean
    # a fonte perde o zero à esquerda (7738319000168 tem 13 dígitos)
    assert all(len(c) == 14 for c in df["cnpj"].to_list())
    assert "07738319000168" in df["cnpj"].to_list()
    assert df["tipo_apresentacao"].to_list()[0] == "Reapresentação"


def test_balancete_de_2005_usa_o_contrato_atual_sem_mudar_colunas(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fi-balancete" / "balancete_fi_2005-01@20200628.zip",
        {"balancete_fi_200501.csv": fixture(P, "balancete_fi_200501.csv")},
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-balancete")
    assert not res.errors, res.errors
    assert (ds / "ano=2005" / "mes=01").is_dir()
    df = pl.read_parquet(next((ds / "ano=2005" / "mes=01").glob("*.parquet")))
    assert df.height == linhas(P, "balancete_fi_200501.csv")
    assert df.schema["data_competencia"] == pl.Date
    assert df.schema["valor_saldo_balancete"].is_decimal()
    assert contrato("fi-balancete").version == 5  # a extensão não mexe no contrato


def test_lamina_de_2016_usa_o_contrato_atual(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fi-lamina" / "lamina_fi_2016-06@20200125.zip",
        {
            "lamina_fi_201606.csv": fixture(P, "lamina_fi_201606.csv"),
            "lamina_fi_carteira_201606.csv": fixture(
                P, "lamina_fi_carteira_201606.csv"
            ),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-lamina")
    assert not res.errors, res.errors
    assert res.converted == 2
    pasta = ds / "ano=2016" / "mes=06"
    principal = pl.read_parquet(pasta / "lamina_fi_2016-06__lamina_fi_201606.parquet")
    assert principal.height == linhas(P, "lamina_fi_201606.csv")
    assert principal.schema["data_competencia"] == pl.Date
    assert contrato("fi-lamina").version == 5


def test_cda_historico_de_2005_tem_so_algumas_tabelas(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fi-cda-historico" / "fi-cda-historico_2005@20180810.zip",
        {
            "cda_fi_BLC_1_2005.csv": fixture(P, "cda_fi_BLC_1_2005.csv"),
            "cda_fi_PL_2005.csv": fixture(P, "cda_fi_PL_2005.csv"),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-cda-historico")
    assert not res.errors, res.errors
    assert res.converted == 2
    pl_2005 = pl.read_parquet(
        ds / "ano=2005" / "fi-cda-historico_2005__cda_fi_pl_2005.parquet"
    )
    assert pl_2005.height == linhas(P, "cda_fi_PL_2005.csv")
    assert pl_2005.schema["valor_patrimonio_liquido"].is_decimal()
    assert contrato("fi-cda-historico").version == 6


def test_fidc_historico_cobre_os_dois_leiautes_no_mesmo_dataset(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "fidc-inf-mensal-historico"
    zipar(
        raw / "fidc-inf-mensal-historico_2013@20260906.zip",
        {
            "inf_mensal_fidc_tab_I_201301.csv": fixture(
                P, "inf_mensal_fidc_tab_I_201301.csv"
            ),
            "inf_mensal_fidc_tab_IV_201301.csv": fixture(
                P, "inf_mensal_fidc_tab_IV_201301.csv"
            ),
        },
    )
    zipar(
        raw / "fidc-inf-mensal-historico_2024@20260906.zip",
        {
            "inf_mensal_fidc_tab_IV_202401.csv": fixture(
                P, "inf_mensal_fidc_tab_IV_202401.csv"
            ),
        },
    )
    res, ds = converter_grupo(
        raw.parent, tmp_path / "lake", "fidc-inf-mensal-historico"
    )
    assert not res.errors, res.errors
    assert res.converted == 3
    assert sorted(p.name for p in ds.glob("ano=*")) == ["ano=2013", "ano=2024"]
    antigo = pl.read_parquet(
        ds
        / "ano=2013"
        / "fidc-inf-mensal-historico_2013__inf_mensal_fidc_tab_i_201301.parquet"
    )
    assert antigo.height == linhas(P, "inf_mensal_fidc_tab_I_201301.csv")
    # leiaute até 2019-10: ``CNPJ_FUNDO`` é a coluna ``cnpj`` e os cedentes são ``i2b1``
    assert "cnpj" in antigo.columns
    assert "percentual_cedente_1_tab_i2b1" in antigo.columns
    assert antigo.schema["percentual_cedente_1_tab_i2b1"] == pl.Float64
    assert "cpf_cnpj_cedente_1_tab_i2a12" not in antigo.columns
    novo = pl.read_parquet(
        ds
        / "ano=2024"
        / "fidc-inf-mensal-historico_2024__inf_mensal_fidc_tab_iv_202401.parquet"
    )
    assert novo.height == linhas(P, "inf_mensal_fidc_tab_IV_202401.csv")
    assert all(len(c) == 14 for c in novo["cnpj"].to_list())
    # o contrato do dataset vivo continua o mesmo (388 colunas, versão 5)
    assert len(contrato("fidc-inf-mensal").fields) == 388
    assert contrato("fidc-inf-mensal").version == 5
    assert len(contrato("fidc-inf-mensal-historico").fields) == 406
