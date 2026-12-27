"""Documentação dos dados conforme a norma (normas/documentacao-dados no site)."""

import json
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import polars as pl  # noqa: E402
from quantilica.core import docs  # noqa: E402

from cvm_fetcher.lake import contrato, converter  # noqa: E402

DOCS = Path(__file__).parents[1] / "docs"
DATASETS = converter.datasets()


def test_documentacao_dos_dados() -> None:
    docs.assert_fetcher_docs(DOCS, DATASETS, converter.source_id)


@pytest.mark.parametrize("dataset", DATASETS)
def test_tabela_de_variaveis_e_a_gerada_pelo_contrato(dataset: str) -> None:
    """A tabela Variáveis da página é a que o contrato gera.

    O verificador da norma confere os nomes das colunas e a categoria do tipo, mas
    não o texto das descrições: sem este teste, editar a descrição no contrato sem
    regerar a página passa despercebido.
    """
    schema = json.loads(
        (DOCS / "datasets" / f"{dataset}.schema.json").read_text("utf-8")
    )
    pagina = (DOCS / "datasets" / f"{dataset}.md").read_text("utf-8")
    contratos = docs.contratos_do_repositorio(DOCS.parent)
    esperada = docs.atualizar_variaveis(
        pagina, docs.gerar_tabela_variaveis(contratos[dataset], schema)
    )
    assert pagina == esperada, (
        f"a tabela Variáveis de {dataset}.md difere da gerada pelo contrato: "
        "regere com docs.atualizar_variaveis(gerar_tabela_variaveis(...))"
    )


@pytest.mark.parametrize("dataset", DATASETS)
def test_esquema_de_referencia_tem_a_precisao_do_contrato(dataset: str) -> None:
    """Os ``decimal(p,s)`` do contrato estão no esquema de referência com o mesmo p e s.

    O verificador da norma só confere que a coluna é ``decimal``, não a precisão e a
    escala: alargar um decimal no contrato sem atualizar o esquema passa despercebido.
    """
    schema = json.loads(
        (DOCS / "datasets" / f"{dataset}.schema.json").read_text("utf-8")
    )
    tipos = {c["nome"]: c["tipos"] for c in schema["colunas"]}
    for campo in contrato(dataset).fields:
        if isinstance(campo.dtype, pl.Decimal) and campo.name in tipos:
            esperado = f"decimal128({campo.dtype.precision}, {campo.dtype.scale})"
            assert esperado in tipos[campo.name], (campo.name, tipos[campo.name])
