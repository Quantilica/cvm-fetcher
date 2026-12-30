"""Cópias laterais do bruto, para a guarda do ZIP sem arquivos.

Antes do download, algumas versões do arquivo (e o manifesto de cada uma) ganham uma
cópia lateral oculta, ``.<nome>.<pid>-<token>.antes``: um hard link (ou, em sistema de
arquivos sem hard link, uma cópia criada com exclusividade). A troca do nome que o
cliente faz mantém o conteúdo anterior no link, e a guarda o devolve se o que chegou é
um ZIP vazio.

O nome é único por chamada (processo e sorteio), para que dois processos sobre a mesma
chave nunca disputem o mesmo nome lateral nem gravem um sobre o outro. A cópia só é
criada com ``open(..., "xb")``: nunca se abre para escrita um nome que já existe (o
que, sendo ele um hard link do original, truncaria o original). Um lateral que sobrou de
um processo que morreu é removido na chamada seguinte da mesma chave; o de um processo
vivo não.

Só ganham lateral o nome pedido, as versões do dia dele e as do dia mais recente da
chave: criar um link muda o ``ctime`` do arquivo, e dezenas de manifestos antigos
mudando a cada download faria outro processo (que decide por ``ctime``) reprocessá-los.
"""

from __future__ import annotations

import logging
import os
import re
import secrets
import shutil
from pathlib import Path

from quantilica.core.lake import _version_stamp, file_key

__all__ = [
    "guardar",
    "guardar_destino",
    "limpar_orfaos",
    "marca",
    "marcas",
    "sidecar",
    "versoes",
]

_LATERAL = re.compile(r"^\.(?P<base>.+)\.(?P<pid>\d+)-[0-9a-f]+\.antes$")
_LOG = logging.getLogger(__name__)


def sidecar(path: Path) -> Path:
    """O manifesto do arquivo."""
    return path.with_name(f"{path.name}.manifest.json")


def marca(path: Path) -> tuple[int, int] | None:
    """(inode, tamanho) do arquivo, ou ``None`` se não existe.

    O núcleo grava num temporário e troca o nome, então um arquivo recém-gravado tem
    inode novo; acertar o mtime de um arquivo que já guardava o mesmo conteúdo não o
    muda.
    """
    try:
        stat = path.stat()
    except OSError:
        return None
    return stat.st_ino, stat.st_size


def versoes(output: Path) -> list[Path]:
    """As versões do mesmo arquivo lógico (chave e extensão) que estão na pasta.

    O destino final pode ser outro nome da mesma chave (o do dia da resposta ou o irmão
    com hora), então o "já estava lá" olha todas as versões da chave.
    """
    chave = file_key(output)
    try:
        return [
            p
            for p in output.parent.iterdir()
            if p.suffix.lower() == output.suffix.lower()
            and file_key(p) == chave
            and p.is_file()
            and not p.name.startswith(".")
        ]
    except OSError:
        return []


def marcas(output: Path) -> dict[str, tuple[int, int] | None]:
    """A marca de cada versão da pasta e do manifesto dela, por nome (só ``stat``)."""
    saida: dict[str, tuple[int, int] | None] = {}
    for versao in versoes(output):
        saida[versao.name] = marca(versao)
        saida[sidecar(versao).name] = marca(sidecar(versao))
    return saida


def _dia(path: Path) -> str:
    return _version_stamp(path.name)[:8]


def _a_proteger(output: Path) -> list[Path]:
    """O nome pedido, as versões do dia dele e as do dia mais recente da chave."""
    todas = versoes(output)
    dias = {_dia(v) for v in todas if _dia(v)}
    recente = max(dias) if dias else ""
    do_pedido = _dia(output)
    escolhidas = [
        v for v in todas if v == output or (_dia(v) and _dia(v) in {recente, do_pedido})
    ]
    return sorted(escolhidas)


def _nome_lateral(original: Path) -> Path:
    token = f"{os.getpid()}-{secrets.token_hex(4)}"
    return original.with_name(f".{original.name}.{token}.antes")


def _criar_lateral(original: Path) -> Path | None:
    """O lateral de ``original`` (hard link ou cópia exclusiva), ou ``None``.

    Qualquer erro do ``os.link`` que não seja nome já existente ou original sumido
    (sem hard link no sistema de arquivos, ``EMLINK``, ``EINVAL``, ``EIO``...) tenta a
    cópia exclusiva; se nem ela dá certo, avisa no log (o arquivo fica sem lateral).
    """
    for _ in range(5):
        lateral = _nome_lateral(original)
        try:
            os.link(original, lateral)
        except FileExistsError:
            continue
        except FileNotFoundError:
            return None
        except OSError as exc:
            try:
                if _copiar_exclusivo(original, lateral):
                    return lateral
            except FileNotFoundError:
                return None
            except OSError as erro:
                _LOG.warning(
                    "sem cópia lateral de %s (link: %s; cópia: %s): se o ZIP novo "
                    "for vazio, este arquivo não poderá ser devolvido",
                    original.name,
                    exc,
                    erro,
                )
                return None
            continue
        return lateral
    _LOG.warning("sem cópia lateral de %s: sem nome livre", original.name)
    return None


def _copiar_exclusivo(original: Path, lateral: Path) -> bool:
    """Copia para ``lateral`` só se ele não existe; ``False`` se já existe.

    Qualquer outro erro de E/S sobe (depois de remover a cópia pela metade).
    """
    try:
        with open(original, "rb") as origem, open(lateral, "xb") as destino:
            shutil.copyfileobj(origem, destino)
    except FileExistsError:
        return False
    except OSError:
        lateral.unlink(missing_ok=True)
        raise
    shutil.copystat(original, lateral)
    return True


def _vivo(pid: int) -> bool:
    """O processo existe? Fora do POSIX nunca se afirma que morreu."""
    if os.name != "posix":
        return True
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except OSError:
        return True
    return True


def limpar_orfaos(output: Path) -> None:
    """Remove os laterais da chave que sobraram de um processo que não existe mais."""
    chave = file_key(output)
    try:
        ocultos = [p for p in output.parent.iterdir() if p.name.endswith(".antes")]
    except OSError:
        return
    for oculto in ocultos:
        achado = _LATERAL.match(oculto.name)
        if (
            achado is None
            or file_key(achado["base"].removesuffix(".manifest.json")) != chave
        ):
            continue
        if not _vivo(int(achado["pid"])):
            oculto.unlink(missing_ok=True)


def _guardar_arquivos(originais: list[Path], ja: set[Path]) -> list[tuple[Path, Path]]:
    pares: list[tuple[Path, Path]] = []
    for original in originais:
        if original in ja or not original.is_file():
            continue
        lateral = _criar_lateral(original)
        if lateral is not None:
            pares.append((original, lateral))
    return pares


def guardar(output: Path) -> list[tuple[Path, Path]]:
    """Laterais (original, lateral) do nome pedido e das versões recentes da chave."""
    limpar_orfaos(output)
    originais = [
        arquivo
        for versao in _a_proteger(output)
        for arquivo in (versao, sidecar(versao))
    ]
    return _guardar_arquivos(originais, set())


def guardar_destino(
    destino: Path, existentes: list[tuple[Path, Path]]
) -> list[tuple[Path, Path]]:
    """Laterais do destino final que o cliente escolheu (e do manifesto dele).

    O destino pode ser um nome que ``guardar`` não cobriu (a resposta traz a data de
    um dia que não é o pedido nem o mais recente): quem o substitui por provar-se
    corrompido precisa devolvê-lo, com o manifesto, se o ZIP novo for vazio. O que já
    tem lateral nesta chamada (``existentes``) não ganha outro.
    """
    ja = {original for original, _ in existentes}
    return _guardar_arquivos([destino, sidecar(destino)], ja)
