# cvm-fetcher

Coletor de dados abertos da **Comissão de Valores Mobiliários (CVM)** para o
ecossistema Quantilica.

Consome o espelho determinístico `https://dados.cvm.gov.br/dados/` (Nginx
auto-index) — sem dependência da API CKAN em tempo de sincronização — e cobre
56 grupos de conjuntos de dados (61 séries de arquivos) organizados em 7 macro-domínios (macro-aliases):

| Macro-alias | Conteúdo |
|---|---|
| `cadastros` | Cias abertas, fundos de investimento (ICVM 555 / RCVM 175), intermediários, auditores, agentes autônomos, consultores, administradores de carteira, agentes fiduciários, administradores de FII, companhias estrangeiras e incentivadas, coordenadores de ofertas, plataformas de crowdfunding, emissores de CEPAC, representantes de investidores não residentes, atos declaratórios e o cadastro geral de pessoas da CVM |
| `cias` | Demonstrações Financeiras Padronizadas (DFP), Informações Trimestrais (ITR), FRE, FCA, IPE e CGVN, valores mobiliários negociados e detidos por administradores (VLMO) e programas de recompra de ações |
| `fundos` | Informe diário (mensal desde 2021 e anual de 2000 a 2020), CDA (carteiras; mensal desde 2023 e anual de 2005 a 2022), extratos (anuais e o vigente), lâminas (desde 2014), perfil mensal, balancetes (desde 2005) e controle de entregas (anuais de 2021 a 2024 e mensais desde 2025), documentos eventuais e o formulário de informações complementares (2018-2019) |
| `estruturados` | FII, FIDC (mensal desde 2025 e anual de 2013 a 2024), FIAGRO e FIP |
| `ofertas` | Ofertas públicas de distribuição e securitização (CRI, CRA e outros títulos) |
| `fie` | Fundos estruturados da pasta `FIE`: balancete (mensal desde 2024 e anual de 2005 a 2023), balanço semestral (2005 a 2020) e medidas mensais (patrimônio líquido e cotistas, desde 2017) |
| `processo` | Processos administrativos sancionadores e processos administrativos públicos, com acusados e interessados |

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

# Descobrir diretórios e arquivos que a CVM publica e o catálogo não conhece
# (só lê o índice do portal; sai 2 se não puder lê-lo; CSV solto de um período cujo
# ZIP está na pasta aparece como "CSV SOLTO" e não conta como novidade)
cvm-fetcher discover
cvm-fetcher discover --json --fail-on-change
```

Comandos equivalentes via CLI do ecossistema: `quantilica cvm <comando> ...`.

## Armazenamento e proveniência

Arquivos são gravados atomicamente em `/data/cvm/{grupo}/` com carimbo temporal:

- `cad_cia_aberta@20261003.csv` (estático)
- `dfp_cia_aberta_2026@20261003.zip` (partição anual)
- `inf_diario_fi_2026-10@20261003.zip` (partição mensal)

Cada download gera um manifesto sidecar `*.manifest.json` com SHA-256, URL de
origem e data de coleta (`DownloadManifest` de `quantilica-core`).

O carimbo é a data de modificação (`Last-Modified`) do arquivo que foi baixado,
lida na resposta do próprio download, não a de uma consulta anterior. A CVM
regrava os ZIPs por cima, às vezes mais de uma vez no mesmo dia, e o bruto é
append-only: um arquivo existente nunca é sobrescrito com conteúdo diferente. A
edição nova de um nome já ocupado vai ao lado, com carimbo de hora
(`inf_diario_fi_2026-11@20261222T151000.zip`); com o mesmo conteúdo nada é
regravado. A conversão para o lake escolhe a edição mais recente de cada arquivo
(a com hora vale mais que a do mesmo dia sem hora). Isso pede `quantilica-core` e
`quantilica-cli` com `stamp_from_response`. Uma edição servida com data anterior à da
versão que o disco já tem (réplica defasada da CVM) não é gravada e o log avisa; é o
único caso em que uma republicação real com data para trás no mesmo dia não é guardada. Um CSV truncado no disco não é detectado pelo formato (só o ZIP é): o
bruto não é substituído, a cópia boa vai ao lado, com hora, e passa a ser a vigente.

## Lake tipado (contrato de colunas)

Com o extra `analysis`, `cvm-fetcher convert` grava Parquet **tipado** (`quantilica.schema_version` 2). Cada um dos 56 datasets tem um contrato de colunas, o arquivo `contratos/<dataset_id>.columns.toml` empacotado com o fetcher, que é a fonte única de nomes e tipos: o nome da coluna no lake (por extenso, sem os prefixos crípticos da fonte: `CD_CVM` vira `codigo_cvm`, `DT_COMPTC` vira `data_competencia`, `VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`), o cabeçalho (ou os cabeçalhos, quando a CVM renomeou a coluna entre eras) no CSV, o tipo, o formato da data, os marcadores que viram nulo, a descrição e a unidade que alimentam a documentação. O conversor o lê por `cvm_fetcher.lake.contrato(dataset_id)` e o aplica ao CSV lido como texto; o rodapé de cada Parquet registra `quantilica.schema_version`, `quantilica.contract.version` e a contagem de valores que viraram nulo por falha de conversão (`quantilica.cast_nulls`).

- Um dataset reúne várias tabelas (um CSV por tabela dentro do ZIP). O contrato é a **união** das colunas das tabelas, e o Parquet de cada tabela traz todas: as que a tabela não tem ficam nulas e são listadas em `quantilica.missing_columns`. A descrição de cada coluna diz em que tabelas ela existe.
- Datas viram `date` (`AAAA-MM-DD`), valores monetários e quantidades com casas decimais viram `decimal(p,s)` (o valor da fonte, sem aplicar a escala: `cia-dfp` e `cia-itr` trazem `escala_moeda` `MIL` ou `UNIDADE`), taxas e percentuais viram `float64`, sinalizadores `S`/`N` viram `bool`, e códigos e identificadores (CNPJ, CPF, CEP, telefone, ISIN, código CVM) ficam texto. CNPJ, CPF e CEP saem **só com dígitos** (`limpeza = "digitos"` no contrato, com `tamanho` 14, 11 e 8; o zero à esquerda que a fonte perde é reposto) nas colunas consistentes; as colunas que misturam CPF, CNPJ e texto (`cpf_cnpj_*`, cedentes e devedores de securitização, prestadores do FII anual) ficam **como a fonte publica**.
- A coluna que a CVM renomeou entre eras é uma coluna só (`CNPJ_FUNDO` e `CNPJ_FUNDO_CLASSE` viram `cnpj`; `TP_FUNDO` e `TP_FUNDO_CLASSE`, `tipo_fundo_classe`).
- Uma coluna do CSV que o contrato **não declara faz a conversão do arquivo falhar**, com o nome da coluna na mensagem: declare-a no contrato (e suba `contract_version`) antes de reconverter. Um valor que não converte vira nulo até 0,1% das linhas do arquivo e, acima disso, derruba o arquivo.
- Mudar o contrato (versão ou conteúdo) faz o próximo `convert` reconverter os arquivos, sem `--force`. Um lake gerado por versões anteriores, em texto e com os cabeçalhos da fonte, só passa ao layout novo na reconstrução do lake a partir do bruto.

## Arquitetura

O pacote base depende apenas de `quantilica-core` para extração HTTP, catálogo
de URLs determinísticos e manifestos de proveniência (`DownloadManifest`). Com o
extra opcional `analysis` (`quantilica-analytics` e `polars`), inclui também a
leitura de CSV (`cvm_fetcher.reader`) e a conversão para o lake Parquet no
layout Hive (`cvm_fetcher.lake`, registrada no entry point `quantilica.lake`), guiada
pelos contratos de colunas de `cvm_fetcher/contratos/`.

## Desenvolvimento

```bash
uv sync --all-packages
uv run --package cvm-fetcher pytest cvm-fetcher/tests/ -v
uv run ruff check cvm-fetcher/
uv run ruff format --check cvm-fetcher/
```

## Documentação dos dados

O que cada dataset contém, de onde vem, como chega ao lake e os cuidados de uso: [docs/README.md](docs/README.md).

### Dado pessoal

Alguns conjuntos trazem dado pessoal que a própria CVM publica: nomes de pessoas físicas (administradores, diretores, sócios, responsáveis, acusados e interessados em processos), e-mail, telefone e, em casos pontuais, CPF. O fetcher e a conversão para o lake **espelham a fonte como ela é, sem mascarar nem remover** esses campos. As colunas de cada dataset que têm dado pessoal estão listadas no campo `dados_pessoais` da ficha em `docs/datasets/<dataset>.md`; quem reutiliza os dados responde pelo tratamento adequado deles (por exemplo, nos termos da LGPD).

## Licença

MIT — consulte [LICENSE](LICENSE).
