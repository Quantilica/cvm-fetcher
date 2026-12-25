"""Catálogo dos Fundos Estruturados (FIE): balancetes, balanços e medidas.

Macro-domínio ``fie``: os documentos e as medidas dos fundos estruturados que a CVM
publica na pasta ``FIE/``, à parte das pastas por produto (``FII``, ``FIDC``, ``FIP``,
``FIAGRO``). O balancete cobre FAPI, FIIM, FMAI, FMP-FGTS e FMP-FGTS CL; o balanço,
também FI-FGTS, FIP, FMIEE e FUNCINE; as medidas, FIP, FIDC, FII e outros.

- ``fie-balancete``: balancete mensal (ZIP mensal desde 2024-01);
- ``fie-balancete-historico``: o mesmo balancete em ZIPs anuais, de 2005 a 2023
  (subpasta ``HIST/``);
- ``fie-balanco``: balanço semestral (ZIP anual, 2005 a 2020; série encerrada);
- ``fie-medidas``: patrimônio líquido e número de cotistas (CSV mensal desde 2017-01).

A pasta ``FIE/CAD/DADOS/`` existe, mas está vazia.
"""

from __future__ import annotations

import datetime as dt
import functools

from ._catalog_base import annual_datasets, monthly_datasets
from .contracts import DatasetEntry, GroupInfo

macro = "fie"

# Primeiro ano/mês publicado no espelho (confirmado via servidor).
_BALANCETE_START = (2024, 1)
# Antes de 2024 o balancete vem em ZIPs anuais, na subpasta ``HIST/``.
_BALANCETE_HIST = (2005, 2023)
# A série semestral do balanço terminou em 2020 (último arquivo do espelho): estendê-la
# até o ano corrente geraria URLs com HTTP 404 permanente.
_BALANCO = (2005, 2020)
_MEDIDAS_START = (2017, 1)


@functools.cache
def _entries_for(today: dt.date) -> dict[str, list[DatasetEntry]]:
    """Montar as entradas do domínio para o dia ``today``.

    O período corrente e as marcas ``pending_publication`` dependem do dia: o
    catálogo é montado na listagem (e guardado por dia), não na importação.
    """
    return {
        "fie-balancete": monthly_datasets(
            "fie-balancete",
            slug="fie-balancete",
            path_pattern=(
                "FIE/DOC/BALANCETE/DADOS/balancete_fie_{year}{month:02d}.zip"
            ),
            start_year=_BALANCETE_START[0],
            months=tuple(range(_BALANCETE_START[1], 13)),
            description="Balancete mensal dos fundos estruturados.",
        ),
        "fie-balancete-historico": annual_datasets(
            "fie-balancete-historico",
            slug="fie-balancete-historico",
            path_pattern="FIE/DOC/BALANCETE/DADOS/HIST/balancete_fie_{year}.zip",
            start_year=_BALANCETE_HIST[0],
            end_year=_BALANCETE_HIST[1],
            pending_grace_days=None,
            description="Balancete dos fundos estruturados, anual de 2005 a 2023.",
        ),
        "fie-balanco": annual_datasets(
            "fie-balanco",
            slug="fie-balanco",
            path_pattern="FIE/DOC/BALANCO/DADOS/balanco_fie_{year}.zip",
            start_year=_BALANCO[0],
            end_year=_BALANCO[1],
            pending_grace_days=None,
            description="Balanço semestral dos fundos estruturados (2005 a 2020).",
        ),
        "fie-medidas": monthly_datasets(
            "fie-medidas",
            slug="fie-medidas",
            path_pattern="FIE/MEDIDAS/DADOS/medidas_mes_fie_{year}{month:02d}.csv",
            start_year=_MEDIDAS_START[0],
            months=tuple(range(_MEDIDAS_START[1], 13)),
            description="Patrimônio líquido e cotistas dos fundos estruturados.",
        ),
    }


GROUPS: dict[str, GroupInfo] = {
    "fie-balancete": GroupInfo(
        id="fie-balancete",
        name="Balancete dos Fundos Estruturados",
        description="Saldo de cada conta do balancete (mensal em ZIP desde 2024).",
        macro=macro,
        partition="monthly",
    ),
    "fie-balancete-historico": GroupInfo(
        id="fie-balancete-historico",
        name="Balancete dos Fundos Estruturados, histórico anual",
        description=(
            "Saldo de cada conta do balancete, arquivos anuais de 2005 a 2023 "
            "(anteriores ao mensal de 2024)."
        ),
        macro=macro,
        partition="annual",
    ),
    "fie-balanco": GroupInfo(
        id="fie-balanco",
        name="Balanço Semestral dos Fundos Estruturados",
        description="Saldo de cada conta do balanço semestral, 2005 a 2020 (anual).",
        macro=macro,
        partition="annual",
    ),
    "fie-medidas": GroupInfo(
        id="fie-medidas",
        name="Medidas dos Fundos Estruturados",
        description="Patrimônio líquido e número de cotistas por fundo (CSV mensal).",
        macro=macro,
        partition="monthly",
    ),
}


def list_datasets(group: str) -> list[DatasetEntry]:
    """Listar as entradas de um grupo do macro-domínio ``fie``.

    Args:
        group: Grupo canônico (ex.: ``"fie-medidas"``).

    Returns:
        list[DatasetEntry]: Entradas do grupo.

    Raises:
        ValueError: Se o grupo não pertencer a este domínio.
    """
    try:
        return list(_entries_for(dt.date.today())[group])
    except KeyError:
        raise ValueError(f"Unknown group: {group!r}") from None
