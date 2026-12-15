"""CDA histórico (``fi-cda-historico``): ZIPs anuais, partição só por ``ano``."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import polars as pl  # noqa: E402

from cvm_fetcher import lake  # noqa: E402
from cvm_fetcher.lake import SOURCE_ID, converter, resolve_group  # noqa: E402
from cvm_fetcher.tipos import (  # noqa: E402
    TIPOS_POR_DATASET,
    RegraDeTipo,
    tipo_overrides,
)

HIST = "fi-cda-historico"

# Cabeçalho do bloco 1 como a CVM publica (mesmas colunas no anual e no mensal até
# 2023-11), com colunas de código que parecem número, uma coluna toda vazia e
# valores decimais.
_BLC_1 = (
    "TP_FUNDO;CNPJ_FUNDO;DENOM_SOCIAL;DT_COMPTC;TP_APLIC;QT_POS_FINAL;"
    "VL_MERC_POS_FINAL;VL_CUSTO_POS_FINAL;CD_ISIN;CD_SELIC;CPF_CNPJ_EMISSOR\n"
    "FI;00.000.000/0001-91;FUNDO UM;2021-01-31;Títulos Públicos;100.500000;"
    "1000.25;;BRSTNCLF1RC8;100000;00012345678\n"
    "FI;11.111.111/0001-11;FUNDO DOIS;2021-01-31;Títulos Públicos;3.000000;"
    "75.00;;;100001;12345678000190\n"
)
_PL = (
    "TP_FUNDO;CNPJ_FUNDO;DENOM_SOCIAL;DT_COMPTC;VL_PATRIM_LIQ\n"
    "FI;00.000.000/0001-91;FUNDO UM;2021-01-31;1000.25\n"
    "FI;11.111.111/0001-11;FUNDO DOIS;2021-01-31;75\n"
)
_FIIM = (
    "TP_FUNDO;CNPJ_FUNDO;DENOM_SOCIAL;DT_COMPTC;ID_DOC;VL_PATRIM_LIQ\n"
    "FIIM;06.323.688/0001-27;IT NOW PIBB;2021-01-31;262773;2745444274.56\n"
)


def _zip(path: Path, membros: dict[str, bytes | str]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, conteudo in membros.items():
            z.writestr(nome, conteudo)
    return path


def _anual(raw: Path, ano: int = 2021, carimbo: str = "20261215", **extra) -> Path:
    membros: dict[str, bytes | str] = {
        f"cda_fi_BLC_1_{ano}.csv": _BLC_1,
        f"cda_fi_PL_{ano}.csv": _PL,
        f"cda_fiim_{ano}.csv": _FIIM,
    }
    membros.update(extra)
    return _zip(raw / HIST / f"{HIST}_{ano}@{carimbo}.zip", membros)


def _converter(raw: Path, lake_dir: Path, dataset: str = HIST):
    res = converter.convert(raw, lake_dir, datasets=[dataset])
    return res, lake_dir / SOURCE_ID / dataset


def test_anual_vai_para_ano_sem_mes(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _anual(raw)
    res, dataset_dir = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    assert (res.converted, res.skipped) == (3, 0)
    # só a partição ``ano=``: nenhuma pasta ``mes=``
    assert sorted(p.name for p in dataset_dir.glob("ano=*")) == ["ano=2021"]
    assert not list(dataset_dir.rglob("mes=*"))
    nomes = sorted(p.name for p in (dataset_dir / "ano=2021").glob("*.parquet"))
    assert nomes == [
        f"{HIST}_2021__cda_fi_blc_1_2021.parquet",
        f"{HIST}_2021__cda_fi_pl_2021.parquet",
        f"{HIST}_2021__cda_fiim_2021.parquet",
    ]
    descritor = (dataset_dir / "_dataset.json").read_text(encoding="utf-8")
    assert '"partition_keys": [\n    "ano"\n  ]' in descritor
    blc1 = pl.read_parquet(dataset_dir / "ano=2021" / nomes[0])
    assert blc1.height == 2
    # códigos como texto, sem perder o zero à esquerda
    assert blc1["CPF_CNPJ_EMISSOR"].to_list() == ["00012345678", "12345678000190"]
    assert blc1.schema["CPF_CNPJ_EMISSOR"] == pl.String
    assert blc1.schema["CNPJ_FUNDO"] == pl.String
    assert blc1.schema["CD_ISIN"] == pl.String


def test_anos_ficam_em_particoes_separadas(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _anual(raw, 2021)
    _anual(raw, 2022)
    res, dataset_dir = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    assert res.converted == 6
    assert sorted(p.name for p in dataset_dir.glob("ano=*")) == ["ano=2021", "ano=2022"]
    lazy = pl.scan_parquet(
        dataset_dir / "ano=*" / f"*{'cda_fi_pl'}*.parquet", hive_partitioning=True
    )
    assert sorted(lazy.select("ano").unique().collect()["ano"].to_list()) == [
        2021,
        2022,
    ]


@pytest.mark.parametrize("codificacao", ["utf-8", "latin-1"])
def test_tipos_e_valores_iguais_aos_do_fi_cda_mensal(
    tmp_path: Path, codificacao: str
) -> None:
    """O mesmo CSV sai com as mesmas colunas, tipos e valores nos dois datasets."""
    raw = tmp_path / "raw"
    corpo = _BLC_1.encode(codificacao)
    _zip(
        raw / HIST / f"{HIST}_2021@20261215.zip",
        {"cda_fi_BLC_1_2021.csv": corpo, "cda_fi_PL_2021.csv": _PL.encode(codificacao)},
    )
    _zip(
        raw / "fi-cda" / "cda_fi_2023-01@20261215.zip",
        {
            "cda_fi_BLC_1_202301.csv": corpo,
            "cda_fi_PL_202301.csv": _PL.encode(codificacao),
        },
    )
    lake_dir = tmp_path / "lake"
    for dataset in (HIST, "fi-cda"):
        res, _ = _converter(raw, lake_dir, dataset)
        assert not res.errors, res.errors
    anual = lake_dir / SOURCE_ID / HIST / "ano=2021"
    mensal = lake_dir / SOURCE_ID / "fi-cda" / "ano=2023" / "mes=01"
    for tabela in ("cda_fi_blc_1", "cda_fi_pl"):
        a = pl.read_parquet(next(anual.glob(f"*__{tabela}_2021.parquet")))
        m = pl.read_parquet(next(mensal.glob(f"*__{tabela}_202301.parquet")))
        assert a.schema == m.schema
        assert a.equals(m)
    # a acentuação sobrevive à troca de encoding
    blc1 = pl.read_parquet(next(anual.glob("*__cda_fi_blc_1_2021.parquet")))
    assert blc1["TP_APLIC"].to_list() == ["Títulos Públicos"] * 2


def test_regras_de_tipo_do_fi_cda_valem_para_o_historico(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    cabecalho = ["CNPJ_FUNDO", "QT_POS_FINAL", "VL_MERC_POS_FINAL"]
    assert tipo_overrides(HIST, cabecalho) == tipo_overrides("fi-cda", cabecalho)
    # uma regra nova do fi-cda é herdada pelo histórico
    regra = RegraDeTipo(__import__("re").compile(r"(QT|VL)_[A-Z_]+"), pl.Float64)
    monkeypatch.setitem(TIPOS_POR_DATASET, "fi-cda", (regra,))
    esperado = {"QT_POS_FINAL": pl.Float64, "VL_MERC_POS_FINAL": pl.Float64}
    assert tipo_overrides("fi-cda", cabecalho) == esperado
    assert tipo_overrides(HIST, cabecalho) == esperado
    assert tipo_overrides("cia-cad", cabecalho) == {}


def test_nao_extrai_o_zip_inteiro(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """O anual é lido membro a membro: ``decompress_archive`` nunca é chamado."""

    def _proibido(*_a, **_k):
        raise AssertionError("extraiu o ZIP inteiro")

    monkeypatch.setattr(lake, "decompress_archive", _proibido)
    raw = tmp_path / "raw"
    _anual(raw)
    res, _ = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    assert res.converted == 3


def test_segunda_rodada_pula_sem_extrair(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw"
    _anual(raw)
    res, _ = _converter(raw, tmp_path / "lake")
    assert res.converted == 3
    extraidos: list[str] = []
    original = lake._extrair_membro_utf8

    def _conta(zf, info, destino):
        extraidos.append(info.filename)
        return original(zf, info, destino)

    monkeypatch.setattr(lake, "_extrair_membro_utf8", _conta)
    res, _ = _converter(raw, tmp_path / "lake")
    assert (res.converted, res.skipped, res.errors) == (0, 3, [])
    assert extraidos == []


def test_retificacao_reconverte_e_poda_membro_removido(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _anual(raw, carimbo="20261215")
    _, dataset_dir = _converter(raw, tmp_path / "lake")
    pl_pq = dataset_dir / "ano=2021" / f"{HIST}_2021__cda_fi_pl_2021.parquet"
    assert pl_pq.exists()
    # a CVM reenvia o ano sem o membro PL e com uma linha a mais no bloco 1
    _zip(
        raw / HIST / f"{HIST}_2021@20261216.zip",
        {
            "cda_fi_BLC_1_2021.csv": _BLC_1
            + "FI;22.222.222/0001-22;FUNDO TRÊS;2021-01-31;X;1.0;2.0;;;1;1\n",
            "cda_fiim_2021.csv": _FIIM,
        },
    )
    res, _ = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    assert not pl_pq.exists()
    blc1 = pl.read_parquet(
        dataset_dir / "ano=2021" / f"{HIST}_2021__cda_fi_blc_1_2021.parquet"
    )
    # o carimbo novo tem outro sha256: o arquivo é reconvertido
    assert blc1.height == 3


def test_aspas_no_texto_e_linha_com_ponto_e_virgula_a_mais(tmp_path: Path) -> None:
    """Aspas soltas e ``;`` no texto saem como no mensal, sem perder linhas."""
    aspas = (
        "TP_FUNDO;CNPJ_FUNDO;DENOM_SOCIAL;VL_PATRIM_LIQ\n"
        'FI;00.000.000/0001-91;FUNDO "ALFA;10.5\n'
        "FI;11.111.111/0001-11;FUNDO BETA;20.5\n"
    )
    raw = tmp_path / "raw"
    _anual(raw, **{"cda_fi_BLC_9_2021.csv": aspas})
    mal_formado = (
        "TP_FUNDO;CNPJ_FUNDO;DENOM_SOCIAL;VL_PATRIM_LIQ\n"
        "FI;00.000.000/0001-91;FUNDO A;10.5\n"
        "FI;11.111.111/0001-11;FUNDO B; SERIE 1;20.5\n"
        "FI;22.222.222/0001-22;FUNDO C;30.5\n"
    )
    _anual(raw, 2022, **{"cda_fi_BLC_9_2022.csv": mal_formado})
    res, dataset_dir = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    a = pl.read_parquet(
        dataset_dir / "ano=2021" / f"{HIST}_2021__cda_fi_blc_9_2021.parquet"
    )
    assert a["DENOM_SOCIAL"].to_list() == ['FUNDO "ALFA', "FUNDO BETA"]
    b = pl.read_parquet(
        dataset_dir / "ano=2022" / f"{HIST}_2022__cda_fi_blc_9_2022.parquet"
    )
    assert b.height == 3
    # a linha com campo a mais é reparada (o ``;`` fica num campo de texto), não
    # descartada: nenhum valor se perde
    assert b["VL_PATRIM_LIQ"].to_list() == [10.5, 20.5, 30.5]
    linha = b.row(1)
    assert any(";" in str(v) for v in linha)
    assert "FUNDO B" in "".join(map(str, linha)) and "SERIE 1" in "".join(
        map(str, linha)
    )


def test_membro_ruim_nao_derruba_os_outros(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _anual(raw, **{"cda_fi_BLC_9_2021.csv": ""})
    res, dataset_dir = _converter(raw, tmp_path / "lake")
    assert res.converted == 3
    assert len(res.errors) == 1
    assert "cda_fi_BLC_9_2021.csv" in res.errors[0]
    assert (dataset_dir / "ano=2021" / f"{HIST}_2021__cda_fi_pl_2021.parquet").exists()
    # com erro, nada é podado e o ZIP é reaberto na rodada seguinte
    res, _ = _converter(raw, tmp_path / "lake")
    assert (res.converted, res.skipped) == (0, 3)
    assert len(res.errors) == 1


def test_zip_sem_csv_e_erro_e_zip_vazio_e_pulado(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _zip(raw / HIST / f"{HIST}_2021@20261215.zip", {"LEIAME.txt": "x"})
    res, _ = _converter(raw, tmp_path / "lake")
    assert res.converted == 0
    assert len(res.errors) == 1 and "nenhum CSV" in res.errors[0]
    _zip(raw / HIST / f"{HIST}_2022@20261215.zip", {})
    res, _ = _converter(raw, tmp_path / "lake2")
    assert res.skipped == 1


def test_resolve_group_prefere_o_nome_mais_longo(tmp_path: Path) -> None:
    assert resolve_group(Path(f"{HIST}_2021@20261215.zip")) == HIST
    assert resolve_group(Path("fi-cda_2023-01@20261215.zip")) == "fi-cda"
    assert resolve_group(Path(f"raw/{HIST}/qualquer@1.zip")) == HIST
    assert HIST in converter.datasets()


def _mal_formado_grande() -> str:
    """CSV com uma linha de ``;`` a mais, que só a leitura em memória repara."""
    return (
        "TP_FUNDO;CNPJ_FUNDO;DENOM_SOCIAL;VL_PATRIM_LIQ\n"
        "FI;00.000.000/0001-91;FUNDO A;10.5\n"
        "FI;11.111.111/0001-11;FUNDO B; SERIE 1;20.5\n"
    )


def test_fallback_em_memoria_so_ate_o_limite(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Acima do limite, o membro vira erro em vez de ser lido inteiro na memória."""
    monkeypatch.setattr(lake, "LIMITE_LEITURA_EM_MEMORIA", 50)
    raw = tmp_path / "raw"
    _anual(raw, **{"cda_fi_BLC_9_2021.csv": _mal_formado_grande()})
    res, dataset_dir = _converter(raw, tmp_path / "lake")
    assert res.converted == 3  # os outros membros não são afetados
    assert len(res.errors) == 1
    assert "cda_fi_BLC_9_2021.csv" in res.errors[0]
    assert "acima do limite" in res.errors[0]
    assert not list(dataset_dir.rglob("*blc_9*"))


def test_fallback_em_memoria_abaixo_do_limite_repara(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _anual(raw, **{"cda_fi_BLC_9_2021.csv": _mal_formado_grande()})
    res, dataset_dir = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    blc9 = pl.read_parquet(
        dataset_dir / "ano=2021" / f"{HIST}_2021__cda_fi_blc_9_2021.parquet"
    )
    assert blc9.height == 2


def _revisao_gravada(parquet: Path) -> int:
    import pyarrow.parquet as pq

    meta = pq.read_metadata(parquet).metadata or {}
    return int(meta.get(b"quantilica.converter_revision", b"0"))


def test_historico_acompanha_a_revisao_do_fi_cda(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Subir a revisão do ``fi-cda`` reconverte também o histórico, sem ``force``."""
    raw = tmp_path / "raw"
    _anual(raw)
    alvo = tmp_path / "lake" / SOURCE_ID / HIST / "ano=2021"
    pl_pq = alvo / f"{HIST}_2021__cda_fi_pl_2021.parquet"
    monkeypatch.setitem(lake.REVISAO_DO_CONVERSOR, "fi-cda", 3)
    res, _ = _converter(raw, tmp_path / "lake")
    assert res.converted == 3
    assert _revisao_gravada(pl_pq) == 3
    # sem mudança: nada a fazer
    res, _ = _converter(raw, tmp_path / "lake")
    assert (res.converted, res.skipped) == (0, 3)
    # a revisão do fi-cda sobe: o histórico reconverte sozinho
    monkeypatch.setitem(lake.REVISAO_DO_CONVERSOR, "fi-cda", 4)
    res, _ = _converter(raw, tmp_path / "lake")
    assert (res.converted, res.errors) == (3, [])
    assert _revisao_gravada(pl_pq) == 4


def test_temporario_leva_o_nome_do_membro_e_a_pasta_do_scratch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    scratch = tmp_path / "scratch"
    monkeypatch.setenv("QUANTILICA_LAKE_SCRATCH", str(scratch))
    vistos: list[tuple[str, str, str]] = []
    original = lake._escrever_csv_em_fluxo

    def _espia(writer, zip_path, csv_path, group, **kwargs):
        vistos.append(
            (csv_path.name, csv_path.parent.name, str(csv_path.parent.parent))
        )
        return original(writer, zip_path, csv_path, group, **kwargs)

    monkeypatch.setattr(lake, "_escrever_csv_em_fluxo", _espia)
    raw = tmp_path / "raw"
    _anual(raw)
    res, _ = _converter(raw, tmp_path / "lake")
    assert not res.errors, res.errors
    assert sorted(n for n, _, _ in vistos) == [
        "cda_fi_BLC_1_2021.csv",
        "cda_fi_PL_2021.csv",
        "cda_fiim_2021.csv",
    ]
    assert all(pasta.startswith("quantilica_extract_") for _, pasta, _ in vistos)
    assert {pai for _, _, pai in vistos} == {str(scratch)}
    # nada fica para trás
    assert not list(scratch.glob("quantilica_extract_*"))


@pytest.mark.parametrize(
    ("nome", "esperado"),
    [
        ("cda_fi_BLC_1_2022.csv", "cda_fi_BLC_1_2022.csv"),
        ("dir/sub/cda_fi_PL_2022.csv", "cda_fi_PL_2022.csv"),
        ("..", "membro.csv"),
        ("../../etc/x y.csv", "x_y.csv"),
        ("", "membro.csv"),
    ],
)
def test_nome_do_temporario_e_seguro(nome: str, esperado: str) -> None:
    assert lake._nome_temporario(nome) == esperado
