"""Caso real do informe diário: a CVM regrava o ZIP do mês entre o plano e o download.

O ``check`` (HEAD) vê o ZIP de 21/12 e planeja o download; antes do ``sync`` a CVM
regrava o arquivo (``Last-Modified`` de 22/12 03:54:48 GMT). Sem o carimbo pelo
arquivo baixado, o conteúdo de 22/12 saía como ``@20261221`` e, como esse nome já
existia, apagava a edição anterior. Aqui o conteúdo é sintético e o servidor é de
mentira (nenhuma requisição sai da máquina).
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import zipfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx2
import pytest
from helpers_carimbo import exige_carimbo_pelo_download
from quantilica.core.http import HttpClient
from typer.testing import CliRunner

from cvm_fetcher import plugin as plugin_module
from cvm_fetcher.plugin import fetcher

pytestmark = exige_carimbo_pelo_download

runner = CliRunner(env={"COLUMNS": "200"})

NOME = "inf_diario_fi_2026-11"
URL_FINAL = "inf_diario_fi_202611.zip"
D1_MANHA = "Mon, 21 Dec 2026 10:00:00 GMT"
D1_TARDE = "Mon, 21 Dec 2026 18:00:00 GMT"
D_MADRUGADA = "Tue, 22 Dec 2026 03:54:48 GMT"
D_TARDE = "Tue, 22 Dec 2026 15:10:00 GMT"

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


class CVM:
    """A fonte: o HEAD diz uma data e o GET entrega o conteúdo atual."""

    def __init__(self, corpo: bytes, head: str, get: str) -> None:
        self.corpo, self.head, self.get = corpo, head, get
        self.pedidos: list[tuple[str, str]] = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.pedidos.append((request.method, request.url.path))
        if not request.url.path.endswith(URL_FINAL):
            return httpx2.Response(404)
        cab = {
            "Content-Length": str(len(self.corpo)),
            "Last-Modified": self.head if request.method == "HEAD" else self.get,
        }
        if request.method == "HEAD":
            return httpx2.Response(200, headers=cab)
        return httpx2.Response(200, headers=cab, content=self.corpo)

    def gets(self) -> int:
        return sum(1 for m, _ in self.pedidos if m == "GET")


@pytest.fixture
def cvm(monkeypatch: pytest.MonkeyPatch) -> CVM:
    fonte = CVM(_zip("1"), D1_TARDE, D1_TARDE)
    monkeypatch.setattr(
        fetcher,
        "client",
        HttpClient(
            attempts=1, retry_base_delay=0.0, transport=httpx2.MockTransport(fonte)
        ),
    )
    todas = fetcher.list_datasets
    entradas = [e for e in todas("fi-inf-diario") if e["url"].endswith(f"/{URL_FINAL}")]
    assert len(entradas) == 1
    monkeypatch.setattr(fetcher, "list_datasets", lambda grupo: list(entradas))
    return fonte


def _bruto(pasta: Path, nome: str, dado: bytes, quando: str) -> Path:
    """Uma edição já no bruto, com o manifesto de um download de verdade."""
    caminho = pasta / "fi-inf-diario" / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_bytes(dado)
    caminho.with_name(f"{nome}.manifest.json").write_text(
        json.dumps(
            {
                "manifest_version": 2,
                "source_id": "cvm",
                "dataset_id": "fi-inf-diario",
                "producer": "cvm-fetcher",
                "sha256": _sha(dado),
                "size_bytes": len(dado),
                "url": f"https://exemplo.invalido/{URL_FINAL}",
                "path": str(caminho),
                "fetched_at": "2026-12-21T11:00:00Z",
                "source_meta": None,
            }
        ),
        encoding="utf-8",
    )
    ts = datetime.strptime(quando, "%a, %d %b %Y %H:%M:%S GMT").replace(tzinfo=UTC)
    os.utime(caminho, (ts.timestamp(), ts.timestamp()))
    return caminho


def _estado(*caminhos: Path) -> dict[str, tuple[bytes, int]]:
    saida = {}
    for c in caminhos:
        for f in (c, c.with_name(f"{c.name}.manifest.json")):
            saida[f.name] = (f.read_bytes(), f.stat().st_mtime_ns)
    return saida


def _cli(*args: str):
    return runner.invoke(fetcher.app, list(args))


def _plano(pasta: Path, arquivo: Path) -> dict[str, Any]:
    r = _cli(
        "check", "fi-inf-diario", "-o", str(pasta), "--json", "--out", str(arquivo)
    )
    assert r.exit_code == 0, r.output
    return json.loads(arquivo.read_text(encoding="utf-8"))


def _nomes(pasta: Path) -> list[str]:
    return sorted(p.name for p in (pasta / "fi-inf-diario").iterdir())


def test_caso_real_ponta_a_ponta_com_plano(tmp_path: Path, cvm: CVM) -> None:
    """HEAD do plano em 21/12, GET em 22/12: grava em @20261222 e preserva @20261221."""
    manha = _zip("0")
    antiga = _bruto(tmp_path, f"{NOME}@20261221.zip", manha, D1_MANHA)
    antes = _estado(antiga)

    # 1. O plano vê o ZIP de 21/12 (tarde) e a cópia local (manhã) está defasada.
    plano = _plano(tmp_path, tmp_path / "plano.json")
    (item,) = plano["items"]
    assert item["action"] == "download"
    assert item["remote_last_modified"] == D1_TARDE
    assert item["local_path"].endswith(f"{NOME}@20261221.zip")

    # 2. A CVM regrava o arquivo antes do sync (e o HEAD seguinte já diz 22/12).
    cvm.corpo, cvm.head, cvm.get = _zip("2"), D_MADRUGADA, D_MADRUGADA
    gets_antes = cvm.gets()
    r = _cli("sync", "--from-plan", str(tmp_path / "plano.json"), "-o", str(tmp_path))
    assert r.exit_code == 0, r.output
    assert cvm.gets() == gets_antes + 1

    nova = tmp_path / "fi-inf-diario" / f"{NOME}@20261222.zip"
    assert nova.read_bytes() == _zip("2")
    assert _estado(antiga) == antes  # a edição anterior, byte a byte e mtime
    manifesto = json.loads(nova.with_name(f"{nova.name}.manifest.json").read_text())
    assert manifesto["sha256"] == _sha(_zip("2"))
    assert manifesto["path"] == str(nova.absolute())
    assert manifesto["source_meta"]["last_modified"] == "2026-12-22T03:54:48Z"
    assert not [p for p in (tmp_path / "fi-inf-diario").iterdir() if ".tmp" in p.name]

    # 3. Nem o check nem o sync seguintes baixam de novo.
    plano2 = _plano(tmp_path, tmp_path / "plano2.json")
    assert [i["action"] for i in plano2["items"]] == ["skip-up-to-date"]
    assert plano2["items"][0]["local_path"] == str(nova)
    r = _cli("sync", "fi-inf-diario", "-o", str(tmp_path))
    assert r.exit_code == 0, r.output
    assert cvm.gets() == gets_antes + 1


def test_a_cvm_regrava_de_novo_no_mesmo_dia(tmp_path: Path, cvm: CVM) -> None:
    """Segunda edição de 22/12: vai ao lado, com hora, e a primeira fica."""
    cvm.corpo, cvm.head, cvm.get = _zip("2"), D_MADRUGADA, D_MADRUGADA
    r = _cli("sync", "fi-inf-diario", "-o", str(tmp_path))
    assert r.exit_code == 0, r.output
    primeira = tmp_path / "fi-inf-diario" / f"{NOME}@20261222.zip"
    assert primeira.read_bytes() == _zip("2")
    antes = _estado(primeira)

    cvm.corpo, cvm.head, cvm.get = _zip("3"), D_TARDE, D_TARDE
    r = _cli("sync", "fi-inf-diario", "-o", str(tmp_path))
    assert r.exit_code == 0, r.output
    segunda = tmp_path / "fi-inf-diario" / f"{NOME}@20261222T151000.zip"
    assert segunda.read_bytes() == _zip("3")
    assert _estado(primeira) == antes

    # O plano reconhece a segunda edição e o sync seguinte não baixa de novo.
    plano = _plano(tmp_path, tmp_path / "plano.json")
    assert [i["action"] for i in plano["items"]] == ["skip-up-to-date"]
    gets = cvm.gets()
    r = _cli("sync", "fi-inf-diario", "-o", str(tmp_path))
    assert r.exit_code == 0, r.output
    assert cvm.gets() == gets


def test_mesmo_conteudo_regravado_nao_duplica(tmp_path: Path, cvm: CVM) -> None:
    cvm.corpo, cvm.head, cvm.get = _zip("2"), D_MADRUGADA, D_MADRUGADA
    assert _cli("sync", "fi-inf-diario", "-o", str(tmp_path)).exit_code == 0
    # A CVM só tocou no arquivo: nova data, mesmo conteúdo.
    cvm.head = cvm.get = D_TARDE
    assert _cli("sync", "fi-inf-diario", "-o", str(tmp_path)).exit_code == 0
    assert _nomes(tmp_path) == [
        f"{NOME}@20261222.zip",
        f"{NOME}@20261222.zip.manifest.json",
    ]


def test_zip_vazio_no_nome_novo_e_recusado_e_a_edicao_anterior_fica(
    tmp_path: Path, cvm: CVM
) -> None:
    antiga = _bruto(tmp_path, f"{NOME}@20261221.zip", _zip("1"), D1_MANHA)
    antes = _estado(antiga)
    cvm.corpo = _zip_vazio()
    cvm.head = cvm.get = D_MADRUGADA
    r = _cli("sync", "fi-inf-diario", "-o", str(tmp_path))
    assert r.exit_code != 0
    assert _estado(antiga) == antes
    assert _nomes(tmp_path) == [
        f"{NOME}@20261221.zip",
        f"{NOME}@20261221.zip.manifest.json",
    ]


def _zip_vazio() -> bytes:
    buf = io.BytesIO()
    zipfile.ZipFile(buf, "w").close()
    return buf.getvalue()


def test_a_cvm_so_liga_a_opcao_no_proprio_app() -> None:
    from quantilica.cli.sdk import FetcherApp

    assert FetcherApp.stamp_from_response is False
    assert plugin_module._CvmFetcherApp.stamp_from_response is True
