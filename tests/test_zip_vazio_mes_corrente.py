"""O ZIP vazio do mês corrente é "ainda não publicado"; os outros continuam erro."""

from __future__ import annotations

import datetime as dt
import io
import json
import types
import zipfile
from pathlib import Path
from typing import Any

import httpx2
import pytest
from quantilica.cli.sdk import PENDING_PUBLICATION_REASON
from quantilica.core.http import HttpClient
from typer.testing import CliRunner

from cvm_fetcher import plugin

GRUPO = "fi-entrega"
ID = "fi_entrega_documento"
BASE = "https://exemplo.invalido/"
HOJE = dt.date(2027, 1, 1)


def _zip(membros: dict[str, str]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for nome, texto in membros.items():
            z.writestr(nome, texto)
    return buf.getvalue()


VAZIO = _zip({})
CHEIO = _zip({"a.csv": "a;b\n1;2\n"})


def _entrada(year: int | None, month: int | None) -> dict[str, Any]:
    sufixo = f"{year or ''}{f'{month:02d}' if month else ''}"
    entrada: dict[str, Any] = {
        "id": ID,
        "group": GRUPO,
        "url": f"{BASE}{ID}_{sufixo}.zip",
        "ext": "zip",
        "partition_type": "monthly" if month else "annual" if year else "static",
    }
    if year:
        entrada["year"] = year
    if month:
        entrada["month"] = month
    return entrada


@pytest.fixture
def fonte(monkeypatch: pytest.MonkeyPatch):
    """Liga o app da CVM a uma fonte de mentira: corpo por (ano, mês) e dia de hoje."""

    def _usar(
        corpos: dict[tuple[int | None, int | None], bytes],
        hoje: dt.date = HOJE,
        modificado: str = "Fri, 01 Jan 2027 04:31:51 GMT",
    ) -> None:
        class _Hoje(dt.date):
            @classmethod
            def today(cls) -> dt.date:
                return hoje

        entradas = [_entrada(*periodo) for periodo in corpos]
        por_url = dict(zip((e["url"] for e in entradas), corpos.values(), strict=True))

        def responder(request: httpx2.Request) -> httpx2.Response:
            corpo = por_url[str(request.url)]
            cab = {"Content-Length": str(len(corpo)), "Last-Modified": modificado}
            if request.method == "HEAD":
                return httpx2.Response(200, headers=cab)
            return httpx2.Response(200, headers=cab, content=corpo)

        fake = types.SimpleNamespace(date=_Hoje, datetime=dt.datetime)
        monkeypatch.setattr(plugin, "dt", fake)
        monkeypatch.setattr(
            plugin.fetcher, "list_datasets", lambda _g: [dict(e) for e in entradas]
        )
        cliente = HttpClient(attempts=1, transport=httpx2.MockTransport(responder))
        monkeypatch.setattr(plugin.fetcher, "client", cliente)

    return _usar


def _sync(raiz: Path, *args: str) -> tuple[int, dict[str, Any]]:
    resumo = raiz / "resumo.json"
    grupos = [] if "--from-plan" in args else [GRUPO]
    r = CliRunner(env={"COLUMNS": "200"}).invoke(
        plugin.fetcher.app,
        [
            "sync",
            *grupos,
            "-o",
            str(raiz / "raw"),
            "--summary-json",
            str(resumo),
            *args,
        ],
    )
    assert resumo.is_file(), r.output
    return r.exit_code, json.loads(resumo.read_text())


def _arquivos(raiz: Path) -> list[str]:
    return sorted(p.name for p in (raiz / "raw").rglob("*") if p.is_file())


PULADA = [{"id": ID, "reason": PENDING_PUBLICATION_REASON}]


def test_mes_corrente_vazio_e_pulado_sem_erro_e_sem_arquivo(
    tmp_path: Path, fonte
) -> None:
    """O caso de 01/01/2027: o resto baixa e a rodada sai com 0."""
    fonte({(2026, 12): CHEIO, (2027, 1): VAZIO})
    code, resumo = _sync(tmp_path)
    assert code == 0
    assert resumo["errors"] == []
    assert resumo["skipped_items"] == PULADA
    nomes = _arquivos(tmp_path)
    assert len(nomes) == 2 and all("2026-12" in n for n in nomes), nomes


def test_mes_corrente_vazio_pelo_plano(tmp_path: Path, fonte) -> None:
    """A coleta agendada baixa por ``check --out`` e ``sync --from-plan``."""
    fonte({(2027, 1): VAZIO})
    plano = tmp_path / "plano.json"
    r = CliRunner().invoke(
        plugin.fetcher.app,
        ["check", GRUPO, "-o", str(tmp_path / "raw"), "--out", str(plano)],
    )
    assert plano.is_file(), r.output
    code, resumo = _sync(tmp_path, "--from-plan", str(plano))
    assert code == 0
    assert resumo["skipped_items"] == PULADA
    assert _arquivos(tmp_path) == []


def test_quando_a_fonte_preenche_o_arquivo_ele_e_baixado(tmp_path: Path, fonte) -> None:
    fonte({(2027, 1): VAZIO})
    assert _sync(tmp_path)[0] == 0
    fonte({(2027, 1): CHEIO}, modificado="Mon, 04 Jan 2027 04:31:51 GMT")
    code, resumo = _sync(tmp_path)
    assert code == 0
    assert resumo["skipped_items"] == []
    assert [n for n in _arquivos(tmp_path) if n.endswith(".zip")]


@pytest.mark.parametrize(
    ("periodo", "hoje"),
    [
        ((2026, 12), HOJE),  # mês anterior, mesmo dentro da folga do 404
        ((2027, 1), dt.date(2027, 2, 1)),  # virou o mês e segue vazio
        ((2026, 1), HOJE),  # mesmo mês de outro ano
        ((2027, None), HOJE),  # anual do ano corrente
        ((None, None), HOJE),  # sem período (o caso do ZIP de ofertas)
    ],
)
def test_fora_do_mes_corrente_continua_erro(
    tmp_path: Path, fonte, periodo: tuple[int | None, int | None], hoje: dt.date
) -> None:
    fonte({periodo: VAZIO}, hoje)
    code, resumo = _sync(tmp_path)
    assert code == 1  # nada baixou
    assert [e["id"] for e in resumo["errors"]] == [ID]
    assert "ZIP sem arquivos" in resumo["errors"][0]["message"]
    assert resumo["skipped_items"] == []


def test_mes_corrente_que_ja_teve_conteudo_continua_erro(tmp_path: Path, fonte) -> None:
    """A fonte trocou o arquivo bom por um vazio: defeito dela, e o bom fica."""
    hoje = dt.date(2027, 1, 20)
    fonte({(2027, 1): CHEIO}, hoje, "Tue, 19 Jan 2027 04:31:51 GMT")
    assert _sync(tmp_path)[0] == 0
    antes = _arquivos(tmp_path)
    fonte({(2027, 1): VAZIO}, hoje, "Wed, 20 Jan 2027 04:31:51 GMT")
    code, resumo = _sync(tmp_path)
    assert code == 1
    assert [e["id"] for e in resumo["errors"]] == [ID]
    assert _arquivos(tmp_path) == antes


def test_corpo_de_zero_byte_no_mes_corrente_continua_erro(
    tmp_path: Path, fonte
) -> None:
    fonte({(2027, 1): b""})
    code, resumo = _sync(tmp_path)
    assert code == 1
    assert resumo["skipped_items"] == []
