"""O download recusa o ZIP sem arquivos publicado pela fonte."""

from __future__ import annotations

import inspect
import io
import os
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


def test_mesmo_nome_regravado_vazio_restaura_a_versao_legitima(
    tmp_path: Path, com_cliente
) -> None:
    alvo = tmp_path / "oferta_distribuicao@20261114.zip"
    sidecar = tmp_path / f"{alvo.name}.manifest.json"
    bom = _zip({"oferta_distribuicao.csv": "a\n1\n"})
    alvo.write_bytes(bom)
    sidecar.write_text('{"sha256": "legitimo"}')
    com_cliente(_zip({}))  # o núcleo regrava o mesmo nome com um ZIP vazio

    with pytest.raises(EmptyPayloadError):
        fetcher._download_file(URL, alvo)

    assert alvo.read_bytes() == bom
    assert sidecar.read_text() == '{"sha256": "legitimo"}'
    assert _laterais(tmp_path) == []


def test_mesmo_nome_regravado_com_conteudo_nao_deixa_lateral(
    tmp_path: Path, com_cliente
) -> None:
    alvo = tmp_path / "oferta_distribuicao@20261114.zip"
    alvo.write_bytes(_zip({"a.csv": "x\n"}))
    alvo.with_name(f"{alvo.name}.manifest.json").write_text("{}")
    novo = _zip({"b.csv": "y\n"})
    com_cliente(novo)
    assert fetcher._download_file(URL, alvo) == alvo
    assert alvo.read_bytes() == novo
    assert _laterais(tmp_path) == []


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
