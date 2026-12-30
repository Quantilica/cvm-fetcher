"""ZIP vazio sobre bruto íntegro nas quatro combinações de núcleo e SDK.

O ``cvm-fetcher`` novo pode rodar com um ``quantilica-core`` e/ou um ``quantilica-cli``
anteriores ao carimbo pelo download. Nessas combinações o cliente grava por cima do
nome pedido; a guarda do ZIP vazio tem de devolver a edição íntegra e o manifesto dela,
como a 0.11 fazia. Aqui o núcleo antigo é um cliente que não aceita
``target_for_last_modified`` e o SDK antigo é o ``stamp_from_response`` desligado (nada
é repassado ao cliente).
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import zipfile
from pathlib import Path
from typing import Any

import httpx2
import pytest
from helpers_carimbo import exige_carimbo_pelo_download
from quantilica.core.exceptions import EmptyPayloadError
from quantilica.core.http import HttpClient

from cvm_fetcher.plugin import fetcher

URL_FINAL = "inf_diario_fi_202611.zip"
NOME = "inf_diario_fi_2026-11"
MANHA = 1_797_911_688  # 2026-12-22 03:54:48 GMT (o Last-Modified da edição boa)
LM = "Tue, 22 Dec 2026 15:10:00 GMT"


def _zip(texto: str | None) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        if texto is not None:
            z.writestr(zipfile.ZipInfo("a.csv", (2026, 1, 1, 0, 0, 0)), texto)
    return buf.getvalue()


class _NucleoAntigo:
    """O cliente de um ``quantilica-core`` sem ``target_for_last_modified``."""

    def __init__(self, real: HttpClient) -> None:
        self._real = real

    def __getattr__(self, nome: str) -> Any:
        return getattr(self._real, nome)

    def download_with_manifest(  # noqa: PLR0913
        self,
        url: str,
        target_path: Path,
        *,
        source_id: str,
        dataset_id: str,
        producer: str,
        force: bool = False,
        progress: Any = None,
        expected_format: Any = None,
        deduplicate_by_sha256: bool = False,
        source_modified: Any = None,
        modified_source: Any = None,
        expected_size: Any = None,
    ) -> Path:
        return self._real.download_with_manifest(
            url,
            target_path,
            source_id=source_id,
            dataset_id=dataset_id,
            producer=producer,
            force=force,
            progress=progress,
            expected_format=expected_format,
            deduplicate_by_sha256=deduplicate_by_sha256,
            source_modified=source_modified,
            modified_source=modified_source,
            expected_size=expected_size,
        )


def _montar(
    monkeypatch: pytest.MonkeyPatch, corpo: bytes, *, nucleo_novo: bool, sdk_novo: bool
) -> dict[str, Any]:
    def fonte(request: httpx2.Request) -> httpx2.Response:
        cab = {"Content-Length": str(len(corpo)), "Last-Modified": LM}
        if request.method == "HEAD":
            return httpx2.Response(200, headers=cab)
        return httpx2.Response(200, headers=cab, content=corpo)

    real = HttpClient(
        attempts=1, retry_base_delay=0.0, transport=httpx2.MockTransport(fonte)
    )
    monkeypatch.setattr(fetcher, "client", real if nucleo_novo else _NucleoAntigo(real))
    monkeypatch.setattr(fetcher, "stamp_from_response", sdk_novo)
    entradas = [
        e
        for e in fetcher.list_datasets("fi-inf-diario")
        if e["url"].endswith(f"/{URL_FINAL}")
    ]
    assert len(entradas) == 1
    return entradas[0]


def _gravar(pasta: Path, nome: str, dado: bytes) -> tuple[Path, Path]:
    caminho = pasta / "fi-inf-diario" / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_bytes(dado)
    sidecar = caminho.with_name(f"{nome}.manifest.json")
    sidecar.write_text(
        json.dumps(
            {
                "manifest_version": 2,
                "source_id": "cvm",
                "dataset_id": "fi-inf-diario",
                "producer": "cvm-fetcher",
                "sha256": hashlib.sha256(dado).hexdigest(),
                "size_bytes": len(dado),
                "url": f"https://exemplo.invalido/{URL_FINAL}",
                "path": str(caminho),
                "source_meta": None,
            }
        ),
        encoding="utf-8",
    )
    os.utime(caminho, (MANHA, MANHA))
    return caminho, sidecar


COMBINACOES = [
    pytest.param(False, False, id="nucleo-antigo-sdk-antigo"),
    pytest.param(False, True, id="nucleo-antigo-sdk-novo"),
    pytest.param(True, False, id="nucleo-novo-sdk-antigo"),
    pytest.param(
        True, True, id="nucleo-novo-sdk-novo", marks=exige_carimbo_pelo_download
    ),
]


@pytest.mark.parametrize(("nucleo_novo", "sdk_novo"), COMBINACOES)
def test_zip_vazio_no_mesmo_dia_nao_apaga_o_bruto_integro(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, nucleo_novo: bool, sdk_novo: bool
) -> None:
    """Noite 1 gravou `@D`; no mesmo dia a fonte publica o ZIP vazio."""
    bom = _zip("1")
    caminho, sidecar = _gravar(tmp_path, f"{NOME}@20261222.zip", bom)
    antes = (caminho.read_bytes(), sidecar.read_bytes())
    entrada = _montar(
        monkeypatch, _zip(None), nucleo_novo=nucleo_novo, sdk_novo=sdk_novo
    )

    with pytest.raises(EmptyPayloadError):
        fetcher.download_entry(entrada, tmp_path, force=True)

    assert (caminho.read_bytes(), sidecar.read_bytes()) == antes
    assert sorted(p.name for p in (tmp_path / "fi-inf-diario").iterdir()) == [
        caminho.name,
        sidecar.name,
    ]


@pytest.mark.parametrize(("nucleo_novo", "sdk_novo"), COMBINACOES)
def test_zip_vazio_sobre_copia_truncada_devolve_o_manifesto_da_edicao_boa(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, nucleo_novo: bool, sdk_novo: bool
) -> None:
    """Cópia truncada (o núcleo novo a substitui por prova de corrupção) e ZIP vazio:
    nada se perde, nem o manifesto da edição boa."""
    bom = _zip("1")
    caminho, sidecar = _gravar(tmp_path, f"{NOME}@20261222.zip", bom)
    caminho.write_bytes(bom[: len(bom) // 2])  # truncada: o manifesto ainda é do todo
    os.utime(caminho, (MANHA, MANHA))
    antes = (caminho.read_bytes(), sidecar.read_bytes())
    entrada = _montar(
        monkeypatch, _zip(None), nucleo_novo=nucleo_novo, sdk_novo=sdk_novo
    )

    with pytest.raises(EmptyPayloadError):
        fetcher.download_entry(entrada, tmp_path, force=True)

    assert (caminho.read_bytes(), sidecar.read_bytes()) == antes
    assert not [
        p for p in (tmp_path / "fi-inf-diario").iterdir() if p.name.startswith(".")
    ]
