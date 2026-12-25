"""Cadastros novos: ADM_FII, ATO_DECLR, CADASTRO, CIA_ESTRANG, CIA_INCENT,
COORD_OFERTA, CROWDFUNDING, EMISSOR_CEPAC e INVNR.

Os CSV de ``tests/fixtures/cadastros`` são recortes de linhas reais, mas **os campos
de pessoa física são sintéticos** (nomes ``PESSOA FICTICIA n``, e-mails
``@exemplo.invalid``, telefones zerados e CPF ``000.000.000-00``): a fonte publica nome
e CPF, e nenhum deles entra no repositório.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import polars as pl  # noqa: E402
from helpers_lake import converter_grupo, fixture, gravar, linhas, zipar  # noqa: E402

P = "cadastros"
UM_DIA = "@20261225"


def _csv(tmp_path: Path, grupo: str, nome: str) -> tuple[Path, Path]:
    raw = tmp_path / "raw"
    gravar(raw / grupo / f"{grupo}{UM_DIA}.csv", fixture(P, nome))
    return raw, tmp_path / "lake"


def _zip(tmp_path: Path, grupo: str, membros: list[str]) -> tuple[Path, Path]:
    raw = tmp_path / "raw"
    zipar(raw / grupo / f"{grupo}{UM_DIA}.zip", {m: fixture(P, m) for m in membros})
    return raw, tmp_path / "lake"


def _ler(ds: Path, grupo: str, tabela: str | None = None) -> pl.DataFrame:
    nome = f"{grupo}.parquet" if tabela is None else f"{grupo}__{tabela}.parquet"
    return pl.read_parquet(ds / nome)


def test_adm_fii(tmp_path: Path) -> None:
    raw, lake = _csv(tmp_path, "adm-fii-cad", "cad_adm_fii.csv")
    res, ds = converter_grupo(raw, lake, "adm-fii-cad")
    assert not res.errors, res.errors
    df = _ler(ds, "adm-fii-cad")
    assert df.height == linhas(P, "cad_adm_fii.csv")
    assert not list(ds.glob("ano=*"))
    assert all(len(c) == 14 for c in df["cnpj"].to_list())
    assert df.schema["data_registro"] == pl.Date
    assert df["email"].drop_nulls().to_list()[0].endswith("@exemplo.invalid")


def test_ato_declaratorio_guarda_o_documento_como_a_fonte(tmp_path: Path) -> None:
    raw, lake = _csv(tmp_path, "ato-declr-intermed", "ato_declr.csv")
    res, ds = converter_grupo(raw, lake, "ato-declr-intermed")
    assert not res.errors, res.errors
    df = _ler(ds, "ato-declr-intermed")
    assert df.height == linhas(P, "ato_declr.csv")
    # CNPJ e CPF no mesmo campo, com máscara: sem limpeza
    assert df["documento"].to_list() == [
        "64.186.679/0001-38",
        "64.186.679/0001-38",
        "000.000.000-00",
    ]
    assert df.schema["numero_ato_declaratorio"] == pl.String
    assert df.schema["data_publicacao_dou"] == pl.Date
    assert df["observacao"].null_count() == df.height


def test_cadastro_geral_pf_sem_documento_e_flags_logicas(tmp_path: Path) -> None:
    raw, lake = _csv(tmp_path, "cadastro-registro", "registro_cadastro.csv")
    res, ds = converter_grupo(raw, lake, "cadastro-registro")
    assert not res.errors, res.errors
    df = _ler(ds, "cadastro-registro")
    assert df.height == linhas(P, "registro_cadastro.csv")
    assert df.schema["suspenso"] == pl.Boolean and df.schema["cancelado"] == pl.Boolean
    assert df.schema["data_registro"] == pl.Date
    pf = df.filter(pl.col("tipo_pessoa") == "Pessoa Física")
    assert pf.height == 2 and pf["documento"].null_count() == 2
    pj = df.filter(pl.col("tipo_pessoa") == "Pessoa Jurídica")
    assert pj["tipo_documento"].unique().to_list() == ["CNPJ"]
    assert pj["codigo_cvm"].dtype == pl.String


def test_companhia_estrangeira_guarda_o_codigo_postal_do_exterior(
    tmp_path: Path,
) -> None:
    raw, lake = _csv(tmp_path, "cia-estrang-cad", "cad_cia_estrang.csv")
    res, ds = converter_grupo(raw, lake, "cia-estrang-cad")
    assert not res.errors, res.errors
    df = _ler(ds, "cia-estrang-cad")
    assert df.height == linhas(P, "cad_cia_estrang.csv")
    assert df.schema["cep"] == pl.String
    assert df.schema["data_constituicao"] == pl.Date
    assert "nome_pais_origem" in df.columns and "nome_cidade" in df.columns


def test_companhia_incentivada_tem_flag_de_registro(tmp_path: Path) -> None:
    raw, lake = _csv(tmp_path, "cia-incent-cad", "cad_cia_incent.csv")
    res, ds = converter_grupo(raw, lake, "cia-incent-cad")
    assert not res.errors, res.errors
    df = _ler(ds, "cia-incent-cad")
    assert df.height == linhas(P, "cad_cia_incent.csv")
    assert df.schema["companhia_incentivada_registrada"] == pl.Boolean
    assert df.schema["cep"] == pl.String
    assert all(len(c) == 8 for c in df["cep"].drop_nulls().to_list())
    assert df.schema["data_cancelamento"] == pl.Date


def test_coordenadores_de_oferta_tem_duas_tabelas(tmp_path: Path) -> None:
    raw, lake = _zip(
        tmp_path,
        "coord-oferta-cad",
        ["cad_coord_oferta.csv", "cad_coord_oferta_resp.csv"],
    )
    res, ds = converter_grupo(raw, lake, "coord-oferta-cad")
    assert not res.errors, res.errors
    assert res.converted == 2
    coord = _ler(ds, "coord-oferta-cad", "cad_coord_oferta")
    resp = _ler(ds, "coord-oferta-cad", "cad_coord_oferta_resp")
    assert coord.height == linhas(P, "cad_coord_oferta.csv")
    assert resp.height == linhas(P, "cad_coord_oferta_resp.csv")
    assert coord.schema["valor_patrimonio_liquido"].is_decimal()
    assert coord.schema["data_patrimonio_liquido"] == pl.Date
    assert resp["responsavel"].to_list()[0].startswith("PESSOA FICTICIA")


def test_crowdfunding_tem_tres_tabelas_e_cep_curto_vira_oito_digitos(
    tmp_path: Path,
) -> None:
    raw, lake = _zip(
        tmp_path,
        "crowdfunding-cad",
        [
            "cad_crowdfunding.csv",
            "cad_crowdfunding_adm_resp.csv",
            "cad_crowdfunding_socios.csv",
        ],
    )
    res, ds = converter_grupo(raw, lake, "crowdfunding-cad")
    assert not res.errors, res.errors
    assert res.converted == 3
    plat = _ler(ds, "crowdfunding-cad", "cad_crowdfunding")
    assert plat.height == linhas(P, "cad_crowdfunding.csv")
    # a fonte perde o zero à esquerda do CEP (``4719002``): o conversor o repõe
    assert all(len(c) == 8 for c in plat["cep"].drop_nulls().to_list())
    adm = _ler(ds, "crowdfunding-cad", "cad_crowdfunding_adm_resp")
    assert (
        adm["nome_administrador_responsavel"].to_list()[0].startswith("PESSOA FICTICIA")
    )
    assert _ler(ds, "crowdfunding-cad", "cad_crowdfunding_socios").height == 3


def test_emissor_de_cepac(tmp_path: Path) -> None:
    raw, lake = _csv(tmp_path, "emissor-cepac-cad", "cad_emissor_cepac.csv")
    res, ds = converter_grupo(raw, lake, "emissor-cepac-cad")
    assert not res.errors, res.errors
    df = _ler(ds, "emissor-cepac-cad")
    assert df.height == linhas(P, "cad_emissor_cepac.csv")
    assert df.schema["data_cancelamento"] == pl.Date  # coluna toda vazia, mas é data
    assert df["nome_diretor"].to_list()[0].startswith("PESSOA FICTICIA")


def test_representantes_de_investidor_nao_residente_pf_e_pj(tmp_path: Path) -> None:
    raw, lake = _zip(
        tmp_path, "invnr-cad", ["cad_invnr_repres_pf.csv", "cad_invnr_repres_pj.csv"]
    )
    res, ds = converter_grupo(raw, lake, "invnr-cad")
    assert not res.errors, res.errors
    pf = _ler(ds, "invnr-cad", "cad_invnr_repres_pf")
    pj = _ler(ds, "invnr-cad", "cad_invnr_repres_pj")
    assert pf.height == linhas(P, "cad_invnr_repres_pf.csv")
    assert pj.height == linhas(P, "cad_invnr_repres_pj.csv")
    # as duas tabelas têm colunas diferentes: a de PF só tem o nome
    assert pf["nome"].to_list()[0].startswith("PESSOA FICTICIA")
    assert all(len(c) == 14 for c in pj["cnpj"].to_list())
    assert pj.schema["valor_patrimonio_liquido"].is_decimal()


def test_segunda_execucao_nao_reconverte(tmp_path: Path) -> None:
    raw, lake = _zip(
        tmp_path, "invnr-cad", ["cad_invnr_repres_pf.csv", "cad_invnr_repres_pj.csv"]
    )
    converter_grupo(raw, lake, "invnr-cad")
    res, _ = converter_grupo(raw, lake, "invnr-cad")
    assert (res.converted, res.skipped) == (0, 2)
