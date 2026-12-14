"""Verificações de ZIP que não dependem do extra ``analysis``."""

from __future__ import annotations

import zipfile
from pathlib import Path

__all__ = ["zip_sem_arquivos"]


def zip_sem_arquivos(path: Path) -> bool:
    """O ZIP não tem arquivo nenhum (a fonte às vezes publica o ZIP vazio).

    Um ZIP vazio tem 22 bytes (só o registro de fim do diretório central), ou 0
    byte quando a coleta gravou um corpo vazio. Um ZIP corrompido que não é nada
    disso continua levantando ``BadZipFile``: é erro de verdade. O critério é a
    lista de membros (``namelist``), não o tamanho.

    Args:
        path: Arquivo ZIP.

    Returns:
        bool: ``True`` se não há nenhum membro que seja arquivo.

    Raises:
        zipfile.BadZipFile: Se o arquivo não é um ZIP e não está vazio.
    """
    try:
        with zipfile.ZipFile(path) as z:
            return not any(not nome.endswith("/") for nome in z.namelist())
    except zipfile.BadZipFile:
        if path.stat().st_size == 0:
            return True
        raise
