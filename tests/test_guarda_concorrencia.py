"""A guarda do ZIP vazio com outro processo no meio e com o destino de outro dia."""

from __future__ import annotations

import hashlib
import io
import json
import os
import zipfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2
import pytest
from helpers_carimbo import exige_carimbo_pelo_download
from quantilica.core.exceptions import EmptyPayloadError
from quantilica.core.http import HttpClient
from test_carimbo_combinacoes import _NucleoAntigo

from cvm_fetcher.plugin import fetcher

URL_FINAL = "inf_diario_fi_202611.zip"
NOME = "inf_diario_fi_2026-11"
MANHA = 1_797_911_688  # 2026-12-22 03:54:48 GMT
LM_22 = "Tue, 22 Dec 2026 15:10:00 GMT"
LM_21 = "Mon, 21 Dec 2026 12:00:00 GMT"
LM_20 = "Sun, 20 Dec 2026 03:00:00 GMT"


def _zip(texto: str | None) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        if texto is not None:
            z.writestr(zipfile.ZipInfo("a.csv", (2026, 1, 1, 0, 0, 0)), texto)
    return buf.getvalue()


def _manifesto(caminho: Path, dado: bytes) -> str:
    return json.dumps(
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
    )


def _gravar(pasta: Path, nome: str, dado: bytes, *, truncar: bool = False) -> Path:
    """Uma edição no disco; ``truncar`` deixa o dado pela metade (manifesto inteiro)."""
    caminho = pasta / "fi-inf-diario" / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_bytes(dado[: len(dado) // 2] if truncar else dado)
    caminho.with_name(f"{nome}.manifest.json").write_text(_manifesto(caminho, dado))
    os.utime(caminho, (MANHA, MANHA))
    return caminho


def _montar(
    monkeypatch: pytest.MonkeyPatch,
    corpo: bytes,
    *,
    head: str,
    get: str,
    nucleo_novo: bool,
    sdk_novo: bool,
    concorrente: Callable[[], None] | None = None,
) -> dict[str, Any]:
    def fonte(request: httpx2.Request) -> httpx2.Response:
        if request.method == "GET" and concorrente is not None:
            concorrente()  # "outro processo" age no disco enquanto este espera o GET
        cab = {
            "Content-Length": str(len(corpo)),
            "Last-Modified": head if request.method == "HEAD" else get,
        }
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


COMBINACOES = [
    pytest.param(False, False, id="nucleo-antigo-sdk-antigo"),
    pytest.param(False, True, id="nucleo-antigo-sdk-novo"),
    pytest.param(True, False, id="nucleo-novo-sdk-antigo"),
    pytest.param(
        True, True, id="nucleo-novo-sdk-novo", marks=exige_carimbo_pelo_download
    ),
]


def _fim(pasta: Path) -> dict[str, bytes]:
    return {p.name: p.read_bytes() for p in (pasta / "fi-inf-diario").iterdir()}


@pytest.mark.parametrize(("nucleo_novo", "sdk_novo"), COMBINACOES)
def test_a_guarda_nao_desfaz_o_conserto_de_outro_processo(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    nucleo_novo: bool,
    sdk_novo: bool,
) -> None:
    """Truncado no disco; A guarda e fica no GET; B baixa a edição boa e conserta;
    A recebe o ZIP vazio: o arquivo bom de B não volta a ser o truncado."""
    bom = _zip("1")
    caminho = _gravar(tmp_path, f"{NOME}@20261222.zip", bom, truncar=True)
    sidecar = caminho.with_name(f"{caminho.name}.manifest.json")
    de_b = (bom, _manifesto(caminho, bom))

    def processo_b() -> None:
        tmp = caminho.with_name(".b.tmp")
        tmp.write_bytes(de_b[0])
        os.replace(tmp, caminho)  # inode novo, como o cliente faz
        tmp_m = sidecar.with_name(".b.manifest.tmp")
        tmp_m.write_text(de_b[1])
        os.replace(tmp_m, sidecar)

    entrada = _montar(
        monkeypatch,
        _zip(None),
        head=LM_22,
        get=LM_22,
        nucleo_novo=nucleo_novo,
        sdk_novo=sdk_novo,
        concorrente=processo_b,
    )

    with pytest.raises(EmptyPayloadError):
        fetcher.download_entry(entrada, tmp_path, force=True)

    arquivos = _fim(tmp_path)
    assert not [n for n in arquivos if n.startswith(".")]
    if nucleo_novo and sdk_novo:
        # O ZIP vazio foi para um nome novo e saiu; o arquivo de B ficou como está.
        assert arquivos[caminho.name] == bom
        assert arquivos[sidecar.name].decode() == de_b[1]
    else:
        # O cliente antigo regrava o nome pedido (e o arquivo de B com ele); a guarda
        # só pode devolver o que esta chamada trocou, e não deixa o ZIP vazio.
        assert arquivos[caminho.name] != _zip(None)


@pytest.mark.parametrize(("nucleo_novo", "sdk_novo"), COMBINACOES)
def test_destino_de_um_terceiro_dia_truncado_volta_com_o_manifesto(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    nucleo_novo: bool,
    sdk_novo: bool,
) -> None:
    """A resposta traz a data de 20/12 (nem o dia pedido, 21/12, nem o mais recente,
    22/12) e esse nome está truncado: o ZIP vazio o devolve, com o manifesto."""
    bom = _zip("1")
    truncado = _gravar(tmp_path, f"{NOME}@20261220.zip", bom, truncar=True)
    _gravar(tmp_path, f"{NOME}@20261221.zip", bom)
    _gravar(tmp_path, f"{NOME}@20261222.zip", bom)
    antes = _fim(tmp_path)
    entrada = _montar(
        monkeypatch,
        _zip(None),
        head=LM_21,
        get=LM_20,
        nucleo_novo=nucleo_novo,
        sdk_novo=sdk_novo,
    )

    with pytest.raises(EmptyPayloadError):
        fetcher.download_entry(entrada, tmp_path, force=True)

    assert _fim(tmp_path) == antes
    assert truncado.with_name(f"{truncado.name}.manifest.json").exists()
