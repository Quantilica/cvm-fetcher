"""Funções construtoras auxiliares do catálogo CVM.

Centraliza a construção de URLs determinísticas sobre o espelho Nginx
``https://dados.cvm.gov.br/dados/`` e a geração de entradas estáticas,
anuais e mensais (com janelas de cobertura plausíveis).
"""

from __future__ import annotations

import calendar
import datetime as dt
from typing import Any, Literal

from .contracts import DatasetEntry

CVM_BASE_URL = "https://dados.cvm.gov.br/dados"
DEFAULT_END_YEAR_PAD = 1

# Janelas de cobertura por prefixo de arquivo (derivadas do espelho público).
WINDOW = 3  # anos/meses de janela padrão quando não especificado

# Publicação pendente. O catálogo é determinístico: gera o arquivo do período
# corrente antes de a CVM tê-lo publicado (1º de janeiro pede ``..._2027``, dia
# 1º de cada mês pede o mês novo), e o espelho responde 404 até a primeira
# entrega. Essas entradas levam ``pending_publication`` (o host trata o 404 delas
# como "ainda não publicado", sem erro) SÓ durante a folga abaixo; passada a
# folga, o 404 volta a ser erro (nome presumido errado não vira silêncio eterno).
#
# As folgas são estimativas a partir dos prazos regulatórios de entrega e da
# observação de 2026-11 (arquivo do mês corrente ainda ausente no meio do mês),
# não medidas. Ajuste aqui se a CVM passar a publicar mais cedo ou mais tarde.
#
# Anual: o arquivo do ano ``Y`` passa a existir com a primeira entrega que cai
# nele. Em FCA, FRE e IPE o ano do arquivo é o ano de ENTREGA; em DFP, ITR, CGVN,
# FII (mensal, trimestral e anual), CRA e CRI é o ano de REFERÊNCIA/competência.
# Dias contados desde 1º de janeiro de ``Y``. Folgas pela primeira entrega medida
# em cada família (anos recentes):
#   - padrão, 150 dias (~31/05): FCA (02/01), FRE (até 03/02), CGVN (24-29/04),
#     ITR e os demais;
#   - DFP, 180 dias (~30/06): a primeira entrega do ano cai em 7-9/05, só por
#     poucas companhias com exercício em fevereiro; sem elas seria setembro;
#   - FII anual, 260 dias (~18/09): o arquivo do ano só aparece em meados de
#     agosto (primeira entrega em 01/08/2024, 30/07/2025, 07/08/2026);
#   - FIP quadrimestral, 230 dias (~19/08): prazos longos depois do período.
ANNUAL_PENDING_GRACE_DAYS = 150
ANNUAL_DFP_PENDING_GRACE_DAYS = 180
ANNUAL_FII_ANUAL_PENDING_GRACE_DAYS = 260
ANNUAL_SLOW_PENDING_GRACE_DAYS = 230
# Mensal (informes publicados DEPOIS do mês): o arquivo do mês ``M`` fica pendente
# durante todo o mês e até 15 dias depois do último dia dele. Dias contados desde
# o fim do mês.
MONTHLY_PENDING_GRACE_DAYS = 15
# Mensal com arquivo que nasce no próprio mês (informe diário: a primeira cota
# sai no dia útil seguinte ao pregão). Dias contados desde o 1º dia do mês.
DAILY_PENDING_GRACE_DAYS = 7

PendingAnchor = Literal["start", "end"]


def dataset_url(*path_segments: str) -> str:
    """Montar a URL determinística do arquivo no espelho da CVM.

    Args:
        *path_segments: Segmentos do caminho relativo a ``dados/``.

    Returns:
        str: URL absoluta do arquivo.
    """
    return f"{CVM_BASE_URL}/{'/'.join(s.strip('/') for s in path_segments)}"


def _partition_start_year(start: int | None, today: dt.date | None = None) -> int:
    """Resolver o primeiro ano de cobertura da partição."""
    if start is not None:
        return start
    return (today or dt.date.today()).year - DEFAULT_END_YEAR_PAD


def _is_pending(
    period_start: dt.date,
    period_end: dt.date,
    *,
    grace_days: int | None,
    anchor: PendingAnchor,
    today: dt.date,
) -> bool:
    """Dizer se a entrada do período ainda pode não estar publicada.

    Args:
        period_start: Primeiro dia do período da entrada.
        period_end: Último dia do período da entrada.
        grace_days: Folga em dias; ``None`` desliga a marca.
        anchor: ``"start"`` conta a folga desde o início do período e
            ``"end"`` desde o fim dele.
        today: Dia da geração do catálogo.

    Returns:
        bool: ``True`` enquanto ``today`` não passa do limite da folga.
    """
    if grace_days is None:
        return False
    base = period_start if anchor == "start" else period_end
    return today <= base + dt.timedelta(days=grace_days)


def static_dataset(
    group: str,
    *,
    slug: str,
    path: str,
    description: str = "",
) -> DatasetEntry:
    """Construir uma entrada estática (arquivo único sem partição).

    Args:
        group: Grupo canônico ao qual a entrada pertence.
        slug: Base do nome de arquivo (ex.: ``"cad_cia_aberta"``).
        path: Caminho relativo do arquivo no espelho (ex.:
            ``"CIA_ABERTA/CAD/DADOS/cad_cia_aberta.csv"``).
        description: Descrição opcional.

    Returns:
        DatasetEntry: A entrada estática gerada.
    """
    filename = path.rsplit("/", 1)[-1]
    ext = filename.rsplit(".", 1)[-1] if "." in filename else "csv"
    return DatasetEntry(
        group=group,
        id=slug,
        url=dataset_url(path),
        ext=ext,
        description=description,
    )


def annual_datasets(
    group: str,
    *,
    slug: str,
    path_pattern: str,
    start_year: int | None = None,
    end_year: int | None = None,
    description: str = "",
    pending_grace_days: int | None = ANNUAL_PENDING_GRACE_DAYS,
    today: dt.date | None = None,
    **extra: Any,
) -> list[DatasetEntry]:
    """Construir entradas com partição anual (``{prefixo}_{ano}.{ext}``).

    Args:
        group: Grupo canônico ao qual as entradas pertencem.
        slug: Base do nome de arquivo (ex.: ``"dfp_cia_aberta"``).
        path_pattern: Padrão do diretório/arquivo. Pode conter ``{year}``
            no nome do arquivo ou ser apenas o diretório ``DADOS/``.
        start_year: Primeiro ano coberto (padrão: ano atual - janela).
        end_year: Último ano coberto (padrão: ano atual).
        description: Descrição opcional aplicada às entradas.
        pending_grace_days: Dias, desde 1º de janeiro, em que a entrada do
            ano ainda pode não estar publicada (``pending_publication``);
            ``None`` não marca nenhuma entrada.
        today: Dia de referência (padrão: hoje); existe para os testes.
        **extra: Metadados extras encaminhados às entradas.

    Returns:
        list[DatasetEntry]: Entradas anuais em ordem crescente de ano.

    Raises:
        ValueError: Se a janela ficar vazia ou negativa.
    """
    today = today or dt.date.today()
    end = end_year or today.year
    start = _partition_start_year(start_year, today)
    if end < start:
        msg = f"Janela anual inválida: {start} > {end}"
        raise ValueError(msg)

    entries = []
    for year in range(start, end + 1):
        if "{year}" in path_pattern:
            url = dataset_url(path_pattern.format(year=year))
        else:
            url = dataset_url(f"{path_pattern}/{slug}_{year}.zip")
        ext = url.rsplit(".", 1)[-1]
        entries.append(
            DatasetEntry(
                group=group,
                id=slug,
                url=url,
                ext=ext,
                description=description,
                year=year,
                pending_publication=_is_pending(
                    dt.date(year, 1, 1),
                    dt.date(year, 12, 31),
                    grace_days=pending_grace_days,
                    anchor="start",
                    today=today,
                ),
                **extra,
            )
        )
    return entries


def monthly_datasets(
    group: str,
    *,
    slug: str,
    path_pattern: str,
    start_year: int | None = None,
    end_year: int | None = None,
    months: tuple[int, ...] | None = None,
    description: str = "",
    pending_grace_days: int | None = MONTHLY_PENDING_GRACE_DAYS,
    pending_anchor: PendingAnchor = "end",
    today: dt.date | None = None,
    **extra: Any,
) -> list[DatasetEntry]:
    """Construir entradas com partição mensal (``{prefixo}_{ano}{mes}.zip``).

    Args:
        group: Grupo canônico ao qual as entradas pertencem.
        slug: Base do nome de arquivo (ex.: ``"inf_diario_fi"``).
        path_pattern: Padrão do diretório ``DADOS/`` junto ao prefixo de
            arquivo com ``{year}`` e ``{month:02d}``, ou apenas o diretório
            do espelho.
        start_year: Primeiro ano coberto (padrão: ano atual - janela).
        end_year: Último ano coberto (padrão: ano atual).
        months: Meses a gerar **no ano de estreia** (``start_year``), 1-12.
            A partir do ano seguinte a série cobre o calendário completo —
            use-o para séries que nasceram no meio de um ano (ex.: FIAGRO em
            2025-05). Se None, todos os meses em todos os anos.
        description: Descrição opcional aplicada às entradas.
        pending_grace_days: Dias em que a entrada do mês ainda pode não estar
            publicada (``pending_publication``); ``None`` não marca nenhuma.
        pending_anchor: De onde contar a folga: ``"end"`` (padrão) desde o
            último dia do mês, para informes publicados depois do mês, e
            ``"start"`` desde o 1º dia, para arquivos que nascem no próprio mês
            (informe diário).
        today: Dia de referência (padrão: hoje); existe para os testes.
        **extra: Metadados extras encaminhados às entradas.

    Returns:
        list[DatasetEntry]: Entradas mensais em ordem cronológica.

    Raises:
        ValueError: Se a janela ficar vazia ou negativa.
    """
    today = today or dt.date.today()
    end = end_year or today.year
    start = _partition_start_year(start_year, today)
    if end < start:
        msg = f"Janela mensal inválida: {start} > {end}"
        raise ValueError(msg)

    full_year = tuple(range(1, 13))
    debut_months = full_year if months is None else tuple(months)

    entries = []
    cursor = dt.date(start, 1, 1)
    last = dt.date(end, 12, 1)
    while cursor <= last:
        year = cursor.year
        month = cursor.month
        # ``months`` descreve a estreia da série, não uma estação: só o ano
        # inicial é incompleto. Os anos seguintes geram os 12 meses.
        allowed = debut_months if year == start else full_year
        if year == today.year:
            last_month = min(max(allowed), today.month)
            if month > last_month:
                break
        if month not in allowed:
            cursor = dt.date(year + (month // 12), (month % 12) + 1, 1)
            continue
        if "{year}" in path_pattern:
            filename = path_pattern.format(year=year, month=month)
        else:
            filename = f"{path_pattern}/{slug}_{year}{month:02d}.zip"
        url = dataset_url(filename)
        ext = url.rsplit(".", 1)[-1]
        entries.append(
            DatasetEntry(
                group=group,
                id=slug,
                url=url,
                ext=ext,
                description=description,
                year=year,
                month=month,
                pending_publication=_is_pending(
                    dt.date(year, month, 1),
                    dt.date(year, month, calendar.monthrange(year, month)[1]),
                    grace_days=pending_grace_days,
                    anchor=pending_anchor,
                    today=today,
                ),
                **extra,
            )
        )
        cursor = dt.date(year + (month // 12), (month % 12) + 1, 1)
    return entries
