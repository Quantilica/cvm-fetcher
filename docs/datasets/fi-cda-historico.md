---
dataset:
  id: fi-cda-historico
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Composição e Diversificação das Aplicações, histórico anual (CVM)"
  resumo: "Composição e Diversificação das Aplicações (CDA) dos fundos de investimento nos arquivos anuais que a CVM publica para os anos anteriores a 2023 (aqui, 2005 a 2022): as posições de cada fundo por bloco de ativo, em 6 a 10 tabelas (conforme o ano), no mesmo leiaute do `fi-cda` até 2023-11."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-cda
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda"
  periodicidade: "anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização"
  cobertura: {inicio: 2005-01, fim: 2022-12}
  unidade: "uma posição de um ativo na carteira de um fundo em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (competência, `DT_COMPTC`), com os 12 meses do ano no mesmo arquivo"}
  formato_bruto: "ZIP anual com um CSV por tabela (ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 59}
  unidades_de_medida:
    quantidade_venda_negociacao: "unidades"
    valor_venda_negociacao: "R$"
    quantidade_aquisicao_negociacao: "unidades"
    valor_aquisicao_negociacao: "R$"
    quantidade_posicao_final: "unidades"
    valor_mercado_posicao_final: "R$"
    valor_custo_posicao_final: "R$"
    valor_patrimonio_liquido: "R$"
    percentual_indexador_posfixado: "%"
    percentual_cupom_posfixado: "%"
    percentual_taxa_prefixado: "%"
    quantidade_ativo_exterior: "unidades"
    valor_ativo_exterior: "R$"
  dados_pessoais:
    - {coluna: cpf_cnpj_emissor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras:
    - {desde: 2007-01, mudanca: "surgem os blocos 5, 6 e 7 (nos arquivos de 2005 e 2006 só há os blocos 1 a 4 e 8 e a tabela `cda_fi_pl`)"}
    - {desde: 2018-01, mudanca: "surge a tabela `cda_fiim` (fundos de índice de mercado)"}
  revisado_em: 2026-12-15
  versao_fetcher: 0.7.0
---

# Fundos de Investimento: Documentos: Composição e Diversificação das Aplicações, histórico anual

## Resumo

Composição e Diversificação das Aplicações (CDA) dos fundos de investimento nos arquivos anuais que a CVM publica para os anos anteriores a 2023 (aqui, 2005 a 2022): as posições de cada fundo por bloco de ativo (títulos públicos, cotas de fundos, swaps, ativos codificados, depósitos, crédito privado, exterior e outros), em 6 a 10 tabelas conforme o ano. É a continuação para trás do [`fi-cda`](fi-cda.md), que começa em 2023-01 com arquivos mensais; os dois datasets não se sobrepõem.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-cda-historico` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-cda |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda |
| Periodicidade | anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização |
| Cobertura | 2005-01 a 2022-12 |
| Unidade (uma linha) | uma posição de um ativo na carteira de um fundo em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (competência, `DT_COMPTC`), com os 12 meses do ano no mesmo arquivo |
| Formato bruto | ZIP anual com um CSV por tabela (ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 59 |
| Unidades de medida | `quantidade_venda_negociacao`: unidades; `valor_venda_negociacao`: R$; `quantidade_aquisicao_negociacao`: unidades; `valor_aquisicao_negociacao`: R$; `quantidade_posicao_final`: unidades; `valor_mercado_posicao_final`: R$; `valor_custo_posicao_final`: R$; `valor_patrimonio_liquido`: R$; `percentual_indexador_posfixado`: %; `percentual_cupom_posfixado`: %; `percentual_taxa_prefixado`: %; `quantidade_ativo_exterior`: unidades; `valor_ativo_exterior`: R$ |
| Dados pessoais | `cpf_cnpj_emissor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | 2007-01: surgem os blocos 5, 6 e 7 (nos arquivos de 2005 e 2006 só há os blocos 1 a 4 e 8 e a tabela `cda_fi_pl`); 2018-01: surge a tabela `cda_fiim` (fundos de índice de mercado) |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 0.7.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-cda). Os arquivos ficam na subpasta `HIST` do espelho público: `https://dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/HIST/`. A pasta tem um ZIP por ano, de `cda_fi_2005.zip` a `cda_fi_2022.zip`; o fetcher coleta os 18 anos, de `cda_fi_2005.zip` (28 MB, 6 membros) a `cda_fi_2022.zip` (147 MB, 10 membros). Em 2026-12-15 conferimos as duas URLs por `HEAD` (200, `Last-Modified` de 2024-03-10) e a listagem da pasta.
- A pasta mensal `.../CDA/DADOS/` (a do `fi-cda`) começa em `cda_fi_202301.zip`; não há ZIP mensal de 2021 nem de 2022 nela. Os dois conjuntos não se repetem: o último mês deste é 2022-12 e o primeiro do `fi-cda` é 2023-01.
- O portal descreve a pasta `HIST` como "histórico desde 2005 (arquivos não sujeitos à política de atualização)": a CVM não reenvia esses arquivos todo dia, como faz com os mensais recentes. O catálogo, por isso, não marca nenhuma entrada como publicação pendente.
- No bruto, o arquivo fica em `fi-cda-historico/fi-cda-historico_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte (por exemplo, `fi-cda-historico_2021@20240310.zip`). O nome na fonte (`cda_fi_AAAA.zip`) não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os dois arquivos (2021 e 2022) foram baixados e convertidos inteiros em 2026-12-15 (20 Parquet, 58 colunas distintas, 15,4 milhões de linhas). Os cabeçalhos dos 10 membros são idênticos nos dois anos, e todos os membros estão em ISO-8859-1 (não são UTF-8 válido). Em 2026-12-25 o catálogo passou a cobrir 2005 a 2020: os arquivos de 2005, 2012 e 2020 (28, 58 e 103 MB) foram baixados e convertidos inteiros, sem mudar o contrato (25 Parquet, 10.441.739 linhas, iguais às do bruto, pico de memória de 1,5 GB, 108 s; a segunda execução pulou os 25), e os cabeçalhos dos outros 13 anos (2006 a 2011 e 2013 a 2019) foram lidos por requisição parcial à central do ZIP, sem baixar o arquivo: todos têm só colunas do contrato e o mesmo número de colunas por tabela. O número de tabelas varia: 6 em 2005 e 2006 (blocos 1 a 4 e 8 e `cda_fi_pl`), 9 de 2007 a 2017 (blocos 1 a 8 e `cda_fi_pl`) e 10 de 2018 em diante (com `cda_fiim`). Linhas convertidas: 1.442.877 em 2005, 3.306.166 em 2012 e 5.692.696 em 2020.

## Conteúdo

- Unidade de análise: uma posição de um ativo na carteira de um fundo em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`).
- Particionado só por `ano`; o catálogo cobre 2005 a 2022. Cada arquivo anual traz as 12 competências do ano (`data_competencia` de `AAAA-01-31` a `AAAA-12-31`); `cda_fi_pl` tem de 19,8 mil a 23,6 mil linhas (um fundo por linha) por mês em 2021 e de 23,2 mil a 25,4 mil em 2022.
- Os blocos seguem o padrão XML do Informe CDA. A tabela `cda_fiim` repete as colunas de todos os blocos (31 colunas) numa só tabela, para os fundos de índice de mercado (FIIM).
- Não há tabelas de posições confidenciais (`cda_fi_confid`, `cda_fie_confid`): elas aparecem só nos arquivos mensais do `fi-cda`, a partir de 2023.
- Este dataset reúne 10 tabelas (um arquivo por tabela em cada ano), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `fi-cda-historico_<ano>__<csv>.parquet`, com o nome do CSV sem maiúsculas e com o ano (`fi-cda-historico_2022__cda_fi_blc_1_2022.parquet`):

| Tabela (nome do CSV sem o período) | Colunas | Linhas em 2021 | Linhas em 2022 | Chave candidata (única nos dois anos) | O que é |
|---|---|---|---|---|---|
| `cda_fi_blc_1` | 21 | 440.788 | 476.217 | não determinada | bloco 1: títulos públicos do Selic |
| `cda_fi_blc_2` | 18 | 1.997.207 | 2.185.281 | não determinada | bloco 2: cotas de fundos de investimento |
| `cda_fi_blc_3` | 18 | 2.365 | 3.040 | `cnpj`, `data_competencia`, `tipo_aplicacao`, `codigo_swap` | bloco 3: swaps |
| `cda_fi_blc_4` | 21 | 1.457.406 | 2.022.838 | não determinada | bloco 4: demais ativos codificados (ações, debêntures, opções e outros) |
| `cda_fi_blc_5` | 29 | 379.935 | 557.609 | não determinada | bloco 5: depósitos a prazo e outros títulos de instituições financeiras |
| `cda_fi_blc_6` | 29 | 180.216 | 146.368 | não determinada | bloco 6: títulos do agronegócio e de crédito privado |
| `cda_fi_blc_7` | 32 | 285.206 | 464.539 | não determinada (única só em 2022) | bloco 7: investimentos no exterior |
| `cda_fi_blc_8` | 20 | 2.079.334 | 2.079.729 | não determinada | bloco 8: demais ativos não codificados |
| `cda_fi_pl` | 5 | 259.890 | 290.994 | `cnpj`, `data_competencia`, `tipo_fundo_classe` | patrimônio líquido de cada fundo na competência |
| `cda_fiim` | 31 | 35.845 | 51.327 | não determinada | aplicações dos fundos de índice de mercado (FIIM), em qualquer bloco |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Nenhuma das 20 tabelas (10 por ano) tem linhas totalmente repetidas.
- O leiaute é o do `fi-cda` até 2023-11: o CNPJ do fundo está em `cnpj` e o tipo em `tipo_fundo_classe` (no `fi-cda` de 2023-12 em diante, `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE`). Os arquivos de 2021 e de 2022 têm o mesmo leiaute.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_fundo_classe` | `TP_FUNDO` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_fundo` (a coluna da fonte é TP_FUNDO: o tipo do fundo). | — | 2005 a 2022 |
| `cnpj` | `CNPJ_FUNDO` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` (a coluna da fonte é CNPJ_FUNDO: o CNPJ do fundo). | — | 2005 a 2022 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2005 a 2022 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2005 a 2022 |
| `tipo_aplicacao` | `TP_APLIC` | texto | Tipo de aplicação. Presente em 9 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `tipo_ativo` | `TP_ATIVO` | texto | Tipo de ativo. Presente em 9 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `emissor_ligado` | `EMISSOR_LIGADO` | lógico | Indica se o emissor da aplicação é ligado ao gestor ou administrador do fundo de investimento. Presente em 9 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `tipo_negociacao` | `TP_NEGOC` | texto | Tipo de negociação. Presente em 9 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `quantidade_venda_negociacao` | `QT_VENDA_NEGOC` | decimal | Quantidade de vendas dos negócios realizados no mês. Presente em 9 das 10 tabelas do dataset. | unidades | 2005 a 2022 |
| `valor_venda_negociacao` | `VL_VENDA_NEGOC` | decimal | Valor das vendas dos negócios realizados no mês. Presente em 9 das 10 tabelas do dataset. | R$ | 2005 a 2022 |
| `quantidade_aquisicao_negociacao` | `QT_AQUIS_NEGOC` | decimal | Quantidade de aquisições dos negócios realizados no mês. Presente em 9 das 10 tabelas do dataset. | unidades | 2005 a 2022 |
| `valor_aquisicao_negociacao` | `VL_AQUIS_NEGOC` | decimal | Valor das aquisições dos negócios realizados no mês. Presente em 9 das 10 tabelas do dataset. | R$ | 2005 a 2022 |
| `quantidade_posicao_final` | `QT_POS_FINAL` | decimal | Quantidade da posição final. Presente em 9 das 10 tabelas do dataset. | unidades | 2005 a 2022 |
| `valor_mercado_posicao_final` | `VL_MERC_POS_FINAL` | decimal | Valor de mercado da posição final. Presente em 9 das 10 tabelas do dataset. | R$ | 2005 a 2022 |
| `valor_custo_posicao_final` | `VL_CUSTO_POS_FINAL` | decimal | Valor de custo da posição final. Presente em 9 das 10 tabelas do dataset. | R$ | 2005 a 2022 |
| `data_confidencial_aplicacao` | `DT_CONFID_APLIC` | data | Prazo de confidencialidade da aplicação. Presente em 9 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `data_vencimento` | `DT_VENC` | data | Data de vencimento. Presente em 5 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `nome_emissor` | `EMISSOR` | texto | Nome do Emissor. Presente em 5 das 10 tabelas do dataset. | — | 2005 a 2022 |
| `descricao_ativo` | `DS_ATIVO` | texto | Descrição do ativo. Só nas tabelas cda_fi_BLC_4, cda_fi_BLC_8, cda_fiim. | — | 2005 a 2022 |
| `tipo_pessoa_emissor` | `PF_PJ_EMISSOR` | texto | Indica se o emissor é pessoa física ou jurídica. Só nas tabelas cda_fi_BLC_6, cda_fi_BLC_8, cda_fiim. | — | 2005 a 2022 |
| `cpf_cnpj_emissor` | `CPF_CNPJ_EMISSOR` | texto | Informa o código de identificação do emissor, pessoa física ou jurídica. Só nas tabelas cda_fi_BLC_6, cda_fi_BLC_8, cda_fiim. | — | 2005 a 2022 |
| `risco_emissor` | `RISCO_EMISSOR` | lógico | Indica se o emissor do título possui classificação de risco. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7, cda_fiim. | — | 2012 a 2022 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só nas tabelas cda_fi_PL, cda_fiim. | R$ | 2005 a 2022 |
| `codigo_ativo` | `CD_ATIVO` | texto | Código do ativo. Só nas tabelas cda_fi_BLC_4, cda_fiim. | — | 2005 a 2022 |
| `codigo_selic` | `CD_SELIC` | texto | Código SELIC. Só nas tabelas cda_fi_BLC_1, cda_fiim. | — | 2005 a 2022 |
| `data_inicio_vigencia` | `DT_INI_VIGENCIA` | data | Data início da vigência. Só nas tabelas cda_fi_BLC_4, cda_fiim. | — | 2005 a 2022 |
| `codigo_pais` | `CD_PAIS` | texto | Código do país. Só nas tabelas cda_fi_BLC_7, cda_fiim. | — | 2012 a 2022 |
| `nome_pais` | `PAIS` | texto | País. Só nas tabelas cda_fi_BLC_7, cda_fiim. | — | 2012 a 2022 |
| `codigo_bv_mercado` | `CD_BV_MERC` | texto | Código da Bolsa ou Mercado de balcão. Só nas tabelas cda_fi_BLC_7, cda_fiim. | — | 2012 a 2022 |
| `bv_mercado` | `BV_MERC` | texto | Bolsa ou Mercado de balcão. Só nas tabelas cda_fi_BLC_7, cda_fiim. | — | 2012 a 2022 |
| `codigo_isin` | `CD_ISIN` | texto | Código ISIN (International Securities Identification Number). Só nas tabelas cda_fi_BLC_1, cda_fi_BLC_4. | — | 2005 a 2022 |
| `titulo_posfixado` | `TITULO_POSFX` | lógico | Indica se é título pós-fixado. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | — | 2012 a 2022 |
| `codigo_indexador_posfixado` | `CD_INDEXADOR_POSFX` | texto | Código do indexador (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | — | 2012 a 2022 |
| `descricao_indexador_posfixado` | `DS_INDEXADOR_POSFX` | texto | Descrição do indexador (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | — | 2012 a 2022 |
| `percentual_indexador_posfixado` | `PR_INDEXADOR_POSFX` | número | Percentual do indexador (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | % | 2012 a 2022 |
| `percentual_cupom_posfixado` | `PR_CUPOM_POSFX` | número | Percentual do cupom (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | % | 2012 a 2022 |
| `percentual_taxa_prefixado` | `PR_TAXA_PREFX` | número | Percentual da taxa contratada (somente pré-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | % | 2012 a 2022 |
| `nome_agencia_risco` | `AG_RISCO` | texto | Nome da agência de classificação de risco. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7. | — | 2012 a 2022 |
| `data_risco` | `DT_RISCO` | data | Data da classificação de risco. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7. | — | 2012 a 2022 |
| `grau_risco` | `GRAU_RISCO` | texto | Grau de risco atribuído. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7. | — | 2012 a 2022 |
| `codigo_documento` | `ID_DOC` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. Só na tabela cda_fiim. | — | 2020 a 2022 |
| `tipo_titulo_publico` | `TP_TITPUB` | texto | Tipo de título público. Só na tabela cda_fi_BLC_1. | — | 2005 a 2022 |
| `data_emissao` | `DT_EMISSAO` | data | Data de emissão. Só na tabela cda_fi_BLC_1. | — | 2005 a 2022 |
| `cnpj_fundo_cota` | `CNPJ_FUNDO_COTA` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj fundo cota. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela cda_fi_BLC_2. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2005 a 2022 |
| `nome_fundo_cota` | `NM_FUNDO_COTA` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nm fundo cota. Só na tabela cda_fi_BLC_2. | — | 2005 a 2022 |
| `codigo_swap` | `CD_SWAP` | texto | Código SWAP. Só na tabela cda_fi_BLC_3. | — | 2005 a 2022 |
| `descricao_swap` | `DS_SWAP` | texto | Descrição do tipo de ativo SWAP. Só na tabela cda_fi_BLC_3. | — | 2005 a 2022 |
| `data_fim_vigencia` | `DT_FIM_VIGENCIA` | data | Data fim da vigência. Só na tabela cda_fi_BLC_4. | — | 2005 a 2022 |
| `cnpj_emissor` | `CNPJ_EMISSOR` | texto | CNPJ do emissor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela cda_fi_BLC_5. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2012 a 2022 |
| `titulo_cetip` | `TITULO_CETIP` | lógico | Indica se é título registrado na CETIP. Só na tabela cda_fi_BLC_6. | — | 2012 a 2022 |
| `titulo_garantia` | `TITULO_GARANTIA` | lógico | Indica se o título possui garantia ou seguro. Só na tabela cda_fi_BLC_6. | — | 2012 a 2022 |
| `cnpj_instituicao_financeira_coobrigacao` | `CNPJ_INSTITUICAO_FINANC_COOBR` | texto | CNPJ da instituição financeira com coobrigação. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela cda_fi_BLC_6. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2012 a 2022 |
| `investimento_coletivo` | `INVEST_COLETIVO` | lógico | Indica se é veículo de investimento coletivo. Só na tabela cda_fi_BLC_7. `S` (também `s`) é verdadeiro e `N`, falso. | — | 2012 a 2022 |
| `investimento_coletivo_gestor` | `INVEST_COLETIVO_GESTOR` | lógico | Indica se a gestão da carteira do veículo de investimento coletivo conta com influência, direta ou indireta, do gestor. Só na tabela cda_fi_BLC_7. `S` (também `s`) é verdadeiro e `N`, falso. | — | 2012 a 2022 |
| `codigo_ativo_bv_mercado` | `CD_ATIVO_BV_MERC` | texto | Código do ativo na Bolsa ou Mercado de balcão onde foi adquirido. Só na tabela cda_fi_BLC_7. | — | 2012 a 2022 |
| `descricao_ativo_exterior` | `DS_ATIVO_EXTERIOR` | texto | Descrição do ativo no exterior. Só na tabela cda_fi_BLC_7. | — | 2012 a 2022 |
| `quantidade_ativo_exterior` | `QT_ATIVO_EXTERIOR` | inteiro | Quantidade de ativos no exterior. Só na tabela cda_fi_BLC_7. | unidades | 2012 a 2022 |
| `valor_ativo_exterior` | `VL_ATIVO_EXTERIOR` | número | Valor do ativo no exterior. Só na tabela cda_fi_BLC_7. | R$ | 2012 a 2022 |

## No lake
- Dataset `cvm/fi-cda-historico`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-cda-historico.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 58 colunas: é a união das colunas das 10 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-cda-historico.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dois datasets para a série inteira.** Até 2022-12 os dados estão aqui (`ano=`); de 2023-01 em diante, no `fi-cda` (`ano=`/`mes=`). Leia os dois e junte pelas colunas, sem usar `mes`: a competência é `data_competencia`. No `fi-cda` o CNPJ passa a `CNPJ_FUNDO_CLASSE` e o tipo a `TP_FUNDO_CLASSE` em 2023-12 (coalesça com `cnpj` e `tipo_fundo_classe`), e há tabelas que não existem aqui (`cda_fi_confid`, `cda_fie`, `cda_fie_confid`).
- **O arquivo anual é um retrato fechado.** Os ZIPs de `HIST` têm `Last-Modified` de 2024-03-10 (2021 e 2022) e o portal os exclui da política de atualização; reapresentações posteriores dos fundos não aparecem aqui. O `fi-cda` mensal é reenviado pela CVM (diariamente para os três meses mais recentes).
- **Somar `valor_patrimonio_liquido` conta duas vezes.** Em 2022-12, a soma do patrimônio líquido de `cda_fi_pl` é R$ 10,23 trilhões, e as posições em cotas de outros fundos (`valor_mercado_posicao_final` de `cda_fi_blc_2`) somam R$ 4,54 trilhões; em 2021-12 são R$ 9,68 e R$ 4,31 trilhões. Fundos que investem em fundos entram duas vezes. Para o patrimônio do setor, desconte as cotas de fundos ou use um recorte sem fundos de fundos.
- **Fundos de índice ficam fora dos blocos.** Nenhum dos 538 (2021) e 954 (2022) pares (fundo, competência) de `cda_fiim` aparece nos blocos 1 a 8: a carteira desses fundos está em `cda_fiim`, não nos blocos. Em 2022-12, 143 dos 25.396 fundos de `cda_fi_pl` (189 dos 23.602 em 2021-12) não têm posição em bloco algum nem em `cda_fiim`.
- **`cda_fi_pl` tem duas linhas para o mesmo CNPJ em poucos pares fundo-competência** (4 em 2021 e 3 em 2022), que diferem em `tipo_fundo_classe` (por exemplo, `FI` e `FIP` para `41957272000161` em 2022-11-30, com o mesmo valor). A chave candidata inclui `tipo_fundo_classe`.
- **Patrimônio líquido negativo.** 128 das 259.890 linhas de `cda_fi_pl` em 2021 (23 em 2021-12) e 153 das 290.994 em 2022 (31 em 2022-12) têm `valor_patrimonio_liquido` negativo; o fetcher e o lake preservam o que a fonte publica.
- **Colunas quase vazias.** `valor_custo_posicao_final` tem 99,8% a 100% de nulos em todas as tabelas de blocos e em `cda_fiim`, nos dois anos; no bloco 3, 8 colunas estão sempre vazias (`emissor_ligado`, `tipo_negociacao`, `quantidade_venda_negociacao`, `valor_venda_negociacao`, `quantidade_aquisicao_negociacao`, `valor_aquisicao_negociacao`, `quantidade_posicao_final` e `valor_custo_posicao_final`); em 2022, nos blocos 7 e 8, as colunas de venda e aquisição têm mais de 93% de nulos.
- **`cpf_cnpj_emissor` mistura CPF, CNPJ e outros códigos.** Em `cda_fi_blc_6`, 146.221 das 146.368 linhas preenchidas de 2022 são CNPJ (14 dígitos) e 147 são CPF (11 dígitos); em 2021, 179.843 e 373. Em `cda_fi_blc_8`, 2 CPF por ano e o resto CNPJ. Todos vêm com máscara nos blocos 6 e 8; em `cda_fiim` não há máscara e os tamanhos vão de 1 a 14 dígitos em 2022 (1.896 de 2.526 com 14) e de 3 a 14 em 2021 (3.718 de 5.838 com 14). O fetcher e o lake preservam o que a fonte publica.
- **Tipo inferido varia entre tabelas.** Como o conversor infere o tipo de cada CSV, a mesma coluna sai com tipo diferente conforme a tabela, igual nos dois anos: `quantidade_venda_negociacao`, `valor_venda_negociacao`, `quantidade_aquisicao_negociacao`, `valor_aquisicao_negociacao` e `quantidade_posicao_final` são texto no bloco 3 (colunas sem nenhum valor) e decimais nas demais; `valor_custo_posicao_final` é texto nos blocos 3, 5, 6, 7 e em `cda_fiim` (sem nenhum valor) e decimal nos demais; `codigo_pais` é texto (código alfa-3, como `USA` e `BRA`) no bloco 7 e inteiro em `cda_fiim`. Converta com `CAST` ao ler várias tabelas ou anos.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 58 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cnpj_fundo_cota`, `cnpj_emissor`, `cnpj_instituicao_financeira_coobrigacao` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf_cnpj_emissor` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Patrimônio líquido total informado no CDA por competência, de 2021 a 2022 (some só depois de descontar os fundos de fundos, conforme os cuidados acima).

```python
import duckdb

duckdb.sql("""
    SELECT data_competencia, count(*) AS fundos, sum(valor_patrimonio_liquido) AS pl
    FROM read_parquet(
        'lake/cvm/fi-cda-historico/**/*__cda_fi_pl_*.parquet',
        hive_partitioning = true, union_by_name = true
    )
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

Série contínua com o `fi-cda` mensal. Os dois datasets têm partições diferentes (`ano` e `ano`/`mes`), e o DuckDB recusa misturá-las na mesma leitura com `hive_partitioning = true`; por isso o exemplo lê sem as partições (a competência está em `data_competencia`), junta as colunas pelo nome e usa `cnpj` (a coluna `CNPJ_FUNDO` até 2023-11 e a `CNPJ_FUNDO_CLASSE` de 2023-12 em diante são uma coluna só no lake).

```python
import duckdb

duckdb.sql("""
    SELECT data_competencia,
           count(DISTINCT cnpj) AS fundos,
           sum(valor_patrimonio_liquido) AS pl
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
