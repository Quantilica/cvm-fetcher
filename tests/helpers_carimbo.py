"""Marca dos testes que dependem do carimbo pelo arquivo baixado."""

from __future__ import annotations

import inspect

import pytest
from quantilica.cli.sdk import FetcherApp
from quantilica.core.http import HttpClient


def _carimbo_disponivel() -> bool:
    """O ``quantilica-cli`` e o ``quantilica-core`` instalados trazem o carimbo?"""
    params = inspect.signature(HttpClient.download_with_manifest).parameters
    return hasattr(FetcherApp, "stamp_from_response") and (
        "target_for_last_modified" in params
    )


exige_carimbo_pelo_download = pytest.mark.skipif(
    not _carimbo_disponivel(),
    reason="quantilica-cli/quantilica-core instalados sem o carimbo pelo download",
)
