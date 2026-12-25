"""Catálogo de demonstrações e formulários de companhias abertas.

Macro-domínio ``cias``: DFP (demonstrações financeiras padronizadas),
ITR (informações trimestrais), FRE (formulário de referência — demonstrações
financeiras e remuneração), FCA (formulário cadastral), IPE (informações
periódicas e eventuais) e CGVN (consultas de governança).
Particionados anualmente em ZIPs no espelho da CVM, mais os valores mobiliários
negociados e detidos por administradores (VLMO, anual) e os programas de recompra de
ações (arquivo único).
"""

from __future__ import annotations

import datetime as dt
import functools

from ._catalog_base import (
    ANNUAL_DFP_PENDING_GRACE_DAYS,
    annual_datasets,
    static_dataset,
)
from .contracts import DatasetEntry, GroupInfo

macro = "cias"

# Primeiro ano publicado no espelho (confirmado via servidor).
_DFP_START = 2010
_ITR_START = 2011
_FRE_START = 2010
_FCA_START = 2010
_IPE_START = 2003
_CGVN_START = 2018
_VLMO_START = 2018


@functools.cache
def _entries_for(today: dt.date) -> dict[str, list[DatasetEntry]]:
    """Montar as entradas do domínio para o dia ``today``.

    O período corrente e as marcas ``pending_publication`` dependem do dia: o
    catálogo é montado na listagem (e guardado por dia), não na importação,
    para um processo que atravesse a meia-noite não ficar com marcas velhas.
    """
    return {
        "cia-dfp": annual_datasets(
            "cia-dfp",
            slug="dfp_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_{year}.zip",
            start_year=_DFP_START,
            pending_grace_days=ANNUAL_DFP_PENDING_GRACE_DAYS,
            description="Demonstrações Financeiras Padronizadas (annual).",
        ),
        "cia-itr": annual_datasets(
            "cia-itr",
            slug="itr_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/ITR/DADOS/itr_cia_aberta_{year}.zip",
            start_year=_ITR_START,
            description="Informações Trimestrais (ITR).",
        ),
        "cia-fre": annual_datasets(
            "cia-fre",
            slug="fre_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/FRE/DADOS/fre_cia_aberta_{year}.zip",
            start_year=_FRE_START,
            description="Formulário de Referência — demonstrações financeiras.",
        ),
        "cia-fca": annual_datasets(
            "cia-fca",
            slug="fca_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/FCA/DADOS/fca_cia_aberta_{year}.zip",
            start_year=_FCA_START,
            description="Formulário Cadastral.",
        ),
        "cia-ipe": annual_datasets(
            "cia-ipe",
            slug="ipe_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/IPE/DADOS/ipe_cia_aberta_{year}.zip",
            start_year=_IPE_START,
            description="Informações Periódicas e Eventuais (IPO, fatos relevantes).",
        ),
        "cia-cgvn": annual_datasets(
            "cia-cgvn",
            slug="cgvn_cia_aberta",
            path_pattern="CIA_ABERTA/DOC/CGVN/DADOS/cgvn_cia_aberta_{year}.zip",
            start_year=_CGVN_START,
            description="Consultas e Junta de Governança Corporativa (CGVN).",
        ),
        "cia-vlmo": annual_datasets(
            "cia-vlmo",
            slug="cia-vlmo",
            path_pattern="CIA_ABERTA/DOC/VLMO/DADOS/vlmo_cia_aberta_{year}.zip",
            start_year=_VLMO_START,
            description=(
                "Valores mobiliários negociados e detidos por administradores "
                "e pessoas ligadas (VLMO)."
            ),
        ),
        "cia-recompra-acoes": [
            static_dataset(
                "cia-recompra-acoes",
                slug="cia-recompra-acoes",
                path=(
                    "CIA_ABERTA/EVENTOS/RECOMPRA_ACOES/DADOS/"
                    "cia_aberta_recompra_acoes.zip"
                ),
                description="Programas de recompra de ações de companhias abertas.",
            ),
        ],
    }


GROUPS: dict[str, GroupInfo] = {
    "cia-dfp": GroupInfo(
        id="cia-dfp",
        name="Demonstrações Financeiras Padronizadas (DFP)",
        description="Balanço, DRE, DFC, DMPL e DVA de companhias abertas (anual).",
        macro=macro,
        partition="annual",
    ),
    "cia-itr": GroupInfo(
        id="cia-itr",
        name="Informações Trimestrais (ITR)",
        description="Balanço e DRE trimestrais de companhias abertas.",
        macro=macro,
        partition="annual",
    ),
    "cia-fre": GroupInfo(
        id="cia-fre",
        name="Formulário de Referência (FRE)",
        description="Governança, remuneração e demonstrações financeiras.",
        macro=macro,
        partition="annual",
    ),
    "cia-fca": GroupInfo(
        id="cia-fca",
        name="Formulário Cadastral (FCA)",
        description="Informações cadastrais de companhias abertas.",
        macro=macro,
        partition="annual",
    ),
    "cia-ipe": GroupInfo(
        id="cia-ipe",
        name="Informações Periódicas e Eventuais (IPE)",
        description="Publicações como IPOs e fatos relevantes.",
        macro=macro,
        partition="annual",
    ),
    "cia-vlmo": GroupInfo(
        id="cia-vlmo",
        name="Valores Mobiliários Negociados e Detidos (VLMO)",
        description=(
            "Posições e negociações de valores mobiliários da companhia por "
            "administradores, conselheiros e pessoas ligadas (anual)."
        ),
        macro=macro,
        partition="annual",
    ),
    "cia-recompra-acoes": GroupInfo(
        id="cia-recompra-acoes",
        name="Programas de Recompra de Ações",
        description="Programas de recompra de ações de companhias abertas.",
        macro=macro,
        partition="static",
    ),
    "cia-cgvn": GroupInfo(
        id="cia-cgvn",
        name="Consultas CGVN",
        description="Consultas à Comissão de Relações com Investidores.",
        macro=macro,
        partition="annual",
    ),
}


def list_datasets(group: str) -> list[DatasetEntry]:
    """Listar as entradas de um grupo do macro-domínio companhias abertas.

    Args:
        group: Grupo canônico (ex.: ``"cia-dfp"``).

    Returns:
        list[DatasetEntry]: Entradas do grupo.

    Raises:
        ValueError: Se o grupo não pertencer a este domínio.
    """
    try:
        return list(_entries_for(dt.date.today())[group])
    except KeyError:
        raise ValueError(f"Unknown group: {group!r}") from None
