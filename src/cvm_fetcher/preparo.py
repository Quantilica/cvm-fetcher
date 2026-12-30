"""Ajuste de um CSV da CVM antes de aplicar o contrato de colunas.

Só um: :func:`preservar_texto_original` copia as colunas que o contrato lê como outro
tipo (``fi-lamina``, horário de aplicação e resgate) para uma coluna irmã de texto. O
contrato não aceita duas colunas com o mesmo ``nome_na_fonte``; a cópia leva o rótulo
``<cabeçalho> (texto original)``, que é o ``nome_na_fonte`` da coluna irmã. Assim o
valor que não é hora (``09:0016:00``, ``2:30 PM``, ``Não há``) nunca se perde.
"""

from __future__ import annotations

import polars as pl
from quantilica.analytics.schema import fold_name

__all__ = ["TEXTO_ORIGINAL", "preservar_texto_original"]

#: Por dataset: rótulo da cópia (o ``nome_na_fonte`` da coluna irmã no contrato) e os
#: cabeçalhos da fonte de que ela é copiada (os da coluna lida, no mesmo contrato).
TEXTO_ORIGINAL: dict[str, dict[str, tuple[str, ...]]] = {
    "fi-lamina": {
        "HORA_APLIC_RESGATE (texto original)": ("HORA_APLIC_RESGATE",),
    },
}


def preservar_texto_original[Quadro: (pl.DataFrame, pl.LazyFrame)](
    dataset_id: str, frame: Quadro
) -> Quadro:
    """Copia cada coluna lida como outro tipo para a irmã de texto original.

    A cópia fica no fim do quadro, com o rótulo de :data:`TEXTO_ORIGINAL`. Tabela do
    dataset que não tem a coluna (``fi-lamina`` tem quatro tabelas) não ganha a
    cópia, e a coluna irmã fica em ``quantilica.missing_columns``.

    Args:
        dataset_id: O dataset do arquivo.
        frame: O CSV lido como texto, com os cabeçalhos da fonte (``DataFrame`` ou
            ``LazyFrame``).

    Returns:
        O mesmo ``frame``, ou uma cópia com as colunas de texto original.
    """
    copias = TEXTO_ORIGINAL.get(dataset_id)
    if not copias:
        return frame
    colunas = (
        frame.collect_schema().names()
        if isinstance(frame, pl.LazyFrame)
        else frame.columns
    )
    novas = []
    for rotulo, cabecalhos in copias.items():
        procurados = {fold_name(c) for c in cabecalhos}
        origem = next((c for c in colunas if fold_name(c) in procurados), None)
        if origem is None or rotulo in colunas:
            continue
        novas.append(pl.col(origem).cast(pl.String).alias(rotulo))
    return frame.with_columns(novas) if novas else frame
