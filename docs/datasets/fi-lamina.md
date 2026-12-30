---
dataset:
  id: fi-lamina
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Lâmina de Informações Essenciais (CVM)"
  resumo: "Lâmina de informações essenciais dos fundos de investimento (ICVM 555): perfil de risco, objetivo, política de investimento, taxas, rentabilidade histórica e cenários de simulação, em quatro tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-lamina
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-lamina"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal (os arquivos recentes foram regravados em 2026-11-14)"
  cobertura: {inicio: 2014-01, fim: em-curso}
  unidade: "a lâmina de um fundo em um mês (tabela `lamina_fi`); uma linha de carteira, de rentabilidade anual ou de rentabilidade mensal da lâmina (nas demais tabelas)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (fim do mês, `DT_COMPTC`)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [], colunas: 91}
  unidades_de_medida:
    percentual_patrimonio_liquido_ativo_exterior: "%"
    percentual_patrimonio_liquido_ativo_credito_privado: "%"
    percentual_patrimonio_liquido_alavancagem: "%"
    percentual_ativo_emissor: "%"
    percentual_patrimonio_liquido_aplicacao_maximo_fundo_unico: "%"
    valor_investimento_inicial_minimo: "R$"
    valor_investimento_adicional: "R$"
    valor_resgate_minimo: "R$"
    valor_minimo_permanente: "R$"
    quantidade_dia_carencia: "dias"
    quantidade_dia_conversao_cota_compra: "cotas"
    quantidade_dia_conversao_cota_resgate: "cotas"
    quantidade_dia_pagto_resgate: "dias"
    taxa_administracao: "%"
    taxa_administracao_minimo: "%"
    taxa_administracao_maximo: "%"
    taxa_entrada: "%"
    quantidade_dia_saida: "dias"
    taxa_saida: "%"
    percentual_patrimonio_liquido_despesa: "%"
    valor_patrimonio_liquido: "R$"
    classe_risco_administrador: "sem unidade definida pela fonte"
    percentual_rentabilidade_fundo_5ano: "%"
    percentual_variacao_indice_referencia_5ano: "%"
    quantidade_ano_perda: "unidades"
    percentual_variacao_performance: "%"
    ano_exemplo: "ano"
    ano_anterior_exemplo: "ano"
    valor_resgate_exemplo: "R$"
    valor_imposto_exemplo: "R$"
    valor_taxa_entrada_exemplo: "R$"
    valor_taxa_saida_exemplo: "R$"
    valor_ajuste_performance_exemplo: "R$"
    valor_despesa_exemplo: "R$"
    valor_despesa_3ano: "R$"
    valor_despesa_5ano: "R$"
    valor_retorno_3ano: "R$"
    valor_retorno_5ano: "R$"
    percentual_patrimonio_liquido_ativo: "%"
    ano_rentabilidade: "ano"
    percentual_rentabilidade_ano: "%"
    percentual_variacao_indice_referencia_ano: "%"
    percentual_performance_indice_referencia_ano: "%"
    mes_rentabilidade: "mês"
    percentual_rentabilidade_mes: "%"
    percentual_variacao_indice_referencia_mes: "%"
    percentual_performance_indice_referencia_mes: "%"
  dados_pessoais:
    - {coluna: endereco_eletronico, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_eletronico_despesa, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_sac, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_eletronico_reclamacao, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras:
    - {desde: 2023-11, mudanca: "`CNPJ_FUNDO` vira `CNPJ_FUNDO_CLASSE`, e entram `TP_FUNDO_CLASSE` e `ID_SUBCLASSE` (adaptação à Resolução CVM 175)"}
  revisado_em: 2026-12-30
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Lâmina de Informações Essenciais

## Resumo

Lâmina de informações essenciais dos fundos de investimento (ICVM 555): perfil de risco, objetivo, política de investimento, taxas, rentabilidade histórica e cenários de simulação, em quatro tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-lamina` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-lamina |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-lamina |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal (os arquivos recentes foram regravados em 2026-11-14) |
| Cobertura | 2014-01 a em-curso |
| Unidade (uma linha) | a lâmina de um fundo em um mês (tabela `lamina_fi`); uma linha de carteira, de rentabilidade anual ou de rentabilidade mensal da lâmina (nas demais tabelas) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (fim do mês, `DT_COMPTC`) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 91 |
| Unidades de medida | `percentual_patrimonio_liquido_ativo_exterior`: %; `percentual_patrimonio_liquido_ativo_credito_privado`: %; `percentual_patrimonio_liquido_alavancagem`: %; `percentual_ativo_emissor`: %; `percentual_patrimonio_liquido_aplicacao_maximo_fundo_unico`: %; `valor_investimento_inicial_minimo`: R$; `valor_investimento_adicional`: R$; `valor_resgate_minimo`: R$; `valor_minimo_permanente`: R$; `quantidade_dia_carencia`: dias; `quantidade_dia_conversao_cota_compra`: cotas; `quantidade_dia_conversao_cota_resgate`: cotas; `quantidade_dia_pagto_resgate`: dias; `taxa_administracao`: %; `taxa_administracao_minimo`: %; `taxa_administracao_maximo`: %; `taxa_entrada`: %; `quantidade_dia_saida`: dias; `taxa_saida`: %; `percentual_patrimonio_liquido_despesa`: %; `valor_patrimonio_liquido`: R$; `classe_risco_administrador`: sem unidade definida pela fonte; `percentual_rentabilidade_fundo_5ano`: %; `percentual_variacao_indice_referencia_5ano`: %; `quantidade_ano_perda`: unidades; `percentual_variacao_performance`: %; `ano_exemplo`: ano; `ano_anterior_exemplo`: ano; `valor_resgate_exemplo`: R$; `valor_imposto_exemplo`: R$; `valor_taxa_entrada_exemplo`: R$; `valor_taxa_saida_exemplo`: R$; `valor_ajuste_performance_exemplo`: R$; `valor_despesa_exemplo`: R$; `valor_despesa_3ano`: R$; `valor_despesa_5ano`: R$; `valor_retorno_3ano`: R$; `valor_retorno_5ano`: R$; `percentual_patrimonio_liquido_ativo`: %; `ano_rentabilidade`: ano; `percentual_rentabilidade_ano`: %; `percentual_variacao_indice_referencia_ano`: %; `percentual_performance_indice_referencia_ano`: %; `mes_rentabilidade`: mês; `percentual_rentabilidade_mes`: %; `percentual_variacao_indice_referencia_mes`: %; `percentual_performance_indice_referencia_mes`: % |
| Dados pessoais | `endereco_eletronico` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_eletronico_despesa` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_sac` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_eletronico_reclamacao` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | 2023-11: `CNPJ_FUNDO` vira `CNPJ_FUNDO_CLASSE`, e entram `TP_FUNDO_CLASSE` e `ID_SUBCLASSE` (adaptação à Resolução CVM 175) |
| Revisado em | 2026-12-30 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-lamina). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/LAMINA/DADOS/`.
- O catálogo do fetcher lista 156 arquivo(s) em 2026-12-25: 60 na subpasta `HIST/` (de `lamina_fi_201401.zip` a `lamina_fi_201812.zip`, anos fechados) e 96 na pasta principal (de `lamina_fi_201901.zip` a `lamina_fi_202612.zip`).
- Em 2026-11-16 conferimos 12 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2019-01, 2022-12, 2026-10).
- No bruto, o arquivo fica em `fi-lamina/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: a lâmina de um fundo em um mês (tabela `lamina_fi`); uma linha de carteira, de rentabilidade anual ou de rentabilidade mensal da lâmina (nas demais tabelas).
- Particionado por `ano` e `mes`; o catálogo cobre 2014-01 a 2026-12, e conferimos as amostras 2014-01, 2016-06, 2018-12 (subpasta `HIST/`), 2019-01, 2022-12 e 2026-10.
- Os 60 arquivos de `HIST/` (2014-01 a 2018-12) têm as mesmas quatro tabelas, e `lamina_fi` com 76 colunas (as outras 3 do contrato, de 2019 em diante, ficam nulas). Em 2026-12-25 baixamos e convertimos 3 (2014-01, 2016-06 e 2018-12: 12 Parquet, 123.059 linhas, iguais às do bruto), sem mudar o contrato; as lâminas são 12 em 2014-01, 3.075 em 2016-06 e 3.411 em 2018-12; os cabeçalhos dos 60 arquivos foram lidos por requisição parcial e todos têm só colunas do contrato. Em 2026-12-27 os 155 arquivos mensais (2014-01 a 2026-11) foram convertidos inteiros: 620 Parquet e 10.261.281 linhas, o mesmo número de linhas dos CSV. Os de 2014-02 a 2015-12 trazem valores que o contrato da versão anterior não aceitava (ver Cuidados de uso).
- O arquivo de 2022-12 tem 5.469 lâminas (uma por fundo, `cnpj` único), o de 2019-01 tem 3.412 e o de 2026-10 tem 968 linhas (967 CNPJ): o número de lâminas cai (968 em 2026-10 contra 5.469 em 2022-12) e a fonte não explica a queda.
- O horário-limite de aplicação e resgate (`hora_aplicacao_resgate`, tabela `lamina_fi`) é `time`, lido em quatro desenhos da fonte (`15:00` e `15:00:00`, `15h00` e `13h`, `1500`, `16`), com o texto original ao lado em `texto_hora_aplicacao_resgate`. 1.496 dos 543.052 valores preenchidos (0,28%) não são uma hora do dia (`09:0016:00`, dois horários colados; `2:30 PM`; `14:00h`; `Até 14:00`; `9h às 16 h`; `Não há`; `*`) e ficam nulos na hora, contados em `quantilica.cast_nulls`; o pior mês é 2014-03, com 5,2%. Os dígitos soltos (`16`, `1500`) foram conferidos por CNPJ entre meses: os mesmos fundos aparecem com horas-limite do dia (`16:00`, `15:50`, `14:30`; `15:00`, `17:00`), nunca com durações ou quantidades.
- As tabelas `lamina_fi_carteira`, `lamina_fi_rentab_ano` e `lamina_fi_rentab_mes` ligam-se a `lamina_fi` pelo CNPJ (e `codigo_subclasse`, quando houver) na mesma competência.
- Este dataset reúne 4 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `lamina_fi` | 80 | 5.469 | não determinada | a lâmina: perfil, objetivo, taxas, condições de aplicação e resgate, cenários (80 colunas) |
| `lamina_fi_carteira` | 8 | 17.401 | `cnpj`, `tipo_ativo` | a carteira do fundo por tipo de ativo, em percentual do patrimônio líquido |
| `lamina_fi_rentab_ano` | 11 | 20.613 | `cnpj`, `ano_rentabilidade` | a rentabilidade anual do fundo e do benchmark |
| `lamina_fi_rentab_mes` | 11 | 59.040 | `cnpj`, `mes_rentabilidade` | a rentabilidade mensal do fundo e do benchmark |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2014-01 a 2026-11 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2014-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2014-01 a 2026-11 |
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | 2023-11 a 2026-11 |
| `codigo_subclasse` | `ID_SUBCLASSE` | texto | Identificador da subclasse. | — | 2023-11 a 2026-11 |
| `nome_fantasia` | `NM_FANTASIA` | texto | Nome fantasia do fundo. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `endereco_eletronico` | `ENDER_ELETRONICO` | texto | Endereço eletrônico. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `publico_alvo` | `PUBLICO_ALVO` | texto | Público-alvo. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `restricao_investimento` | `RESTR_INVEST` | texto | Restrições de investimento. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `objetivo` | `OBJETIVO` | texto | Objetivos do fundo. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `polit_investimento` | `POLIT_INVEST` | texto | Política de investimento. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `percentual_patrimonio_liquido_ativo_exterior` | `PR_PL_ATIVO_EXTERIOR` | número | Percentual do PL que pode ser aplicado em ativos do exterior. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `percentual_patrimonio_liquido_ativo_credito_privado` | `PR_PL_ATIVO_CRED_PRIV` | número | Percentual do PL que pode ser aplicado em crédito privado. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `percentual_patrimonio_liquido_alavancagem` | `PR_PL_ALAVANC` | número | Limite de alavancagem (% em relação ao PL). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `percentual_ativo_emissor` | `PR_ATIVO_EMISSOR` | número | Limite de concentração em ativos de um só emissor que não seja a União Federal. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `derivativos_protecao_carteira` | `DERIV_PROTECAO_CARTEIRA` | lógico | Indica se o fundo utiliza derivativos apenas para proteção da carteira. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `risco_perda` | `RISCO_PERDA` | lógico | Indica se as estratégias de investimento do fundo podem resultar em perdas patrimoniais significativas para seus cotistas. Só na tabela lamina_fi. O domínio na fonte é S/N (`s` e `n` minúsculos são lidos como S e N); o `-` (não informado) vira nulo sem contar como falha, e `0`, `1`, `F` ou `5`, fora do domínio, também viram nulos e contam em `quantilica.cast_nulls`, sem serem lidos como verdadeiro ou falso. Esses valores aparecem sobretudo nos arquivos de 2014 e 2015, com casos isolados em 2016 e 2023 (inclusive um `5` em 2016-06 e outro em 2016-07); a tolerância é de 1% das linhas de cada arquivo. | — | 2014-01 a 2026-11 |
| `risco_perda_negativo` | `RISCO_PERDA_NEGATIVO` | lógico | Indica se as estratégias de investimento do fundo podem resultar em perdas superiores ao capital aplicado e a consequente obrigação do cotista de aportar recursos adicionais para cobrir o prejuízo do fundo. Só na tabela lamina_fi. O domínio na fonte é S/N (`s` e `n` minúsculos são lidos como S e N); o `-` (não informado) vira nulo sem contar como falha, e `0` ou `1`, fora do domínio, também viram nulos e contam em `quantilica.cast_nulls`, sem serem lidos como verdadeiro ou falso. Esses valores aparecem sobretudo nos arquivos de 2014 e 2015, com casos isolados em 2016; a tolerância é de 1% das linhas de cada arquivo. | — | 2014-01 a 2026-11 |
| `percentual_patrimonio_liquido_aplicacao_maximo_fundo_unico` | `PR_PL_APLIC_MAX_FUNDO_UNICO` | número | Percentual máximo do PL que pode ser aplicado em um só fundo de investimento. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `valor_investimento_inicial_minimo` | `INVEST_INICIAL_MIN` | decimal | Investimento inicial mínimo. Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_investimento_adicional` | `INVEST_ADIC` | decimal | Investimento adicional. Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_resgate_minimo` | `RESGATE_MIN` | decimal | Resgate mínimo. Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `hora_aplicacao_resgate` | `HORA_APLIC_RESGATE` | hora | Horário-limite para aplicação e resgate. Só na tabela lamina_fi. A fonte escreve a hora de quatro maneiras: `15:00` e `15:00:00` (97,8% dos valores), `15h00` e `13h` (1,9%), `1500` (quatro dígitos) e `16` (dois dígitos, a hora cheia), que juntos são 0,09%; uma hora de um dígito (`9:30`) também vale. O que não é uma hora do dia fica nulo e conta em `quantilica.cast_nulls`: dois horários colados (`09:0016:00`), `2:30 PM`, `14:00h`, `13:00:`, `Até 14:00`, `9h às 16 h`, `Não há`, `*`, `0`. São 1.496 dos 543.052 valores preenchidos (0,28%) nos 155 meses; oito meses passam de 1% (2014-03 a 2014-09 e 2016-07; o pior, 2014-03, tem 5,2%) e nos outros 147 a fração é menor que 1%, e por isso o limite desta coluna é 8%. Os dígitos soltos foram conferidos por CNPJ entre meses: os fundos com `16`, `1500` e `1700` aparecem em outros meses com horas-limite do dia (`16:00`, `15:50`, `14:30`, `15:00`, `17:00`). O texto original está em `texto_hora_aplicacao_resgate`. | — | 2014-01 a 2026-11 |
| `texto_hora_aplicacao_resgate` | `HORA_APLIC_RESGATE (texto original)` | texto | Horário para aplicação e resgate como a CVM publica, sem leitura (`15:00`, `15h00`, `09:0016:00`, `2:30 PM`, `Não há`...). Só na tabela lamina_fi. Antes desta versão a coluna se chamava `horario_aplicacao_resgate`. O conversor a copia da coluna `HORA_APLIC_RESGATE` do CSV. | — | 2014-01 a 2026-11 |
| `valor_minimo_permanente` | `VL_MIN_PERMAN` | decimal | Valor mínimo para permanência. Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `quantidade_dia_carencia` | `QT_DIA_CAREN` | inteiro | Número de dias de carência. Só na tabela lamina_fi. | dias | 2014-01 a 2026-11 |
| `condicao_carencia` | `CONDIC_CAREN` | texto | Condições do período de carência. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `conversao_cota_compra` | `CONVERSAO_COTA_COMPRA` | texto | Evento considerado para o cálculo do valor das cotas compradas. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `quantidade_dia_conversao_cota_compra` | `QT_DIA_CONVERSAO_COTA_COMPRA` | inteiro | Número de dias para conversão de cotas contado da data da aplicação. Só na tabela lamina_fi. | cotas | 2014-01 a 2026-11 |
| `conversao_cota_cancelamento` | `CONVERSAO_COTA_CANC` | texto | Evento considerado para o cálculo do valor das cotas canceladas. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `quantidade_dia_conversao_cota_resgate` | `QT_DIA_CONVERSAO_COTA_RESGATE` | inteiro | Número de dias para conversão de cotas após o pedido de resgate. Só na tabela lamina_fi. | cotas | 2014-01 a 2026-11 |
| `tipo_dia_pagto_resgate` | `TP_DIA_PAGTO_RESGATE` | texto | Tipo de prazo para o efetivo pagamento dos resgates. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `quantidade_dia_pagto_resgate` | `QT_DIA_PAGTO_RESGATE` | inteiro | Prazo para o efetivo pagamento dos resgates, contado a partir da data do pedido. Só na tabela lamina_fi. | dias | 2014-01 a 2026-11 |
| `tipo_taxa_administracao` | `TP_TAXA_ADM` | texto | Tipo da taxa de administração. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `taxa_administracao` | `TAXA_ADM` | número | Taxa de administração. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `taxa_administracao_minimo` | `TAXA_ADM_MIN` | número | Taxa de administração mínima (quando variável). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `taxa_administracao_maximo` | `TAXA_ADM_MAX` | número | Taxa de administração máxima (quando variável). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `taxa_administracao_observacao` | `TAXA_ADM_OBS` | texto | Comentários ou esclarecimentos sobre a taxa de administração. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `taxa_entrada` | `TAXA_ENTR` | número | Taxa de entrada. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `condicao_entrada` | `CONDIC_ENTR` | texto | Condições de entrada. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `quantidade_dia_saida` | `QT_DIA_SAIDA` | inteiro | Número de dias de saída para resgatar suas cotas do fundo. Só na tabela lamina_fi. | dias | 2014-01 a 2026-11 |
| `taxa_saida` | `TAXA_SAIDA` | número | Taxa de saída. Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `condicao_saida` | `CONDIC_SAIDA` | texto | Condições de saída. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `taxa_performance` | `TAXA_PERFM` | texto | Taxa de performance. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `percentual_patrimonio_liquido_despesa` | `PR_PL_DESPESA` | número | Despesas pagas pelo fundo (em % do PL diário médio). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `data_inicio_despesa` | `DT_INI_DESPESA` | data | Início do período considerado para o cálculo das despesas. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `data_fim_despesa` | `DT_FIM_DESPESA` | data | Fim do período considerado para o cálculo das despesas. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `endereco_eletronico_despesa` | `ENDER_ELETRONICO_DESPESA` | texto | Endereço eletrônico do administrador onde a descrição das despesas do fundo pode ser encontrada. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `classe_risco_administrador` | `CLASSE_RISCO_ADMIN` | inteiro | Risco do fundo de acordo com a classificação do administrador (escala de 1 a 5). Só na tabela lamina_fi. | sem unidade definida pela fonte | 2014-01 a 2026-11 |
| `percentual_rentabilidade_fundo_5ano` | `PR_RENTAB_FUNDO_5ANO` | número | Rentabilidade acumulada nos últimos 5 anos (valor percentual). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `indice_referencia` | `INDICE_REFER` | texto | Índice de referência do fundo. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `percentual_variacao_indice_referencia_5ano` | `PR_VARIACAO_INDICE_REFER_5ANO` | número | Variação do índice de referência do fundo, nos últimos 5 anos (valor percentual). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `quantidade_ano_perda` | `QT_ANO_PERDA` | inteiro | Número de anos em que o fundo perdeu parte do patrimônio que detinha no início do respectivo ano. Só na tabela lamina_fi. | unidades | 2014-01 a 2026-11 |
| `data_inicio_atividade_5ano` | `DT_INI_ATIV_5ANO` | data | Data de início do funcionamento do fundo (quando o fundo tiver sido constituído há menos de 5 anos). Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `ano_sem_rentabilidade` | `ANO_SEM_RENTAB` | texto | Anos em que não foram apresentados dados de rentabilidade. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `calculo_rentabilidade_fundo_gatilho` | `CALC_RENTAB_FUNDO_GATILHO` | texto | Descrição da fórmula de cálculo da rentabilidade do fundo, incluindo todas as condições (gatilhos) e cláusulas que afetarão o desempenho. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `percentual_variacao_performance` | `PR_VARIACAO_PERFM` | número | Variação do desempenho do fundo (valor percentual). Só na tabela lamina_fi. | % | 2014-01 a 2026-11 |
| `calculo_rentabilidade_fundo` | `CALC_RENTAB_FUNDO` | texto | Fórmula de cálculo de sua rentabilidade. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `rentabilidade_gatilho` | `RENTAB_GATILHO` | texto | Indicação dos valores dos cenários ou gatilhos que afetam a rentabilidade. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `descricao_rentabilidade_gatilho` | `DS_RENTAB_GATILHO` | texto | Descrição de como o cenário/gatilho afeta a variação do desempenho do fundo. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `ano_exemplo` | `ANO_EXEMPLO` | inteiro | Ano de referência (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | ano | 2014-01 a 2026-11 |
| `ano_anterior_exemplo` | `ANO_ANTER_EXEMPLO` | inteiro | Ano anterior ao de referência (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | ano | 2014-01 a 2026-11 |
| `valor_resgate_exemplo` | `VL_RESGATE_EXEMPLO` | decimal | Valor que poderia ser resgatado já deduzido dos impostos (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_imposto_exemplo` | `VL_IMPOSTO_EXEMPLO` | decimal | Valor dos impostos que seriam pagos (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_taxa_entrada_exemplo` | `VL_TAXA_ENTR_EXEMPLO` | decimal | Valor da taxa de ingresso (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_taxa_saida_exemplo` | `VL_TAXA_SAIDA_EXEMPLO` | decimal | Valor da taxa de saída (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_ajuste_performance_exemplo` | `VL_AJUSTE_PERFM_EXEMPLO` | decimal | Valor do ajuste sobre performance individual (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_despesa_exemplo` | `VL_DESPESA_EXEMPLO` | decimal | Valor total das despesas do fundo (exemplo para comparar custos e benefícios de se investir no fundo). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_despesa_3ano` | `VL_DESPESA_3ANO` | decimal | Despesas previstas para 3 anos (se a taxa total de despesas se mantiver constante). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_despesa_5ano` | `VL_DESPESA_5ANO` | decimal | Despesas previstas para 5 anos (se a taxa total de despesas se mantiver constante). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_retorno_3ano` | `VL_RETORNO_3ANO` | decimal | Retorno bruto hipotético para 3 anos após dedução das despesas e do valor do investimento original (antes da incidência de impostos, de taxas de ingresso e/ou saída, ou de taxa de performance). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `valor_retorno_5ano` | `VL_RETORNO_5ANO` | decimal | Retorno bruto hipotético para 5 anos após dedução das despesas e do valor do investimento original (antes da incidência de impostos, de taxas de ingresso e/ou saída, ou de taxa de performance). Só na tabela lamina_fi. | R$ | 2014-01 a 2026-11 |
| `remuneracao_distribuicao` | `REMUN_DISTRIB` | texto | Descrição da forma de remuneração dos distribuidores. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `distribuicao_gestor_unico` | `DISTRIB_GESTOR_UNICO` | texto | Informa se o principal distribuidor oferta, para o público alvo do fundo, preponderantemente fundos geridos por um único gestor, ou por gestores ligados a um mesmo grupo econômico. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `conflito_venda` | `CONFLITO_VENDA` | texto | Informa se existe conflito de interesses no esforço de venda. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `telefone_sac` | `TEL_SAC` | texto | Telefone do serviço de atendimento ao cotista. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `endereco_eletronico_reclamacao` | `ENDER_ELETRONICO_RECLAMACAO` | texto | Endereço eletrônico e demais canais disponíveis para o encaminhamento de reclamações. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `informacao_sac` | `INF_SAC` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: inf sac. Só na tabela lamina_fi. | — | 2014-01 a 2026-11 |
| `tipo_ativo` | `TP_ATIVO` | texto | Tipo de ativo. Só na tabela lamina_fi_carteira. | — | 2014-01 a 2026-11 |
| `percentual_patrimonio_liquido_ativo` | `PR_PL_ATIVO` | número | Concentração dos investimentos do fundo por tipo de ativo (em % do PL). Só na tabela lamina_fi_carteira. | % | 2014-01 a 2026-11 |
| `ano_rentabilidade` | `ANO_RENTAB` | inteiro | Ano referente à rentabilidade do fundo. Só na tabela lamina_fi_rentab_ano. | ano | 2014-01 a 2026-11 |
| `percentual_rentabilidade_ano` | `PR_RENTAB_ANO` | número | Rentabilidade (líquida de despesas, mas não de impostos) do fundo no ano de referência (valor percentual). Só na tabela lamina_fi_rentab_ano. | % | 2014-01 a 2026-11 |
| `percentual_variacao_indice_referencia_ano` | `PR_VARIACAO_INDICE_REFER_ANO` | número | Variação anual do índice de referência do fundo (valor percentual). Só na tabela lamina_fi_rentab_ano. | % | 2014-01 a 2026-11 |
| `percentual_performance_indice_referencia_ano` | `PR_PERFM_INDICE_REFER_ANO` | número | Desempenho anual do fundo como percentual do índice de referência. Só na tabela lamina_fi_rentab_ano. | % | 2014-01 a 2026-11 |
| `rentabilidade_ano_observacao` | `RENTAB_ANO_OBS` | texto | Comentários ou esclarecimentos sobre a rentabilidade do fundo no ano de referência. Só na tabela lamina_fi_rentab_ano. | — | 2014-01 a 2026-11 |
| `mes_rentabilidade` | `MES_RENTAB` | inteiro | Mês referente à rentabilidade do fundo. Só na tabela lamina_fi_rentab_mes. | mês | 2014-01 a 2026-11 |
| `percentual_rentabilidade_mes` | `PR_RENTAB_MES` | número | Rentabilidade (líquida de despesas, mas não de impostos) do fundo no mês de referência (valor percentual). Só na tabela lamina_fi_rentab_mes. | % | 2014-01 a 2026-11 |
| `percentual_variacao_indice_referencia_mes` | `PR_VARIACAO_INDICE_REFER_MES` | número | Variação mensal do índice de referência do fundo (valor percentual). Só na tabela lamina_fi_rentab_mes. | % | 2014-01 a 2026-11 |
| `percentual_performance_indice_referencia_mes` | `PR_PERFM_INDICE_REFER_MES` | número | Desempenho mensal do fundo como percentual do índice de referência. Só na tabela lamina_fi_rentab_mes. | % | 2014-01 a 2026-11 |
| `rentabilidade_mes_observacao` | `RENTAB_MES_OBS` | texto | Comentários ou esclarecimentos sobre a rentabilidade do fundo no mês de referência. Só na tabela lamina_fi_rentab_mes. | — | 2014-01 a 2026-11 |

## No lake
- Dataset `cvm/fi-lamina`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-lamina.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 91 colunas: é a união das colunas das 4 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-lamina.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Sinalizadores de risco fora do domínio.** `RISCO_PERDA` e `RISCO_PERDA_NEGATIVO` têm domínio S/N no dicionário da CVM. Os arquivos de 2014 e 2015 trazem `-` em 304 e 343 lâminas de `RISCO_PERDA` (e 297 e 291 de `RISCO_PERDA_NEGATIVO`), e nos outros meses o mesmo fundo traz `S` ou `N`: é "não informado". Trazem também, em poucas linhas, `0`, `1` e `F`, e há casos isolados fora desse período: `0` em `RISCO_PERDA` em 2016-01 e de 2023-01 a 2023-08 (uma linha por mês), `0` em `RISCO_PERDA_NEGATIVO` em 2016-11 e `5` em `RISCO_PERDA` em 2016-06 e 2016-07 (uma linha em cada). Os valores `s` e `n` minúsculos (986 linhas entre 2014 e 2019) são lidos como `S` e `N`. O `-` vira nulo sem contar como falha. `0`, `1`, `F` e `5` também viram nulos e entram em `quantilica.cast_nulls`: não são lidos como falso ou verdadeiro, porque os fundos com `0` em `RISCO_PERDA` trazem `S` na maioria dos outros meses. A tolerância desses valores fora do domínio nas duas colunas é de 1% das linhas de cada arquivo (nas demais colunas é 0,1%); o maior valor medido é 0,86% (2014-02, 6 de 701 lâminas).
- **Despesas implausíveis em todo o período.** A lâmina simula um investimento de R$ 1.000 (a mediana de `VL_RESGATE_EXEMPLO` é de cerca de R$ 1.000), mas a fonte publica valores implausíveis nas colunas de exemplo, e não só em 2014. `VL_DESPESA_3ANO` acima de R$ 10.000 aparece em 103 dos 118 meses de 2014-03 a 2023-12, de 1 a 23 lâminas por mês (489 linhas no total) e em nenhum mês a partir de 2024-01. Os casos extremos são 5 linhas acima de R$ 1 trilhão, com até 15 dígitos inteiros (1 em 2014-11 e 4 em 2014-12; por exemplo `536262349432666.000000`, o mesmo em `VL_DESPESA_5ANO`). Valores muito altos também aparecem em outras colunas de exemplo (como `VL_DESPESA_EXEMPLO` e `VL_RESGATE_EXEMPLO`, medidos em 2014-12 e 2022-12). Soma ou média dessas colunas fica dominada por poucas linhas: filtre por uma faixa plausível antes de agregar (ou use a mediana). `VL_TAXA_SAIDA_EXEMPLO` traz 6 casas decimais de 2014-06 a 2014-10 (`6.355489`). O lake guarda os valores como a fonte publica: as colunas são `decimal(22,6)` (a precisão que o dicionário da CVM declara para elas) em `VL_DESPESA_3ANO` e `VL_DESPESA_5ANO` e `decimal(18,6)` em `VL_TAXA_SAIDA_EXEMPLO`; antes eram `decimal(18,6)` e `decimal(18,4)`.
- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Troca de coluna de identificação em 2023-11.** Até 2023-10 o CNPJ está em `cnpj`; depois, em `cnpj`, com `tipo_fundo_classe` e `codigo_subclasse`. Coalesça as duas colunas ao ler vários meses.
- **Texto livre com espaços nas pontas.** Colunas como `objetivo`, `polit_investimento`, `distribuicao_gestor_unico` e `conflito_venda` têm espaços no início ou no fim do texto; aplique `trim` antes de comparar.
- **Percentuais fora de 0 a 100.** `percentual_patrimonio_liquido_ativo` (carteira) vai de -282 a 2.407 em 2026-10, porque um ativo (um derivativo, por exemplo) pode superar o patrimônio ou ter sinal negativo; as rentabilidades e `percentual_ativo_emissor` também vêm em pontos percentuais, não em fração.
- **Horário de aplicação e resgate: hora e texto.** `hora_aplicacao_resgate` é `time`; o valor que não é uma hora do dia fica nulo ali e inteiro em `texto_hora_aplicacao_resgate`. Antes do lake com este contrato a coluna era o texto `horario_aplicacao_resgate`; quem a lia troca pelo nome do texto ou pela hora. Um `16` solto vira `16:00:00`: se a lâmina disser outra coisa, o texto está ao lado.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 90 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Lâminas por competência (esquema desde 2023-11 usa `cnpj`).

```python
import duckdb

duckdb.sql("""
    SELECT ano, mes, count(*) AS laminas
    FROM read_parquet('lake/cvm/fi-lamina/**/lamina_fi_20*__lamina_fi_20*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-lamina
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/LAMINA/
