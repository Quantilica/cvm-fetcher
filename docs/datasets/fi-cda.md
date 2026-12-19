---
dataset:
  id: fi-cda
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Composição e Diversificação das Aplicações (CVM)"
  resumo: "Composição e Diversificação das Aplicações (CDA) dos fundos de investimento: as posições de cada fundo ou classe por bloco de ativo (títulos públicos, cotas de fundos, swaps, ativos codificados, depósitos, crédito privado, exterior e outros), em 13 tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-cda
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização diária para os três meses mais recentes e semanal para os demais"
  cobertura: {inicio: 2023-01, fim: em-curso}
  unidade: "uma posição de um ativo na carteira de um fundo ou classe em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (competência, `DT_COMPTC`)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [], colunas: 61}
  unidades_de_medida:
    valor_venda_negociacao: "R$"
    valor_aquisicao_negociacao: "R$"
    valor_mercado_posicao_final: "R$"
    valor_custo_posicao_final: "R$"
    quantidade_venda_negociacao: "unidades"
    quantidade_aquisicao_negociacao: "unidades"
    quantidade_posicao_final: "unidades"
    valor_patrimonio_liquido: "R$"
    percentual_indexador_posfixado: "%"
    percentual_cupom_posfixado: "%"
    percentual_taxa_prefixado: "%"
    quantidade_ativo_exterior: "unidades"
    valor_ativo_exterior: "R$"
  dados_pessoais:
    - {coluna: cpf_cnpj_emissor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras:
    - {desde: 2023-12, mudanca: "`CNPJ_FUNDO` e `TP_FUNDO` viram `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE` (adaptação à Resolução CVM 175)"}
    - {desde: 2024-03, mudanca: "as aplicações dos fundos de índice de mercado (competência 2018-06 em diante) passam a vir em `cda_fiim`, independentemente do bloco"}
    - {desde: 2025-11, mudanca: "`cda_fiim` passa a se chamar `cda_fie` e a incluir os FIDC e os FIAGRO"}
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Composição e Diversificação das Aplicações

## Resumo

Composição e Diversificação das Aplicações (CDA) dos fundos de investimento: as posições de cada fundo ou classe por bloco de ativo (títulos públicos, cotas de fundos, swaps, ativos codificados, depósitos, crédito privado, exterior e outros), em 13 tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-cda` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-cda |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização diária para os três meses mais recentes e semanal para os demais |
| Cobertura | 2023-01 a em-curso |
| Unidade (uma linha) | uma posição de um ativo na carteira de um fundo ou classe em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (competência, `DT_COMPTC`) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 61 |
| Unidades de medida | `valor_venda_negociacao`: R$; `valor_aquisicao_negociacao`: R$; `valor_mercado_posicao_final`: R$; `valor_custo_posicao_final`: R$; `quantidade_venda_negociacao`: unidades; `quantidade_aquisicao_negociacao`: unidades; `quantidade_posicao_final`: unidades; `valor_patrimonio_liquido`: R$; `percentual_indexador_posfixado`: %; `percentual_cupom_posfixado`: %; `percentual_taxa_prefixado`: %; `quantidade_ativo_exterior`: unidades; `valor_ativo_exterior`: R$ |
| Dados pessoais | `cpf_cnpj_emissor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | 2023-12: `CNPJ_FUNDO` e `TP_FUNDO` viram `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE` (adaptação à Resolução CVM 175); 2024-03: as aplicações dos fundos de índice de mercado (competência 2018-06 em diante) passam a vir em `cda_fiim`, independentemente do bloco; 2025-11: `cda_fiim` passa a se chamar `cda_fie` e a incluir os FIDC e os FIAGRO |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-cda). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/`.
- O catálogo do fetcher lista 47 arquivo(s): de `cda_fi_202301.zip` a `cda_fi_202611.zip`.
- Em 2026-11-16 conferimos 32 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2023-01, 2024-12, 2026-10).
- No bruto, o arquivo fica em `fi-cda/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: uma posição de um ativo na carteira de um fundo ou classe em uma competência (nas tabelas de blocos); o patrimônio líquido de um fundo (em `cda_fi_pl`).
- Particionado por `ano` e `mes`; o catálogo cobre 2023-01 a 2026-11, e conferimos as amostras 2023-01, 2024-12, 2026-10.
- Os blocos seguem o padrão XML do Informe CDA. As tabelas `cda_fiim` e `cda_fie` repetem as colunas de todos os blocos (31 colunas) numa só tabela; no lake, cada arquivo de origem traz uma ou outra conforme a data em que a CVM o regravou (o arquivo de 2023-01 tem `cda_fiim`; os de 2024-12 e 2026-10, `cda_fie`).
- As posições confidenciais só aparecem em `cda_fi_confid` e `cda_fie_confid`, de forma consolidada (sem o ativo), até expirar o prazo de confidencialidade; o arquivo de 2026-10 tem 55.037 linhas em `cda_fi_confid` e 770 em `cda_fie_confid`.
- Tamanho no arquivo de 2026-10: `cda_fi_blc_4` (demais ativos codificados) tem 132.385 linhas, `cda_fi_blc_8` 141.808, `cda_fi_blc_7` 55.567 e `cda_fi_pl` 24.775 fundos ou classes. O catálogo deste dataset parte de 2023-01; os anos de 2021 e 2022 saem em arquivos anuais e estão no dataset [`fi-cda-historico`](fi-cda-historico.md).
- Este dataset reúne 13 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `cda_fi_blc_1` | 23 | 44.689 | `cnpj`, `emissor_ligado`, `tipo_negociacao`, `codigo_isin` | bloco 1: títulos públicos do Selic |
| `cda_fi_blc_2` | 23 | 182.884 | `cnpj`, `cnpj_fundo_cota`, `codigo_subclasse` | bloco 2: cotas de fundos de investimento |
| `cda_fi_blc_3` | 20 | 308 | `cnpj`, `tipo_aplicacao`, `codigo_swap` | bloco 3: swaps |
| `cda_fi_blc_4` | 23 | 237.292 | `cnpj`, `tipo_aplicacao`, `tipo_negociacao`, `codigo_ativo` | bloco 4: demais ativos codificados (ações, debêntures, opções e outros) |
| `cda_fi_blc_5` | 31 | 70.622 | não determinada | bloco 5: depósitos a prazo e outros títulos de instituições financeiras |
| `cda_fi_blc_6` | 31 | 11.144 | não determinada | bloco 6: títulos do agronegócio e de crédito privado |
| `cda_fi_blc_7` | 34 | 59.691 | `cnpj`, `nome_emissor`, `data_vencimento`, `codigo_ativo_bv_mercado` | bloco 7: investimentos no exterior |
| `cda_fi_blc_8` | 22 | 223.365 | não determinada | bloco 8: demais ativos não codificados |
| `cda_fi_confid` | 10 | 55.037 | `cnpj`, `tipo_aplicacao` | aplicações sob prazo de confidencialidade, só em forma consolidada |
| `cda_fi_pl` | 7 | 26.304 | `cnpj` | patrimônio líquido de cada fundo ou classe na competência |
| `cda_fie` | 31 | 15.390 | não determinada | aplicações dos fundos estruturados (índice de mercado, FIDC e FIAGRO), em qualquer bloco; nome usado desde 2025-11 (antes, `cda_fiim`) |
| `cda_fie_confid` | 11 | 770 | `cnpj`, `valor_mercado_posicao_final` | aplicações dos fundos estruturados sob prazo de confidencialidade |
| `cda_fiim` | 31 | 4.467 | não determinada | aplicações dos fundos de índice de mercado (FIIM), em qualquer bloco; nome usado de 2024-03 a 2025-11 (depois, `cda_fie`) |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_fundo_classe` | `TP_FUNDO` / `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_fundo` quando a coluna da fonte é TP_FUNDO (o tipo do fundo, modelo anterior à RCVM 175) e a `tipo_classe` quando é TP_FUNDO_CLASSE (o tipo da classe, depois da RCVM 175). | — | 2023-01 a 2026-11 |
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2023-01 a 2026-11 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2023-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2023-01 a 2026-11 |
| `tipo_aplicacao` | `TP_APLIC` | texto | Tipo de aplicação. Presente em 12 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `valor_venda_negociacao` | `VL_VENDA_NEGOC` | decimal | Valor das vendas dos negócios realizados no mês. Presente em 12 das 13 tabelas do dataset. | R$ | 2023-01 a 2026-11 |
| `valor_aquisicao_negociacao` | `VL_AQUIS_NEGOC` | decimal | Valor das aquisições dos negócios realizados no mês. Presente em 12 das 13 tabelas do dataset. | R$ | 2023-01 a 2026-11 |
| `valor_mercado_posicao_final` | `VL_MERC_POS_FINAL` | decimal | Valor de mercado da posição final. Presente em 12 das 13 tabelas do dataset. | R$ | 2023-01 a 2026-11 |
| `valor_custo_posicao_final` | `VL_CUSTO_POS_FINAL` | decimal | Valor de custo da posição final. Presente em 12 das 13 tabelas do dataset. | R$ | 2023-01 a 2026-11 |
| `data_confidencial_aplicacao` | `DT_CONFID_APLIC` | data | Prazo de confidencialidade da aplicação. Presente em 12 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `tipo_ativo` | `TP_ATIVO` | texto | Tipo de ativo. Presente em 10 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `emissor_ligado` | `EMISSOR_LIGADO` | lógico | Indica se o emissor da aplicação é ligado ao gestor ou administrador do fundo de investimento. Presente em 10 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `tipo_negociacao` | `TP_NEGOC` | texto | Tipo de negociação. Presente em 10 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `quantidade_venda_negociacao` | `QT_VENDA_NEGOC` | decimal | Quantidade de vendas dos negócios realizados no mês. Presente em 10 das 13 tabelas do dataset. | unidades | 2023-01 a 2026-11 |
| `quantidade_aquisicao_negociacao` | `QT_AQUIS_NEGOC` | decimal | Quantidade de aquisições dos negócios realizados no mês. Presente em 10 das 13 tabelas do dataset. | unidades | 2023-01 a 2026-11 |
| `quantidade_posicao_final` | `QT_POS_FINAL` | decimal | Quantidade da posição final. Presente em 10 das 13 tabelas do dataset. | unidades | 2023-01 a 2026-11 |
| `data_vencimento` | `DT_VENC` | data | Data de vencimento. Presente em 6 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `nome_emissor` | `EMISSOR` | texto | Nome do Emissor. Presente em 6 das 13 tabelas do dataset. | — | 2023-01 a 2026-11 |
| `descricao_ativo` | `DS_ATIVO` | texto | Descrição do ativo. Só nas tabelas cda_fi_BLC_4, cda_fi_BLC_8, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `tipo_pessoa_emissor` | `PF_PJ_EMISSOR` | texto | Indica se o emissor é pessoa física ou jurídica. Só nas tabelas cda_fi_BLC_6, cda_fi_BLC_8, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `cpf_cnpj_emissor` | `CPF_CNPJ_EMISSOR` | texto | Informa o código de identificação do emissor, pessoa física ou jurídica. Só nas tabelas cda_fi_BLC_6, cda_fi_BLC_8, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `risco_emissor` | `RISCO_EMISSOR` | lógico | Indica se o emissor do título possui classificação de risco. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `codigo_documento` | `ID_DOC` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. Só nas tabelas cda_fie, cda_fie_CONFID, cda_fiim. | — | 2023-01 a 2026-11 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só nas tabelas cda_fi_PL, cda_fie, cda_fiim. | R$ | 2023-01 a 2026-11 |
| `codigo_ativo` | `CD_ATIVO` | texto | Código do ativo. Só nas tabelas cda_fi_BLC_4, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `codigo_selic` | `CD_SELIC` | texto | Código SELIC. Só nas tabelas cda_fi_BLC_1, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `data_inicio_vigencia` | `DT_INI_VIGENCIA` | data | Data início da vigência. Só nas tabelas cda_fi_BLC_4, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `codigo_pais` | `CD_PAIS` | texto | Código do país. Só nas tabelas cda_fi_BLC_7, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `nome_pais` | `PAIS` | texto | País. Só nas tabelas cda_fi_BLC_7, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `codigo_bv_mercado` | `CD_BV_MERC` | texto | Código da Bolsa ou Mercado de balcão. Só nas tabelas cda_fi_BLC_7, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `bv_mercado` | `BV_MERC` | texto | Bolsa ou Mercado de balcão. Só nas tabelas cda_fi_BLC_7, cda_fie, cda_fiim. | — | 2023-01 a 2026-11 |
| `codigo_isin` | `CD_ISIN` | texto | Código ISIN (International Securities Identification Number). Só nas tabelas cda_fi_BLC_1, cda_fi_BLC_4. | — | 2023-01 a 2026-11 |
| `titulo_posfixado` | `TITULO_POSFX` | lógico | Indica se é título pós-fixado. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | — | 2023-01 a 2026-11 |
| `codigo_indexador_posfixado` | `CD_INDEXADOR_POSFX` | texto | Código do indexador (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | — | 2023-01 a 2026-11 |
| `descricao_indexador_posfixado` | `DS_INDEXADOR_POSFX` | texto | Descrição do indexador (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | — | 2023-01 a 2026-11 |
| `percentual_indexador_posfixado` | `PR_INDEXADOR_POSFX` | número | Percentual do indexador (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | % | 2023-01 a 2026-11 |
| `percentual_cupom_posfixado` | `PR_CUPOM_POSFX` | número | Percentual do cupom (somente pós-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | % | 2023-01 a 2026-11 |
| `percentual_taxa_prefixado` | `PR_TAXA_PREFX` | número | Percentual da taxa contratada (somente pré-fixados). Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_6. | % | 2023-01 a 2026-11 |
| `nome_agencia_risco` | `AG_RISCO` | texto | Nome da agência de classificação de risco. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7. | — | 2023-01 a 2026-11 |
| `data_risco` | `DT_RISCO` | data | Data da classificação de risco. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7. | — | 2023-01 a 2026-11 |
| `grau_risco` | `GRAU_RISCO` | texto | Grau de risco atribuído. Só nas tabelas cda_fi_BLC_5, cda_fi_BLC_7. | — | 2023-01 a 2026-11 |
| `tipo_titulo_publico` | `TP_TITPUB` | texto | Tipo de título público. Só na tabela cda_fi_BLC_1. | — | 2023-01 a 2026-11 |
| `data_emissao` | `DT_EMISSAO` | data | Data de emissão. Só na tabela cda_fi_BLC_1. | — | 2023-01 a 2026-11 |
| `cnpj_fundo_cota` | `CNPJ_FUNDO_CLASSE_COTA` / `CNPJ_FUNDO_COTA` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj fundo classe cota. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela cda_fi_BLC_2. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2023-01 a 2026-11 |
| `nome_fundo_cota` | `NM_FUNDO_CLASSE_SUBCLASSE_COTA` / `NM_FUNDO_COTA` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nm fundo classe subclasse cota. Só na tabela cda_fi_BLC_2. | — | 2023-01 a 2026-11 |
| `codigo_subclasse` | `ID_SUBCLASSE` | texto | Identificador da subclasse. Só na tabela cda_fi_BLC_2. | — | 2023-01 a 2026-11 |
| `codigo_swap` | `CD_SWAP` | texto | Código SWAP. Só na tabela cda_fi_BLC_3. | — | 2023-01 a 2026-11 |
| `descricao_swap` | `DS_SWAP` | texto | Descrição do tipo de ativo SWAP. Só na tabela cda_fi_BLC_3. | — | 2023-01 a 2026-11 |
| `data_fim_vigencia` | `DT_FIM_VIGENCIA` | data | Data fim da vigência. Só na tabela cda_fi_BLC_4. | — | 2023-01 a 2026-11 |
| `cnpj_emissor` | `CNPJ_EMISSOR` | texto | CNPJ do emissor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela cda_fi_BLC_5. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2023-01 a 2026-11 |
| `titulo_cetip` | `TITULO_CETIP` | lógico | Indica se é título registrado na CETIP. Só na tabela cda_fi_BLC_6. | — | 2023-01 a 2026-11 |
| `titulo_garantia` | `TITULO_GARANTIA` | lógico | Indica se o título possui garantia ou seguro. Só na tabela cda_fi_BLC_6. | — | 2023-01 a 2026-11 |
| `cnpj_instituicao_financeira_coobrigacao` | `CNPJ_INSTITUICAO_FINANC_COOBR` | texto | CNPJ da instituição financeira com coobrigação. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela cda_fi_BLC_6. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2023-01 a 2026-11 |
| `investimento_coletivo` | `INVEST_COLETIVO` | lógico | Indica se é veículo de investimento coletivo. Só na tabela cda_fi_BLC_7. `S` (também `s`) é verdadeiro e `N`, falso. | — | 2023-01 a 2026-11 |
| `investimento_coletivo_gestor` | `INVEST_COLETIVO_GESTOR` | lógico | Indica se a gestão da carteira do veículo de investimento coletivo conta com influência, direta ou indireta, do gestor. Só na tabela cda_fi_BLC_7. `S` (também `s`) é verdadeiro e `N`, falso. | — | 2023-01 a 2026-11 |
| `codigo_ativo_bv_mercado` | `CD_ATIVO_BV_MERC` | texto | Código do ativo na Bolsa ou Mercado de balcão onde foi adquirido. Só na tabela cda_fi_BLC_7. | — | 2023-01 a 2026-11 |
| `descricao_ativo_exterior` | `DS_ATIVO_EXTERIOR` | texto | Descrição do ativo no exterior. Só na tabela cda_fi_BLC_7. | — | 2023-01 a 2026-11 |
| `quantidade_ativo_exterior` | `QT_ATIVO_EXTERIOR` | inteiro | Quantidade de ativos no exterior. Só na tabela cda_fi_BLC_7. | unidades | 2023-01 a 2026-11 |
| `valor_ativo_exterior` | `VL_ATIVO_EXTERIOR` | número | Valor do ativo no exterior. Só na tabela cda_fi_BLC_7. | R$ | 2023-01 a 2026-11 |

## No lake
- Dataset `cvm/fi-cda`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-cda.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 59 colunas: é a união das colunas das 13 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-cda.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Troca de coluna de identificação em 2023-12.** Até 2023-11 o CNPJ do fundo está em `cnpj` (e há `tipo_fundo_classe`); de 2023-12 em diante, em `cnpj` e `tipo_fundo_classe`. Nos blocos de cotas (`cda_fi_blc_2`), a coluna da cota investida também muda (`cnpj_fundo_cota` para `cnpj_fundo_cota`).
- **Fundos de índice, FIDC e FIAGRO ficam fora dos blocos.** Nenhum dos 689 CNPJ de `cda_fie` (arquivo de 2026-10) aparece nos blocos 1 a 8 do mesmo mês: a carteira desses fundos está em `cda_fie` (antes, `cda_fiim`), não nos blocos. Junte as tabelas para ter a carteira completa; `cda_fi_pl` traz o patrimônio líquido de cada fundo.
- **Colunas quase vazias.** `valor_custo_posicao_final` e `data_confidencial_aplicacao` têm mais de 98% de nulos na maioria dos blocos do arquivo de 2026-10.
- **`cpf_cnpj_emissor` mistura CPF e CNPJ.** Em `cda_fi_blc_6` do arquivo de 2026-10, 1.542 das 1.547 linhas preenchidas são CNPJ e 5 são CPF (11 dígitos); o formato varia entre tabelas (com e sem máscara). O fetcher e o lake preservam o que a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 59 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cnpj_fundo_cota`, `cnpj_emissor`, `cnpj_instituicao_financeira_coobrigacao` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf_cnpj_emissor` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Patrimônio líquido total informado no CDA por competência (esquema desde 2023-12).

```python
import duckdb

duckdb.sql("""
    SELECT data_competencia, count(*) AS fundos_e_classes, sum(valor_patrimonio_liquido) AS pl
    FROM read_parquet('lake/cvm/fi-cda/**/*__cda_fi_pl_*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-cda
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/CDA/
