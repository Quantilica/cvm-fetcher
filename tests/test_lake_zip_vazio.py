"""ZIP da fonte vazio ou com mais membros que o convertido antes (ofertas)."""

from __future__ import annotations

import logging
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import polars as pl  # noqa: E402

from cvm_fetcher.lake import SOURCE_ID, converter  # noqa: E402


def _converter(raw: Path, tmp_path: Path, dataset: str):
    lake = tmp_path / "lake"
    res = converter.convert(raw, lake, datasets=[dataset])
    return res, lake / SOURCE_ID / dataset


def _zip_ofertas(path: Path, membros: dict[str, str]) -> None:
    with zipfile.ZipFile(path, "w") as z:
        for nome, texto in membros.items():
            z.writestr(nome, texto)


def test_ofertas_grava_os_tres_membros(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "ofertas"
    raw.mkdir(parents=True)
    _zip_ofertas(
        raw / "oferta_distribuicao@20261214.zip",
        {
            "oferta_distribuicao.csv": "Numero_Processo;Emissao\nRJ-2020-1;1\n",
            "oferta_resolucao_160.csv": "Numero_Requerimento;Emissao\nSRE/1/2023;*\n",
            "oferta_plataforma_crowdfunding.csv": (
                "CNPJ_Ofertante;CNPJ_Emissor;Valor_Total\n"
                "00.000.000/0001-91;11.111.111/0001-11;1000.5\n"
            ),
        },
    )
    res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "ofertas")
    assert not res.errors, res.errors
    assert res.converted == 3
    nomes = sorted(p.name for p in dataset_dir.glob("*.parquet"))
    assert nomes == [
        "oferta_distribuicao__oferta_distribuicao.parquet",
        "oferta_distribuicao__oferta_plataforma_crowdfunding.parquet",
        "oferta_distribuicao__oferta_resolucao_160.parquet",
    ]
    crowd = pl.read_parquet(dataset_dir / nomes[1])
    assert crowd["cnpj_ofertante"].to_list() == ["00000000000191"]


def test_ofertas_zip_novo_com_membro_a_mais_reconverte(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "ofertas"
    raw.mkdir(parents=True)
    dois = {
        "oferta_distribuicao.csv": "Numero_Processo;Emissao\nRJ-2020-1;1\n",
        "oferta_resolucao_160.csv": "Numero_Requerimento;Emissao\nSRE/1/2023;5\n",
    }
    _zip_ofertas(raw / "oferta_distribuicao@20261206.zip", dois)
    res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "ofertas")
    assert res.converted == 2 and not res.errors

    (raw / "oferta_distribuicao@20261206.zip").unlink()
    _zip_ofertas(
        raw / "oferta_distribuicao@20261214.zip",
        {
            **dois,
            "oferta_plataforma_crowdfunding.csv": "CNPJ_Ofertante\n00000000000191\n",
        },
    )
    res = converter.convert(tmp_path / "raw", tmp_path / "lake", datasets=["ofertas"])
    assert not res.errors, res.errors
    assert len(list(dataset_dir.glob("*.parquet"))) == 3


@pytest.mark.parametrize("conteudo", ["vazio_zip", "zero_byte"])
def test_zip_vazio_e_pulado_com_aviso(
    tmp_path: Path, caplog: pytest.LogCaptureFixture, conteudo: str
) -> None:
    raw = tmp_path / "raw" / "ofertas"
    raw.mkdir(parents=True)
    vazio = raw / "oferta_distribuicao@20261114.zip"
    if conteudo == "vazio_zip":
        with zipfile.ZipFile(vazio, "w"):
            pass
        assert vazio.stat().st_size == 22
    else:
        vazio.write_bytes(b"")
    with caplog.at_level(logging.WARNING, logger="cvm_fetcher.lake"):
        res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "ofertas")
    assert res.errors == []
    assert res.converted == 0
    assert res.skipped == 1
    assert "sem arquivos" in caplog.text
    assert not list(dataset_dir.glob("*.parquet"))


def test_zip_vazio_nao_apaga_a_conversao_anterior(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "ofertas"
    raw.mkdir(parents=True)
    _zip_ofertas(
        raw / "oferta_distribuicao@20261113.zip",
        {"oferta_distribuicao.csv": "Numero_Processo\nRJ-2020-1\n"},
    )
    res, dataset_dir = _converter(tmp_path / "raw", tmp_path, "ofertas")
    assert res.converted == 1
    with zipfile.ZipFile(raw / "oferta_distribuicao@20261114.zip", "w"):
        pass
    res = converter.convert(tmp_path / "raw", tmp_path / "lake", datasets=["ofertas"])
    assert res.errors == []
    assert len(list(dataset_dir.glob("*.parquet"))) == 1


def test_zip_corrompido_continua_sendo_erro(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "ofertas"
    raw.mkdir(parents=True)
    (raw / "oferta_distribuicao@20261114.zip").write_bytes(b"isto nao e um zip")
    res, _ = _converter(tmp_path / "raw", tmp_path, "ofertas")
    assert len(res.errors) == 1


def test_zip_com_nome_de_membro_invalido_e_erro_so_dele(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "ofertas"
    raw.mkdir(parents=True)
    ruim = raw / "oferta_distribuicao@20261114.zip"
    with zipfile.ZipFile(ruim, "w") as z:
        z.writestr("aa.csv", "x\n1\n")
    dados = bytearray(ruim.read_bytes().replace(b"aa.csv", b"\xff\xfe.csv"))
    # Liga a flag "nome em UTF-8" (bit 11) nos cabeçalhos local e central.
    for marca, deslocamento in ((b"PK\x03\x04", 6), (b"PK\x01\x02", 8)):
        i = dados.index(marca) + deslocamento
        dados[i + 1] |= 0x08
    ruim.write_bytes(bytes(dados))
    # Outro dataset no mesmo convert: precisa ser convertido mesmo assim.
    cad = tmp_path / "raw" / "cia-cad"
    cad.mkdir()
    (cad / "cad_cia_aberta@20261201.csv").write_text(
        "CNPJ_CIA\n00000000000191\n", encoding="latin-1"
    )

    res = converter.convert(tmp_path / "raw", tmp_path / "lake")

    assert len(res.errors) == 1
    assert res.errors[0].startswith("oferta_distribuicao@20261114.zip:")
    assert res.converted == 1
