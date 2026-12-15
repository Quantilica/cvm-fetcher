---
dataset:
  id: fi-cda-historico
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Composição e Diversificação das Aplicações, histórico anual (CVM)"
  resumo: "Composição e Diversificação das Aplicações (CDA) dos fundos de investimento nos arquivos anuais que a CVM publica para os anos anteriores a 2023 (aqui, 2021 e 2022): as posições de cada fundo por bloco de ativo, em 10 tabelas, no mesmo leiaute do `fi-cda` até 2023-11."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-cda
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda"
  periodicidade: "anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização"
  cobertura: {inicio: 2021-01, fim: 2022-12}
  unidade: "uma posição de um ativo na carteira de um fundo em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (competência, `DT_COMPTC`), com os 12 meses do ano no mesmo arquivo"}
  formato_bruto: "ZIP anual com um CSV por tabela (ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 58}
  unidades_de_medida:
    QT_VENDA_NEGOC: "quantidade"
    VL_VENDA_NEGOC: "moeda (R$)"
    QT_AQUIS_NEGOC: "quantidade"
    VL_AQUIS_NEGOC: "moeda (R$)"
    QT_POS_FINAL: "quantidade"
    VL_MERC_POS_FINAL: "moeda (R$)"
    VL_CUSTO_POS_FINAL: "moeda (R$)"
    CD_SELIC: "código ou número de identificação (sem unidade)"
    PR_INDEXADOR_POSFX: "percentual (%)"
    PR_CUPOM_POSFX: "percentual (%)"
    PR_TAXA_PREFX: "percentual (%)"
    CD_PAIS: "código ou número de identificação (sem unidade)"
    QT_ATIVO_EXTERIOR: "quantidade"
    VL_ATIVO_EXTERIOR: "moeda (R$)"
    VL_PATRIM_LIQ: "moeda (R$)"
    ID_DOC: "código ou número de identificação (sem unidade)"
  dados_pessoais:
    - {coluna: CPF_CNPJ_EMISSOR, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-12-15
  versao_fetcher: 0.7.0
---

# Fundos de Investimento: Documentos: Composição e Diversificação das Aplicações, histórico anual

## Resumo

Composição e Diversificação das Aplicações (CDA) dos fundos de investimento nos arquivos anuais que a CVM publica para os anos anteriores a 2023 (aqui, 2021 e 2022): as posições de cada fundo por bloco de ativo (títulos públicos, cotas de fundos, swaps, ativos codificados, depósitos, crédito privado, exterior e outros), em 10 tabelas. É a continuação para trás do [`fi-cda`](fi-cda.md), que começa em 2023-01 com arquivos mensais; os dois datasets não se sobrepõem.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-cda-historico` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-cda |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda |
| Periodicidade | anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização |
| Cobertura | 2021-01 a 2022-12 |
| Unidade (uma linha) | uma posição de um ativo na carteira de um fundo em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (competência, `DT_COMPTC`), com os 12 meses do ano no mesmo arquivo |
| Formato bruto | ZIP anual com um CSV por tabela (ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 58 |
| Unidades de medida | `QT_VENDA_NEGOC`: quantidade; `VL_VENDA_NEGOC`: moeda (R$); `QT_AQUIS_NEGOC`: quantidade; `VL_AQUIS_NEGOC`: moeda (R$); `QT_POS_FINAL`: quantidade; `VL_MERC_POS_FINAL`: moeda (R$); `VL_CUSTO_POS_FINAL`: moeda (R$); `CD_SELIC`: código ou número de identificação (sem unidade); `PR_INDEXADOR_POSFX`: percentual (%); `PR_CUPOM_POSFX`: percentual (%); `PR_TAXA_PREFX`: percentual (%); `CD_PAIS`: código ou número de identificação (sem unidade); `QT_ATIVO_EXTERIOR`: quantidade; `VL_ATIVO_EXTERIOR`: moeda (R$); `VL_PATRIM_LIQ`: moeda (R$); `ID_DOC`: código ou número de identificação (sem unidade) |
| Dados pessoais | `CPF_CNPJ_EMISSOR` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 0.7.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-cda). Os arquivos ficam na subpasta `HIST` do espelho público: `https://dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/HIST/`. A pasta tem um ZIP por ano, de `cda_fi_2005.zip` a `cda_fi_2022.zip`; o fetcher coleta `cda_fi_2021.zip` (128 MB, 10 membros) e `cda_fi_2022.zip` (147 MB, 10 membros), e os anos anteriores entram estendendo o catálogo. Em 2026-12-15 conferimos as duas URLs por `HEAD` (200, `Last-Modified` de 2024-03-10) e a listagem da pasta.
- A pasta mensal `.../CDA/DADOS/` (a do `fi-cda`) começa em `cda_fi_202301.zip`; não há ZIP mensal de 2021 nem de 2022 nela. Os dois conjuntos não se repetem: o último mês deste é 2022-12 e o primeiro do `fi-cda` é 2023-01.
- O portal descreve a pasta `HIST` como "histórico desde 2005 (arquivos não sujeitos à política de atualização)": a CVM não reenvia esses arquivos todo dia, como faz com os mensais recentes. O catálogo, por isso, não marca nenhuma entrada como publicação pendente.
- No bruto, o arquivo fica em `fi-cda-historico/fi-cda-historico_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte (por exemplo, `fi-cda-historico_2021@20240310.zip`). O nome na fonte (`cda_fi_AAAA.zip`) não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os dois arquivos (2021 e 2022) foram baixados e convertidos inteiros em 2026-12-15 (20 Parquet, 58 colunas distintas, 15,4 milhões de linhas). Os cabeçalhos dos 10 membros são idênticos nos dois anos, e todos os membros estão em ISO-8859-1 (não são UTF-8 válido).

## Conteúdo

- Unidade de análise: uma posição de um ativo na carteira de um fundo em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`).
- Particionado só por `ano`; o catálogo cobre 2021 e 2022. Cada arquivo anual traz as 12 competências do ano (`DT_COMPTC` de `AAAA-01-31` a `AAAA-12-31`); `cda_fi_pl` tem de 19,8 mil a 23,6 mil linhas (um fundo por linha) por mês em 2021 e de 23,2 mil a 25,4 mil em 2022.
- Os blocos seguem o padrão XML do Informe CDA. A tabela `cda_fiim` repete as colunas de todos os blocos (31 colunas) numa só tabela, para os fundos de índice de mercado (FIIM).
- Não há tabelas de posições confidenciais (`cda_fi_confid`, `cda_fie_confid`): elas aparecem só nos arquivos mensais do `fi-cda`, a partir de 2023.
- Este dataset reúne 10 tabelas (um arquivo por tabela em cada ano), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `fi-cda-historico_<ano>__<csv>.parquet`, com o nome do CSV sem maiúsculas e com o ano (`fi-cda-historico_2022__cda_fi_blc_1_2022.parquet`):

| Tabela (nome do CSV sem o período) | Colunas | Linhas em 2021 | Linhas em 2022 | Chave candidata (única nos dois anos) | O que é |
|---|---|---|---|---|---|
| `cda_fi_blc_1` | 21 | 440.788 | 476.217 | não determinada | bloco 1: títulos públicos do Selic |
| `cda_fi_blc_2` | 18 | 1.997.207 | 2.185.281 | não determinada | bloco 2: cotas de fundos de investimento |
| `cda_fi_blc_3` | 18 | 2.365 | 3.040 | `CNPJ_FUNDO`, `DT_COMPTC`, `TP_APLIC`, `CD_SWAP` | bloco 3: swaps |
| `cda_fi_blc_4` | 21 | 1.457.406 | 2.022.838 | não determinada | bloco 4: demais ativos codificados (ações, debêntures, opções e outros) |
| `cda_fi_blc_5` | 29 | 379.935 | 557.609 | não determinada | bloco 5: depósitos a prazo e outros títulos de instituições financeiras |
| `cda_fi_blc_6` | 29 | 180.216 | 146.368 | não determinada | bloco 6: títulos do agronegócio e de crédito privado |
| `cda_fi_blc_7` | 32 | 285.206 | 464.539 | não determinada (única só em 2022) | bloco 7: investimentos no exterior |
| `cda_fi_blc_8` | 20 | 2.079.334 | 2.079.729 | não determinada | bloco 8: demais ativos não codificados |
| `cda_fi_pl` | 5 | 259.890 | 290.994 | `CNPJ_FUNDO`, `DT_COMPTC`, `TP_FUNDO` | patrimônio líquido de cada fundo na competência |
| `cda_fiim` | 31 | 35.845 | 51.327 | não determinada | aplicações dos fundos de índice de mercado (FIIM), em qualquer bloco |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Nenhuma das 20 tabelas (10 por ano) tem linhas totalmente repetidas.
- O leiaute é o do `fi-cda` até 2023-11: o CNPJ do fundo está em `CNPJ_FUNDO` e o tipo em `TP_FUNDO` (no `fi-cda` de 2023-12 em diante, `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE`). Os arquivos de 2021 e de 2022 têm o mesmo leiaute.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM. Os nomes de coluna são os do arquivo, sem normalização. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem. A coluna Período mostra os períodos das amostras convertidas em que a coluna aparece (`todo` = em todos os arquivos das tabelas em que existe; a amostra convertida é a de 2022).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `TP_FUNDO` | `TP_FUNDO` | texto | Tipo de fundo (FI, FIP, FAPI, FMP-FGTS e outros) | — | todo |
| `CNPJ_FUNDO` | `CNPJ_FUNDO` | texto | CNPJ do fundo | — | todo |
| `DENOM_SOCIAL` | `DENOM_SOCIAL` | texto | Denominação Social | — | todo |
| `DT_COMPTC` | `DT_COMPTC` | texto | Data de competência do documento | — | todo |
| `TP_APLIC` | `TP_APLIC` | texto | Tipo de aplicação (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | — | todo |
| `TP_ATIVO` | `TP_ATIVO` | texto | Tipo de ativo (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | — | todo |
| `EMISSOR_LIGADO` | `EMISSOR_LIGADO` | texto | Indica se o emissor da aplicação é ligado ao gestor ou administrador do fundo de investimento (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | S/N | todo |
| `TP_NEGOC` | `TP_NEGOC` | texto | Tipo de negociação (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | Para negociação/Mantido até o vencimento | todo |
| `QT_VENDA_NEGOC` | `QT_VENDA_NEGOC` | decimal / texto | Quantidade de vendas dos negócios realizados no mês (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | quantidade | todo |
| `VL_VENDA_NEGOC` | `VL_VENDA_NEGOC` | decimal / texto | Valor das vendas dos negócios realizados no mês (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | moeda (R$) | todo |
| `QT_AQUIS_NEGOC` | `QT_AQUIS_NEGOC` | decimal / texto | Quantidade de aquisições dos negócios realizados no mês (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | quantidade | todo |
| `VL_AQUIS_NEGOC` | `VL_AQUIS_NEGOC` | decimal / texto | Valor das aquisições dos negócios realizados no mês (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | moeda (R$) | todo |
| `QT_POS_FINAL` | `QT_POS_FINAL` | decimal / texto | Quantidade da posição final (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | quantidade | todo |
| `VL_MERC_POS_FINAL` | `VL_MERC_POS_FINAL` | decimal | Valor de mercado da posição final (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | moeda (R$) | todo |
| `VL_CUSTO_POS_FINAL` | `VL_CUSTO_POS_FINAL` | decimal / texto | Valor de custo da posição final (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | moeda (R$) | todo |
| `DT_CONFID_APLIC` | `DT_CONFID_APLIC` | texto | Prazo de confidencialidade da aplicação (só em: `cda_fi_blc_1`, `cda_fi_blc_2`, `cda_fi_blc_3`, `cda_fi_blc_4` e mais 5) | — | todo |
| `TP_TITPUB` | `TP_TITPUB` | texto | Tipo de título público (só em: `cda_fi_blc_1`) | — | todo |
| `CD_ISIN` | `CD_ISIN` | texto | Código ISIN (International Securities Identification Number) (só em: `cda_fi_blc_1`, `cda_fi_blc_4`) | — | todo |
| `CD_SELIC` | `CD_SELIC` | inteiro | Código SELIC (só em: `cda_fi_blc_1`, `cda_fiim`) | código ou número de identificação (sem unidade) | todo |
| `DT_EMISSAO` | `DT_EMISSAO` | texto | Data de emissão (só em: `cda_fi_blc_1`) | — | todo |
| `DT_VENC` | `DT_VENC` | texto | Data de vencimento (só em: `cda_fi_blc_1`, `cda_fi_blc_5`, `cda_fi_blc_6`, `cda_fi_blc_7` e mais 1) | — | todo |
| `CNPJ_FUNDO_COTA` | `CNPJ_FUNDO_COTA` | texto | CNPJ do fundo cujas cotas foram adquiridas (só em: `cda_fi_blc_2`) | — | todo |
| `NM_FUNDO_COTA` | `NM_FUNDO_COTA` | texto | Nome do fundo cujas cotas foram adquiridas (sem descrição no dicionário da CVM; pelo nome da coluna) (só em: `cda_fi_blc_2`) | — | todo |
| `CD_SWAP` | `CD_SWAP` | texto | Código SWAP (só em: `cda_fi_blc_3`) | — | todo |
| `DS_SWAP` | `DS_SWAP` | texto | Descrição do tipo de ativo SWAP (só em: `cda_fi_blc_3`) | — | todo |
| `CD_ATIVO` | `CD_ATIVO` | texto | Código do ativo (só em: `cda_fi_blc_4`, `cda_fiim`) | — | todo |
| `DS_ATIVO` | `DS_ATIVO` | texto | Descrição do ativo (só em: `cda_fi_blc_4`, `cda_fi_blc_8`, `cda_fiim`) | — | todo |
| `DT_INI_VIGENCIA` | `DT_INI_VIGENCIA` | texto | Data início da vigência (só em: `cda_fi_blc_4`, `cda_fiim`) | — | todo |
| `DT_FIM_VIGENCIA` | `DT_FIM_VIGENCIA` | texto | Data fim da vigência (só em: `cda_fi_blc_4`) | — | todo |
| `CNPJ_EMISSOR` | `CNPJ_EMISSOR` | texto | CNPJ do emissor (só em: `cda_fi_blc_5`) | — | todo |
| `EMISSOR` | `EMISSOR` | texto | Nome do Emissor (só em: `cda_fi_blc_5`, `cda_fi_blc_6`, `cda_fi_blc_7`, `cda_fi_blc_8` e mais 1) | — | todo |
| `TITULO_POSFX` | `TITULO_POSFX` | texto | Indica se é título pós-fixado (só em: `cda_fi_blc_5`, `cda_fi_blc_6`) | S/N | todo |
| `CD_INDEXADOR_POSFX` | `CD_INDEXADOR_POSFX` | texto | Código do indexador (somente pós-fixados) (só em: `cda_fi_blc_5`, `cda_fi_blc_6`) | — | todo |
| `DS_INDEXADOR_POSFX` | `DS_INDEXADOR_POSFX` | texto | Descrição do indexador (somente pós-fixados) (só em: `cda_fi_blc_5`, `cda_fi_blc_6`) | — | todo |
| `PR_INDEXADOR_POSFX` | `PR_INDEXADOR_POSFX` | decimal | Percentual do indexador (somente pós-fixados) (só em: `cda_fi_blc_5`, `cda_fi_blc_6`) | percentual (%) | todo |
| `PR_CUPOM_POSFX` | `PR_CUPOM_POSFX` | decimal | Percentual do cupom (somente pós-fixados) (só em: `cda_fi_blc_5`, `cda_fi_blc_6`) | percentual (%) | todo |
| `PR_TAXA_PREFX` | `PR_TAXA_PREFX` | decimal | Percentual da taxa contratada (somente pré-fixados) (só em: `cda_fi_blc_5`, `cda_fi_blc_6`) | percentual (%) | todo |
| `RISCO_EMISSOR` | `RISCO_EMISSOR` | texto | Indica se o emissor do título possui classificação de risco (só em: `cda_fi_blc_5`, `cda_fi_blc_7`, `cda_fiim`) | S/N | todo |
| `AG_RISCO` | `AG_RISCO` | texto | Nome da agência de classificação de risco (só em: `cda_fi_blc_5`, `cda_fi_blc_7`) | — | todo |
| `DT_RISCO` | `DT_RISCO` | texto | Data da classificação de risco (só em: `cda_fi_blc_5`, `cda_fi_blc_7`) | — | todo |
| `GRAU_RISCO` | `GRAU_RISCO` | texto | Grau de risco atribuído (só em: `cda_fi_blc_5`, `cda_fi_blc_7`) | — | todo |
| `PF_PJ_EMISSOR` | `PF_PJ_EMISSOR` | texto | Indica se o emissor é pessoa física ou jurídica (só em: `cda_fi_blc_6`, `cda_fi_blc_8`, `cda_fiim`) | PF/PJ | todo |
| `CPF_CNPJ_EMISSOR` | `CPF_CNPJ_EMISSOR` | texto | Informa o código de identificação do emissor, pessoa física ou jurídica (só em: `cda_fi_blc_6`, `cda_fi_blc_8`, `cda_fiim`) | — | todo |
| `TITULO_CETIP` | `TITULO_CETIP` | texto | Indica se é título registrado na CETIP (só em: `cda_fi_blc_6`) | S/N | todo |
| `TITULO_GARANTIA` | `TITULO_GARANTIA` | texto | Indica se o título possui garantia ou seguro (só em: `cda_fi_blc_6`) | S/N | todo |
| `CNPJ_INSTITUICAO_FINANC_COOBR` | `CNPJ_INSTITUICAO_FINANC_COOBR` | texto | CNPJ da instituição financeira com coobrigação (só em: `cda_fi_blc_6`) | — | todo |
| `INVEST_COLETIVO` | `INVEST_COLETIVO` | texto | Indica se é veículo de investimento coletivo (só em: `cda_fi_blc_7`) | S/N | todo |
| `INVEST_COLETIVO_GESTOR` | `INVEST_COLETIVO_GESTOR` | texto | Indica se a gestão da carteira do veículo de investimento coletivo conta com influência, direta ou indireta, do gestor (só em: `cda_fi_blc_7`) | S/N | todo |
| `CD_PAIS` | `CD_PAIS` | inteiro / texto | Código do país (alfa-3, como `USA` e `BRA`, em `cda_fi_blc_7`; número em `cda_fiim`) (só em: `cda_fi_blc_7`, `cda_fiim`) | código ou número de identificação (sem unidade) | todo |
| `PAIS` | `PAIS` | texto | País (só em: `cda_fi_blc_7`, `cda_fiim`) | — | todo |
| `CD_BV_MERC` | `CD_BV_MERC` | texto | Código da Bolsa ou Mercado de balcão (só em: `cda_fi_blc_7`, `cda_fiim`) | — | todo |
| `BV_MERC` | `BV_MERC` | texto | Bolsa ou Mercado de balcão (só em: `cda_fi_blc_7`, `cda_fiim`) | — | todo |
| `CD_ATIVO_BV_MERC` | `CD_ATIVO_BV_MERC` | texto | Código do ativo na Bolsa ou Mercado de balcão onde foi adquirido (só em: `cda_fi_blc_7`) | — | todo |
| `DS_ATIVO_EXTERIOR` | `DS_ATIVO_EXTERIOR` | texto | Descrição do ativo no exterior (só em: `cda_fi_blc_7`) | — | todo |
| `QT_ATIVO_EXTERIOR` | `QT_ATIVO_EXTERIOR` | inteiro | Quantidade de ativos no exterior (só em: `cda_fi_blc_7`) | quantidade | todo |
| `VL_ATIVO_EXTERIOR` | `VL_ATIVO_EXTERIOR` | decimal | Valor do ativo no exterior (só em: `cda_fi_blc_7`) | moeda (R$) | todo |
| `VL_PATRIM_LIQ` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido (só em: `cda_fi_pl`, `cda_fiim`) | moeda (R$) | todo |
| `ID_DOC` | `ID_DOC` | inteiro | Identificador do documento (só em: `cda_fiim`) | código ou número de identificação (sem unidade) | todo |
| `ano` | — (partição) | inteiro | Ano do arquivo de origem | — | todo |

## No lake

- Dataset `cvm/fi-cda-historico`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP). Não há partição `mes`: a competência está na coluna `DT_COMPTC`.
- O conversor lê o CSV (separador `;`, UTF-8 e, se falhar, ISO-8859-1; os arquivos de 2021 e de 2022 são ISO-8859-1 e saem do lake em UTF-8, com a acentuação preservada), mantém os nomes de coluna do arquivo, deixa CNPJ, ISIN e códigos CVM como texto e **infere** os demais tipos (número ou texto): datas ficam como texto `AAAA-MM-DD`. São as mesmas regras de tipo do `fi-cda` (`TIPOS_POR_DATASET` e as colunas de código pelo nome), e o mesmo CSV sai com as mesmas colunas, tipos e valores nos dois datasets (teste de regressão).
- Os ZIPs anuais são convertidos **um membro por vez**: cada CSV é extraído do ZIP, em blocos, para um arquivo temporário em UTF-8 (com o nome do membro), gravado no Parquet em fluxo e removido antes do próximo. O maior CSV (o bloco 2 de 2022) tem 643 MB. Medimos, na conversão de um ano inteiro, de 40 a 43 s e um pico de memória do processo de 2,1 a 2,2 GB com `polars` 1.41 e `quantilica-analytics` 0.18, e de 1,5 GB com `polars` 2.2; o temporário ocupa, no pico, o tamanho do maior membro (643 MB), na memória se a pasta de temporários for um tmpfs (a variável `QUANTILICA_LAKE_SCRATCH`, quando definida, a substitui). Um membro que já está no lake (mesmo SHA-256 do ZIP) nem é extraído.
- Se a leitura em fluxo falhar (aspas soltas no texto ou linhas com `;` a mais), o conversor tenta sem aspas como delimitador e, por último, lê o CSV inteiro na memória com o reparo de linhas; nada é descartado. Esse último recurso só vale para CSV de até 200 MB: acima disso o membro fica sem converter, com o erro registrado, em vez de estourar a memória. Em 2022, os blocos 6 e 8 trazem aspas soltas, e em 2021 o bloco 8; todos saem pela leitura sem aspas.
- Linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo bruto (`fi-cda-historico_AAAA@...`).

## Cuidados de uso

- **Dois datasets para a série inteira.** Até 2022-12 os dados estão aqui (`ano=`); de 2023-01 em diante, no `fi-cda` (`ano=`/`mes=`). Leia os dois e junte pelas colunas, sem usar `mes`: a competência é `DT_COMPTC`. No `fi-cda` o CNPJ passa a `CNPJ_FUNDO_CLASSE` e o tipo a `TP_FUNDO_CLASSE` em 2023-12 (coalesça com `CNPJ_FUNDO` e `TP_FUNDO`), e há tabelas que não existem aqui (`cda_fi_confid`, `cda_fie`, `cda_fie_confid`).
- **O arquivo anual é um retrato fechado.** Os ZIPs de `HIST` têm `Last-Modified` de 2024-03-10 (2021 e 2022) e o portal os exclui da política de atualização; reapresentações posteriores dos fundos não aparecem aqui. O `fi-cda` mensal é reenviado pela CVM (diariamente para os três meses mais recentes).
- **Somar `VL_PATRIM_LIQ` conta duas vezes.** Em 2022-12, a soma do patrimônio líquido de `cda_fi_pl` é R$ 10,23 trilhões, e as posições em cotas de outros fundos (`VL_MERC_POS_FINAL` de `cda_fi_blc_2`) somam R$ 4,54 trilhões; em 2021-12 são R$ 9,68 e R$ 4,31 trilhões. Fundos que investem em fundos entram duas vezes. Para o patrimônio do setor, desconte as cotas de fundos ou use um recorte sem fundos de fundos.
- **Fundos de índice ficam fora dos blocos.** Nenhum dos 538 (2021) e 954 (2022) pares (fundo, competência) de `cda_fiim` aparece nos blocos 1 a 8: a carteira desses fundos está em `cda_fiim`, não nos blocos. Em 2022-12, 143 dos 25.396 fundos de `cda_fi_pl` (189 dos 23.602 em 2021-12) não têm posição em bloco algum nem em `cda_fiim`.
- **`cda_fi_pl` tem duas linhas para o mesmo CNPJ em poucos pares fundo-competência** (4 em 2021 e 3 em 2022), que diferem em `TP_FUNDO` (por exemplo, `FI` e `FIP` para `41.957.272/0001-61` em 2022-11-30, com o mesmo valor). A chave candidata inclui `TP_FUNDO`.
- **Patrimônio líquido negativo.** 128 das 259.890 linhas de `cda_fi_pl` em 2021 (23 em 2021-12) e 153 das 290.994 em 2022 (31 em 2022-12) têm `VL_PATRIM_LIQ` negativo; o fetcher e o lake preservam o que a fonte publica.
- **Colunas quase vazias.** `VL_CUSTO_POS_FINAL` tem 99,8% a 100% de nulos em todas as tabelas de blocos e em `cda_fiim`, nos dois anos; no bloco 3, 8 colunas estão sempre vazias (`EMISSOR_LIGADO`, `TP_NEGOC`, `QT_VENDA_NEGOC`, `VL_VENDA_NEGOC`, `QT_AQUIS_NEGOC`, `VL_AQUIS_NEGOC`, `QT_POS_FINAL` e `VL_CUSTO_POS_FINAL`); em 2022, nos blocos 7 e 8, as colunas de venda e aquisição têm mais de 93% de nulos.
- **`CPF_CNPJ_EMISSOR` mistura CPF, CNPJ e outros códigos.** Em `cda_fi_blc_6`, 146.221 das 146.368 linhas preenchidas de 2022 são CNPJ (14 dígitos) e 147 são CPF (11 dígitos); em 2021, 179.843 e 373. Em `cda_fi_blc_8`, 2 CPF por ano e o resto CNPJ. Todos vêm com máscara nos blocos 6 e 8; em `cda_fiim` não há máscara e os tamanhos vão de 1 a 14 dígitos em 2022 (1.896 de 2.526 com 14) e de 3 a 14 em 2021 (3.718 de 5.838 com 14). O fetcher e o lake preservam o que a fonte publica.
- **Tipo inferido varia entre tabelas.** Como o conversor infere o tipo de cada CSV, a mesma coluna sai com tipo diferente conforme a tabela, igual nos dois anos: `QT_VENDA_NEGOC`, `VL_VENDA_NEGOC`, `QT_AQUIS_NEGOC`, `VL_AQUIS_NEGOC` e `QT_POS_FINAL` são texto no bloco 3 (colunas sem nenhum valor) e decimais nas demais; `VL_CUSTO_POS_FINAL` é texto nos blocos 3, 5, 6, 7 e em `cda_fiim` (sem nenhum valor) e decimal nos demais; `CD_PAIS` é texto (código alfa-3, como `USA` e `BRA`) no bloco 7 e inteiro em `cda_fiim`. Converta com `CAST` ao ler várias tabelas ou anos.

## Exemplos

Patrimônio líquido total informado no CDA por competência, de 2021 a 2022 (some só depois de descontar os fundos de fundos, conforme os cuidados acima).

```python
import duckdb

duckdb.sql("""
    SELECT DT_COMPTC, count(*) AS fundos, sum(VL_PATRIM_LIQ) AS pl
    FROM read_parquet(
        'lake/cvm/fi-cda-historico/**/*__cda_fi_pl_*.parquet',
        hive_partitioning = true, union_by_name = true
    )
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

Série contínua com o `fi-cda` mensal. Os dois datasets têm partições diferentes (`ano` e `ano`/`mes`), e o DuckDB recusa misturá-las na mesma leitura com `hive_partitioning = true`; por isso o exemplo lê sem as partições (a competência está em `DT_COMPTC`), junta as colunas pelo nome e usa `CNPJ_FUNDO` (até 2023-11) ou `CNPJ_FUNDO_CLASSE` (de 2023-12 em diante).

```python
import duckdb

duckdb.sql("""
    SELECT DT_COMPTC,
           count(DISTINCT coalesce(CNPJ_FUNDO_CLASSE, CNPJ_FUNDO)) AS fundos,
           sum(VL_PATRIM_LIQ) AS pl
    FROM read_parquet(
        ['lake/cvm/fi-cda-historico/**/*__cda_fi_pl_*.parquet',
         'lake/cvm/fi-cda/**/*__cda_fi_pl_*.parquet'],
        hive_partitioning = false, union_by_name = true
    )
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda
- Arquivos anuais (2005 a 2022): https://dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/HIST/
- Dados mensais (a partir de 2023-01) e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/CDA/
