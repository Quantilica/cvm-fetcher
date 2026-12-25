---
dataset:
  id: fi-extrato-vigente
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Extrato das Informações, versão vigente (CVM)"
  resumo: "O extrato mais recente de cada fundo ou classe de fundos de investimento, em um arquivo único que a CVM regrava todo dia: dados cadastrais e de estrutura (condomínio, prazo, público-alvo, política de investimento, taxas, prazos de cotização e resgate e demais itens do Extrato das Informações, versão 2.0), uma linha por CNPJ. Tem as mesmas colunas do [`fi-extrato`](fi-extrato.md) anual, mas só a versão vigente."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-extrato
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-extrato"
  periodicidade: "diária (o portal declara que o arquivo da versão mais recente do documento para todos os fundos é atualizado diariamente)"
  cobertura: {inicio: 2015-10, fim: em-curso}
  unidade: "o extrato vigente de um fundo ou de uma classe de cotas"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (um extrato por CNPJ; `data_competencia` é a data de competência do último extrato, de 2015-10-02 a 2026-12-24)"}
  formato_bruto: "CSV (ponto e vírgula, ISO-8859-1) sem partição de período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [cnpj], colunas: 117}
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
  eras:
    - {desde: 2023-12, mudanca: "a CVM passou a chamar o identificador de `CNPJ_FUNDO_CLASSE` (e `TP_FUNDO` de `TP_FUNDO_CLASSE`) com a RCVM 175; o arquivo vigente já usa os nomes novos"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Fundos de Investimento: Documentos: Extrato das Informações, versão vigente

## Resumo

O extrato mais recente de cada fundo ou classe de fundos de investimento, em um arquivo único que a CVM regrava todo dia: dados cadastrais e de estrutura (condomínio, prazo, público-alvo, política de investimento, taxas, prazos de cotização e resgate e demais itens do Extrato das Informações, versão 2.0), uma linha por CNPJ. Tem as mesmas colunas do [`fi-extrato`](fi-extrato.md) anual, mas só a versão vigente.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-extrato-vigente` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-extrato |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-extrato |
| Periodicidade | diária (o portal declara que o arquivo da versão mais recente do documento para todos os fundos é atualizado diariamente) |
| Cobertura | 2015-10 a em-curso |
| Unidade (uma linha) | o extrato vigente de um fundo ou de uma classe de cotas |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (um extrato por CNPJ; `data_competencia` é a data de competência do último extrato, de 2015-10-02 a 2026-12-24) |
| Formato bruto | CSV (ponto e vírgula, ISO-8859-1) sem partição de período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | `cnpj` |
| Colunas | 117 |
| Unidades de medida | `percentual_aplicacao_maximo_fundo_ligado`: %; `valor_aplicacao_minimo`: R$; `quantidade_dia_conversao_cota`: cotas; `quantidade_dia_pagto_cota`: cotas; `quantidade_dia_resgate_cotas`: cotas; `quantidade_dia_pagto_resgate`: dias; `taxa_administracao`: %; `taxa_custodia_maximo`: %; `taxa_performance`: %; `percentual_indice_referencia_taxa_performance`: %; `valor_cupom`: R$; `taxa_ingresso_real`: %; `taxa_ingresso_pr`: %; `taxa_saida_real`: %; `taxa_saida_pr`: %; `fator_operacao_vl_superior_patrimonio_liquido`: sem unidade definida pela fonte; `valor_aplicacao_maximo_ativo_exterior`: R$; `valor_aplicacao_maximo_ativo_credito_privado`: R$; `percentual_instituicao_financeira_minimo`: %; `percentual_instituicao_financeira_maximo`: %; `percentual_cia_minimo`: %; `percentual_cia_maximo`: %; `percentual_fi_minimo`: %; `percentual_fi_maximo`: %; `percentual_uniao_minimo`: %; `percentual_uniao_maximo`: %; `percentual_administrador_gestor_minimo`: %; `percentual_administrador_gestor_maximo`: %; `percentual_emissor_outro_minimo`: %; `percentual_emissor_outro_maximo`: %; `percentual_cota_fi_minimo`: %; `percentual_cota_fi_maximo`: %; `percentual_cota_fic_minimo`: %; `percentual_cota_fic_maximo`: %; `percentual_cota_fi_qualificado_minimo`: %; `percentual_cota_fi_qualificado_maximo`: %; `percentual_cota_fic_qualificado_minimo`: %; `percentual_cota_fic_qualificado_maximo`: %; `percentual_cota_fi_profissional_minimo`: %; `percentual_cota_fi_profissional_maximo`: %; `percentual_cota_fic_profissional_minimo`: %; `percentual_cota_fic_profissional_maximo`: %; `percentual_cota_fii_minimo`: %; `percentual_cota_fii_maximo`: %; `percentual_cota_fidc_minimo`: %; `percentual_cota_fidc_maximo`: %; `percentual_cota_fic_fidc_minimo`: %; `percentual_cota_fic_fidc_maximo`: %; `percentual_cota_fidc_nao_padronizado_minimo`: %; `percentual_cota_fidc_nao_padronizado_maximo`: %; `percentual_cota_fic_fidc_nao_padronizado_minimo`: %; `percentual_cota_fic_fidc_nao_padronizado_maximo`: %; `percentual_cota_etf_minimo`: %; `percentual_cota_etf_maximo`: %; `percentual_cri_minimo`: %; `percentual_cri_maximo`: %; `percentual_titulo_publico_minimo`: %; `percentual_titulo_publico_maximo`: %; `percentual_ouro_minimo`: %; `percentual_ouro_maximo`: %; `percentual_titulo_instituicao_financeira_bacen_minimo`: %; `percentual_titulo_instituicao_financeira_bacen_maximo`: %; `percentual_valores_mobiliarios_minimo`: %; `percentual_valores_mobiliarios_maximo`: %; `percentual_acao_minimo`: %; `percentual_acao_maximo`: %; `percentual_debenture_minimo`: %; `percentual_debenture_maximo`: %; `percentual_nao_padronizado_minimo`: %; `percentual_nao_padronizado_maximo`: %; `percentual_comprom_minimo`: %; `percentual_comprom_maximo`: %; `percentual_derivativos_minimo`: %; `percentual_derivativos_maximo`: %; `percentual_ativo_outro_minimo`: %; `percentual_ativo_outro_maximo`: %; `percentual_cota_fmiee_minimo`: %; `percentual_cota_fmiee_maximo`: %; `percentual_cota_fip_minimo`: %; `percentual_cota_fip_maximo`: %; `percentual_cota_fic_fip_minimo`: %; `percentual_cota_fic_fip_maximo`: % |
| Dados pessoais | nenhum |
| Eras | 2023-12: a CVM passou a chamar o identificador de `CNPJ_FUNDO_CLASSE` (e `TP_FUNDO` de `TP_FUNDO_CLASSE`) com a RCVM 175; o arquivo vigente já usa os nomes novos |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-extrato). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/EXTRATO/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `extrato_fi.csv`.
- O arquivo `extrato_fi.csv` (sem ano) fica ao lado dos anuais `extrato_fi_2015.csv` a `extrato_fi_2026.csv` (do `fi-extrato`). Não é a soma deles: tem uma linha por CNPJ, a do extrato mais recente, e por isso não tem partição por ano. Num grupo à parte porque misturar um arquivo sem partição com `ano=` na mesma pasta do lake quebraria a leitura.
- Conferido contra `extrato_fi_2026.csv` (8.547 linhas, 6.390 CNPJ): os 6.390 CNPJ estão no arquivo vigente, em 6.259 deles com a mesma data de competência máxima e em 131 com data posterior (extratos entregues depois da última regravação do anual); nenhum com data anterior.
- No bruto, o arquivo fica em `fi-extrato-vigente/fi-extrato-vigente@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (34,6 MB, 39.266 linhas) foi baixado e convertido inteiro em 2026-12-25; as 39.266 linhas do CSV estão no Parquet.

## Conteúdo

- Unidade de análise: o extrato vigente de um fundo ou de uma classe de cotas.
- Uma linha por CNPJ: 39.266 linhas e 39.266 CNPJ distintos; 26.338 são de tipo `FI` e 12.928 de `CLASSES - FIF`. As datas de competência vão de 2015-10-02 a 2026-12-24 (6.684 linhas em 2026, 7.759 em 2025, 4.859 em 2024).
- O contrato é uma cópia do `fi-extrato` (as mesmas 117 colunas).
- Uma tabela, com 117 colunas; 39.266 linhas no recorte convertido (1 arquivo(s)).

## Variáveis

<!-- gerado:legenda-variaveis -->

Cada linha é uma coluna do Parquet do lake, na ordem do arquivo.

- **Coluna no lake**: o nome gravado no arquivo, já padronizado. **Na fonte**: o cabeçalho com que a fonte publica a coluna; quando há mais de um, a fonte mudou o nome ao longo do tempo e todos levam à mesma coluna do lake.
- **Tipo**: o tipo declarado no contrato de colunas. O valor é convertido na carga e gravado já com esse tipo (`texto`, `inteiro`, `decimal`, `número`, `data`, `data e hora`, `hora` ou `lógico`); `decimal` guarda o valor exato, sem arredondamento de ponto flutuante. As datas e horas são lidas no formato da fonte e gravadas no padrão do lake.
- **Nulos**: o campo vazio e os marcadores de ausência que o contrato declara (as sentinelas) viram nulo. O valor que não converte ao tipo também vira nulo e é contado no rodapé do Parquet; se passa do limite do contrato, a carga falha em vez de gravar dado ruim.
- **Unidade / códigos**: a unidade de medida da coluna ou o significado dos códigos; `—` quando o contrato não informa.
- **Período**: o primeiro e o último período, nas partições do lake, em que a coluna aparece; `—` quando o dataset não tem partição de período.

<!-- /gerado:legenda-variaveis -->

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | — |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | — |
| `condominio` | `CONDOM` | texto | Forma de condomínio. | — | — |
| `negociacao_mercado` | `NEGOC_MERC` | lógico | Indica se as cotas do fundo são admitidas à negociação em mercado organizado. | — | — |
| `nome_mercado` | `MERCADO` | texto | Nome do Mercado. | — | — |
| `tipo_prazo` | `TP_PRAZO` | texto | Tipo de prazo. | — | — |
| `prazo` | `PRAZO` | texto | Detalhamento sobre o prazo. | — | — |
| `publico_alvo` | `PUBLICO_ALVO` | texto | Público-alvo. | — | — |
| `registro_anbima` | `REG_ANBIMA` | lógico | Indica se o fundo é registrado na ANBIMA. | — | — |
| `classe_anbima` | `CLASSE_ANBIMA` | texto | Classificação de Fundos regulados ANBIMA. É a mesma informação de `classificacao_anbima` do `fi-cad` (coluna CLASSE_ANBIMA da fonte nos dois). | — | — |
| `distribuicao` | `DISTRIB` | texto | Forma de distribuição. | — | — |
| `polit_investimento` | `POLIT_INVEST` | texto | Política de investimento. | — | — |
| `percentual_aplicacao_maximo_fundo_ligado` | `APLIC_MAX_FUNDO_LIGADO` | número | Percentual máximo de aplicação em cotas de fundos de investimento com o mesmo administrador, gestor ou empresas a eles ligadas. | % | — |
| `resultado_carteira_incorporacao_patrimonio_liquido` | `RESULT_CART_INCORP_PL` | lógico | Indica se os resultados atrelados à carteira de ativos (dividendos, JSCP, etc) são incorporados ao patrimônio líquido do fundo. | — | — |
| `fundo_cotas` | `FUNDO_COTAS` | lógico | Indica se é fundo de cotas. | — | — |
| `fundo_espelho` | `FUNDO_ESPELHO` | lógico | Indica se é fundo-espelho. | — | — |
| `valor_aplicacao_minimo` | `APLIC_MIN` | decimal | Aplicação mínima. | R$ | — |
| `atualizacao_diaria_cota` | `ATUALIZ_DIARIA_COTA` | lógico | Indica se o valor da cota será atualizado e informado diariamente. | — | — |
| `prazo_atualizacao_cota` | `PRAZO_ATUALIZ_COTA` | texto | Prazo de atualização do valor da cota. | — | — |
| `cota_emissao` | `COTA_EMISSAO` | texto | Valor da cota utilizado na emissão de cotas. | — | — |
| `cota_patrimonio_liquido` | `COTA_PL` | texto | Patrimônio Líquido base para o cálculo do valor da cota. | — | — |
| `quantidade_dia_conversao_cota` | `QT_DIA_CONVERSAO_COTA` | inteiro | Prazo em dias úteis para conversão de cotas após o pedido de resgate. | cotas | — |
| `quantidade_dia_pagto_cota` | `QT_DIA_PAGTO_COTA` | inteiro | Prazo em dias úteis para pagamento de resgates após a conversão de cotas. | cotas | — |
| `quantidade_dia_resgate_cotas` | `QT_DIA_RESGATE_COTAS` | inteiro | Dias de carência para o resgate de cotas. | cotas | — |
| `quantidade_dia_pagto_resgate` | `QT_DIA_PAGTO_RESGATE` | inteiro | Prazo para o efetivo pagamento dos resgates, contado a partir da data do pedido. | dias | — |
| `tipo_dia_pagto_resgate` | `TP_DIA_PAGTO_RESGATE` | texto | Tipo de prazo para o efetivo pagamento dos resgates. | — | — |
| `taxa_saida_pagto_resgate` | `TAXA_SAIDA_PAGTO_RESGATE` | lógico | Indica se, para o efetivo pagamento dos resgates, há cobrança de taxa de saída. | — | — |
| `taxa_administracao` | `TAXA_ADM` | número | Taxa de administração. | % | — |
| `taxa_custodia_maximo` | `TAXA_CUSTODIA_MAX` | número | Taxa máxima de custódia. | % | — |
| `existe_taxa_performance` | `EXISTE_TAXA_PERFM` | lógico | Indica se o fundo cobra taxa de performance. | — | — |
| `taxa_performance` | `TAXA_PERFM` | número | Taxa de performance. | % | — |
| `parametro_taxa_performance` | `PARAM_TAXA_PERFM` | texto | Parâmetro utilizado para cobrança de taxa de performance. | — | — |
| `percentual_indice_referencia_taxa_performance` | `PR_INDICE_REFER_TAXA_PERFM` | número | Percentual do Índice de Referência (Taxa de performance). | % | — |
| `valor_cupom` | `VL_CUPOM` | decimal | Valor do Cupom. | R$ | — |
| `calculo_taxa_performance` | `CALC_TAXA_PERFM` | texto | Método de cálculo da taxa de performance. | — | — |
| `informacao_taxa_performance` | `INF_TAXA_PERFM` | texto | Informações Adicionais (Taxa de performance). | — | — |
| `existe_taxa_ingresso` | `EXISTE_TAXA_INGRESSO` | lógico | Indica se o fundo cobra taxa de ingresso. | — | — |
| `taxa_ingresso_real` | `TAXA_INGRESSO_REAL` | número | Taxa de ingresso (Real). | % | — |
| `taxa_ingresso_pr` | `TAXA_INGRESSO_PR` | número | Taxa de ingresso (Percentagem). | % | — |
| `existe_taxa_saida` | `EXISTE_TAXA_SAIDA` | lógico | Indica se o fundo cobra taxa de saída. | — | — |
| `taxa_saida_real` | `TAXA_SAIDA_REAL` | número | Taxa de saída (Real). | % | — |
| `taxa_saida_pr` | `TAXA_SAIDA_PR` | número | Taxa de saída (Percentagem). | % | — |
| `operacao_derivativos` | `OPER_DERIV` | lógico | Indica se o fundo pode realizar operações com derivativos. | — | — |
| `finalidade_operacao_derivativos` | `FINALIDADE_OPER_DERIV` | texto | Finalidade das operações com derivativos. | — | — |
| `operacao_vl_superior_patrimonio_liquido` | `OPER_VL_SUPERIOR_PL` | lógico | Indica se o fundo pode realizar operações em valor superior ao seu patrimônio líquido. | — | — |
| `fator_operacao_vl_superior_patrimonio_liquido` | `FATOR_OPER_VL_SUPERIOR_PL` | número | Fator limite para o valor total das operações, em relação ao patrimônio líquido. | sem unidade definida pela fonte | — |
| `contraparte_ligado` | `CONTRAP_LIGADO` | lógico | Indica se o regulamento permite que, em mercado sem contraparte central, o fundo tenha como contraparte o administrador, gestor, fundos de investimento por eles administrados ou geridos, conforme o caso, ou pessoas ligadas. | — | — |
| `investimento_exterior` | `INVEST_EXTERIOR` | lógico | Indica se o fundo pode realizar investimentos no exterior. | — | — |
| `valor_aplicacao_maximo_ativo_exterior` | `APLIC_MAX_ATIVO_EXTERIOR` | decimal | Limite máximo, em relação ao Patrimônio Líquido do fundo, que pode ser aplicado em ativos no exterior. | R$ | — |
| `ativo_credito_privado` | `ATIVO_CRED_PRIV` | lógico | Indica se o regulamento permite que o fundo adquira ativos de crédito privado. | — | — |
| `valor_aplicacao_maximo_ativo_credito_privado` | `APLIC_MAX_ATIVO_CRED_PRIV` | decimal | Limite máximo, em relação ao Patrimônio Líquido do fundo, que pode ser aplicado em ativos de crédito privado. | R$ | — |
| `percentual_instituicao_financeira_minimo` | `PR_INSTITUICAO_FINANC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Instituições Financeiras. | % | — |
| `percentual_instituicao_financeira_maximo` | `PR_INSTITUICAO_FINANC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Instituições Financeiras. | % | — |
| `percentual_cia_minimo` | `PR_CIA_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Companhias Abertas. | % | — |
| `percentual_cia_maximo` | `PR_CIA_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Companhias Abertas. | % | — |
| `percentual_fi_minimo` | `PR_FI_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Fundos de Investimento. | % | — |
| `percentual_fi_maximo` | `PR_FI_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Fundos de Investimento. | % | — |
| `percentual_uniao_minimo` | `PR_UNIAO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo União Federal. | % | — |
| `percentual_uniao_maximo` | `PR_UNIAO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo União Federal. | % | — |
| `percentual_administrador_gestor_minimo` | `PR_ADMIN_GESTOR_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Administrador, Gestor ou Pessoas Ligadas. | % | — |
| `percentual_administrador_gestor_maximo` | `PR_ADMIN_GESTOR_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Administrador, Gestor ou Pessoas Ligadas. | % | — |
| `percentual_emissor_outro_minimo` | `PR_EMISSOR_OUTRO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para emissor do tipo Outros (art. 102, IV, ICVM 555). | % | — |
| `percentual_emissor_outro_maximo` | `PR_EMISSOR_OUTRO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para emissor do tipo Outros (art. 102, IV, ICVM 555). | % | — |
| `percentual_cota_fi_minimo` | `PR_COTA_FI_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555. | % | — |
| `percentual_cota_fi_maximo` | `PR_COTA_FI_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555. | % | — |
| `percentual_cota_fic_minimo` | `PR_COTA_FIC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555. | % | — |
| `percentual_cota_fic_maximo` | `PR_COTA_FIC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555. | % | — |
| `percentual_cota_fi_qualificado_minimo` | `PR_COTA_FI_QUALIF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores qualificados. | % | — |
| `percentual_cota_fi_qualificado_maximo` | `PR_COTA_FI_QUALIF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores qualificados. | % | — |
| `percentual_cota_fic_qualificado_minimo` | `PR_COTA_FIC_QUALIF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores qualificados. | % | — |
| `percentual_cota_fic_qualificado_maximo` | `PR_COTA_FIC_QUALIF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores qualificados. | % | — |
| `percentual_cota_fi_profissional_minimo` | `PR_COTA_FI_PROF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores profissionais. | % | — |
| `percentual_cota_fi_profissional_maximo` | `PR_COTA_FI_PROF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FI 555 para investidores profissionais. | % | — |
| `percentual_cota_fic_profissional_minimo` | `PR_COTA_FIC_PROF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores profissionais. | % | — |
| `percentual_cota_fic_profissional_maximo` | `PR_COTA_FIC_PROF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIC 555 para investidores profissionais. | % | — |
| `percentual_cota_fii_minimo` | `PR_COTA_FII_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FII. | % | — |
| `percentual_cota_fii_maximo` | `PR_COTA_FII_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FII. | % | — |
| `percentual_cota_fidc_minimo` | `PR_COTA_FIDC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC. | % | — |
| `percentual_cota_fidc_maximo` | `PR_COTA_FIDC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC. | % | — |
| `percentual_cota_fic_fidc_minimo` | `PR_COTA_FICFIDC_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC. | % | — |
| `percentual_cota_fic_fidc_maximo` | `PR_COTA_FICFIDC_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC. | % | — |
| `percentual_cota_fidc_nao_padronizado_minimo` | `PR_COTA_FIDC_NP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC-NP. | % | — |
| `percentual_cota_fidc_nao_padronizado_maximo` | `PR_COTA_FIDC_NP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIDC-NP. | % | — |
| `percentual_cota_fic_fidc_nao_padronizado_minimo` | `PR_COTA_FICFIDC_NP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC-NP. | % | — |
| `percentual_cota_fic_fidc_nao_padronizado_maximo` | `PR_COTA_FICFIDC_NP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIDC-NP. | % | — |
| `percentual_cota_etf_minimo` | `PR_COTA_ETF_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de Fundos de Índice de Mercado (ETF). | % | — |
| `percentual_cota_etf_maximo` | `PR_COTA_ETF_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de Fundos de Índice de Mercado (ETF). | % | — |
| `percentual_cri_minimo` | `PR_CRI_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo CRI. | % | — |
| `percentual_cri_maximo` | `PR_CRI_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo CRI. | % | — |
| `percentual_titulo_publico_minimo` | `PR_TITPUB_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos públicos e operações compromissadas lastreadas nestes títulos. | % | — |
| `percentual_titulo_publico_maximo` | `PR_TITPUB_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos públicos e operações compromissadas lastreadas nestes títulos. | % | — |
| `percentual_ouro_minimo` | `PR_OURO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Ouro. | % | — |
| `percentual_ouro_maximo` | `PR_OURO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Ouro. | % | — |
| `percentual_titulo_instituicao_financeira_bacen_minimo` | `PR_TIT_INSTITUICAO_FINANC_BACEN_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos de emissão ou coobrigação de instituição financeira autorizada a funcionar pelo Banco Central do Brasil e operações compromissadas lastreadas nestes títulos. | % | — |
| `percentual_titulo_instituicao_financeira_bacen_maximo` | `PR_TIT_INSTITUICAO_FINANC_BACEN_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Títulos de emissão ou coobrigação de instituição financeira autorizada a funcionar pelo Banco Central do Brasil e operações compromissadas lastreadas nestes títulos. | % | — |
| `percentual_valores_mobiliarios_minimo` | `PR_VLMOB_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Valores mobiliários previstos na alínea (d) do inciso III do art. 103 da ICVM 555. | % | — |
| `percentual_valores_mobiliarios_maximo` | `PR_VLMOB_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Valores mobiliários previstos na alínea (d) do inciso III do art. 103 da ICVM 555. | % | — |
| `percentual_acao_minimo` | `PR_ACAO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Ações ou Certificados de Depósito de Ações. | % | — |
| `percentual_acao_maximo` | `PR_ACAO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Ações ou Certificados de Depósito de Ações. | % | — |
| `percentual_debenture_minimo` | `PR_DEBENTURE_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Debêntures. | % | — |
| `percentual_debenture_maximo` | `PR_DEBENTURE_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Debêntures. | % | — |
| `percentual_nao_padronizado_minimo` | `PR_NP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Notas promissórias. | % | — |
| `percentual_nao_padronizado_maximo` | `PR_NP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Notas promissórias. | % | — |
| `percentual_comprom_minimo` | `PR_COMPROM_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Operações compromissadas lastreadas em títulos de crédito privado. | % | — |
| `percentual_comprom_maximo` | `PR_COMPROM_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Operações compromissadas lastreadas em títulos de crédito privado. | % | — |
| `percentual_derivativos_minimo` | `PR_DERIV_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Derivativos. | % | — |
| `percentual_derivativos_maximo` | `PR_DERIV_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Derivativos. | % | — |
| `percentual_ativo_outro_minimo` | `PR_ATIVO_OUTRO_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Outros (art. 103, I, j, ICVM 555). | % | — |
| `percentual_ativo_outro_maximo` | `PR_ATIVO_OUTRO_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Outros (art. 103, I, j, ICVM 555). | % | — |
| `percentual_cota_fmiee_minimo` | `PR_COTA_FMIEE_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FMIEE (art. 109, §8º, ICVM 555). | % | — |
| `percentual_cota_fmiee_maximo` | `PR_COTA_FMIEE_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FMIEE (art. 109, §8º, ICVM 555). | % | — |
| `percentual_cota_fip_minimo` | `PR_COTA_FIP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIP (art. 109, §8º, ICVM 555). | % | — |
| `percentual_cota_fip_maximo` | `PR_COTA_FIP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FIP (art. 109, §8º, ICVM 555). | % | — |
| `percentual_cota_fic_fip_minimo` | `PR_COTA_FICFIP_MIN` | número | Exposição mínima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIP (art. 109, §8º, ICVM 555). | % | — |
| `percentual_cota_fic_fip_maximo` | `PR_COTA_FICFIP_MAX` | número | Exposição máxima (em percentual) permitida pelo Regulamento para ativo do tipo Cotas de FICFIP (art. 109, §8º, ICVM 555). | % | — |
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | — |

## No lake
- Dataset `cvm/fi-extrato-vigente`, sem partição; um arquivo Parquet por CSV, com o nome `fi-extrato-vigente.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-extrato-vigente.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 117 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`fi-extrato-vigente.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **É o extrato vigente, não a série.** Para a evolução de um fundo ao longo do tempo use o `fi-extrato` anual (um fundo aparece em várias datas de competência por ano); aqui só há a última versão entregue.
- **A CVM regrava o arquivo todo dia.** Cada execução do `convert` troca o conteúdo do Parquet pelo do dia (o bruto guarda uma versão por carimbo `@AAAAMMDD`; só a mais recente vai ao lake).
- **Mesmos cuidados do `fi-extrato`** sobre sinalizadores, prazos em texto livre e políticas de investimento longas: ver a página do [`fi-extrato`](fi-extrato.md).
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Fundos e classes com extrato vigente por tipo.

```python
import duckdb

duckdb.sql("""
    SELECT tipo_fundo_classe, count(*) AS fundos
    FROM read_parquet('lake/cvm/fi-extrato-vigente/fi-extrato-vigente.parquet')
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-extrato
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/EXTRATO/DADOS/
