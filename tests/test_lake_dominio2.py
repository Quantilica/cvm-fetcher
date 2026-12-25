"""Diretórios novos em domínios cobertos: VLMO, recompra, eventuais, complementar, OTS.

Os CSV de ``tests/fixtures/dominio2`` são recortes (cabeçalho e primeiras linhas) dos
arquivos da CVM, nos bytes originais.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import polars as pl  # noqa: E402
from helpers_lake import converter_grupo, fixture, gravar, linhas, zipar  # noqa: E402

P = "dominio2"


def test_vlmo_tem_duas_tabelas_e_particao_anual(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "cia-vlmo" / "cia-vlmo_2018@20230626.zip",
        {
            "vlmo_cia_aberta_2018.csv": fixture(P, "vlmo_cia_aberta_2018.csv"),
            "vlmo_cia_aberta_con_2018.csv": fixture(P, "vlmo_cia_aberta_con_2018.csv"),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "cia-vlmo")
    assert not res.errors, res.errors
    assert res.converted == 2
    assert sorted(p.name for p in ds.glob("ano=*")) == ["ano=2018"]
    docs = pl.read_parquet(
        ds / "ano=2018" / "cia-vlmo_2018__vlmo_cia_aberta_2018.parquet"
    )
    movs = pl.read_parquet(
        ds / "ano=2018" / "cia-vlmo_2018__vlmo_cia_aberta_con_2018.parquet"
    )
    assert docs.height == linhas(P, "vlmo_cia_aberta_2018.csv")
    assert movs.height == linhas(P, "vlmo_cia_aberta_con_2018.csv")
    assert docs.schema["data_referencia_documento"] == pl.Date
    assert docs.schema["data_entrega"] == pl.Date
    assert docs.schema["versao"] == pl.Int32
    assert docs.schema["codigo_cvm"] == pl.String
    assert all(len(c) == 14 for c in docs["cnpj"].to_list())
    # o saldo inicial não tem data de movimentação; a quantidade é inteira
    assert movs.schema["quantidade"] == pl.Int64
    assert movs.schema["preco_unitario"].is_decimal()
    assert movs.schema["data_movimentacao"] == pl.Date
    assert movs["tipo_movimentacao"].to_list()[0] == "Saldo Inicial"
    saldo = movs.filter(pl.col("tipo_movimentacao") == "Saldo Inicial")
    assert saldo["data_movimentacao"].null_count() == saldo.height > 0
    # a segunda execução não reconverte
    res2, _ = converter_grupo(raw, tmp_path / "lake", "cia-vlmo")
    assert (res2.converted, res2.skipped) == (0, 2)


def test_recompra_de_acoes_e_estatica_com_tres_tabelas(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "cia-recompra-acoes" / "cia-recompra-acoes@20261225.zip",
        {
            "cia_aberta_recompra_acoes.csv": fixture(
                P, "cia_aberta_recompra_acoes.csv"
            ),
            "cia_aberta_recompra_acoes_intermediarios.csv": fixture(
                P, "cia_aberta_recompra_acoes_intermediarios.csv"
            ),
            "cia_aberta_recompra_acoes_quantidades.csv": fixture(
                P, "cia_aberta_recompra_acoes_quantidades.csv"
            ),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "cia-recompra-acoes")
    assert not res.errors, res.errors
    assert res.converted == 3
    assert not list(ds.glob("ano=*"))
    nomes = sorted(p.name for p in ds.glob("*.parquet"))
    assert nomes == [
        "cia-recompra-acoes__cia_aberta_recompra_acoes.parquet",
        "cia-recompra-acoes__cia_aberta_recompra_acoes_intermediarios.parquet",
        "cia-recompra-acoes__cia_aberta_recompra_acoes_quantidades.parquet",
    ]
    prog = pl.read_parquet(ds / nomes[0])
    assert prog.height == linhas(P, "cia_aberta_recompra_acoes.csv")
    assert prog.schema["data_deliberacao"] == pl.Date
    assert prog.schema["quantidade_acoes_preferenciais"] == pl.Int64
    assert prog["codigo_programa"].dtype == pl.String
    interm = pl.read_parquet(ds / nomes[1])
    assert all(len(c) == 14 for c in interm["cnpj_intermediario"].to_list())


def test_eventuais_junta_as_duas_eras_de_cabecalho(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "fi-eventual"
    gravar(raw / "fi-eventual_2005@20230510.csv", fixture(P, "eventual_fi_2005.csv"))
    gravar(raw / "fi-eventual_2026@20261219.csv", fixture(P, "eventual_fi_2026.csv"))
    res, ds = converter_grupo(raw.parent, tmp_path / "lake", "fi-eventual")
    assert not res.errors, res.errors
    assert res.converted == 2
    antigo = pl.read_parquet(ds / "ano=2005" / "fi-eventual_2005.parquet")
    novo = pl.read_parquet(ds / "ano=2026" / "fi-eventual_2026.parquet")
    assert antigo.height == linhas(P, "eventual_fi_2005.csv")
    assert novo.height == linhas(P, "eventual_fi_2026.csv")
    # TP_FUNDO/TP_FUNDO_CLASSE e CNPJ_FUNDO/CNPJ_FUNDO_CLASSE são uma coluna só
    for df in (antigo, novo):
        assert {"tipo_fundo_classe", "cnpj", "data_recebimento"} <= set(df.columns)
        assert df.schema["data_competencia"] == pl.Date
        assert all(len(c) == 14 for c in df["cnpj"].to_list())
    assert (
        "codigo_subclasse" in novo.columns and "codigo_subclasse" not in antigo.columns
    )


def test_compl_e_mensal_e_a_flag_vira_logica(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "fi-compl" / "fi-compl_2018-06@20261219.zip",
        {
            "compl_fi_201806.csv": fixture(P, "compl_fi_201806.csv"),
            "compl_fi_inf_201806.csv": fixture(P, "compl_fi_inf_201806.csv"),
            "compl_fi_prest_201806.csv": fixture(P, "compl_fi_prest_201806.csv"),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-compl")
    assert not res.errors, res.errors
    assert res.converted == 3
    pasta = ds / "ano=2018" / "mes=06"
    assert pasta.is_dir()
    geral = pl.read_parquet(pasta / "fi-compl_2018-06__compl_fi_201806.parquet")
    assert geral.height == linhas(P, "compl_fi_201806.csv")
    assert geral.schema["gestor_vota_assembleias"] == pl.Boolean
    assert geral.schema["data_competencia"] == pl.Date
    prest = pl.read_parquet(pasta / "fi-compl_2018-06__compl_fi_prest_201806.parquet")
    assert prest.height == linhas(P, "compl_fi_prest_201806.csv")
    assert "nome_prestador_servico" in prest.columns


def test_securit_ots_documento_de_cedente_fica_como_a_fonte(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    zipar(
        raw / "securit-ots" / "securit-ots_2025@20261220.zip",
        {
            "inf_mensal_ots_geral_2025.csv": fixture(
                P, "inf_mensal_ots_geral_2025.csv"
            ),
            "inf_mensal_ots_cedente_devedor_2025.csv": fixture(
                P, "inf_mensal_ots_cedente_devedor_2025.csv"
            ),
        },
    )
    res, ds = converter_grupo(raw, tmp_path / "lake", "securit-ots")
    assert not res.errors, res.errors
    assert res.converted == 2
    ced = pl.read_parquet(
        ds
        / "ano=2025"
        / "securit-ots_2025__inf_mensal_ots_cedente_devedor_2025.parquet"
    )
    assert ced.height == linhas(P, "inf_mensal_ots_cedente_devedor_2025.csv")
    # CNPJ, CPF ou texto: sem limpeza (o ``0`` da fonte fica como está)
    assert "0" in ced["documento_cedente_devedor"].to_list()
    assert ced.schema["percentual"] == pl.Float64
    geral = pl.read_parquet(
        ds / "ano=2025" / "securit-ots_2025__inf_mensal_ots_geral_2025.parquet"
    )
    assert all(len(c) == 14 for c in geral["cnpj_securitizadora"].to_list())
    assert geral.schema["data_referencia_documento"] == pl.Date
