"""O download recusa o ZIP sem arquivos publicado pela fonte."""

from __future__ import annotations

import io
import zipfile
from pathlib import Path
from typing import Any

import pytest
from quantilica.core.exceptions import EmptyPayloadError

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
            target.write_bytes(self.payload)
            target.with_name(f"{target.name}.manifest.json").write_text("{}")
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
