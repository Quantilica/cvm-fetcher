---
dataset:
  id: fi-extrato
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Extrato das Informações (CVM)"
  resumo: "Extrato anual das informações dos fundos de investimento (versão 2.0): dados cadastrais, taxas, prazos, limites de aplicação e regras de investimento declaradas pelo fundo, uma linha por fundo e competência, com 118 colunas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-extrato
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-extrato"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização diária do arquivo mais recente e semanal dos demais (os arquivos de 2024 a 2026 foram regravados em 2026-11-14)"
  cobertura: {inicio: 2015, fim: em-curso}
  unidade: "o extrato de informações de um fundo (ou classe) em uma data de competência"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (arquivo por ano, com várias datas de competência)"}
  formato_bruto: "CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [CNPJ_FUNDO_CLASSE, DT_COMPTC], colunas: 118}
  unidades_de_medida:
    percentual_aplicacao_maximo_fundo_ligado: "%"
    valor_aplicacao_minimo: "R$"
    quantidade_dia_conversao_cota: "cotas"
    quantidade_dia_pagto_cota: "cotas"
    quantidade_dia_resgate_cotas: "cotas"
    quantidade_dia_pagto_resgate: "dias"
    taxa_administracao: "%"
    taxa_custodia_maximo: "%"
    taxa_performance: "%"
    percentual_indice_referencia_taxa_performance: "%"
    valor_cupom: "R$"
    taxa_ingresso_real: "%"
    taxa_ingresso_pr: "%"
    taxa_saida_real: "%"
    taxa_saida_pr: "%"
    fator_operacao_vl_superior_patrimonio_liquido: "sem unidade definida pela fonte"
    valor_aplicacao_maximo_ativo_exterior: "R$"
    valor_aplicacao_maximo_ativo_credito_privado: "R$"
    percentual_instituicao_financeira_minimo: "%"
    percentual_instituicao_financeira_maximo: "%"
    percentual_cia_minimo: "%"
    percentual_cia_maximo: "%"
    percentual_fi_minimo: "%"
    percentual_fi_maximo: "%"
    percentual_uniao_minimo: "%"
    percentual_uniao_maximo: "%"
    percentual_administrador_gestor_minimo: "%"
    percentual_administrador_gestor_maximo: "%"
    percentual_emissor_outro_minimo: "%"
    percentual_emissor_outro_maximo: "%"
    percentual_cota_fi_minimo: "%"
    percentual_cota_fi_maximo: "%"
    percentual_cota_fic_minimo: "%"
    percentual_cota_fic_maximo: "%"
    percentual_cota_fi_qualificado_minimo: "%"
    percentual_cota_fi_qualificado_maximo: "%"
    percentual_cota_fic_qualificado_minimo: "%"
    percentual_cota_fic_qualificado_maximo: "%"
    percentual_cota_fi_profissional_minimo: "%"
    percentual_cota_fi_profissional_maximo: "%"
    percentual_cota_fic_profissional_minimo: "%"
    percentual_cota_fic_profissional_maximo: "%"
    percentual_cota_fii_minimo: "%"
    percentual_cota_fii_maximo: "%"
    percentual_cota_fidc_minimo: "%"
    percentual_cota_fidc_maximo: "%"
    percentual_cota_fic_fidc_minimo: "%"
    percentual_cota_fic_fidc_maximo: "%"
    percentual_cota_fidc_nao_padronizado_minimo: "%"
    percentual_cota_fidc_nao_padronizado_maximo: "%"
    percentual_cota_fic_fidc_nao_padronizado_minimo: "%"
    percentual_cota_fic_fidc_nao_padronizado_maximo: "%"
    percentual_cota_etf_minimo: "%"
    percentual_cota_etf_maximo: "%"
    percentual_cri_minimo: "%"
    percentual_cri_maximo: "%"
    percentual_titulo_publico_minimo: "%"
    percentual_titulo_publico_maximo: "%"
    percentual_ouro_minimo: "%"
    percentual_ouro_maximo: "%"
    percentual_titulo_instituicao_financeira_bacen_minimo: "%"
    percentual_titulo_instituicao_financeira_bacen_maximo: "%"
    percentual_valores_mobiliarios_minimo: "%"
    percentual_valores_mobiliarios_maximo: "%"
    percentual_acao_minimo: "%"
    percentual_acao_maximo: "%"
    percentual_debenture_minimo: "%"
    percentual_debenture_maximo: "%"
    percentual_nao_padronizado_minimo: "%"
    percentual_nao_padronizado_maximo: "%"
    percentual_comprom_minimo: "%"
    percentual_comprom_maximo: "%"
    percentual_derivativos_minimo: "%"
    percentual_derivativos_maximo: "%"
    percentual_ativo_outro_minimo: "%"
    percentual_ativo_outro_maximo: "%"
    percentual_cota_fmiee_minimo: "%"
    percentual_cota_fmiee_maximo: "%"
    percentual_cota_fip_minimo: "%"
    percentual_cota_fip_maximo: "%"
    percentual_cota_fic_fip_minimo: "%"
    percentual_cota_fic_fip_maximo: "%"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Extrato das Informações

## Resumo

Extrato anual das informações dos fundos de investimento (versão 2.0): dados cadastrais, taxas, prazos, limites de aplicação e regras de investimento declaradas pelo fundo, uma linha por fundo e competência, com 118 colunas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-extrato` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-extrato |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-extrato |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização diária do arquivo mais recente e semanal dos demais (os arquivos de 2024 a 2026 foram regravados em 2026-11-14) |
| Cobertura | 2015 a em-curso |
| Unidade (uma linha) | o extrato de informações de um fundo (ou classe) em uma data de competência |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (arquivo por ano, com várias datas de competência) |
| Formato bruto | CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `CNPJ_FUNDO_CLASSE`, `DT_COMPTC` |
| Colunas | 118 |
| Unidades de medida | `percentual_aplicacao_maximo_fundo_ligado`: %; `valor_aplicacao_minimo`: R$; `quantidade_dia_conversao_cota`: cotas; `quantidade_dia_pagto_cota`: cotas; `quantidade_dia_resgate_cotas`: cotas; `quantidade_dia_pagto_resgate`: dias; `taxa_administracao`: %; `taxa_custodia_maximo`: %; `taxa_performance`: %; `percentual_indice_referencia_taxa_performance`: %; `valor_cupom`: R$; `taxa_ingresso_real`: %; `taxa_ingresso_pr`: %; `taxa_saida_real`: %; `taxa_saida_pr`: %; `fator_operacao_vl_superior_patrimonio_liquido`: sem unidade definida pela fonte; `valor_aplicacao_maximo_ativo_exterior`: R$; `valor_aplicacao_maximo_ativo_credito_privado`: R$; `percentual_instituicao_financeira_minimo`: %; `percentual_instituicao_financeira_maximo`: %; `percentual_cia_minimo`: %; `percentual_cia_maximo`: %; `percentual_fi_minimo`: %; `percentual_fi_maximo`: %; `percentual_uniao_minimo`: %; `percentual_uniao_maximo`: %; `percentual_administrador_gestor_minimo`: %; `percentual_administrador_gestor_maximo`: %; `percentual_emissor_outro_minimo`: %; `percentual_emissor_outro_maximo`: %; `percentual_cota_fi_minimo`: %; `percentual_cota_fi_maximo`: %; `percentual_cota_fic_minimo`: %; `percentual_cota_fic_maximo`: %; `percentual_cota_fi_qualificado_minimo`: %; `percentual_cota_fi_qualificado_maximo`: %; `percentual_cota_fic_qualificado_minimo`: %; `percentual_cota_fic_qualificado_maximo`: %; `percentual_cota_fi_profissional_minimo`: %; `percentual_cota_fi_profissional_maximo`: %; `percentual_cota_fic_profissional_minimo`: %; `percentual_cota_fic_profissional_maximo`: %; `percentual_cota_fii_minimo`: %; `percentual_cota_fii_maximo`: %; `percentual_cota_fidc_minimo`: %; `percentual_cota_fidc_maximo`: %; `percentual_cota_fic_fidc_minimo`: %; `percentual_cota_fic_fidc_maximo`: %; `percentual_cota_fidc_nao_padronizado_minimo`: %; `percentual_cota_fidc_nao_padronizado_maximo`: %; `percentual_cota_fic_fidc_nao_padronizado_minimo`: %; `percentual_cota_fic_fidc_nao_padronizado_maximo`: %; `percentual_cota_etf_minimo`: %; `percentual_cota_etf_maximo`: %; `percentual_cri_minimo`: %; `percentual_cri_maximo`: %; `percentual_titulo_publico_minimo`: %; `percentual_titulo_publico_maximo`: %; `percentual_ouro_minimo`: %; `percentual_ouro_maximo`: %; `percentual_titulo_instituicao_financeira_bacen_minimo`: %; `percentual_titulo_instituicao_financeira_bacen_maximo`: %; `percentual_valores_mobiliarios_minimo`: %; `percentual_valores_mobiliarios_maximo`: %; `percentual_acao_minimo`: %; `percentual_acao_maximo`: %; `percentual_debenture_minimo`: %; `percentual_debenture_maximo`: %; `percentual_nao_padronizado_minimo`: %; `percentual_nao_padronizado_maximo`: %; `percentual_comprom_minimo`: %; `percentual_comprom_maximo`: %; `percentual_derivativos_minimo`: %; `percentual_derivativos_maximo`: %; `percentual_ativo_outro_minimo`: %; `percentual_ativo_outro_maximo`: %; `percentual_cota_fmiee_minimo`: %; `percentual_cota_fmiee_maximo`: %; `percentual_cota_fip_minimo`: %; `percentual_cota_fip_maximo`: %; `percentual_cota_fic_fip_minimo`: %; `percentual_cota_fic_fip_maximo`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-extrato). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/EXTRATO/DADOS/`.
- O catálogo do fetcher lista 12 arquivo(s): de `extrato_fi_2015.csv` a `extrato_fi_2026.csv`.
- Em 2026-11-16 conferimos 3 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2015, 2021, 2026).
- No bruto, o arquivo fica em `fi-extrato/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o extrato de informações de um fundo (ou classe) em uma data de competência.
- Particionado por `ano`; o catálogo cobre 2015 a 2026, e conferimos as amostras 2015, 2021, 2026.
- O arquivo de 2026 tem 7.748 linhas, 5.929 CNPJ e 213 datas de competência entre 2026-01-02 e 2026-11-13; o de 2021 tem 12.860 linhas e 9.813 CNPJ; o de 2015 tem 967 linhas (de 2015-10-01 a 2015-12-30). As datas de competência não são fins de mês (213 datas distintas em 2026).
- O portal publica os extratos dos últimos cinco anos; o histórico desde 2015 existe, mas só os últimos arquivos são regravados.
- Uma tabela, com 118 colunas; o maior arquivo convertido tem 12.860 linhas. Chave candidata (única no arquivo mais recente convertido): `cnpj`, `data_competencia`.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2015 a 2026 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2015 a 2026 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2015 a 2026 |
| `condominio` | `CONDOM` | texto | Forma de condomínio. | — | 2015 a 2026 |
| `negociacao_mercado` | `NEGOC_MERC` | lógico | Indica se as cotas do fundo são admitidas à negociação em mercado organizado. | — | 2015 a 2026 |
| `nome_mercado` | `MERCADO` | texto | Nome do Mercado. | — | 2015 a 2026 |
| `tipo_prazo` | `TP_PRAZO` | texto | Tipo de prazo. | — | 2015 a 2026 |
| `prazo` | `PRAZO` | texto | Detalhamento sobre o prazo. | — | 2015 a 2026 |
| `publico_alvo` | `PUBLICO_ALVO` | texto | Público-alvo. | — | 2015 a 2026 |
| `registro_anbima` | `REG_ANBIMA` | lógico | Indica se o fundo é registrado na ANBIMA. | — | 2015 a 2026 |
| `classe_anbima` | `CLASSE_ANBIMA` | texto | Classificação de Fundos regulados ANBIMA. É a mesma informação de `classificacao_anbima` do `fi-cad` (coluna CLASSE_ANBIMA da fonte nos dois). | — | 2015 a 2026 |
| `distribuicao` | `DISTRIB` | texto | Forma de distribuição. | — | 2015 a 2026 |
| `polit_investimento` | `POLIT_INVEST` | texto | Política de investimento. | — | 2015 a 2026 |
| `percentual_aplicacao_maximo_fundo_ligado` | `APLIC_MAX_FUNDO_LIGADO` | número | Percentual máximo de aplicação em cotas de fundos de investimento com o mesmo administrador, gestor ou empresas a eles ligadas. | % | 2015 a 2026 |
| `resultado_carteira_incorporacao_patrimonio_liquido` | `RESULT_CART_INCORP_PL` | lógico | Indica se os resultados atrelados à carteira de ativos (dividendos, JSCP, etc) são incorporados ao patrimônio líquido do fundo. | — | 2015 a 2026 |
| `fundo_cotas` | `FUNDO_COTAS` | lógico | Indica se é fundo de cotas. | — | 2015 a 2026 |
| `fundo_espelho` | `FUNDO_ESPELHO` | lógico | Indica se é fundo-espelho. | — | 2015 a 2026 |
| `valor_aplicacao_minimo` | `APLIC_MIN` | decimal | Aplicação mínima. | R$ | 2015 a 2026 |
| `atualizacao_diaria_cota` | `ATUALIZ_DIARIA_COTA` | lógico | Indica se o valor da cota será atualizado e informado diariamente. | — | 2015 a 2026 |
| `prazo_atualizacao_cota` | `PRAZO_ATUALIZ_COTA` | texto | Prazo de atualização do valor da cota. | — | 2015 a 2026 |
| `cota_emissao` | `COTA_EMISSAO` | texto | Valor da cota utilizado na emissão de cotas. | — | 2015 a 2026 |
| `cota_patrimonio_liquido` | `COTA_PL` | texto | Patrimônio Líquido base para o cálculo do valor da cota. | — | 2015 a 2026 |
| `quantidade_dia_conversao_cota` | `QT_DIA_CONVERSAO_COTA` | inteiro | Prazo em dias úteis para conversão de cotas após o pedido de resgate. | cotas | 2015 a 2026 |
| `quantidade_dia_pagto_cota` | `QT_DIA_PAGTO_COTA` | inteiro | Prazo em dias úteis para pagamento de resgates após a conversão de cotas. | cotas | 2015 a 2026 |
| `quantidade_dia_resgate_cotas` | `QT_DIA_RESGATE_COTAS` | inteiro | Dias de carência para o resgate de cotas. | cotas | 2015 a 2026 |
| `quantidade_dia_pagto_resgate` | `QT_DIA_PAGTO_RESGATE` | inteiro | Prazo para o efetivo pagamento dos resgates, contado a partir da data do pedido. | dias | 2015 a 2026 |
| `tipo_dia_pagto_resgate` | `TP_DIA_PAGTO_RESGATE` | texto | Tipo de prazo para o efetivo pagamento dos resgates. | — | 2015 a 2026 |
| `taxa_saida_pagto_resgate` | `TAXA_SAIDA_PAGTO_RESGATE` | lógico | Indica se, para o efetivo pagamento dos resgates, há cobrança de taxa de saída. | — | 2015 a 2026 |
| `taxa_administracao` | `TAXA_ADM` | número | Taxa de administração. | % | 2015 a 2026 |
| `taxa_custodia_maximo` | `TAXA_CUSTODIA_MAX` | número | Taxa máxima de custódia. | % | 2015 a 2026 |
| `existe_taxa_performance` | `EXISTE_TAXA_PERFM` | lógico | Indica se o fundo cobra taxa de performance. | — | 2015 a 2026 |
| `taxa_performance` | `TAXA_PERFM` | número | Taxa de performance. | % | 2015 a 2026 |
| `parametro_taxa_performance` | `PARAM_TAXA_PERFM` | texto | Parâmetro utilizado para cobrança de taxa de performance. | — | 2015 a 2026 |
| `percentual_indice_referencia_taxa_performance` | `PR_INDICE_REFER_TAXA_PERFM` | número | Percentual do Índice de Referência (Taxa de performance). | % | 2015 a 2026 |
| `valor_cupom` | `VL_CUPOM` | decimal | Valor do Cupom. | R$ | 2015 a 2026 |
| `calculo_taxa_performance` | `CALC_TAXA_PERFM` | texto | Método de cálculo da taxa de performance. | — | 2015 a 2026 |
| `informacao_taxa_performance` | `INF_TAXA_PERFM` | texto | Informações Adicionais (Taxa de performance). | — | 2015 a 2026 |
| `existe_taxa_ingresso` | `EXISTE_TAXA_INGRESSO` | lógico | Indica se o fundo cobra taxa de ingresso. | — | 2015 a 2026 |
| `taxa_ingresso_real` | `TAXA_INGRESSO_REAL` | número | Taxa de ingresso (Real). | % | 2015 a 2026 |
| `taxa_ingresso_pr` | `TAXA_INGRESSO_PR` | número | Taxa de ingresso (Percentagem). | % | 2015 a 2026 |
| `existe_taxa_saida` | `EXISTE_TAXA_SAIDA` | lógico | Indica se o fundo cobra taxa de saída. | — | 2015 a 2026 |
| `taxa_saida_real` | `TAXA_SAIDA_REAL` | número | Taxa de saída (Real). | % | 2015 a 2026 |
| `taxa_saida_pr` | `TAXA_SAIDA_PR` | número | Taxa de saída (Percentagem). | % | 2015 a 2026 |
| `operacao_derivativos` | `OPER_DERIV` | lógico | Indica se o fundo pode realizar operações com derivativos. | — | 2015 a 2026 |
| `finalidade_operacao_derivativos` | `FINALIDADE_OPER_DERIV` | texto | Finalidade das operações com derivativos. | — | 2015 a 2026 |
| `operacao_vl_superior_patrimonio_liquido` | `OPER_VL_SUPERIOR_PL` | lógico | Indica se o fundo pode realizar operações em valor superior ao seu patrimônio líquido. | — | 2015 a 2026 |
| `fator_operacao_vl_superior_patrimonio_liquido` | `FATOR_OPER_VL_SUPERIOR_PL` | número | Fator limite para o valor total das operações, em relação ao patrimônio líquido. | sem unidade definida pela fonte | 2015 a 2026 |
| `contraparte_ligado` | `CONTRAP_LIGADO` | lógico | Indica se o regulamento permite que, em mercado sem contraparte central, o fundo tenha como contraparte o administrador, gestor, fundos de investimento por eles administrados ou geridos, conforme o caso, ou pessoas ligadas. | — | 2015 a 2026 |
| `investimento_exterior` | `INVEST_EXTERIOR` | lógico | Indica se o fundo pode realizar investimentos no exterior. | — | 2015 a 2026 |
| `valor_aplicacao_maximo_ativo_exterior` | `APLIC_MAX_ATIVO_EXTERIOR` | decimal | Limite máximo, em relação ao Patrimônio Líquido do fundo, que pode ser aplicado em ativos no exterior. | R$ | 2015 a 2026 |
| `ativo_credito_privado` | `ATIVO_CRED_PRIV` | lógico | Indica se o regulamento permite que o fundo adquira ativos de crédito privado. | — | 2015 a 2026 |
| `valor_aplicacao_maximo_ativo_credito_privado` | `APLIC_MAX_ATIVO_CRED_PRIV` | decimal | Limite máximo, em relação ao Patrimônio Líquido do fundo, que pode ser aplicado em ativos de crédito privado. | R$ | 2015 a 2026 |
| `percentual_instituicao_financeira_minimo` | `PR_INSTITUICAO_FINANC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Instituições Financeiras. | % | 2015 a 2026 |
| `percentual_instituicao_financeira_maximo` | `PR_INSTITUICAO_FINANC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Instituições Financeiras. | % | 2015 a 2026 |
| `percentual_cia_minimo` | `PR_CIA_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Companhias Abertas. | % | 2015 a 2026 |
| `percentual_cia_maximo` | `PR_CIA_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Companhias Abertas. | % | 2015 a 2026 |
| `percentual_fi_minimo` | `PR_FI_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Fundos de Investimento. | % | 2015 a 2026 |
| `percentual_fi_maximo` | `PR_FI_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Fundos de Investimento. | % | 2015 a 2026 |
| `percentual_uniao_minimo` | `PR_UNIAO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo União Federal. | % | 2015 a 2026 |
| `percentual_uniao_maximo` | `PR_UNIAO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo União Federal. | % | 2015 a 2026 |
| `percentual_administrador_gestor_minimo` | `PR_ADMIN_GESTOR_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Administrador, Gestor ou Pessoas Ligadas. | % | 2015 a 2026 |
| `percentual_administrador_gestor_maximo` | `PR_ADMIN_GESTOR_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Administrador, Gestor ou Pessoas Ligadas. | % | 2015 a 2026 |
| `percentual_emissor_outro_minimo` | `PR_EMISSOR_OUTRO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Outros (art. 102, IV, ICVM 555). | % | 2015 a 2026 |
| `percentual_emissor_outro_maximo` | `PR_EMISSOR_OUTRO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Outros (art. 102, IV, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fi_minimo` | `PR_COTA_FI_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555. | % | 2015 a 2026 |
| `percentual_cota_fi_maximo` | `PR_COTA_FI_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555. | % | 2015 a 2026 |
| `percentual_cota_fic_minimo` | `PR_COTA_FIC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555. | % | 2015 a 2026 |
| `percentual_cota_fic_maximo` | `PR_COTA_FIC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555. | % | 2015 a 2026 |
| `percentual_cota_fi_qualificado_minimo` | `PR_COTA_FI_QUALIF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores qualificados. | % | 2015 a 2026 |
| `percentual_cota_fi_qualificado_maximo` | `PR_COTA_FI_QUALIF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores qualificados. | % | 2015 a 2026 |
| `percentual_cota_fic_qualificado_minimo` | `PR_COTA_FIC_QUALIF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores qualificados. | % | 2015 a 2026 |
| `percentual_cota_fic_qualificado_maximo` | `PR_COTA_FIC_QUALIF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores qualificados. | % | 2015 a 2026 |
| `percentual_cota_fi_profissional_minimo` | `PR_COTA_FI_PROF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores profissionais. | % | 2015 a 2026 |
| `percentual_cota_fi_profissional_maximo` | `PR_COTA_FI_PROF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores profissionais. | % | 2015 a 2026 |
| `percentual_cota_fic_profissional_minimo` | `PR_COTA_FIC_PROF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores profissionais. | % | 2015 a 2026 |
| `percentual_cota_fic_profissional_maximo` | `PR_COTA_FIC_PROF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores profissionais. | % | 2015 a 2026 |
| `percentual_cota_fii_minimo` | `PR_COTA_FII_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FII. | % | 2015 a 2026 |
| `percentual_cota_fii_maximo` | `PR_COTA_FII_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FII. | % | 2015 a 2026 |
| `percentual_cota_fidc_minimo` | `PR_COTA_FIDC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC. | % | 2015 a 2026 |
| `percentual_cota_fidc_maximo` | `PR_COTA_FIDC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC. | % | 2015 a 2026 |
| `percentual_cota_fic_fidc_minimo` | `PR_COTA_FICFIDC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC. | % | 2015 a 2026 |
| `percentual_cota_fic_fidc_maximo` | `PR_COTA_FICFIDC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC. | % | 2015 a 2026 |
| `percentual_cota_fidc_nao_padronizado_minimo` | `PR_COTA_FIDC_NP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC-NP. | % | 2015 a 2026 |
| `percentual_cota_fidc_nao_padronizado_maximo` | `PR_COTA_FIDC_NP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC-NP. | % | 2015 a 2026 |
| `percentual_cota_fic_fidc_nao_padronizado_minimo` | `PR_COTA_FICFIDC_NP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC-NP. | % | 2015 a 2026 |
| `percentual_cota_fic_fidc_nao_padronizado_maximo` | `PR_COTA_FICFIDC_NP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC-NP. | % | 2015 a 2026 |
| `percentual_cota_etf_minimo` | `PR_COTA_ETF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de Fundos de Índice de Mercado (ETF). | % | 2015 a 2026 |
| `percentual_cota_etf_maximo` | `PR_COTA_ETF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de Fundos de Índice de Mercado (ETF). | % | 2015 a 2026 |
| `percentual_cri_minimo` | `PR_CRI_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo CRI. | % | 2015 a 2026 |
| `percentual_cri_maximo` | `PR_CRI_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo CRI. | % | 2015 a 2026 |
| `percentual_titulo_publico_minimo` | `PR_TITPUB_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos públicos e operações compromissadas lastreadas nestes títulos. | % | 2015 a 2026 |
| `percentual_titulo_publico_maximo` | `PR_TITPUB_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos públicos e operações compromissadas lastreadas nestes títulos. | % | 2015 a 2026 |
| `percentual_ouro_minimo` | `PR_OURO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Ouro. | % | 2015 a 2026 |
| `percentual_ouro_maximo` | `PR_OURO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Ouro. | % | 2015 a 2026 |
| `percentual_titulo_instituicao_financeira_bacen_minimo` | `PR_TIT_INSTITUICAO_FINANC_BACEN_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos de emissão ou coobrigação de instituição financeira autorizada a funcionar pelo Banco Central do Brasil e operações compromissadas lastreadas nestes títulos. | % | 2015 a 2026 |
| `percentual_titulo_instituicao_financeira_bacen_maximo` | `PR_TIT_INSTITUICAO_FINANC_BACEN_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos de emissão ou coobrigação de instituição financeira autorizada a funcionar pelo Banco Central do Brasil e operações compromissadas lastreadas nestes títulos. | % | 2015 a 2026 |
| `percentual_valores_mobiliarios_minimo` | `PR_VLMOB_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Valores mobiliários previstos na alínea (d) do inciso III do art. 103 da ICVM 555. | % | 2015 a 2026 |
| `percentual_valores_mobiliarios_maximo` | `PR_VLMOB_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Valores mobiliários previstos na alínea (d) do inciso III do art. 103 da ICVM 555. | % | 2015 a 2026 |
| `percentual_acao_minimo` | `PR_ACAO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Ações ou Certificados de Depósito de Ações. | % | 2015 a 2026 |
| `percentual_acao_maximo` | `PR_ACAO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Ações ou Certificados de Depósito de Ações. | % | 2015 a 2026 |
| `percentual_debenture_minimo` | `PR_DEBENTURE_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Debêntures. | % | 2015 a 2026 |
| `percentual_debenture_maximo` | `PR_DEBENTURE_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Debêntures. | % | 2015 a 2026 |
| `percentual_nao_padronizado_minimo` | `PR_NP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Notas promissórias. | % | 2015 a 2026 |
| `percentual_nao_padronizado_maximo` | `PR_NP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Notas promissórias. | % | 2015 a 2026 |
| `percentual_comprom_minimo` | `PR_COMPROM_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Operações compromissadas lastreadas em títulos de crédito privado. | % | 2015 a 2026 |
| `percentual_comprom_maximo` | `PR_COMPROM_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Operações compromissadas lastreadas em títulos de crédito privado. | % | 2015 a 2026 |
| `percentual_derivativos_minimo` | `PR_DERIV_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Derivativos. | % | 2015 a 2026 |
| `percentual_derivativos_maximo` | `PR_DERIV_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Derivativos. | % | 2015 a 2026 |
| `percentual_ativo_outro_minimo` | `PR_ATIVO_OUTRO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Outros (art. 103, I, j, ICVM 555). | % | 2015 a 2026 |
| `percentual_ativo_outro_maximo` | `PR_ATIVO_OUTRO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Outros (art. 103, I, j, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fmiee_minimo` | `PR_COTA_FMIEE_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FMIEE (art. 109, §8º, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fmiee_maximo` | `PR_COTA_FMIEE_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FMIEE (art. 109, §8º, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fip_minimo` | `PR_COTA_FIP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIP (art. 109, §8º, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fip_maximo` | `PR_COTA_FIP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIP (art. 109, §8º, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fic_fip_minimo` | `PR_COTA_FICFIP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIP (art. 109, §8º, ICVM 555). | % | 2015 a 2026 |
| `percentual_cota_fic_fip_maximo` | `PR_COTA_FICFIP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIP (art. 109, §8º, ICVM 555). | % | 2015 a 2026 |
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | 2015 a 2026 |

## No lake
- Dataset `cvm/fi-extrato`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-extrato.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `CNPJ_FUNDO` vira `cnpj`, `DENOM_SOCIAL` vira `denominacao_social`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 117 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-extrato.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Colunas de CNPJ por arquivo.** O arquivo de 2015 traz `CNPJ_FUNDO` e os de 2021 e 2026 (regravados em 2025-12 e 2026-11), `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE`. Arquivos antigos que a CVM não regrava mantêm o layout anterior; no lake as duas grafias são a coluna `cnpj` (e `tipo_fundo_classe`, nula nos arquivos antigos).
- **Várias versões por fundo.** Um fundo aparece em várias datas de competência no mesmo ano: para o extrato vigente, tome a maior `data_competencia` de cada CNPJ.
- **Taxas com valores absurdos.** `taxa_administracao` do arquivo de 2026 chega a 262.600 (mediana de 0,09); trate valores muito acima de 100 como erro de preenchimento antes de agregar.
- **Colunas quase vazias.** `prazo_atualizacao_cota`, `quantidade_dia_resgate_cotas`, `taxa_ingresso_real` e `taxa_ingresso_pr` têm mais de 98% de nulos no arquivo de 2026; os limites de aplicação (`PR_*_MIN`, `PR_*_MAX`) valem como declarados no regulamento, não como posição da carteira.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Último extrato de cada classe em 2026.

```python
import duckdb

duckdb.sql("""
    SELECT cnpj, max(data_competencia) AS ultima_competencia, any_value(taxa_administracao) AS taxa_adm
    FROM read_parquet('lake/cvm/fi-extrato/ano=2026/*.parquet')
    GROUP BY 1
    ORDER BY 1
    LIMIT 10
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-extrato
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/EXTRATO/
