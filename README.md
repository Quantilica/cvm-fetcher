# cvm-fetcher

Coletor de dados abertos da **Comissão de Valores Mobiliários (CVM)** para o
ecossistema Quantilica.

Consome o espelho determinístico `https://dados.cvm.gov.br/dados/` (Nginx
auto-index) — sem dependência da API CKAN em tempo de sincronização — e cobre
31 grupos de conjuntos de dados (36 séries de arquivos) organizados em 5 macro-domínios (macro-aliases):

| Macro-alias | Conteúdo |
|---|---|
| `cadastros` | Cias abertas, fundos de investimento (ICVM 555 / RCVM 175), intermediários, auditores, agentes autônomos, consultores, administradores de carteira e agentes fiduciários |
| `cias` | Demonstrações Financeiras Padronizadas (DFP), Informações Trimestrais (ITR), FRE, FCA, IPE e CGVN |
| `fundos` | Informe diário, CDA (carteiras; mensal desde 2023 e anual em 2021 e 2022), extratos, lâminas, perfil mensal, balancetes e controle de entregas |
| `estruturados` | FII, FIDC, FIAGRO e FIP |
| `ofertas` | Ofertas públicas de distribuição e securitização (CRI/CRA) |

## Instalação

Requer **Python >= 3.12**.

```bash
# Via CLI unificada
quantilica install cvm

# Com suporte a leitura de CSV e conversão para o lake Parquet (extra analysis)
quantilica install cvm --extra analysis

# Ou como biblioteca no seu projeto
uv add cvm-fetcher --index https://index.quantilica.com/simple/
uv add 'cvm-fetcher[analysis]' --index https://index.quantilica.com/simple/
```

## Uso

```bash
# Listar todos os grupos e datasets do catálogo
cvm-fetcher list

# Planejar (dry-run) o download dos conjuntos de fundos
cvm-fetcher sync fundos --dry-run -o /data/cvm

# Baixar apenas o grupo de demonstrações financeiras padronizadas (DFP)
cvm-fetcher sync cia-dfp

# Baixar apenas cadastros (com macro-alias)
cvm-fetcher sync cadastros

# Converter CSV/ZIP brutos para o lake Parquet Hive (requer o extra analysis)
# --lake (alias -o/--output) usa por padrão QUANTILICA_LAKE_DIR (~/.local/share/quantilica/lake)
# e grava em <lake>/cvm/<grupo>/[ano=.../][mes=.../]<arquivo>.parquet
cvm-fetcher convert -i /data/cvm --lake /data/lake
```

Comandos equivalentes via CLI do ecossistema: `quantilica cvm <comando> ...`.

## Armazenamento e proveniência

Arquivos são gravados atomicamente em `/data/cvm/{grupo}/` com carimbo temporal:

- `cad_cia_aberta@20261003.csv` (estático)
- `dfp_cia_aberta_2026@20261003.zip` (partição anual)
- `inf_diario_fi_2026-10@20261003.zip` (partição mensal)

Cada download gera um manifesto sidecar `*.manifest.json` com SHA-256, URL de
origem e data de coleta (`DownloadManifest` de `quantilica-core`).

## Arquitetura

O pacote base depende apenas de `quantilica-core` para extração HTTP, catálogo
de URLs determinísticos e manifestos de proveniência (`DownloadManifest`). Com o
extra opcional `analysis` (`quantilica-analytics` e `polars`), inclui também a
leitura de CSV (`cvm_fetcher.reader`) e a conversão para o lake Parquet no
layout Hive (`cvm_fetcher.lake`, registrada no entry point `quantilica.lake`).

## Desenvolvimento

```bash
uv sync --all-packages
uv run --package cvm-fetcher pytest cvm-fetcher/tests/ -v
uv run ruff check cvm-fetcher/
uv run ruff format --check cvm-fetcher/
```

## Documentação dos dados

O que cada dataset contém, de onde vem, como chega ao lake e os cuidados de uso: [docs/README.md](docs/README.md).

## Licença

MIT — consulte [LICENSE](LICENSE).
