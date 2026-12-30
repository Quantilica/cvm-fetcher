"""Nome com hora (``@AAAAMMDDTHHMMSS``) no lake: grupo, partição, vigente, conversão."""

from __future__ import annotations

import hashlib
import io
import json
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

from quantilica.core.lake import select_current  # noqa: E402

from cvm_fetcher.lake import (  # noqa: E402
    converter,
    resolve_group,
    resolve_partitions,
)

NOME = "inf_diario_fi_2026-11"
_CSV = "CNPJ_FUNDO;DT_COMPTC;VL_TOTAL\n11.111.111/0001-11;2026-11-30;{valor}\n"


def _zip(valor: str) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        # Data fixa: writestr com o nome grava a hora atual, e dois ZIPs iguais
        # montados em instantes diferentes teriam bytes diferentes.
        membro = zipfile.ZipInfo("inf_diario_fi_202611.csv", (2026, 1, 1, 0, 0, 0))
        z.writestr(membro, _CSV.format(valor=valor))
    return buf.getvalue()


def _sha(dado: bytes) -> str:
    return hashlib.sha256(dado).hexdigest()


def test_o_nome_com_hora_resolve_grupo_e_particao(tmp_path: Path) -> None:
    p = Path(f"fi-inf-diario/{NOME}@20261222T151000.zip")
    assert resolve_group(p) == "fi-inf-diario"
    assert resolve_partitions(p) == (["ano", "mes"], {"ano": "2026", "mes": "11"})


def test_a_edicao_com_hora_e_a_vigente(tmp_path: Path) -> None:
    nomes = [
        f"fi-inf-diario/{NOME}@20261221.zip",
        f"fi-inf-diario/{NOME}@20261222.zip",
        f"fi-inf-diario/{NOME}@20261222T151000.zip",
    ]
    assert list(select_current(nomes)) == [nomes[-1]]


def test_o_conversor_do_lake_converte_a_edicao_com_hora(tmp_path: Path) -> None:
    pytest.importorskip("quantilica.analytics.lake")
    pytest.importorskip("duckdb")
    import polars as pl

    raw = tmp_path / "raw"
    pasta = raw / "fi-inf-diario"
    pasta.mkdir(parents=True)
    (pasta / f"{NOME}@20261222.zip").write_bytes(_zip("100.00"))
    (pasta / f"{NOME}@20261222T151000.zip").write_bytes(_zip("200.00"))
    for f in sorted(pasta.iterdir()):
        dado = f.read_bytes()
        Path(f"{f}.manifest.json").write_text(
            json.dumps({"sha256": _sha(dado), "size_bytes": len(dado)})
        )

    res = converter.convert(raw, tmp_path / "lake", datasets=["fi-inf-diario"])

    assert not res.errors, res.errors
    assert (res.converted, res.skipped) == (1, 1)  # a do dia fica como superada
    parquets = sorted((tmp_path / "lake").rglob("*.parquet"))
    assert len(parquets) == 1
    assert pl.read_parquet(parquets[0])["valor_total"].cast(pl.Float64).to_list() == [
        200.0
    ]
