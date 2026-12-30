"""Parquet tipado do lake da CVM: um contrato de colunas por dataset."""

from __future__ import annotations

import json
import zipfile
from datetime import date, datetime, time
from decimal import Decimal
from importlib import resources
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")

import pyarrow.parquet as pq  # noqa: E402
from quantilica.analytics.lake import check_dataset  # noqa: E402
from quantilica.analytics.lake_nomes import (  # noqa: E402
    nome_conforma,
    tipo_logico_de_arrow,
    tipos_logicos_esperados,
)
from quantilica.analytics.schema import DataContract, Field  # noqa: E402

import cvm_fetcher.lake as lake_mod  # noqa: E402
from cvm_fetcher.catalog import GROUPS, list_canonical_datasets  # noqa: E402
from cvm_fetcher.lake import SOURCE_ID, contrato, converter  # noqa: E402

DATASETS = converter.datasets()

ARROW = {
    "string": "string",
    "int32": "int32",
    "int64": "int64",
    "float64": "double",
    "date": "date32[day]",
    "time": "time64[us]",
    "timestamp": "timestamp[us]",
    "bool": "bool",
}


def _arrow_esperado(campo: Field) -> str:
    tipo = campo.tipo or ""
    if tipo.startswith("decimal"):
        p, s = tipo[len("decimal(") : -1].split(",")
        return f"decimal128({int(p)}, {int(s)})"
    return ARROW[tipo]


def _formato(campo: Field) -> str:
    fmt = campo.formato
    return fmt[0] if isinstance(fmt, (list, tuple)) else (fmt or "")


def _exemplo(campo: Field) -> str:
    """Texto de exemplo, no formato da fonte, para uma coluna do contrato."""
    tipo = campo.tipo or ""
    nome = campo.name
    if tipo == "string":
        if campo.limpeza in ("digitos", "alfanumerico"):  # a fonte publica com máscara
            return {14: "11.111.111/0001-11", 11: "123.456.789-09", 8: "01.001-000"}[
                campo.tamanho
            ]
        if "cnpj" in nome:
            return "11.111.111/0001-11"
        return f"texto {nome}"
    if tipo in ("int32", "int64"):
        return "12"
    if tipo == "float64":
        return "1.5"
    if tipo.startswith("decimal"):
        casas = int(tipo[len("decimal(") : -1].split(",")[1])
        return "12.5" if casas else "12"
    if tipo == "bool":
        return campo.verdadeiro[0]
    if tipo == "date":
        return {
            "ymd": "2024-05-02",
            "ymd_zero": "2024-05-02",
            "dmy": "02/05/2024",
            "dmy_zero": "02/05/2024",
            "aaaamm": "202405",
        }[_formato(campo)]
    if tipo == "timestamp":
        return {
            "iso": "2024-05-02T10:11:12",
            "dmy_hms": "02/05/2024 10:11:12",
            "ymd_opt_hms": "2024-05-02 10:11:12",
            "dmy_opt_hms": "02/05/2024 10:11:12",
        }[_formato(campo)]
    if tipo == "time":
        return "10:11:12"
    raise AssertionError(f"tipo sem exemplo: {tipo}")


def _valor_esperado(campo: Field):
    tipo = campo.tipo or ""
    if tipo == "bool":
        return True
    if tipo in ("int32", "int64"):
        return 12
    if tipo == "float64":
        return 1.5
    if tipo.startswith("decimal"):
        casas = int(tipo[len("decimal(") : -1].split(",")[1])
        return Decimal("12.5") if casas else Decimal("12")
    if tipo == "string" and campo.limpeza in ("digitos", "alfanumerico"):
        return "".join(c for c in _exemplo(campo) if c.isdigit())
    if tipo == "date":
        return date(2024, 5, 2) if _formato(campo) != "aaaamm" else date(2024, 5, 1)
    if tipo == "timestamp":
        return datetime(2024, 5, 2, 10, 11, 12)
    if tipo == "time":
        return time(10, 11, 12)
    return _exemplo(campo)


def _csv(campos: list[Field], cabecalho: int = 0, linhas: int = 1) -> str:
    """CSV com o cabeçalho de uma grafia da fonte e ``linhas`` linhas de exemplo."""
    cab = [c.nome_na_fonte[min(cabecalho, len(c.nome_na_fonte) - 1)] for c in campos]
    corpo = [";".join(_exemplo(c) for c in campos) for _ in range(linhas)]
    return "\n".join([";".join(cab), *corpo]) + "\n"


def _bruto(tmp_path: Path, dataset: str, csvs: dict[str, str]) -> Path:
    """Grava o bruto do dataset (CSV ou ZIP, com o nome que o conversor reconhece)."""
    entradas = list_canonical_datasets(dataset)
    ext = entradas[0].ext
    particao = GROUPS[dataset].partition
    base = {"static": "base", "annual": "base_2024", "monthly": "base_2024-05"}[
        particao or "static"
    ]
    pasta = tmp_path / "raw" / dataset
    pasta.mkdir(parents=True)
    if ext == "csv":
        nome = f"{base}@20260601.csv"
        (pasta / nome).write_text(next(iter(csvs.values())), encoding="utf-8")
        return tmp_path / "raw"
    with zipfile.ZipFile(pasta / f"{base}@20260601.zip", "w") as zf:
        for membro, texto in csvs.items():
            zf.writestr(membro, texto)
    return tmp_path / "raw"


def _parquets(lake: Path, dataset: str) -> list[Path]:
    return sorted((lake / SOURCE_ID / dataset).rglob("*.parquet"))


def test_todo_dataset_tem_contrato_empacotado() -> None:
    pasta = resources.files("cvm_fetcher") / "contratos"
    arquivos = {
        p.name.removesuffix(".columns.toml")
        for p in pasta.iterdir()
        if p.name.endswith(".columns.toml")
    }
    assert arquivos == set(DATASETS)  # nenhum contrato órfão, nenhum dataset sem


# Datasets cujo contrato subiu uma versão ao receber tipo em colunas que ficavam texto.
REVISADOS_NO_RETROFIT = frozenset(
    {
        "cia-fre",
        "fi-cda",
        "fi-cda-historico",
        "fi-extrato",
        "fii-inf-anual",
        "fii-inf-mensal",
        "fii-inf-trim",
        "ofertas",
    }
)


# Datasets cujo contrato subiu mais uma versão na revisão dos nomes e das descrições
# (documento de cedente e devedor, UF, correspondência com o fi-cad).
REVISADOS_NOS_NOMES = frozenset(
    {
        "cia-fca",
        "cia-fre",
        "fi-balancete",
        "fi-cad",
        "fi-cda",
        "fi-cda-historico",
        "fi-entrega",
        "fi-extrato",
        "fi-inf-diario",
        "fi-lamina",
        "fi-perfil",
        "fidc-inf-mensal",
        "fii-dfin",
        "fii-inf-anual",
        "fii-inf-mensal",
        "fii-inf-trim",
        "fip-inf",
        "securit-cra",
        "securit-cri",
    }
)


# Datasets criados depois da revisão dos contratos (contrato novo, na versão 1).
CONTRATOS_NOVOS = frozenset(
    {
        "fi-entrega-historico",
        "fi-extrato-vigente",
        "fi-inf-diario-historico",
        "fidc-inf-mensal-historico",
        "cia-recompra-acoes",
        "cia-vlmo",
        "fi-compl",
        "fi-eventual",
        "securit-ots",
        "adm-fii-cad",
        "ato-declr-intermed",
        "cadastro-registro",
        "cia-estrang-cad",
        "cia-incent-cad",
        "coord-oferta-cad",
        "crowdfunding-cad",
        "emissor-cepac-cad",
        "invnr-cad",
        "fie-balancete",
        "fie-balancete-historico",
        "fie-balanco",
        "fie-medidas",
        "processo-sancionador",
        "processo-administrativo",
    }
)


# Datasets cujo contrato subiu mais uma versão ao receber os arquivos antigos (valores
# e precisões que só os anos de ``HIST/`` trazem).
REVISADOS_NOS_ARQUIVOS_ANTIGOS = frozenset({"fi-lamina"})


# Datasets cujo contrato subiu mais uma versão ao ler com os formatos novos do motor.
REVISADOS_NOS_FORMATOS_NOVOS = frozenset({"fi-lamina"})


@pytest.mark.parametrize("dataset", DATASETS)
def test_contrato_valido_e_conforme(dataset: str) -> None:
    c = contrato(dataset)
    c.check_definition()
    assert isinstance(c, DataContract) and c.conformado
    assert c.dataset_id == dataset
    base = 4 if any(f.limpeza for f in c.fields) else 2
    assert c.version == (
        1
        if dataset in CONTRATOS_NOVOS
        else base
        + (dataset in REVISADOS_NO_RETROFIT)
        + (dataset in REVISADOS_NOS_NOMES)
        + (dataset in REVISADOS_NOS_ARQUIVOS_ANTIGOS)
        + (dataset in REVISADOS_NOS_FORMATOS_NOVOS)
    )
    nomes = [f.name for f in c.fields]
    assert len(nomes) == len(set(nomes))
    for f in c.fields:
        assert nome_conforma(f.name), f.name
        assert f.nome_na_fonte, f.name
        assert (f.description or "").strip().endswith("."), f.name
        esperado = tipos_logicos_esperados(f.name)
        if esperado:
            assert tipo_logico_de_arrow(_arrow_esperado(f)) in esperado, f.name
        tipo = f.tipo or ""
        if tipo in ("int32", "int64", "float64") or tipo.startswith("decimal"):
            assert f.separador_decimal == ".", f.name
            assert f.unidade, f"{f.name}: coluna numérica sem unidade"


@pytest.mark.parametrize("dataset", DATASETS)
def test_converte_com_os_tipos_do_contrato(dataset: str, tmp_path: Path) -> None:
    c = contrato(dataset)
    raw = _bruto(tmp_path, dataset, {"tabela_unica.csv": _csv(list(c.fields))})
    lake = tmp_path / "lake"
    res = converter.convert(raw, lake)
    assert not res.errors, res.errors
    assert res.converted == 1 and res.skipped == 0
    arquivos = _parquets(lake, dataset)
    assert len(arquivos) == 1
    pf = pq.ParquetFile(arquivos[0])
    esquema = pf.schema_arrow
    assert esquema.names == [f.name for f in c.fields]
    for campo, f in zip(c.fields, pf.schema_arrow, strict=True):
        assert str(f.type) == _arrow_esperado(campo), campo.name
    linha = pf.read().to_pylist()[0]
    for campo in c.fields:
        assert linha[campo.name] == _valor_esperado(campo), campo.name
    meta = pf.schema_arrow.metadata
    assert meta[b"quantilica.schema_version"] == b"2"
    assert json.loads(meta.get(b"quantilica.cast_nulls") or b"{}") == {}
    assert check_dataset(lake / SOURCE_ID / dataset) == []
    # segunda passada: tudo em dia, nada regravado
    res2 = converter.convert(raw, lake)
    assert not res2.errors, res2.errors
    assert res2.converted == 0 and res2.skipped == 1


@pytest.mark.parametrize("dataset", DATASETS)
def test_coluna_nao_declarada_e_erro_com_o_nome_da_coluna(
    dataset: str, tmp_path: Path
) -> None:
    c = contrato(dataset)
    texto = _csv(list(c.fields)[:3])
    cab, resto = texto.split("\n", 1)
    texto = f"{cab};COLUNA_NOVA_DA_FONTE\n" + resto.replace("\n", ";x\n", 1)
    raw = _bruto(tmp_path, dataset, {"tabela.csv": texto})
    res = converter.convert(raw, tmp_path / "lake")
    assert res.converted == 0
    assert len(res.errors) == 1
    assert "COLUNA_NOVA_DA_FONTE" in res.errors[0]
    assert not _parquets(tmp_path / "lake", dataset)


def test_sinonimos_de_eras_viram_uma_coluna(tmp_path: Path) -> None:
    """O cabeçalho antigo e o novo do informe diário caem na mesma coluna."""
    c = contrato("fi-inf-diario")
    por_nome = {f.name: f for f in c.fields}
    assert set(por_nome["cnpj"].nome_na_fonte) >= {"CNPJ_FUNDO", "CNPJ_FUNDO_CLASSE"}
    assert set(por_nome["tipo_fundo_classe"].nome_na_fonte) >= {
        "TP_FUNDO",
        "TP_FUNDO_CLASSE",
    }
    campos = [por_nome[n] for n in ("tipo_fundo_classe", "cnpj", "data_competencia")]
    velho = _csv(campos, cabecalho=0)
    novo = _csv(campos, cabecalho=1)
    assert velho.splitlines()[0] != novo.splitlines()[0]
    for ano_mes, texto in (("2023-10", velho), ("2024-05", novo)):
        raw = tmp_path / ano_mes / "raw" / "fi-inf-diario"
        raw.mkdir(parents=True)
        with zipfile.ZipFile(raw / f"inf_diario_fi_{ano_mes}@20260601.zip", "w") as z:
            z.writestr(f"inf_diario_fi_{ano_mes.replace('-', '')}.csv", texto)
        res = converter.convert(tmp_path / ano_mes / "raw", tmp_path / "lake")
        assert not res.errors, res.errors
    arquivos = _parquets(tmp_path / "lake", "fi-inf-diario")
    assert len(arquivos) == 2
    esquemas = {
        tuple((f.name, str(f.type)) for f in pq.ParquetFile(a).schema_arrow)
        for a in arquivos
    }
    assert len(esquemas) == 1  # as duas eras saem com o mesmo esquema


def test_codigos_ficam_texto_so_com_digitos_e_zero_a_esquerda(tmp_path: Path) -> None:
    c = contrato("cia-cad")
    campos = [f for f in c.fields if f.name in ("cnpj", "cep", "ddd_telefone")]
    assert {f.name for f in campos} == {"cnpj", "cep", "ddd_telefone"}
    cab = ";".join(f.nome_na_fonte[0] for f in campos)
    linhas = {
        "cnpj": "00.000.000/0001-91",
        "cep": "1001000",
        "ddd_telefone": "011",
    }
    corpo = ";".join(linhas[f.name] for f in campos)
    raw = _bruto(tmp_path, "cia-cad", {"x.csv": f"{cab}\n{corpo}\n"})
    res = converter.convert(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    linha = pq.read_table(_parquets(tmp_path / "lake", "cia-cad")[0]).to_pylist()[0]
    assert linha["cnpj"] == "00000000000191"  # só dígitos, 14 posições
    assert linha["cep"] == "01001000"  # o zero que a fonte perdeu é reposto
    assert linha["ddd_telefone"] == "011"


def test_cnpj_cpf_e_cep_vazio_ou_curto_ficam_nulo_ou_com_zeros(tmp_path: Path) -> None:
    cab = "CNPJ_CIA;CNPJ_AUDITOR;CEP_RESP"
    linhas = [
        "00.000.000/0001-91;;1001000",  # auditor vazio; CEP de 7 dígitos
        "11111111000111;123456789012;60.115-170",  # 12 dígitos: zero à esquerda
    ]
    corpo = "\n".join(linhas)
    raw = _bruto(tmp_path, "cia-cad", {"x.csv": f"{cab}\n{corpo}\n"})

    res = converter.convert(raw, tmp_path / "lake")

    assert not res.errors, res.errors
    tabela = pq.read_table(_parquets(tmp_path / "lake", "cia-cad")[0]).to_pylist()
    assert [r["cnpj_auditor"] for r in tabela] == [None, "00123456789012"]
    assert [r["cep_responsavel"] for r in tabela] == ["01001000", "60115170"]


def test_cnpj_alfanumerico_cnpj_e_cep_curtos(tmp_path: Path) -> None:
    cab = "CNPJ_CIA;CNPJ_AUDITOR;CEP_RESP"
    linhas = [
        "12.ABC.345/01DE-35;12.abc.345/01de-35;28020",  # letras; CEP de 5 dígitos
        "11111111000111;3000167000101;1001000",  # 13 dígitos; CEP de 7
        "11111111000111;167000101;60.115-170",  # 9 dígitos: não é CNPJ
    ]
    corpo = "\n".join(linhas + ["11111111000111;11111111000111;60115170"] * 997)
    raw = _bruto(tmp_path, "cia-cad", {"x.csv": f"{cab}\n{corpo}\n"})

    res = converter.convert(raw, tmp_path / "lake")

    assert not res.errors, res.errors  # 2 falhas em 1000 linhas: dentro do limite
    tabela = pq.read_table(_parquets(tmp_path / "lake", "cia-cad")[0]).to_pylist()
    assert [r["cnpj"] for r in tabela[:3]] == [
        "12ABC34501DE35",
        "11111111000111",
        "11111111000111",
    ]
    assert [r["cnpj_auditor"] for r in tabela[:3]] == [
        "12ABC34501DE35",
        "03000167000101",
        None,
    ]
    assert [r["cep_responsavel"] for r in tabela[:3]] == [None, "01001000", "60115170"]
    meta = pq.read_schema(_parquets(tmp_path / "lake", "cia-cad")[0]).metadata
    assert json.loads(meta[b"quantilica.cast_nulls"]) == {
        "cnpj_auditor": 1,
        "cep_responsavel": 1,
    }


def test_cnpj_com_digitos_a_mais_derruba_o_arquivo_acima_do_limite(
    tmp_path: Path,
) -> None:
    corpo = "\n".join(["00.000.000/0001-91"] * 5 + ["123456789012345"] * 5)
    raw = _bruto(tmp_path, "cia-cad", {"x.csv": f"CNPJ_CIA\n{corpo}\n"})

    res = converter.convert(raw, tmp_path / "lake")

    assert res.converted == 0
    assert "cnpj" in res.errors[0] and "123456789012345" in res.errors[0]


def test_cnpj_sem_nenhum_digito_e_falha(tmp_path: Path) -> None:
    corpo = "\n".join(["00.000.000/0001-91"] * 5 + ["N/A"] * 5)
    raw = _bruto(tmp_path, "cia-cad", {"x.csv": f"CNPJ_CIA\n{corpo}\n"})

    res = converter.convert(raw, tmp_path / "lake")

    assert res.converted == 0
    assert "N/A" in res.errors[0]


def test_valor_que_nao_converte_acima_do_limite_derruba_o_arquivo(
    tmp_path: Path,
) -> None:
    c = contrato("fi-inf-diario")
    por_nome = {f.name: f for f in c.fields}
    campos = [por_nome["cnpj"], por_nome["data_competencia"], por_nome["valor_total"]]
    cab = ";".join(f.nome_na_fonte[-1] for f in campos)
    texto = f"{cab}\n11.111.111/0001-11;2024-05-02;abc\n"
    raw = _bruto(tmp_path, "fi-inf-diario", {"inf.csv": texto})
    res = converter.convert(raw, tmp_path / "lake")
    assert res.converted == 0
    assert "valor_total" in res.errors[0]
    assert "abc" in res.errors[0]


def test_coluna_que_o_arquivo_nao_tem_fica_nula(tmp_path: Path) -> None:
    c = contrato("cia-dfp")
    por_nome = {f.name: f for f in c.fields}
    campos = [por_nome["cnpj"], por_nome["data_referencia_documento"]]
    raw = _bruto(tmp_path, "cia-dfp", {"dfp_cia_aberta_2024.csv": _csv(campos)})
    res = converter.convert(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    arquivo = _parquets(tmp_path / "lake", "cia-dfp")[0]
    pf = pq.ParquetFile(arquivo)
    # Colunas ausentes na era não são gravadas como colunas de nulos: ficam em
    # quantilica.missing_columns no rodapé.
    assert pf.schema_arrow.names == ["cnpj", "data_referencia_documento"]
    linha = pf.read().to_pylist()[0]
    assert linha["cnpj"] == "11111111000111"
    meta = pf.metadata.metadata or {}
    missing = json.loads(meta[b"quantilica.missing_columns"])
    assert "valor_conta" in missing
    assert len(missing) == len(c.fields) - 2


def test_alterar_o_contrato_reconverte_o_zip(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Outro texto de contrato (mesma versão) muda o sha256 e reconverte o ZIP."""
    c = contrato("cia-dfp")
    por_nome = {f.name: f for f in c.fields}
    campos = [por_nome["cnpj"], por_nome["data_referencia_documento"]]
    raw = _bruto(tmp_path, "cia-dfp", {"dfp_cia_aberta_2024.csv": _csv(campos)})
    lake = tmp_path / "lake"
    assert converter.convert(raw, lake).converted == 1
    assert converter.convert(raw, lake).skipped == 1
    texto = (
        resources.files("cvm_fetcher") / "contratos" / "cia-dfp.columns.toml"
    ).read_text(encoding="utf-8")
    alterado = DataContract.from_toml(
        texto.replace(
            '[[coluna]]\nnome = "cnpj"',
            '[[coluna]]\nsentinelas = ["-"]\nnome = "cnpj"',
            1,
        )
    )
    assert alterado.version == c.version and alterado.sha256() != c.sha256()
    monkeypatch.setattr(lake_mod, "contrato", lambda dataset_id: alterado)
    res = converter.convert(raw, lake)
    assert not res.errors, res.errors
    assert res.converted == 1


def test_contratos_nao_declaram_colunas_reservadas_nem_de_particao() -> None:
    for dataset in DATASETS:
        nomes = {f.name for f in contrato(dataset).fields}
        assert not nomes & {"_origem", "geom_wkb", "ano", "mes"}, dataset


def test_leitura_em_texto_nao_infere_tipo_nenhum(tmp_path: Path) -> None:
    import polars as pl

    from cvm_fetcher.reader import read_csv_smart

    csv = tmp_path / "x.csv"
    csv.write_text("A;B;C\n001;2024-05-02;1,5\n002;;\n", encoding="utf-8")
    df = read_csv_smart(csv, texto=True)
    assert df.schema == {"A": pl.String, "B": pl.String, "C": pl.String}
    assert df["A"].to_list() == ["001", "002"]


def test_leitura_em_texto_repara_linha_com_ponto_e_virgula_a_mais(
    tmp_path: Path,
) -> None:
    import polars as pl

    from cvm_fetcher.reader import read_csv_smart

    csv = tmp_path / "x.csv"
    csv.write_text("A;B;C\n1;texto; com ponto e virgula;3\n2;ok;4\n", encoding="utf-8")
    df = read_csv_smart(csv, texto=True)
    assert df.schema == {"A": pl.String, "B": pl.String, "C": pl.String}
    assert "ponto e virgula" in " ".join(df.row(0))
    assert df.height == 2


def test_cnpj_da_sociedade_do_fre_tem_coluna_propria(tmp_path: Path) -> None:
    """``CNPJ`` da participação societária (a investida) não vira a coluna ``cnpj``.

    O contrato declara ``CNPJ`` em ``nome_na_fonte`` de ``cnpj_sociedade``, e um
    ``nome_na_fonte`` declarado vence o nome de outra coluna: o cabeçalho ``CNPJ`` vai
    para a investida, ao lado de ``cnpj`` (a companhia, ``CNPJ_Companhia``).
    """
    csv = (
        "CNPJ_Companhia;ID_Sociedade;Razao_Social;CNPJ\n"
        "00.000.000/0001-91;7;SOCIEDADE X;22.222.222/0001-22\n"
    )
    raw = _bruto(
        tmp_path,
        "cia-fre",
        {"fre_cia_aberta_participacao_sociedade_2024.csv": csv},
    )
    res = converter.convert(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    linha = pq.read_table(_parquets(tmp_path / "lake", "cia-fre")[0]).to_pylist()[0]
    assert linha["cnpj"] == "00000000000191"
    assert linha["cnpj_sociedade"] == "22.222.222/0001-22"  # como a fonte publica
    assert linha["razao_social"] == "SOCIEDADE X"


def _converte_colunas(
    tmp_path: Path,
    dataset: str,
    membro: str,
    colunas: dict[str, list[str]],
) -> tuple[list[dict], dict[str, int], pq.ParquetFile]:
    """Converte um CSV só com as colunas dadas (nome no lake -> valores da fonte).

    Usa o primeiro cabeçalho de cada coluna no contrato; devolve as linhas, os
    ``cast_nulls`` do rodapé e o arquivo Parquet.
    """
    c = contrato(dataset)
    por_nome = {f.name: f for f in c.fields}
    cab = ";".join(por_nome[n].nome_na_fonte[0] for n in colunas)
    n_linhas = len(next(iter(colunas.values())))
    corpo = [";".join(colunas[n][i] for n in colunas) for i in range(n_linhas)]
    raw = _bruto(tmp_path, dataset, {membro: "\n".join([cab, *corpo]) + "\n"})
    res = converter.convert(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    pf = pq.ParquetFile(_parquets(tmp_path / "lake", dataset)[0])
    meta = pf.metadata.metadata or {}
    cast_nulls = json.loads(meta.get(b"quantilica.cast_nulls") or b"{}")
    return pf.read().to_pylist(), cast_nulls, pf


@pytest.mark.parametrize(
    ("dataset", "membro", "coluna", "fonte", "esperado"),
    [
        (
            "fi-cda",
            "cda_fi_BLC_7_202405.csv",
            "investimento_coletivo",
            ["S", "N", "s", "S"],
            [True, False, True, True],
        ),
        (
            "fi-cda",
            "cda_fi_BLC_7_202405.csv",
            "investimento_coletivo_gestor",
            ["N", "S"],
            [False, True],
        ),
        (
            "fi-cda-historico",
            "cda_fi_BLC_7_2021.csv",
            "investimento_coletivo",
            ["S", "N"],
            [True, False],
        ),
        (
            "fi-extrato",
            "extrato_fi_2024.csv",
            "taxa_saida_pagto_resgate",
            ["N", "S"],
            [False, True],
        ),
        (
            "fii-inf-anual",
            "inf_anual_fii_ativo_valor_contabil_2024.csv",
            "valor_justo",
            ["S", "N"],
            [True, False],
        ),
        (
            "cia-fre",
            "fre_cia_aberta_direito_acao_2024.csv",
            "conversibilidade",
            ["Sim", "Não", "S", "N"],
            [True, False, True, False],
        ),
        (
            "cia-fre",
            "fre_cia_aberta_direito_acao_2024.csv",
            "restricao_circulacao",
            ["Não", "Sim"],
            [False, True],
        ),
        (
            "cia-fre",
            "fre_cia_aberta_direito_acao_2024.csv",
            "resgatavel",
            ["Sim", "S"],
            [True, True],
        ),
    ],
)
def test_sinalizadores_que_a_fonte_traz_como_sim_nao_ou_s_n_viram_logico(
    tmp_path: Path,
    dataset: str,
    membro: str,
    coluna: str,
    fonte: list[str],
    esperado: list[bool],
) -> None:
    linhas, cast_nulls, pf = _converte_colunas(
        tmp_path, dataset, membro, {coluna: fonte}
    )
    assert str(pf.schema_arrow.field(coluna).type) == "bool"
    assert [linha[coluna] for linha in linhas] == esperado
    assert cast_nulls == {}


def test_sinalizador_com_texto_que_nao_e_sim_nem_nao_derruba_o_arquivo(
    tmp_path: Path,
) -> None:
    """``Talvez`` não é nem verdadeiro nem falso: falha de cast, não nulo silencioso."""
    c = contrato("fi-extrato")
    campo = next(f for f in c.fields if f.name == "taxa_saida_pagto_resgate")
    texto = f"{campo.nome_na_fonte[0]}\nTalvez\n"
    raw = _bruto(tmp_path, "fi-extrato", {"extrato_fi_2024.csv": texto})
    res = converter.convert(raw, tmp_path / "lake")
    assert res.converted == 0
    assert "taxa_saida_pagto_resgate" in res.errors[0]
    assert "Talvez" in res.errors[0]


def test_idade_aceita_o_sufixo_anos_e_nao_informada_vira_nulo(tmp_path: Path) -> None:
    linhas, cast_nulls, pf = _converte_colunas(
        tmp_path,
        "fii-inf-anual",
        "inf_anual_fii_diretor_responsavel_2024.csv",
        {"idade": ["41 anos", "40 Anos", "43 ANOS", "45", "N/A", "-"]},
    )
    assert str(pf.schema_arrow.field("idade").type) == "int32"
    assert [linha["idade"] for linha in linhas] == [41, 40, 43, 45, None, None]
    assert cast_nulls == {}  # N/A e - são sentinelas declaradas, não falhas de cast


def test_idade_com_texto_que_nao_e_idade_derruba_o_arquivo(tmp_path: Path) -> None:
    c = contrato("fii-inf-anual")
    campo = next(f for f in c.fields if f.name == "idade")
    texto = f"{campo.nome_na_fonte[0]}\nquarenta anos\n"
    raw = _bruto(
        tmp_path,
        "fii-inf-anual",
        {"inf_anual_fii_diretor_responsavel_2024.csv": texto},
    )
    res = converter.convert(raw, tmp_path / "lake")
    assert res.converted == 0
    assert "idade" in res.errors[0]


def test_area_do_fii_fica_texto_porque_traz_virgula_unidade_e_rotulo(
    tmp_path: Path,
) -> None:
    """Uma coluna numérica só aceita um separador decimal: o valor com vírgula, unidade
    ou rótulo não pode virar nulo, então ``area`` segue como a fonte publica."""
    valores = ["10.35", "1.1616e+006", "58,87 m²", "Área (m2): 11.363,84"]
    linhas, cast_nulls, pf = _converte_colunas(
        tmp_path,
        "fii-inf-trim",
        "inf_trimestral_fii_imovel_2024.csv",
        {"area": valores},
    )
    assert str(pf.schema_arrow.field("area").type) == "string"
    assert [linha["area"] for linha in linhas] == valores
    assert cast_nulls == {}


def test_cepac_do_informe_mensal_e_decimal_em_reais(tmp_path: Path) -> None:
    linhas, cast_nulls, pf = _converte_colunas(
        tmp_path,
        "fii-inf-mensal",
        "inf_mensal_fii_ativo_passivo_2024.csv",
        {"cepac": ["0", "175000", "5886840024.89"]},
    )
    assert str(pf.schema_arrow.field("cepac").type) == "decimal128(18, 2)"
    assert [linha["cepac"] for linha in linhas] == [
        Decimal("0"),
        Decimal("175000"),
        Decimal("5886840024.89"),
    ]
    assert cast_nulls == {}


def test_contagens_das_ligadas_da_oferta_sao_numericas(tmp_path: Path) -> None:
    colunas = {
        "numero_demais_pessoa_juridica_ligadas": ["0", "3"],
        "quantidade_demais_pessoa_juridica_ligadas": ["0.0000", "1000.0000"],
        "numero_socios_administradores_ligados": ["2", "0"],
        "quantidade_socios_administradores_ligados": ["3000.0000", "0.0000"],
        "quantidade_clientes_socios_administradores_ligados": ["4", "0"],
    }
    linhas, cast_nulls, pf = _converte_colunas(
        tmp_path, "ofertas", "oferta_distribuicao.csv", colunas
    )
    tipos = {n: str(pf.schema_arrow.field(n).type) for n in colunas}
    assert tipos == {
        "numero_demais_pessoa_juridica_ligadas": "int32",
        "quantidade_demais_pessoa_juridica_ligadas": "decimal128(18, 4)",
        "numero_socios_administradores_ligados": "int32",
        "quantidade_socios_administradores_ligados": "decimal128(18, 4)",
        "quantidade_clientes_socios_administradores_ligados": "int32",
    }
    assert linhas[1]["quantidade_demais_pessoa_juridica_ligadas"] == Decimal(
        "1000.0000"
    )
    assert linhas[0]["numero_socios_administradores_ligados"] == 2
    assert cast_nulls == {}


# --- nomes que dizem o que a coluna guarda (documento, UF) ---------------------------


def _coluna(dataset: str, nome: str) -> Field:
    achadas = [f for f in contrato(dataset).fields if f.name == nome]
    assert len(achadas) == 1, (dataset, nome)
    return achadas[0]


@pytest.mark.parametrize("dataset", ["securit-cri", "securit-cra"])
def test_documento_de_cedente_e_devedor_nao_e_cnpj_nem_chave(dataset: str) -> None:
    nomes = {f.name for f in contrato(dataset).fields}
    assert "cnpj" not in nomes
    f = _coluna(dataset, "documento_cedente_devedor")
    assert list(f.nome_na_fonte) == ["CNPJ"]
    assert f.tipo == "string" and not f.limpeza  # texto, sem limpeza
    assert not f.chave_cruzamento
    texto = f.description or ""
    assert "CNPJ, CPF ou texto livre" in texto and "cedente" in texto


def test_uf_do_fre_mistura_sigla_e_nome_e_o_fca_so_nome() -> None:
    nomes = {f.name for f in contrato("cia-fre").fields}
    assert "uf_sigla_ou_nome" in nomes and "nome_uf" not in nomes
    texto = _coluna("cia-fre", "uf_sigla_ou_nome").description or ""
    assert "sigla" in texto and "por extenso" in texto
    fca = _coluna("cia-fca", "nome_uf").description or ""
    assert "por extenso" in fca


@pytest.mark.parametrize("dataset", ["fii-inf-anual", "fii-inf-trim", "fii-inf-mensal"])
def test_estado_do_fii_e_sigla_uf(dataset: str) -> None:
    nomes = {f.name for f in contrato(dataset).fields}
    assert "estado" not in nomes
    f = _coluna(dataset, "sigla_uf")
    assert list(f.nome_na_fonte) == ["Estado"] and "duas letras" in (
        f.description or ""
    )


def test_descricoes_dizem_a_correspondencia_com_o_fi_cad() -> None:
    assert "cnpj_fundo" in (_coluna("fi-inf-diario", "cnpj").description or "")
    assert "cnpj_classe" in (_coluna("fi-inf-diario", "cnpj").description or "")
    assert "tipo_classe" in (
        _coluna("fi-extrato", "tipo_fundo_classe").description or ""
    )
    assert "`cnpj`" in (_coluna("fi-cad", "cnpj_fundo").description or "")
    assert "`cnpj`" in (_coluna("fi-cad", "cnpj_classe").description or "")
    assert "classe_anbima" in (
        _coluna("fi-cad", "classificacao_anbima").description or ""
    )
    assert "classificacao_anbima" in (
        _coluna("fi-extrato", "classe_anbima").description or ""
    )
