"""Fixtures compartilhadas dos testes do cvm-fetcher."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest


@pytest.fixture
def data_dir(tmp_path: Path) -> Iterator[Path]:
    """Diretório temporário de dados (raiz do repositório)."""
    yield tmp_path / "cvm"
