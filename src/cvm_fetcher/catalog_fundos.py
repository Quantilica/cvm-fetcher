"""Catálogo da indústria de fundos de investimento (ICVM 555 / RCVM 175).

Macro-domínio ``fundos``: informe diário de cotas e patrimônio líquido,
composição e diversificação das aplicações (CDA), extratos de documentos,
lâminas, perfil mensal, balancetes e controle de entregas.
"""

from __future__ import annotations

import datetime as dt
import functools

from ._catalog_base import (
    DAILY_PENDING_GRACE_DAYS,
    annual_datasets,
    monthly_datasets,
    static_dataset,
)
from .contracts import DatasetEntry, GroupInfo

macro = "fundos"

# Primeiro mês/ano publicado no espelho (confirmado via servidor).
_INF_DIARIO_START = (2021, 1)
_CDA_START = (2023, 1)
# Antes de 2023 a CVM publica o CDA em ZIPs anuais, na subpasta ``HIST/``
# (``cda_fi_2005.zip`` a ``cda_fi_2022.zip``); o catálogo cobre os 18 anos.
_CDA_HIST_START = 2005
_CDA_HIST_END = 2022
_LAMINA_START = (2019, 1)
_PERFIL_START = (2019, 1)
_BALANCETE_START = (2015, 1)
_ENTREGA_START = (2025, 1)
_EXTRATO_START = 2015
_EVENTUAL_START = 2005
# O formulário de informações complementares foi exigido de 01/2018 a 04/2019.
_COMPL_START = (2018, 1)
_COMPL_END = (2019, 4)
# Subpastas ``HIST/`` (anos fechados, que a CVM não reenvia): o balancete mensal de
# 2005 a 2014 e a lâmina mensal de 2014 a 2018 seguem o mesmo leiaute e a mesma
# partição (``ano=``/``mes=``) das séries vivas, então entram no mesmo grupo. O
# informe diário (2000 a 2020) e as entregas (2021 a 2024) vêm em ZIPs anuais, e
# misturar ``ano=`` com ``ano=``/``mes=`` na mesma pasta do lake quebraria a leitura:
# cada um é um grupo próprio, partido só por ``ano``.
_BALANCETE_HIST_START = 2005
_BALANCETE_HIST_END = 2014
_LAMINA_HIST_START = 2014
_LAMINA_HIST_END = 2018
_INF_DIARIO_HIST = (2000, 2020)
_ENTREGA_HIST = (2021, 2024)


@functools.cache
def _entries_for(today: dt.date) -> dict[str, list[DatasetEntry]]:
    """Montar as entradas do domínio para o dia ``today``.

    O período corrente e as marcas ``pending_publication`` dependem do dia: o
    catálogo é montado na listagem (e guardado por dia), não na importação,
    para um processo que atravesse a meia-noite não ficar com marcas velhas.
    """
    _INF_DIARIO: list[DatasetEntry] = monthly_datasets(
        "fi-inf-diario",
        slug="inf_diario_fi",
        path_pattern="FI/DOC/INF_DIARIO/DADOS/inf_diario_fi_{year}{month:02d}.zip",
        start_year=_INF_DIARIO_START[0],
        months=tuple(range(_INF_DIARIO_START[1], 13)),
        pending_grace_days=DAILY_PENDING_GRACE_DAYS,
        pending_anchor="start",
        description="Informe diário de cotas e patrimônio líquido.",
    )

    _CDA: list[DatasetEntry] = monthly_datasets(
        "fi-cda",
        slug="cda_fi",
        path_pattern="FI/DOC/CDA/DADOS/cda_fi_{year}{month:02d}.zip",
        start_year=_CDA_START[0],
        months=tuple(range(_CDA_START[1], 13)),
        description="Composição e Diversificação das Aplicações (carteiras).",
    )

    # Grupo próprio, partido só por ano: pôr os anuais na pasta do ``fi-cda``
    # (``ano=/mes=``) misturaria dois níveis de partição no mesmo dataset. O prefixo
    # do arquivo no bruto é o id do grupo (norma de identificadores), e a CVM não
    # republica os anos fechados com folga de calendário: nada fica pendente.
    _CDA_HIST: list[DatasetEntry] = annual_datasets(
        "fi-cda-historico",
        slug="fi-cda-historico",
        path_pattern="FI/DOC/CDA/DADOS/HIST/cda_fi_{year}.zip",
        start_year=_CDA_HIST_START,
        end_year=_CDA_HIST_END,
        pending_grace_days=None,
        description=(
            "Composição e Diversificação das Aplicações (carteiras), "
            "arquivos anuais anteriores a 2023."
        ),
    )

    _LAMINA: list[DatasetEntry] = [
        *monthly_datasets(
            "fi-lamina",
            slug="lamina_fi",
            path_pattern="FI/DOC/LAMINA/DADOS/HIST/lamina_fi_{year}{month:02d}.zip",
            start_year=_LAMINA_HIST_START,
            end_year=_LAMINA_HIST_END,
            pending_grace_days=None,
            description="Lâminas dos fundos de investimento (HIST).",
        ),
        *monthly_datasets(
            "fi-lamina",
            slug="lamina_fi",
            path_pattern="FI/DOC/LAMINA/DADOS/lamina_fi_{year}{month:02d}.zip",
            start_year=_LAMINA_START[0],
            months=tuple(range(_LAMINA_START[1], 13)),
            description="Lâminas dos fundos de investimento.",
        ),
    ]

    _PERFIL: list[DatasetEntry] = monthly_datasets(
        "fi-perfil",
        slug="perfil_mensal_fi",
        path_pattern="FI/DOC/PERFIL_MENSAL/DADOS/perfil_mensal_fi_{year}{month:02d}.csv",
        start_year=_PERFIL_START[0],
        months=tuple(range(_PERFIL_START[1], 13)),
        description="Perfil mensal dos fundos de investimento.",
    )

    _BALANCETE: list[DatasetEntry] = [
        *monthly_datasets(
            "fi-balancete",
            slug="balancete_fi",
            path_pattern=(
                "FI/DOC/BALANCETE/DADOS/HIST/balancete_fi_{year}{month:02d}.zip"
            ),
            start_year=_BALANCETE_HIST_START,
            end_year=_BALANCETE_HIST_END,
            pending_grace_days=None,
            description="Balancetes mensais dos fundos de investimento (HIST).",
        ),
        *monthly_datasets(
            "fi-balancete",
            slug="balancete_fi",
            path_pattern="FI/DOC/BALANCETE/DADOS/balancete_fi_{year}{month:02d}.zip",
            start_year=_BALANCETE_START[0],
            months=tuple(range(_BALANCETE_START[1], 13)),
            description="Balancetes mensais dos fundos de investimento.",
        ),
    ]

    _ENTREGA: list[DatasetEntry] = monthly_datasets(
        "fi-entrega",
        slug="fi_entrega_documento",
        path_pattern=(
            "FI/DOC/ENTREGA/DADOS/fi_entrega_documento_{year}{month:02d}.zip"
        ),
        start_year=_ENTREGA_START[0],
        months=tuple(range(_ENTREGA_START[1], 13)),
        description="Documentos entregues pelos fundos (controle de entregas).",
    )

    _EXTRATO: list[DatasetEntry] = annual_datasets(
        "fi-extrato",
        slug="extrato_fi",
        path_pattern="FI/DOC/EXTRATO/DADOS/extrato_fi_{year}.csv",
        start_year=_EXTRATO_START,
        description="Extrato de documentos entregues (anual, CSV).",
    )

    # Um arquivo sem ano, com o último extrato de cada fundo ou classe (de 2015 em
    # diante), regravado todo dia: partição diferente da do ``fi-extrato`` (``ano=``),
    # então é um grupo próprio, sem partição.
    _EXTRATO_VIGENTE: list[DatasetEntry] = [
        static_dataset(
            "fi-extrato-vigente",
            slug="fi-extrato-vigente",
            path="FI/DOC/EXTRATO/DADOS/extrato_fi.csv",
            description="Último extrato de cada fundo ou classe (CSV único).",
        ),
    ]

    _INF_DIARIO_HIST_ENTRIES: list[DatasetEntry] = annual_datasets(
        "fi-inf-diario-historico",
        slug="fi-inf-diario-historico",
        path_pattern="FI/DOC/INF_DIARIO/DADOS/HIST/inf_diario_fi_{year}.zip",
        start_year=_INF_DIARIO_HIST[0],
        end_year=_INF_DIARIO_HIST[1],
        pending_grace_days=None,
        description="Informe diário dos fundos, arquivos anuais de 2000 a 2020.",
    )

    _ENTREGA_HIST_ENTRIES: list[DatasetEntry] = annual_datasets(
        "fi-entrega-historico",
        slug="fi-entrega-historico",
        path_pattern="FI/DOC/ENTREGA/DADOS/HIST/fi_entrega_documento_{year}.zip",
        start_year=_ENTREGA_HIST[0],
        end_year=_ENTREGA_HIST[1],
        pending_grace_days=None,
        description="Entregas de documentos dos fundos, anuais de 2021 a 2024.",
    )

    _EVENTUAL: list[DatasetEntry] = annual_datasets(
        "fi-eventual",
        slug="fi-eventual",
        path_pattern="FI/DOC/EVENTUAL/DADOS/eventual_fi_{year}.csv",
        start_year=_EVENTUAL_START,
        description="Documentos eventuais dos fundos (atas, demonstrações, outros).",
    )

    # Série encerrada (a entrega do formulário deixou de ser exigida em 04/2019):
    # um ZIP por mês, sem ano corrente a acompanhar.
    _COMPL: list[DatasetEntry] = [
        *monthly_datasets(
            "fi-compl",
            slug="fi-compl",
            path_pattern="FI/DOC/COMPL/DADOS/compl_fi_{year}{month:02d}.zip",
            start_year=_COMPL_START[0],
            end_year=_COMPL_START[0],
            months=tuple(range(_COMPL_START[1], 13)),
            pending_grace_days=None,
            description="Formulário de informações complementares dos fundos.",
        ),
        *monthly_datasets(
            "fi-compl",
            slug="fi-compl",
            path_pattern="FI/DOC/COMPL/DADOS/compl_fi_{year}{month:02d}.zip",
            start_year=_COMPL_END[0],
            end_year=_COMPL_END[0],
            months=tuple(range(1, _COMPL_END[1] + 1)),
            pending_grace_days=None,
            description="Formulário de informações complementares dos fundos.",
        ),
    ]

    return {
        "fi-inf-diario": _INF_DIARIO,
        "fi-inf-diario-historico": _INF_DIARIO_HIST_ENTRIES,
        "fi-cda": _CDA,
        "fi-cda-historico": _CDA_HIST,
        "fi-extrato": _EXTRATO,
        "fi-extrato-vigente": _EXTRATO_VIGENTE,
        "fi-lamina": _LAMINA,
        "fi-perfil": _PERFIL,
        "fi-balancete": _BALANCETE,
        "fi-entrega": _ENTREGA,
        "fi-entrega-historico": _ENTREGA_HIST_ENTRIES,
        "fi-eventual": _EVENTUAL,
        "fi-compl": _COMPL,
    }


GROUPS: dict[str, GroupInfo] = {
    "fi-inf-diario": GroupInfo(
        id="fi-inf-diario",
        name="Informe Diário de Fundos",
        description="Cotas e patrimônio líquido diários (mensal em ZIP).",
        macro=macro,
        partition="monthly",
    ),
    "fi-inf-diario-historico": GroupInfo(
        id="fi-inf-diario-historico",
        name="Informe Diário de Fundos, histórico anual",
        description=(
            "Cotas e patrimônio líquido diários, arquivos anuais de 2000 a 2020 "
            "(anteriores ao informe mensal em ZIP de 2021)."
        ),
        macro=macro,
        partition="annual",
    ),
    "fi-cda": GroupInfo(
        id="fi-cda",
        name="Composição da Carteira (CDA)",
        description="Composição e diversificação das aplicações (mensal).",
        macro=macro,
        partition="monthly",
    ),
    "fi-cda-historico": GroupInfo(
        id="fi-cda-historico",
        name="Composição da Carteira (CDA), histórico anual",
        description=(
            "Composição e diversificação das aplicações, arquivos anuais "
            "anteriores a 2023 (2005 a 2022)."
        ),
        macro=macro,
        partition="annual",
    ),
    "fi-extrato": GroupInfo(
        id="fi-extrato",
        name="Extrato de Documentos Entregues",
        description="Extrato anual de documentos entregues por gestores.",
        macro=macro,
        partition="annual",
    ),
    "fi-extrato-vigente": GroupInfo(
        id="fi-extrato-vigente",
        name="Extrato de Documentos Entregues, vigente",
        description="Último extrato de cada fundo ou classe, em um arquivo único.",
        macro=macro,
        partition="static",
    ),
    "fi-lamina": GroupInfo(
        id="fi-lamina",
        name="Lâminas dos Fundos",
        description="Lâminas de divulgação dos fundos de investimento.",
        macro=macro,
        partition="monthly",
    ),
    "fi-perfil": GroupInfo(
        id="fi-perfil",
        name="Perfil Mensal dos Fundos",
        description="Perfil de investimento dos fundos (CSV mensal).",
        macro=macro,
        partition="monthly",
    ),
    "fi-balancete": GroupInfo(
        id="fi-balancete",
        name="Balancetes Mensais",
        description="Balancetes dos fundos de investimento (mensal em ZIP).",
        macro=macro,
        partition="monthly",
    ),
    "fi-entrega": GroupInfo(
        id="fi-entrega",
        name="Entregas de Documentos",
        description="Controle de entregas de documentos por fundos (mensal).",
        macro=macro,
        partition="monthly",
    ),
    "fi-eventual": GroupInfo(
        id="fi-eventual",
        name="Documentos Eventuais dos Fundos",
        description=(
            "Documentos eventuais, demonstrações financeiras e demonstrativos "
            "trimestrais entregues pelos fundos (anual, CSV)."
        ),
        macro=macro,
        partition="annual",
    ),
    "fi-compl": GroupInfo(
        id="fi-compl",
        name="Formulário de Informações Complementares",
        description=(
            "Formulário de informações complementares dos fundos, "
            "exigido de 2018-01 a 2019-04 (mensal em ZIP)."
        ),
        macro=macro,
        partition="monthly",
    ),
    "fi-entrega-historico": GroupInfo(
        id="fi-entrega-historico",
        name="Entregas de Documentos, histórico anual",
        description=(
            "Controle de entregas de documentos por fundos, arquivos anuais de "
            "2021 a 2024 (anteriores ao mensal de 2025)."
        ),
        macro=macro,
        partition="annual",
    ),
}


def list_datasets(group: str) -> list[DatasetEntry]:
    """Listar as entradas de um grupo do macro-domínio fundos.

    Args:
        group: Grupo canônico (ex.: ``"fi-inf-diario"``).

    Returns:
        list[DatasetEntry]: Entradas do grupo.

    Raises:
        ValueError: Se o grupo não pertencer a este domínio.
    """
    try:
        return list(_entries_for(dt.date.today())[group])
    except KeyError:
        raise ValueError(f"Unknown group: {group!r}") from None
