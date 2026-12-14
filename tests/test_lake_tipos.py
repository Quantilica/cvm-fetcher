"""Tipos fixos das colunas e ZIP da fonte vazio ou com mais membros."""

from __future__ import annotations

import logging
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import polars as pl  # noqa: E402

from cvm_fetcher.lake import (  # noqa: E402
    SOURCE_ID,
    _read_csv_with_codes,
    converter,
)
from cvm_fetcher.tipos import eh_coluna_de_codigo, tipo_overrides  # noqa: E402


@pytest.mark.parametrize(
    "nome",
    [
        "CEP",
        "CEP_RESP",
        "DDD",
        "DDD_TEL",
        "DDD_FAX_RESP",
        "TEL",
        "TEL_SAC",
        "FAX",
        "Telefone",
        "Telefone1",
        "DDI_Telefone",
        "Telefone_Gestor",
        "CPF",
        "CPF_Auditor",
        "CPF_CNPJ_Acionista",
        "CNPJ_FUNDO",
        "CD_CVM",
    ],
)
def test_colunas_de_codigo(nome: str) -> None:
    assert eh_coluna_de_codigo(nome)


@pytest.mark.parametrize(
    "nome", ["CEPAC", "VL_TOTAL", "QT_COTA", "Idade", "Quantidade_Pessoa_Fisica"]
)
def test_colunas_que_nao_sao_de_codigo(nome: str) -> None:
    assert not eh_coluna_de_codigo(nome)


def test_tipo_overrides_so_do_dataset_declarado() -> None:
    cab = ["CNPJ_FUNDO", "QT_COTA", "VL_QUOTA_CLASSE", "DENOM_SOCIAL"]
    assert tipo_overrides("fip-inf", cab) == {
        "QT_COTA": pl.Float64,
        "VL_QUOTA_CLASSE": pl.Float64,
    }
    assert tipo_overrides("cia-cad", cab) == {}
    assert tipo_overrides(None, cab) == {}


def _converter(raw: Path, tmp_path: Path, dataset: str):
    lake = tmp_path / "lake"
    res = converter.convert(raw, lake, datasets=[dataset])
    return res, lake / SOURCE_ID / dataset


def test_cadastro_mantem_zero_a_esquerda_em_cep_ddd_e_telefone(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw" / "intermed-cad"
    raw.mkdir(parents=True)
    (raw / "cad_intermed@20261201.csv").write_text(
        "CNPJ;CEP;DDD_TEL;TEL;DDD_FAX;FAX;VL_PATRIM_LIQ\n"
        "00.000.000/0001-91;01310100;011;03133334444;011;03133335555;10,5\n"
        "11.111.111/0001-11;20040020;21;22223333;;;20,5\n",
        encoding="latin-1",
    )
    res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "intermed-cad")
    assert not res.errors, res.errors
    df = pl.read_parquet(next(dataset_dir.rglob("*.parquet")))
    for col in ("CEP", "DDD_TEL", "TEL", "DDD_FAX", "FAX"):
        assert df.schema[col] == pl.String, col
    assert df["CEP"].to_list() == ["01310100", "20040020"]
    assert df["DDD_TEL"].to_list() == ["011", "21"]
    assert df["TEL"].to_list() == ["03133334444", "22223333"]


def test_cpf_e_texto_com_ou_sem_mascara(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "fii-inf-anual"
    raw.mkdir(parents=True)
    # Um ano só com CPF numérico e outro com máscara: antes, inteiro e texto.
    for ano, cpfs in (
        ("2016", ["01234567890", "98765432100"]),
        ("2017", ["012.345.678-90"]),
    ):
        with zipfile.ZipFile(raw / f"inf_anual_fii_{ano}@20261201.zip", "w") as z:
            z.writestr(
                f"inf_anual_fii_cotista_{ano}.csv",
                "CNPJ_Fundo;CPF;Quantidade_Cotas\n"
                + "".join(f"00.000.000/0001-91;{c};10\n" for c in cpfs),
            )
    res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "fii-inf-anual")
    assert not res.errors, res.errors
    parquets = sorted(dataset_dir.rglob("*.parquet"))
    assert len(parquets) == 2
    for p in parquets:
        assert pl.read_parquet(p).schema["CPF"] == pl.String
    antigo = next(p for p in parquets if "2016" in p.name)
    assert pl.read_parquet(antigo)["CPF"].to_list() == ["01234567890", "98765432100"]


def test_fip_inf_tem_o_mesmo_tipo_com_coluna_toda_vazia(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "fip-inf"
    raw.mkdir(parents=True)
    cab = "CNPJ_FUNDO;QT_COTA;VL_PATRIM_COTA;NR_COTST;NR_COTST_SUBSCR_PF\n"
    # Trimestral: colunas por tipo de cotista vazias (liam como texto).
    (raw / "inf_trimestral_fip_2020@20261201.csv").write_text(
        cab + "00.000.000/0001-91;100;1.5;3;\n", encoding="latin-1"
    )
    (raw / "inf_quadrimestral_fip_2024@20261201.csv").write_text(
        cab + "00.000.000/0001-91;100.5;1.5;3;2.5\n", encoding="latin-1"
    )
    res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "fip-inf")
    assert not res.errors, res.errors
    parquets = sorted(dataset_dir.rglob("*.parquet"))
    assert len(parquets) == 2
    esquemas = [pl.read_parquet(p).schema for p in parquets]
    for col in ("QT_COTA", "VL_PATRIM_COTA", "NR_COTST", "NR_COTST_SUBSCR_PF"):
        assert {e[col] for e in esquemas} == {pl.Float64}, col
    assert {e["CNPJ_FUNDO"] for e in esquemas} == {pl.String}


def test_tipo_fixo_que_nao_cabe_so_a_coluna_culpada_vira_texto(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    path = tmp_path / "inf_trimestral_fip_2020.csv"
    path.write_text(
        "CNPJ_FUNDO;QT_COTA;VL_PATRIM_COTA;NR_COTST\n"
        "00.000.000/0001-91;n/d;1.5;3\n"
        "00.000.000/0002-72;10;2.5;\n",
        encoding="latin-1",
    )
    with caplog.at_level(logging.WARNING, logger="cvm_fetcher.lake"):
        df = _read_csv_with_codes(path, "fip-inf")
    assert df["QT_COTA"].to_list() == ["n/d", "10"]
    assert df.schema["VL_PATRIM_COTA"] == pl.Float64
    assert df.schema["NR_COTST"] == pl.Float64
    assert "QT_COTA" in caplog.text
    assert "VL_PATRIM_COTA" not in caplog.text
    assert "NR_COTST" not in caplog.text


def test_erro_que_nao_e_de_tipo_fixo_nao_vira_aviso_de_tipo(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    path = tmp_path / "inexistente.csv"  # a leitura falha por outra causa
    with caplog.at_level(logging.WARNING, logger="cvm_fetcher.lake"):
        with pytest.raises(Exception):  # noqa: B017, PT011
            _read_csv_with_codes(path, "fip-inf")
    assert "tipo fixo" not in caplog.text


def test_coluna_so_de_espacos_ou_vazia_vira_nula_e_nao_texto(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    path = tmp_path / "inf_trimestral_fip_2020.csv"
    path.write_text(
        "CNPJ_FUNDO;QT_COTA;VL_PATRIM_COTA\n"
        "00.000.000/0001-91;  ;1.5\n"
        "00.000.000/0002-72; ;n/d\n",
        encoding="latin-1",
    )
    with caplog.at_level(logging.WARNING, logger="cvm_fetcher.lake"):
        df = _read_csv_with_codes(path, "fip-inf")
    assert df.schema["QT_COTA"] == pl.Float64
    assert df["QT_COTA"].null_count() == 2
    assert df.schema["VL_PATRIM_COTA"] == pl.String  # n/d: esta sim vira texto
    assert "QT_COTA" not in caplog.text
    assert "VL_PATRIM_COTA" in caplog.text
