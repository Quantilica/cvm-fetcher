"""API obsoleta: avisa quando usada, não quando importada."""

from __future__ import annotations

import subprocess
import sys
import warnings

import pytest

pytest.importorskip("polars")
pytest.importorskip("quantilica.analytics.writer")

import polars as pl  # noqa: E402

from cvm_fetcher import wrangling  # noqa: E402


def _avisa_aqui(nome, uso):
    with warnings.catch_warnings(record=True) as avisos:
        warnings.simplefilter("always")
        resultado = uso()
    (aviso,) = [a for a in avisos if a.category is DeprecationWarning]
    assert nome in str(aviso.message)
    assert "MAJOR" in str(aviso.message)
    # stacklevel certo: o aviso aponta para quem usou o nome.
    assert aviso.filename == __file__
    return resultado


def test_convert_all_avisa_uma_vez_mesmo_gravando(tmp_path):
    entrada = tmp_path / "bruto"
    entrada.mkdir()
    (entrada / "a.csv").write_text("a;b\n1;2\n", encoding="utf-8")
    uso = lambda: wrangling.convert_all(entrada, tmp_path / "saida")  # noqa: E731
    assert _avisa_aqui("convert_all", uso) == 1


def test_write_parquet_avisa(tmp_path):
    alvo = tmp_path / "a.parquet"
    df = pl.DataFrame({"a": [1]})
    _avisa_aqui("write_parquet", lambda: wrangling.write_parquet(df, alvo))
    assert alvo.is_file()


def test_importar_nao_avisa():
    codigo = "import cvm_fetcher, cvm_fetcher.wrangling"
    subprocess.run(
        [sys.executable, "-W", "error::DeprecationWarning", "-c", codigo], check=True
    )
