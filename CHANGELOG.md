# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Unreleased]

### Corrigido

- `lake`: colunas de CEP, DDD, DDI, telefone, fax e CPF saem sempre como texto (`String`), em todos os datasets. Antes, o tipo era inferido de cada CSV: `CEP`, `DDD_*`, `TEL*`, `FAX*` viravam inteiro e perdiam o zero à esquerda em `adm-cart-cad`, `agente-auton-cad`, `agente-fiduc-cad`, `auditor-cad`, `consultor-cad`, `intermed-cad`, `cia-cad`, `cia-fca`, `cia-fre` e `fi-lamina` (`TEL_SAC`); `CPF` variava entre inteiro e texto em `fii-inf-anual` (e `CPF_Auditor` e `CPF_Responsavel_Tecnico` eram inteiros em `cia-fre`). O valor é o que a fonte publica, sem preenchimento: um CEP que a CVM grava sem o zero continua sem ele. **Reconverta** esses dez datasets e `fii-inf-anual`.
- `lake`: `fip-inf` fixa o tipo das 46 colunas numéricas (`QT_*`, `VL_*`, `NR_*`, `PR_*`) em `Float64`. Antes, a coluna toda vazia num arquivo saía como texto e nos outros como decimal ou inteiro (45 colunas com tipo diferente entre os Parquet). Se um arquivo trouxer texto numa coluna fixada, o conversor avisa e lê aquele arquivo com o tipo inferido, sem falhar. **Reconverta `fip-inf`**. Os tipos fixos por dataset ficam em `cvm_fetcher.tipos.TIPOS_POR_DATASET`.
- `lake`: o ZIP da fonte sem arquivo nenhum (22 bytes, só o registro de fim; a CVM publicou assim o de `ofertas` em 2026-11-14) deixa de ser erro de conversão. O ZIP é pulado com aviso, nada é gravado nem podado, e o próximo ZIP com conteúdo reconverte o dataset. Um ZIP corrompido continua sendo erro.
- `docs`: as páginas e os esquemas de `adm-cart-cad`, `agente-auton-cad`, `agente-fiduc-cad`, `auditor-cad`, `consultor-cad`, `intermed-cad`, `cia-cad`, `cia-fca`, `cia-fre`, `fi-lamina`, `fii-inf-anual` e `fip-inf` passam a descrever os tipos fixos acima (CEP, DDD, telefone e CPF como texto; colunas numéricas de `fip-inf` como decimal).
- `docs`: a página e o esquema de `ofertas` passam a descrever as três tabelas do ZIP (158 colunas), conferidos contra uma conversão da cópia de 2026-12-14; `oferta_plataforma_crowdfunding` (2.626 linhas, 30 colunas) entra com dicionário, unidades e cuidados de uso.
- `ofertas`: o ZIP passou a trazer três CSV (`oferta_distribuicao`, `oferta_resolucao_160` e `oferta_plataforma_crowdfunding`, este novo). O conversor já gravava todos os membros do ZIP; a mudança é coberta por teste. **Reconverta `ofertas`** para ganhar o Parquet de `oferta_plataforma_crowdfunding`.

## [0.6.2] - 2026-12-09

### Corrigido

- `docs`: a página do dataset `ofertas` passa de `so-bruto` a `convertido`. A página anterior foi escrita a partir de uma cópia vazia do ZIP da fonte (publicada só em 2026-11-14); agora traz o esquema de referência (`ofertas.schema.json`, 140 colunas em dois Parquet de leiautes diferentes, com 7 colunas em comum), o dicionário conferido contra os cabeçalhos, as unidades de medida e os cuidados de uso (sem chave única em `oferta_distribuicao`, linhas repetidas, datas e valores fora do possível, grafias diferentes entre as tabelas).

## [0.6.1] - 2026-12-01

### Corrigido

- `lake`: quando a CVM retifica um ZIP e a nova versão deixa de conter um membro, os Parquets desse membro (que ficavam órfãos na partição) são removidos, tanto na conversão quanto no caminho em que o ZIP já está em dia.

## [0.6.1] - 2026-12-01

### Corrigido

- `lake`: quando a CVM retifica um ZIP e a nova versão deixa de conter um membro, os Parquets desse membro (que ficavam órfãos na partição) são removidos, tanto na conversão quanto no caminho em que o ZIP já está em dia.

## [0.6.0] - 2026-11-28

### Corrigido

- `catalog`: a virada de ano (e de mês) não gera mais 404 e saída 3 diários até a CVM publicar. O catálogo gera o arquivo do período corrente antes da primeira entrega (`dfp_cia_aberta_2027.zip`, `inf_mensal_fii_2027.zip`, `inf_diario_fi_202701.zip` em 1º de janeiro), e o espelho responde 404 até lá. Essas entradas passam a levar `pending_publication` (`DatasetEntry.pending_publication`, enviada ao host só quando verdadeira), e o `sync` do host trata o 404 delas como "ainda não publicado": pula, sem erro e sem afetar o código de saída (no `--dry-run`/`check`, motivo `pending-publication`).
- A marca vale só durante uma folga documentada em `_catalog_base.py`; passada a folga, o 404 volta a ser erro (nome presumido errado não vira silêncio eterno). Folgas por família, a partir da primeira entrega medida de cada uma: anual, 150 dias desde 1º de janeiro (~31/05; FCA, FRE, CGVN, ITR e os demais); DFP, 180 dias (a primeira entrega cai em maio só por poucas companhias com exercício em fevereiro); FII anual, 260 dias (o arquivo só aparece em meados de agosto); FIP quadrimestral, 230 dias; mensal (informes publicados depois do mês), o mês inteiro e mais 15 dias depois do último dia dele; informe diário (`fi-inf-diario`), 7 dias desde o 1º dia do mês. As folgas são estimativas (prazos regulatórios e entregas observadas): ajuste as constantes se a CVM publicar mais cedo ou mais tarde. Em DFP, ITR, CGVN, FII e securitização o ano do arquivo é o de referência/competência; em FCA, FRE e IPE, o de entrega.
- `catalog`: as entradas dos domínios `cias`, `fundos`, `estruturados` e `mercado` passam a ser montadas na listagem (e guardadas por dia), não na importação do módulo: um processo que atravessa a meia-noite não fica com o período corrente e as marcas do dia anterior.
- `annual_datasets` e `monthly_datasets` ganham `pending_grace_days` (e `pending_anchor` no mensal) e `today` (só para testes).

### Alterado

- Requer `quantilica-cli>=0.30.0` como host (primeira versão que reconhece `pending_publication`); antes dela, a marca é ignorada e o 404 continua sendo erro.

## [0.5.1] - 2026-11-19

### Alterado

- CI e infraestrutura alinhados ao template (fetcher-template v0.2.1).

### Corrigido

- `lake`: o build sem mudança não lê mais o bruto. Antes de ler o CSV (e de detectar seu cabeçalho) ou de extrair o ZIP, confere no rodapé do Parquet se o arquivo já está em dia e, estando, só conta `skipped`. No ZIP, os membros em dia são localizados pelos Parquets da partição gravados a partir dele, sem abrir o ZIP. Mesma contagem de `converted`/`skipped`/`errors`; `force` e bruto novo seguem convertendo.
- `lake`: um ZIP só é dado por completo (pulo sem abri-lo) quando todas as suas saídas, declaradas ao lake antes da primeira gravação (`origin_outputs`), existem com o sha256 atual (`LakeWriter.origin_complete`) e a partição do nome é a das saídas. Uma conversão interrompida ou um membro que falhou deixa de virar pulo permanente: o ZIP é reaberto e só o que falta é gravado, sem reler o CSV dos membros em dia; erros de membro seguem aparecendo a cada build. Lake gravado sem a declaração reconverte uma vez. `skipped` de um ZIP em dia conta as saídas (chaves distintas). Exige `quantilica-analytics>=0.15.0`.
- `lake`: mudança no código que deriva chaves, partições ou o filtro de membros dos ZIPs passa a ser detectada pelo pulo. A constante `LAKE_LAYOUT_REVISION` (começa em 1; incremente SÓ quando mudar como chaves, partições ou o filtro de membros são derivados) é gravada no rodapé dos Parquets de ZIP (`quantilica.converter`, agora `cvm-fetcher layout-<revisão>` em vez da versão do pacote) e conferida antes do pulo: com outra revisão no lake o ZIP é reaberto e regravado; a versão do pacote não reconverte. A reconversão não apaga as saídas de chaves antigas. Lake gravado com a tag anterior reconverte os ZIPs uma vez.

## [0.5.0] - 2026-11-16
### Adicionado
- Testes: identidade do registro conferida.
- Documentação dos dados em `docs/`, conforme a norma de documentação dos dados: página da fonte, página e esquema de referência para cada um dos 31 datasets, com o dicionário de todas as variáveis a partir dos arquivos `META` da CVM. Um teste a verifica.

### Corrigido
- CI: o pyproject declara o PyPI antes do índice Quantilica (`[[tool.uv.index]]`), e o workflow perde `--index` e `--index-strategy`. Com a estratégia padrão `first-index`, o `uv sync` só consulta o índice para o que não está no PyPI (`quantilica-analytics`) e deixa de receber o 503 intermitente que o GitHub Pages devolve a caminhos inexistentes.
- `lake`: a detecção de cabeçalho para leitura de CNPJ/ISIN/códigos CVM como texto registra em log (`warning`) quando falha, em vez de engolir o erro em silêncio. Sem mudança de comportamento.

## [0.4.0] - 2026-11-14

### Adicionado
- O fetcher declara os fatos da fonte (`FetcherInfo`: id canônico, apelidos, órgão, licença, página e cadência) para o registro de fetchers da Quantilica.

### Alterado
- Requer `quantilica-core>=0.19.0` (e `quantilica-cli>=0.17.0` como host).
- `FetcherInfo.licenca` passa a declarar a licença da fonte: ODbL (evidência: https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp).

## [0.3.1] - 2026-11-04

### Corrigido
- Sem o extra `analysis`, o comando `convert` termina com código 1 e a instrução de instalação (`quantilica install cvm --extra analysis`), sem traceback.

### Alterado
- O diretório de saída padrão (`/data/cvm`) passa a ser declarado explicitamente no plugin; o valor não muda.
- A leitura dos CSVs com colunas de código (CNPJ, ISIN, código CVM) fica em uma única função, sem mudança no resultado do lake.

## [0.3.0] - 2026-11-04

### Corrigido
- Política de frescor volta a F1 (`HEAD_OR_MANIFEST`): `REMOTE_ONLY` (F3, para fontes sem validadores) causava re-download diário de fontes com Last-Modified/ETag, porque descartava o Last-Modified e o nome do arquivo caía em `@hoje`.
- A conversão para o lake pula o arquivo bruto que já está lá: com vários arquivos do mesmo dado guardados em datas diferentes (`cad_adm_cart@20261027.zip`, `@20261028.zip`...), só o mais recente é convertido e os anteriores contam como pulados. Antes, cada um sobrescrevia o anterior no lake e a execução seguinte reconvertia todos os cadastros e parte das séries mensais.
- ZIPs com vários CSVs (os cadastros, a CDA e outros) agora levam todos os CSVs ao lake; antes só o primeiro era convertido e os demais eram ignorados em silêncio.
- `read_csv_smart` lê CSVs com linhas de campos a mais, em que um `;` digitado dentro de um texto livre, sem aspas, criava uma coluna extra e a conversão falhava com "found more fields than defined in 'Schema'" (caso do `securit-cra`: o campo `CNPJ` do cedente/devedor de CRA traz texto como `Ata da Assembleia (27052026, 04052026); Sumário da`). O `;` volta para o campo a que pertence, nenhuma linha é descartada e um aviso informa a quantidade e os números das linhas reparadas.
- Dependência `quantilica-core` atualizada para `>=0.15.0`, que traz a escolha da versão vigente do arquivo bruto.

### Alterado
- Exige `quantilica-core>=0.16.0`.

## [0.2.1] - 2026-10-29

### Corrigido
- `read_csv_smart` relê sem tratar aspas os CSVs em que elas fazem parte do texto
  ("Spin-off" da Contax, no Assunto do IPE); antes, cerca de 250 arquivos falhavam com
  "could not parse" ou "CSV malformed".
- `read_csv_smart` infere o esquema a partir do arquivo inteiro: na CDA de fundos,
  `CD_SELIC` é numérico nas primeiras linhas e traz texto ("PDD") mais adiante.

## [0.2.0] - 2026-10-27

### Adicionado
- Módulo `cvm_fetcher.lake` e entry point `quantilica.lake`: conversão direta dos arquivos abertos da CVM (CSV e ZIP) para o lake Parquet particionado no formato Hive (`ano=/mes=` para séries mensais/diárias de fundos, `ano=` para anuais e sem partição para cadastros estáticos).
- Comandos CLI `convert` e `pipeline` integrados via SDK do `FetcherApp`, com suporte a `--lake`, `--dataset` e `--force`.
- Extra `analysis` atualizado para `quantilica-analytics>=0.5.0`.
- Dependência `quantilica-core` atualizada para `>=0.13.0`, primeira versão com o contrato do lake.

## [0.1.1] - 2026-10-20

### Corrigido
- Testes com fake HTTP isolado (`transport`, `emulate_browser` e `__exit__`).
- Compatibilidade de testes de storage em ambiente Windows.
- `.gitignore`: cabeçalho do bloco de IA de volta ao canônico `# Claude`.
- `plugin.py` (`cmd_convert`): comentário documentando que o `ImportError`
  de polars/analysis é tratado pelo SDK (`command_convert`); sem mudança de
  comportamento.

### Alterado

- `cli.py` protege o import do plugin; sem o host a CLI standalone sai com
  código 1 e orienta `quantilica install cvm`.
- `analysis`: extração de `reader` e `wrangling` do plugin, com metadados canônicos de proveniência Parquet.
- Dependências atualizadas: `quantilica-core>=0.12.0` e `quantilica-analytics>=0.4.0`.

## [0.1.0] - 2026-10-04

Primeira release do `cvm-fetcher`. Catálogo determinístico sobre o espelho
`https://dados.cvm.gov.br/dados/`, CLI dupla (standalone + plugin do
`quantilica-cli`) e conversão para Parquet.

### Adicionado
- Catálogo modular de 5 macro-domínios da CVM: `cadastros`, `cias`, `fundos`,
  `estruturados` e `mercado`, com resolução por grupo, alias e macro-alias.
- `catalog.list_canonical_datasets(grupo)`: entradas de um id canônico sem
  expansão de alias — para hooks que já receberam o grupo resolvido.
- CLI dupla canônica: `plugin.py` (Typer via `FetcherApp` do `quantilica.cli.sdk`)
  e `cli.py` standalone fina, com comandos `sync` (concorrente, `--dry-run`,
  filtros de grupo/ano/mês), `list` e `convert` (Parquet via extra `analysis`).
- Armazenamento com carimbos temporais (`{slug}@{YYYYMMDD}.{ext}`,
  `{slug}_{particao}@{YYYYMMDD}.{ext}`) e layout `{raiz}/{grupo}/{arquivo}`.
- Cliente HTTP `CvmClient` sobre o espelho determinístico
  `https://dados.cvm.gov.br/dados/` com gravação atômica e manifesto sidecar
  SHA-256 (`DownloadManifest` de `quantilica-core`).

### Corrigido
- Testes com fake HTTP isolado (`transport`, `emulate_browser` e `__exit__`).
- Compatibilidade de testes de storage em ambiente Windows.
- `sync` total não planeja mais 33 arquivos duplicados: o hook do SDK consultava
  o catálogo reexpandindo o macro-alias `ofertas` (que também é grupo canônico),
  duplicando `securit-cra` (2×) e `securit-cri` (2×).
- Informe trimestral de FIP encerra em 2023 — a série foi descontinuada e
  substituída pela quadrimestral a partir de 2024, o que gerava 3 URLs com
  HTTP 404 permanente.
- Filtro de meses da série mensal passa a valer só no ano de estreia: o
  recorte de estreia do FIAGRO (2025-05) não omite mais janeiro–abril de 2027+
  (`_catalog_base.monthly_datasets`).
