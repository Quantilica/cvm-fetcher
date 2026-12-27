"""Lâmina de 2014 e 2015 (``HIST/``): valores que a fonte grava fora do domínio.

O cabeçalho é o real (o da fixture de 2016-06, igual ao dos arquivos de 2014); as
linhas são inventadas, só com os campos que o teste exercita. Reproduzem o que
os 19 arquivos de 2014-02 a 2015-12 trazem e que derrubava a conversão: ``-`` nos
sinalizadores de risco (não informado), ``0``, ``1`` e ``F`` fora do domínio
``S``/``N`` e valores de despesa e de taxa de saída com mais casas ou dígitos do que
o contrato comportava.
"""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import polars as pl  # noqa: E402
from helpers_lake import converter_grupo, fixture, zipar  # noqa: E402

from cvm_fetcher.lake import contrato  # noqa: E402

P = "historicos"
CABECALHO = fixture(P, "lamina_fi_201606.csv").decode("latin-1").splitlines()[0]
COLUNAS = CABECALHO.split(";")
ARQUIVO = "lamina_fi_2014-12@20200125.zip"
MEMBRO = "lamina_fi_201412.csv"


def _csv(linhas: list[dict[str, str]]) -> bytes:
    """CSV da lâmina (ISO-8859-1, cabeçalho real) com as colunas dadas por linha."""
    corpo = [CABECALHO]
    for dados in linhas:
        extras = set(dados) - set(COLUNAS)
        assert not extras, extras
        corpo.append(";".join(dados.get(c, "") for c in COLUNAS))
    return ("\r\n".join(corpo) + "\r\n").encode("latin-1")


def _linha(i: int, **campos: str) -> dict[str, str]:
    return {
        "CNPJ_FUNDO": f"11.111.{i % 1000:03d}/0001-{i % 90 + 10:02d}",
        "DENOM_SOCIAL": f"FUNDO DE TESTE {i}",
        "DT_COMPTC": "2014-12-31",
        "RISCO_PERDA": "S",
        "RISCO_PERDA_NEGATIVO": "N",
        **campos,
    }


def _converter(tmp_path: Path, linhas: list[dict[str, str]]):
    raw = tmp_path / "raw"
    zipar(raw / "fi-lamina" / ARQUIVO, {MEMBRO: _csv(linhas)})
    res, ds = converter_grupo(raw, tmp_path / "lake", "fi-lamina")
    saida = ds / "ano=2014" / "mes=12" / f"lamina_fi_2014-12__{MEMBRO[:-4]}.parquet"
    return res, saida


def _cast_nulls(parquet: Path) -> dict[str, int]:
    return json.loads(pl.read_parquet_metadata(parquet)["quantilica.cast_nulls"])


def test_cabecalho_real_so_tem_colunas_do_contrato() -> None:
    declaradas = {n for f in contrato("fi-lamina").fields for n in f.nome_na_fonte}
    assert len(COLUNAS) == 76
    assert set(COLUNAS) <= declaradas


def test_traco_nos_sinalizadores_de_risco_e_nao_informado(tmp_path: Path) -> None:
    linhas = [_linha(i) for i in range(400)]
    # O ``-`` é a marca de "não informado": 5% das linhas não derrubam o arquivo
    # nem contam como valor que não converte.
    for i in range(0, 400, 20):
        linhas[i]["RISCO_PERDA"] = "-"
        linhas[i]["RISCO_PERDA_NEGATIVO"] = "-"
    linhas[1]["RISCO_PERDA"] = "s"
    linhas[1]["RISCO_PERDA_NEGATIVO"] = "n"
    res, saida = _converter(tmp_path, linhas)
    assert not res.errors, res.errors
    df = pl.read_parquet(saida)
    assert df.height == 400
    assert df.schema["risco_perda"] == pl.Boolean
    assert df["risco_perda"].null_count() == 20
    assert df["risco_perda_negativo"].null_count() == 20
    assert df["risco_perda"][1] is True
    assert df["risco_perda_negativo"][1] is False
    assert df["risco_perda"][2] is True
    assert "quantilica.cast_nulls" not in pl.read_parquet_metadata(saida)


def test_valores_fora_do_dominio_viram_nulos_dentro_da_tolerancia(
    tmp_path: Path,
) -> None:
    linhas = [_linha(i) for i in range(500)]
    # ``0``, ``F`` e ``1`` não são ``S``/``N``: não são lidos como falso ou verdadeiro
    # (os fundos com ``0`` trazem ``S`` em outros meses), ficam nulos e contam.
    linhas[3]["RISCO_PERDA"] = "0"
    linhas[4]["RISCO_PERDA"] = "F"
    linhas[5]["RISCO_PERDA_NEGATIVO"] = "1"
    linhas[6]["RISCO_PERDA_NEGATIVO"] = "0"
    linhas[7]["RISCO_PERDA_NEGATIVO"] = "-"
    res, saida = _converter(tmp_path, linhas)
    assert not res.errors, res.errors
    df = pl.read_parquet(saida)
    assert df["risco_perda"].null_count() == 2
    assert df["risco_perda_negativo"].null_count() == 3
    assert df["risco_perda"][3] is None
    assert df["risco_perda_negativo"][5] is None
    assert _cast_nulls(saida) == {"risco_perda": 2, "risco_perda_negativo": 2}


def test_tolerancia_dos_sinalizadores_de_risco_continua_limitada(
    tmp_path: Path,
) -> None:
    linhas = [_linha(i) for i in range(100)]
    for i in range(3):  # 3% de valores fora do domínio, acima do 1% do contrato
        linhas[i]["RISCO_PERDA"] = "0"
    res, _ = _converter(tmp_path, linhas)
    assert len(res.errors) == 1
    assert "risco_perda" in res.errors[0]


def test_taxa_de_saida_e_despesas_mantem_os_valores_da_fonte(tmp_path: Path) -> None:
    linhas = [
        _linha(
            0,
            VL_TAXA_SAIDA_EXEMPLO="6.355489",
            VL_DESPESA_3ANO="536262349432666.000000",
            VL_DESPESA_5ANO="985376604692235.000000",
        ),
        _linha(
            1,
            VL_TAXA_SAIDA_EXEMPLO="21.065211",
            VL_DESPESA_3ANO="12.345678",
            VL_DESPESA_5ANO="20.500000",
        ),
        _linha(2, VL_TAXA_SAIDA_EXEMPLO="0.0000"),
    ]
    res, saida = _converter(tmp_path, linhas)
    assert not res.errors, res.errors
    df = pl.read_parquet(saida)
    assert df.schema["valor_taxa_saida_exemplo"] == pl.Decimal(18, 6)
    assert df.schema["valor_despesa_3ano"] == pl.Decimal(22, 6)
    assert df.schema["valor_despesa_5ano"] == pl.Decimal(22, 6)
    assert df["valor_taxa_saida_exemplo"].to_list() == [
        Decimal("6.355489"),
        Decimal("21.065211"),
        Decimal("0"),
    ]
    assert df["valor_despesa_3ano"].to_list()[:2] == [
        Decimal("536262349432666.000000"),
        Decimal("12.345678"),
    ]
    assert df["valor_despesa_5ano"][0] == Decimal("985376604692235.000000")
    assert "quantilica.cast_nulls" not in pl.read_parquet_metadata(saida)
