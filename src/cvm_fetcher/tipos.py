"""Tipos fixos das colunas dos CSVs da CVM (requer o extra ``analysis``).

O Polars infere o tipo de cada coluna olhando o arquivo todo. Dois efeitos ruins
para um dataset que junta muitos arquivos:

- códigos que parecem número (CEP, DDD, telefone, CPF) viram inteiro e perdem o
  zero à esquerda;
- uma coluna que vem toda vazia num arquivo sai como texto, e a mesma coluna sai
  decimal ou inteira nos outros, de modo que os Parquet do mesmo dataset ficam com
  tipos diferentes para a mesma coluna.

Este módulo fixa o tipo antes da leitura: ``codigo_overrides`` pelo nome da coluna
(vale para qualquer dataset) e ``tipo_overrides`` por dataset (padrão de nome →
tipo), para as colunas numéricas que variam.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

try:
    import polars as pl
except ImportError as exc:
    raise ImportError(
        "cvm_fetcher.tipos requer o extra 'analysis': "
        "uv add 'cvm-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

__all__ = [
    "TIPOS_POR_DATASET",
    "TIPOS_COMO",
    "codigo_overrides",
    "eh_coluna_de_codigo",
    "tipo_overrides",
]

#: Trechos do nome que marcam um código: texto em qualquer posição do nome.
_TRECHOS_DE_CODIGO = ("cnpj", "isin", "codigo_cvm", "cd_cvm")

#: Partes do nome (separado por ``_``, sem os dígitos finais) que marcam um código
#: que parece número: CEP, DDD/DDI, telefone, fax e CPF. ``CEPAC`` (valor
#: mobiliário) e ``Telefone1`` (parte ``telefone``) são tratados pela comparação
#: exata da parte inteira.
_PARTES_DE_CODIGO = frozenset(
    {"cep", "ddd", "ddi", "tel", "telefone", "fone", "fax", "cpf"}
)


def _normalizar(nome: str) -> str:
    return nome.strip().lower().replace("-", "_")


def eh_coluna_de_codigo(nome: str) -> bool:
    """A coluna guarda um código que deve ficar como texto, pelo nome."""
    norm = _normalizar(nome)
    if any(trecho in norm for trecho in _TRECHOS_DE_CODIGO):
        return True
    partes = (parte.rstrip("0123456789") for parte in norm.split("_"))
    return any(parte in _PARTES_DE_CODIGO for parte in partes)


def codigo_overrides(cabecalho: list[str]) -> dict[str, pl.DataType | type]:
    """Colunas de código do cabeçalho, lidas como texto."""
    return {nome: pl.String for nome in cabecalho if eh_coluna_de_codigo(nome)}


@dataclass(frozen=True)
class RegraDeTipo:
    """Padrão de nome de coluna (``re.fullmatch`` no nome exato) e o tipo fixo."""

    padrao: re.Pattern[str]
    tipo: pl.DataType | type


def _regra(padrao: str, tipo: pl.DataType | type) -> RegraDeTipo:
    return RegraDeTipo(re.compile(padrao), tipo)


#: Tipos fixos por dataset, para colunas numéricas cujo tipo inferido muda de um
#: arquivo para outro (coluna toda vazia num arquivo vira texto; inteira num e
#: decimal noutro). ``Float64`` guarda sem perda inteiros até 2**53 (cerca de 15
#: dígitos), o que cobre as contagens e os valores desses datasets; um código
#: longo que pareça número não deve entrar aqui (use texto).
TIPOS_POR_DATASET: dict[str, tuple[RegraDeTipo, ...]] = {
    # 45 das 46 colunas numéricas mudavam de tipo: em parte dos arquivos (por
    # exemplo, as de subscrição por tipo de cotista nos trimestrais antigos e
    # ``QT_COTA`` nos quadrimestrais) a coluna existe, mas vem vazia, e o Polars
    # a lia como texto.
    "fip-inf": (_regra(r"(QT|VL|NR|PR)_[A-Z_]+", pl.Float64),),
}


#: Dataset que usa as regras de tipo de outro: ``fi-cda-historico`` é o mesmo CDA
#: em arquivos anuais, e tem de sair com os tipos do ``fi-cda``. Uma regra nova
#: para o ``fi-cda`` vale para os dois.
TIPOS_COMO: dict[str, str] = {"fi-cda-historico": "fi-cda"}


def tipo_overrides(
    dataset: str | None, cabecalho: list[str]
) -> dict[str, pl.DataType | type]:
    """Tipos fixos do dataset para as colunas presentes no cabeçalho."""
    dataset = TIPOS_COMO.get(dataset or "", dataset or "")
    regras = TIPOS_POR_DATASET.get(dataset, ())
    fixos: dict[str, pl.DataType | type] = {}
    for nome in cabecalho:
        for regra in regras:
            if regra.padrao.fullmatch(nome.strip()):
                fixos[nome] = regra.tipo
                break
    return fixos
