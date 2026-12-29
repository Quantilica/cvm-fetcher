"""O download recusa o ZIP sem arquivos publicado pela fonte."""

from __future__ import annotations

import hashlib
import inspect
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
from cvm_fetcher.zips import zip_sem_arquivos


def _zip(membros: dict[str, str]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for nome, texto in membros.items():
            z.writestr(nome, texto)
    return buf.getvalue()


class _Cliente:
    """Dublê do cliente HTTP: grava ``payload`` (ou nada, como um arquivo em dia)."""

    def __init__(self, payload: bytes | None) -> None:
        self.payload = payload

    def download_with_manifest(
        self, url: str, target_path: str | Path, **kwargs: Any
    ) -> Path:
        target = Path(target_path)
        if self.payload is not None:
            # Como o núcleo: grava num temporário e troca o nome (novo inode).
            tmp = target.with_name(f"{target.name}.tmp")
            tmp.write_bytes(self.payload)
            os.replace(tmp, target)
            manifest = target.with_name(f"{target.name}.manifest.json")
            tmp_manifest = manifest.with_name(f"{manifest.name}.tmp")
            tmp_manifest.write_text("{}")
            os.replace(tmp_manifest, manifest)
        return target


@pytest.fixture
def com_cliente(monkeypatch: pytest.MonkeyPatch):
    def _usar(payload: bytes | None) -> None:
        monkeypatch.setattr(fetcher, "client", _Cliente(payload))

    return _usar


URL = "https://exemplo.invalido/oferta_distribuicao.zip"


def test_zip_vazio_e_recusado_sem_gravar_versao_nova(
    tmp_path: Path, com_cliente
) -> None:
    anterior = tmp_path / "oferta_distribuicao@20261113.zip"
    anterior.write_bytes(_zip({"oferta_distribuicao.csv": "a\n1\n"}))
    novo = tmp_path / "oferta_distribuicao@20261114.zip"
    com_cliente(_zip({}))  # 22 bytes, só o registro de fim

    with pytest.raises(EmptyPayloadError):
        fetcher._download_file(URL, novo)

    assert not novo.exists()
    assert not novo.with_name(f"{novo.name}.manifest.json").exists()
    assert anterior.is_file()


def test_zip_com_conteudo_passa(tmp_path: Path, com_cliente) -> None:
    alvo = tmp_path / "oferta_distribuicao@20261114.zip"
    com_cliente(_zip({"oferta_distribuicao.csv": "a\n1\n"}))
    assert fetcher._download_file(URL, alvo) == alvo
    assert alvo.is_file()


def test_zip_vazio_antigo_dado_como_em_dia_nao_e_tocado(
    tmp_path: Path, com_cliente
) -> None:
    alvo = tmp_path / "oferta_distribuicao@20261114.zip"
    alvo.write_bytes(_zip({}))
    com_cliente(None)  # o cliente acha o arquivo em dia e não grava nada
    assert fetcher._download_file(URL, alvo) == alvo
    assert alvo.is_file()


def test_csv_nao_e_verificado(tmp_path: Path, com_cliente) -> None:
    alvo = tmp_path / "cad_cia_aberta@20261114.csv"
    com_cliente(b"a;b\n1;2\n")
    assert fetcher._download_file(URL, alvo) == alvo


def test_zip_sem_arquivos_pelo_namelist(tmp_path: Path) -> None:
    vazio = tmp_path / "v.zip"
    vazio.write_bytes(_zip({}))
    assert zip_sem_arquivos(vazio)
    cheio = tmp_path / "c.zip"
    cheio.write_bytes(_zip({"a.csv": "x\n"}))
    assert not zip_sem_arquivos(cheio)
    zero = tmp_path / "z.zip"
    zero.write_bytes(b"")
    assert zip_sem_arquivos(zero)
    ruim = tmp_path / "r.zip"
    ruim.write_bytes(b"isto nao e zip")
    with pytest.raises(zipfile.BadZipFile):
        zip_sem_arquivos(ruim)


def _laterais(pasta: Path) -> list[str]:
    return sorted(p.name for p in pasta.iterdir() if p.name.startswith("."))


def _cliente_real(corpo: bytes, last_modified: str) -> HttpClient:
    """O cliente HTTP do núcleo diante de uma fonte que entrega ``corpo``."""

    def fonte(request: httpx2.Request) -> httpx2.Response:
        cab = {"Content-Length": str(len(corpo)), "Last-Modified": last_modified}
        if request.method == "HEAD":
            return httpx2.Response(200, headers=cab)
        return httpx2.Response(200, headers=cab, content=corpo)

    return HttpClient(attempts=1, transport=httpx2.MockTransport(fonte))


LM = "Tue, 22 Dec 2026 15:10:00 GMT"


def _envelhecer(*caminhos: Path) -> None:
    """O mtime de uma edição baixada de manhã (o do ``Last-Modified`` dela)."""
    manha = 1_797_911_688  # 2026-12-22 03:54:48 GMT
    for caminho in caminhos:
        os.utime(caminho, (manha, manha))


def _nome_pelo_dia(pasta: Path):  # noqa: ANN202
    """O destino pelo dia do ``Last-Modified``, como o ``download_entry`` o passa."""
    return lambda m: pasta / f"oferta_distribuicao@{m:%Y%m%d}.zip"


@exige_carimbo_pelo_download
def test_mesmo_nome_regravado_vazio_nao_leva_a_versao_legitima(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """O núcleo não sobrescreve o bruto vigente: o ZIP vazio cai no irmão com hora
    e é o único a ser descartado."""
    alvo = tmp_path / "oferta_distribuicao@20261222.zip"
    sidecar = tmp_path / f"{alvo.name}.manifest.json"
    bom = _zip({"oferta_distribuicao.csv": "a\n1\n"})
    alvo.write_bytes(bom)
    sidecar.write_text(
        json.dumps({"sha256": hashlib.sha256(bom).hexdigest(), "size_bytes": len(bom)})
    )
    _envelhecer(alvo)
    antes = (alvo.read_bytes(), sidecar.read_bytes())
    monkeypatch.setattr(fetcher, "client", _cliente_real(_zip({}), LM))

    with pytest.raises(EmptyPayloadError):
        fetcher._download_file(
            URL, alvo, force=True, target_for_last_modified=_nome_pelo_dia(alvo.parent)
        )

    assert (alvo.read_bytes(), sidecar.read_bytes()) == antes
    assert sorted(p.name for p in tmp_path.iterdir()) == [alvo.name, sidecar.name]


@exige_carimbo_pelo_download
def test_mesmo_nome_com_conteudo_novo_vai_ao_lado_sem_lateral_oculta(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    alvo = tmp_path / "oferta_distribuicao@20261222.zip"
    antigo = _zip({"a.csv": "x\n"})
    alvo.write_bytes(antigo)
    sidecar = alvo.with_name(f"{alvo.name}.manifest.json")
    sidecar.write_text(
        json.dumps(
            {"sha256": hashlib.sha256(antigo).hexdigest(), "size_bytes": len(antigo)}
        )
    )
    _envelhecer(alvo)
    novo = _zip({"b.csv": "y\n"})
    monkeypatch.setattr(fetcher, "client", _cliente_real(novo, LM))

    path = fetcher._download_file(
        URL, alvo, force=True, target_for_last_modified=_nome_pelo_dia(alvo.parent)
    )

    assert path == tmp_path / "oferta_distribuicao@20261222T151000.zip"
    assert path.read_bytes() == novo
    assert alvo.read_bytes() == antigo  # o que a CVM regravou não apaga a anterior
    assert _laterais(tmp_path) == []


@exige_carimbo_pelo_download
def test_o_host_liga_o_carimbo_pelo_arquivo_baixado() -> None:
    assert fetcher.stamp_from_response is True


def test_arquivo_em_dia_nao_deixa_lateral(tmp_path: Path, com_cliente) -> None:
    alvo = tmp_path / "oferta_distribuicao@20261114.zip"
    alvo.write_bytes(_zip({"a.csv": "x\n"}))
    com_cliente(None)
    fetcher._download_file(URL, alvo)
    assert _laterais(tmp_path) == []


def test_host_ainda_tem_download_file_com_a_assinatura_usada() -> None:
    """Sem ``_download_file`` no host a guarda do ZIP vazio sumiria em silêncio."""
    from quantilica.cli.sdk import FetcherApp

    from cvm_fetcher.plugin import _CvmFetcherApp

    assert "_download_file" in vars(FetcherApp)
    params = list(inspect.signature(FetcherApp._download_file).parameters)
    assert params[:3] == ["self", "url", "output"]
    assert "_download_file" in vars(_CvmFetcherApp)
    assert isinstance(fetcher, FetcherApp)
