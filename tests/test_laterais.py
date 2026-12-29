"""Cópias laterais do bruto: nomes únicos, sem truncar, só das versões recentes."""

from __future__ import annotations

import errno
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

import cvm_fetcher.laterais as lat
from cvm_fetcher.laterais import guardar, limpar_orfaos, marcas

NOME = "inf_diario_fi_2026-11"


def _versao(pasta: Path, nome: str, dado: bytes) -> Path:
    caminho = pasta / nome
    caminho.write_bytes(dado)
    caminho.with_name(f"{nome}.manifest.json").write_text(
        json.dumps(
            {"sha256": hashlib.sha256(dado).hexdigest(), "size_bytes": len(dado)}
        )
    )
    return caminho


def _ocultos(pasta: Path) -> list[Path]:
    return sorted(p for p in pasta.iterdir() if p.name.startswith("."))


def test_duas_chamadas_abertas_usam_nomes_laterais_diferentes(tmp_path: Path) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK-bom")
    primeira = guardar(alvo)
    segunda = guardar(alvo)

    nomes = [lateral for _, lateral in [*primeira, *segunda]]
    assert len(nomes) == len(set(nomes)) == 4  # dado e manifesto, duas vezes
    assert all(lateral.exists() for lateral in nomes)
    assert alvo.read_bytes() == b"PK-bom"
    assert alvo.with_name(f"{alvo.name}.manifest.json").stat().st_size > 0
    assert all(n.name.startswith(".") and n.name.endswith(".antes") for n in nomes)


def test_lateral_de_nome_fixo_de_outro_processo_nao_e_tocado(tmp_path: Path) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK-bom")
    legado = tmp_path / f".{alvo.name}.antes"
    os.link(alvo, legado)  # o lateral que a versão anterior criaria
    guardar(alvo)
    assert legado.exists()
    assert alvo.read_bytes() == b"PK-bom"
    assert legado.read_bytes() == b"PK-bom"


def test_varios_processos_guardando_a_mesma_chave_nunca_truncam_o_bruto(
    tmp_path: Path,
) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK" + b"x" * 5000)
    sidecar = alvo.with_name(f"{alvo.name}.manifest.json")
    tamanhos = (alvo.stat().st_size, sidecar.stat().st_size)
    erros: list[str] = []

    def laco() -> None:
        for _ in range(60):
            pares = guardar(alvo)
            if (alvo.stat().st_size, sidecar.stat().st_size) != tamanhos:
                erros.append("truncado")
            for _, lateral in pares:
                lateral.unlink(missing_ok=True)

    fios = [threading.Thread(target=laco) for _ in range(6)]
    for f in fios:
        f.start()
    for f in fios:
        f.join(timeout=30)
    assert erros == []
    assert (alvo.stat().st_size, sidecar.stat().st_size) == tamanhos


def test_sem_hard_link_a_copia_e_exclusiva_e_nunca_trunca(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK-bom")

    def sem_link(*a: object, **k: object) -> None:
        raise OSError(errno.EPERM, "sem hard link")

    monkeypatch.setattr(lat.os, "link", sem_link)
    # O primeiro nome sorteado já existe (e tem conteúdo de outro): tem de ser mantido.
    sorteios = iter(["aa", "bb", "cc", "dd", "ee"])
    monkeypatch.setattr(lat.secrets, "token_hex", lambda n: next(sorteios))
    ocupado = tmp_path / f".{alvo.name}.{os.getpid()}-aa.antes"
    ocupado.write_bytes(b"de outro processo")

    pares = guardar(alvo)

    assert ocupado.read_bytes() == b"de outro processo"
    (original, lateral), *_ = pares
    assert original == alvo
    assert lateral.name == f".{alvo.name}.{os.getpid()}-bb.antes"
    assert lateral.read_bytes() == b"PK-bom"
    assert lateral.stat().st_ino != alvo.stat().st_ino  # uma cópia, não um link
    assert alvo.read_bytes() == b"PK-bom"


def _pid_morto() -> int:
    proc = subprocess.Popen([sys.executable, "-c", "pass"])
    proc.wait()
    return proc.pid


@pytest.mark.skipif(os.name != "posix", reason="a checagem de processo é do POSIX")
def test_lateral_de_processo_morto_e_removido_e_o_de_vivo_fica(tmp_path: Path) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK-bom")
    morto = tmp_path / f".{alvo.name}.{_pid_morto()}-ab12cd34.antes"
    morto.write_bytes(b"sobra")
    morto_manifesto = (
        tmp_path / f".{alvo.name}.manifest.json.{_pid_morto()}-ab12cd34.antes"
    )
    morto_manifesto.write_bytes(b"{}")
    vivo_proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    try:
        vivo = tmp_path / f".{alvo.name}.{vivo_proc.pid}-ab12cd34.antes"
        vivo.write_bytes(b"em uso")
        proprio = tmp_path / f".{alvo.name}.{os.getpid()}-ab12cd34.antes"
        proprio.write_bytes(b"deste processo")
        outra_chave = (
            tmp_path / f".outro_arquivo@20261222.zip.{_pid_morto()}-ab12cd34.antes"
        )
        outra_chave.write_bytes(b"de outra chave")

        limpar_orfaos(alvo)

        assert not morto.exists()
        assert not morto_manifesto.exists()
        assert vivo.exists() and proprio.exists() and outra_chave.exists()
    finally:
        vivo_proc.kill()
        vivo_proc.wait()


def test_so_o_nome_pedido_e_as_versoes_recentes_ganham_lateral(tmp_path: Path) -> None:
    for dia in range(1, 31):
        _versao(tmp_path, f"{NOME}@202611{dia:02d}.zip", f"PK-{dia}".encode())
    time.sleep(0.05)
    antes = {p.name: p.stat().st_ctime_ns for p in tmp_path.iterdir()}
    alvo = tmp_path / f"{NOME}@20261115.zip"

    pares = guardar(alvo)

    mudaram = {
        p.name
        for p in tmp_path.iterdir()
        if p.name in antes and p.stat().st_ctime_ns != antes[p.name]
    }
    esperados = {
        f"{NOME}@{dia}.zip{sufixo}"
        for dia in ("20261115", "20261130")
        for sufixo in ("", ".manifest.json")
    }
    assert mudaram == esperados
    assert len(pares) == 4
    assert marcas(alvo)  # as marcas continuam cobrindo todas as versões (só stat)
    assert len(marcas(alvo)) == 60


@pytest.mark.parametrize("codigo", [errno.EMLINK, errno.EINVAL, errno.EIO, errno.EPERM])
def test_qualquer_erro_do_link_tenta_a_copia_exclusiva(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, codigo: int
) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK-bom")

    def link_falha(*a: object, **k: object) -> None:
        raise OSError(codigo, "o link falhou")

    monkeypatch.setattr(lat.os, "link", link_falha)

    pares = dict(guardar(alvo))

    lateral = pares[alvo]
    assert lateral.read_bytes() == b"PK-bom"
    assert lateral.stat().st_ino != alvo.stat().st_ino
    assert alvo.read_bytes() == b"PK-bom"


def test_sem_link_nem_copia_o_aviso_vai_para_o_log_e_nada_quebra(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    alvo = _versao(tmp_path, f"{NOME}@20261222.zip", b"PK-bom")

    def link_falha(*a: object, **k: object) -> None:
        raise OSError(errno.EMLINK, "muitos links")

    def copia_falha(*a: object, **k: object) -> None:
        raise OSError(errno.EIO, "erro de E/S")

    monkeypatch.setattr(lat.os, "link", link_falha)
    monkeypatch.setattr(lat.shutil, "copyfileobj", copia_falha)

    with caplog.at_level("WARNING"):
        pares = guardar(alvo)

    assert pares == []
    assert not _ocultos(tmp_path)  # nenhuma cópia pela metade
    assert alvo.read_bytes() == b"PK-bom"
    avisos = [r.getMessage() for r in caplog.records if r.levelname == "WARNING"]
    assert any(alvo.name in a for a in avisos)
