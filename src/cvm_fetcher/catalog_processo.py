"""Catálogo dos processos da CVM: sancionadores e administrativos.

Macro-domínio ``processo``: os processos administrativos sancionadores (PAS) e os
processos administrativos de caráter público cadastrados no sistema SEI! da CVM.
São dois arquivos únicos em ZIP, regravados pela CVM e sem partição de período. As
tabelas de acusados e de interessados trazem **nomes de pessoas físicas** (e de
pessoas jurídicas), que o fetcher espelha como a fonte publica.
"""

from __future__ import annotations

from ._catalog_base import static_dataset
from .contracts import DatasetEntry, GroupInfo

macro = "processo"

_ENTRIES: dict[str, list[DatasetEntry]] = {
    "processo-sancionador": [
        static_dataset(
            "processo-sancionador",
            slug="processo-sancionador",
            path="PROCESSO/SANCIONADOR/DADOS/processo_sancionador.zip",
            description="Processos administrativos sancionadores e seus acusados.",
        ),
    ],
    "processo-administrativo": [
        static_dataset(
            "processo-administrativo",
            slug="processo-administrativo",
            path="PROCESSO/ADMINISTRATIVO/DADOS/processo_administrativo.zip",
            description="Processos administrativos públicos e seus interessados.",
        ),
    ],
}

GROUPS: dict[str, GroupInfo] = {
    "processo-sancionador": GroupInfo(
        id="processo-sancionador",
        name="Processos Sancionadores",
        description="Processos administrativos sancionadores (PAS) e seus acusados.",
        macro=macro,
        partition="static",
    ),
    "processo-administrativo": GroupInfo(
        id="processo-administrativo",
        name="Processos Administrativos",
        description="Processos administrativos públicos do SEI! e seus interessados.",
        macro=macro,
        partition="static",
    ),
}


def list_datasets(group: str) -> list[DatasetEntry]:
    """Listar as entradas de um grupo do macro-domínio ``processo``.

    Args:
        group: Grupo canônico (ex.: ``"processo-sancionador"``).

    Returns:
        list[DatasetEntry]: Entradas do grupo.

    Raises:
        ValueError: Se o grupo não pertencer a este domínio.
    """
    try:
        return list(_ENTRIES[group])
    except KeyError:
        raise ValueError(f"Unknown group: {group!r}") from None
