"""Apoio dos testes de conversão para o lake: fixtures recortadas e ZIPs."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

from cvm_fetcher.lake import SOURCE_ID, converter  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures"


def fixture(pasta: str, nome: str) -> bytes:
    """Bytes de uma fixture (recorte do dado real, na codificação da fonte)."""
    return (FIXTURES / pasta / nome).read_bytes()


def linhas(pasta: str, nome: str) -> int:
    """Número de linhas de dados (sem o cabeçalho) de uma fixture."""
    return len((FIXTURES / pasta / nome).read_bytes().splitlines()) - 1


def zipar(destino: Path, membros: dict[str, bytes | str]) -> Path:
    """Grava um ZIP com os membros; cria a pasta do destino."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, conteudo in membros.items():
            z.writestr(nome, conteudo)
    return destino


def gravar(destino: Path, conteudo: bytes | str) -> Path:
    """Grava um arquivo (CSV) no bruto de teste."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(
        conteudo if isinstance(conteudo, bytes) else conteudo.encode("utf-8")
    )
    return destino


def converter_grupo(raw: Path, lake_dir: Path, grupo: str):
    """Converte ``raw`` e devolve ``(resultado, pasta do dataset no lake)``."""
    resultado = converter.convert(raw, lake_dir, datasets=[grupo])
    return resultado, lake_dir / SOURCE_ID / grupo
