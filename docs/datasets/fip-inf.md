---
dataset:
  id: fip-inf
  fonte: cvm
  titulo: "Fundos de Investimento em Participações: Documentos: Informes Trimestral e Quadrimestral (CVM)"
  resumo: "Informes dos Fundos de Investimento em Participações (FIP): trimestral de 2010 a 2023 e quadrimestral desde 2024, com patrimônio, cotas, cotistas, capital comprometido e demais itens, em duas tabelas (uma por periodicidade)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fip-doc-inf_trimestral
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fip-doc-inf_trimestral"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização semanal para os últimos cinco anos"
  cobertura: {inicio: 2010, fim: em-curso}
  unidade: "o informe de um FIP (fundo ou classe) em uma data de competência"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "trimestral até 2023 e quadrimestral desde 2024 (`DT_COMPTC`), em arquivos anuais"}
  formato_bruto: "CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 56}
  unidades_de_medida:
    valor_patrimonio_liquido: "R$"
    quantidade_cota: "cotas"
    valor_patrimonio_cota: "R$ por cota"
    numero_cotistas: "cotistas"
    valor_capital_comprom: "R$"
    quantidade_cota_subscritas: "cotas"
    valor_capital_subscritas: "R$"
    quantidade_cota_integralizado: "cotas"
    valor_capital_integralizado: "R$"
    valor_investimento_fip_cota: "R$ por cota"
    numero_cotistas_subscritas_pessoa_fisica: "cotistas"
    percentual_cota_subscritas_pessoa_fisica: "%"
    numero_cotistas_subscritas_pessoa_juridica_nao_financeira: "cotistas"
    percentual_cota_subscritas_pessoa_juridica_nao_financeira: "%"
    numero_cotistas_subscritas_banco: "cotistas"
    percentual_cota_subscritas_banco: "%"
    numero_cotistas_subscritas_corretora_distribuicao: "cotistas"
    percentual_cota_subscritas_corretora_distribuicao: "%"
    numero_cotistas_subscritas_pessoa_juridica_financeira: "cotistas"
    percentual_cota_subscritas_pessoa_juridica_financeira: "%"
    numero_cotistas_subscritas_invnr: "cotistas"
    percentual_cota_subscritas_invnr: "%"
    numero_cotistas_subscritas_eapc: "cotistas"
    percentual_cota_subscritas_eapc: "%"
    numero_cotistas_subscritas_efpc: "cotistas"
    percentual_cota_subscritas_efpc: "%"
    numero_cotistas_subscritas_rpps: "cotistas"
    percentual_cota_subscritas_rpps: "%"
    numero_cotistas_subscritas_seguradora: "cotistas"
    percentual_cota_subscritas_seguradora: "%"
    numero_cotistas_subscritas_capitalizacao: "cotistas"
    percentual_cota_subscritas_capitalizacao: "%"
    numero_cotistas_subscritas_fii: "cotistas"
    percentual_cota_subscritas_fii: "%"
    numero_cotistas_subscritas_fi: "cotistas"
    percentual_cota_subscritas_fi: "%"
    numero_cotistas_subscritas_distribuicao: "cotistas"
    percentual_cota_subscritas_distribuicao: "%"
    numero_cotistas_subscritas_outro: "cotistas"
    percentual_cota_subscritas_outro: "%"
    numero_total_cotistas_subscritas: "cotistas"
    percentual_total_cota_subscritas: "%"
    numero_cotistas_subscritas_classe: "cotistas"
    quantidade_cota_subscritas_classe: "cotas"
    quantidade_cota_integralizado_classe: "cotas"
    valor_quota_classe: "R$ por cota"
  dados_pessoais: nenhum
  eras:
    - {desde: 2024-01, mudanca: "o informe, antes trimestral, passa a quadrimestral (o arquivo trimestral de 2024 foi descontinuado em 2025-01-27 e substituído pelo quadrimestral)"}
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento em Participações: Documentos: Informes Trimestral e Quadrimestral

## Resumo

Informes dos Fundos de Investimento em Participações (FIP): trimestral de 2010 a 2023 e quadrimestral desde 2024, com patrimônio, cotas, cotistas, capital comprometido e demais itens, em duas tabelas (uma por periodicidade).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fip-inf` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fip-doc-inf_trimestral |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fip-doc-inf_trimestral |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização semanal para os últimos cinco anos |
| Cobertura | 2010 a em-curso |
| Unidade (uma linha) | o informe de um FIP (fundo ou classe) em uma data de competência |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: trimestral até 2023 e quadrimestral desde 2024 (`DT_COMPTC`), em arquivos anuais |
| Formato bruto | CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 56 |
| Unidades de medida | `valor_patrimonio_liquido`: R$; `quantidade_cota`: cotas; `valor_patrimonio_cota`: R$ por cota; `numero_cotistas`: cotistas; `valor_capital_comprom`: R$; `quantidade_cota_subscritas`: cotas; `valor_capital_subscritas`: R$; `quantidade_cota_integralizado`: cotas; `valor_capital_integralizado`: R$; `valor_investimento_fip_cota`: R$ por cota; `numero_cotistas_subscritas_pessoa_fisica`: cotistas; `percentual_cota_subscritas_pessoa_fisica`: %; `numero_cotistas_subscritas_pessoa_juridica_nao_financeira`: cotistas; `percentual_cota_subscritas_pessoa_juridica_nao_financeira`: %; `numero_cotistas_subscritas_banco`: cotistas; `percentual_cota_subscritas_banco`: %; `numero_cotistas_subscritas_corretora_distribuicao`: cotistas; `percentual_cota_subscritas_corretora_distribuicao`: %; `numero_cotistas_subscritas_pessoa_juridica_financeira`: cotistas; `percentual_cota_subscritas_pessoa_juridica_financeira`: %; `numero_cotistas_subscritas_invnr`: cotistas; `percentual_cota_subscritas_invnr`: %; `numero_cotistas_subscritas_eapc`: cotistas; `percentual_cota_subscritas_eapc`: %; `numero_cotistas_subscritas_efpc`: cotistas; `percentual_cota_subscritas_efpc`: %; `numero_cotistas_subscritas_rpps`: cotistas; `percentual_cota_subscritas_rpps`: %; `numero_cotistas_subscritas_seguradora`: cotistas; `percentual_cota_subscritas_seguradora`: %; `numero_cotistas_subscritas_capitalizacao`: cotistas; `percentual_cota_subscritas_capitalizacao`: %; `numero_cotistas_subscritas_fii`: cotistas; `percentual_cota_subscritas_fii`: %; `numero_cotistas_subscritas_fi`: cotistas; `percentual_cota_subscritas_fi`: %; `numero_cotistas_subscritas_distribuicao`: cotistas; `percentual_cota_subscritas_distribuicao`: %; `numero_cotistas_subscritas_outro`: cotistas; `percentual_cota_subscritas_outro`: %; `numero_total_cotistas_subscritas`: cotistas; `percentual_total_cota_subscritas`: %; `numero_cotistas_subscritas_classe`: cotistas; `quantidade_cota_subscritas_classe`: cotas; `quantidade_cota_integralizado_classe`: cotas; `valor_quota_classe`: R$ por cota |
| Dados pessoais | nenhum |
| Eras | 2024-01: o informe, antes trimestral, passa a quadrimestral (o arquivo trimestral de 2024 foi descontinuado em 2025-01-27 e substituído pelo quadrimestral) |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fip-doc-inf_trimestral, https://dados.cvm.gov.br/dataset/fip-doc-inf_quadrimestral). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIP/DOC/INF_QUADRIMESTRAL/DADOS/`, `https://dados.cvm.gov.br/dados/FIP/DOC/INF_TRIMESTRAL/DADOS/`.
- O catálogo do fetcher lista 17 arquivo(s), em 2 séries: `inf_trimestral_fip` (de `inf_trimestral_fip_2010.csv` a `inf_trimestral_fip_2023.csv`); `inf_quadrimestral_fip` (de `inf_quadrimestral_fip_2024.csv` a `inf_quadrimestral_fip_2026.csv`).
- Em 2026-11-16 conferimos 5 arquivos Parquet convertidos de 5 arquivo(s) de origem (amostra: 2010, 2018, 2023, 2024, 2026).
- No bruto, o arquivo fica em `fip-inf/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe de um FIP (fundo ou classe) em uma data de competência.
- Particionado por `ano`; o catálogo cobre 2010 a 2026, e conferimos as amostras 2010, 2018, 2023, 2024, 2026.
- O arquivo trimestral de 2023 tem 7.847 linhas, 1.787 fundos e 8 datas de competência (de 2023-01-31 a 2023-12-31); o de 2018 tem 3.934 linhas e o de 2010 tem 1.102. O quadrimestral de 2024 tem 6.821 linhas e 1.986 fundos em 4 datas (2024-03-31 a 2024-12-31) e o de 2026 tem 5.754 linhas em 3 datas (2026-04-30, 2026-08-31 e 2026-12-31).
- O portal avisa que, desde 2017-09, `quantidade_cota` e `valor_patrimonio_cota` foram descontinuados no informe trimestral; as duas colunas continuam nos arquivos, quase sempre vazias.
- Este dataset reúne 2 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `inf_quadrimestral_fip` | 55 | 6.821 | não determinada | informes quadrimestrais, de 2024 em diante |
| `inf_trimestral_fip` | 54 | 7.847 | não determinada | informes trimestrais, de 2010 a 2023 |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2015 a 2024 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2015 a 2024 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2015 a 2024 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. | R$ | 2015 a 2024 |
| `quantidade_cota` | `QT_COTA` | decimal | Quantidade de Cotas. | cotas | 2015 a 2024 |
| `valor_patrimonio_cota` | `VL_PATRIM_COTA` | decimal | Valor Patrimonial da Cota. | R$ por cota | 2015 a 2024 |
| `numero_cotistas` | `NR_COTST` | inteiro | Número de cotistas. | cotistas | 2015 a 2024 |
| `entidade_investimento` | `ENTID_INVEST` | lógico | Indica se o fundo é entidade de investimento. | — | 2015 a 2024 |
| `publico_alvo` | `PUBLICO_ALVO` | texto | Público-alvo. | — | 2015 a 2024 |
| `valor_capital_comprom` | `VL_CAP_COMPROM` | decimal | Valor total do capital comprometido. | R$ | 2015 a 2024 |
| `quantidade_cota_subscritas` | `QT_COTA_SUBSCR` | decimal | Quantidade de cotas subscritas. | cotas | 2015 a 2024 |
| `valor_capital_subscritas` | `VL_CAP_SUBSCR` | decimal | Valor total do capital subscrito. | R$ | 2015 a 2024 |
| `quantidade_cota_integralizado` | `QT_COTA_INTEGR` | decimal | Quantidade de cotas integralizadas. | cotas | 2015 a 2024 |
| `valor_capital_integralizado` | `VL_CAP_INTEGR` | decimal | Valor total do capital integralizado. | R$ | 2015 a 2024 |
| `valor_investimento_fip_cota` | `VL_INVEST_FIP_COTA` | decimal | Valor total investido em cotas de outros FIP. | R$ por cota | 2015 a 2024 |
| `numero_cotistas_subscritas_pessoa_fisica` | `NR_COTST_SUBSCR_PF` | inteiro | Número de cotistas subscritores na categoria Pessoa Física. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_pessoa_fisica` | `PR_COTA_SUBSCR_PF` | número | Percentual das cotas subscritas na categoria Pessoa Física. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_pessoa_juridica_nao_financeira` | `NR_COTST_SUBSCR_PJ_NAO_FINANC` | inteiro | Número de cotistas subscritores na categoria Pessoa Jurídica Não Financeira. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_pessoa_juridica_nao_financeira` | `PR_COTA_SUBSCR_PJ_NAO_FINANC` | número | Percentual das cotas subscritas na categoria Pessoa Jurídica Não Financeira. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_banco` | `NR_COTST_SUBSCR_BANCO` | inteiro | Número de cotistas subscritores na categoria Banco Comercial. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_banco` | `PR_COTA_SUBSCR_BANCO` | número | Percentual das cotas subscritas na categoria Banco Comercial. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_corretora_distribuicao` | `NR_COTST_SUBSCR_CORRETORA_DISTRIB` | inteiro | Número de cotistas subscritores na categoria Corretora ou Distribuidora. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_corretora_distribuicao` | `PR_COTA_SUBSCR_CORRETORA_DISTRIB` | número | Percentual das cotas subscritas na categoria Corretora ou Distribuidora. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_pessoa_juridica_financeira` | `NR_COTST_SUBSCR_PJ_FINANC` | inteiro | Número de cotistas subscritores na categoria Outras Pessoas Jurídicas Financeiras. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_pessoa_juridica_financeira` | `PR_COTA_SUBSCR_PJ_FINANC` | número | Percentual das cotas subscritas na categoria Outras Pessoas Jurídicas Financeiras. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_invnr` | `NR_COTST_SUBSCR_INVNR` | inteiro | Número de cotistas subscritores na categoria Investidores Não Residentes. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_invnr` | `PR_COTA_SUBSCR_INVNR` | número | Percentual das cotas subscritas na categoria Investidores Não Residentes. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_eapc` | `NR_COTST_SUBSCR_EAPC` | inteiro | Número de cotistas subscritores na categoria Entidade Aberta de Previdência Complementar. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_eapc` | `PR_COTA_SUBSCR_EAPC` | número | Percentual das cotas subscritas na categoria Entidade Aberta de Previdência Complementar. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_efpc` | `NR_COTST_SUBSCR_EFPC` | inteiro | Número de cotistas subscritores na categoria Entidade Fechada de Previdência Complementar. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_efpc` | `PR_COTA_SUBSCR_EFPC` | número | Percentual das cotas subscritas na categoria Entidade Fechada de Previdência Complementar. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_rpps` | `NR_COTST_SUBSCR_RPPS` | inteiro | Número de cotistas subscritores na categoria Regime Próprio de Previdência dos Servidores Públicos. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_rpps` | `PR_COTA_SUBSCR_RPPS` | número | Percentual das cotas subscritas na categoria Regime Próprio de Previdência dos Servidores Públicos. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_seguradora` | `NR_COTST_SUBSCR_SEGUR` | inteiro | Número de cotistas subscritores na categoria Sociedade Seguradora ou Resseguradora. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_seguradora` | `PR_COTA_SUBSCR_SEGUR` | número | Percentual das cotas subscritas na categoria Sociedade Seguradora ou Resseguradora. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_capitalizacao` | `NR_COTST_SUBSCR_CAPITALIZ` | inteiro | Número de cotistas subscritores na categoria Sociedade de Capitalização e de Arrendamento Mercantil. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_capitalizacao` | `PR_COTA_SUBSCR_CAPITALIZ` | número | Percentual das cotas subscritas na categoria Sociedade de Capitalização e de Arrendamento Mercantil. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_fii` | `NR_COTST_SUBSCR_FII` | inteiro | Número de cotistas subscritores na categoria Fundos de Investimento Imobiliário. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_fii` | `PR_COTA_SUBSCR_FII` | número | Percentual das cotas subscritas na categoria Fundos de Investimento Imobiliário. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_fi` | `NR_COTST_SUBSCR_FI` | inteiro | Número de cotistas subscritores na categoria Outros Fundos de Investimento. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_fi` | `PR_COTA_SUBSCR_FI` | número | Percentual das cotas subscritas na categoria Outros Fundos de Investimento. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_distribuicao` | `NR_COTST_SUBSCR_DISTRIB` | inteiro | Número de cotistas subscritores na categoria Cotistas de Distribuidores do Fundo. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_distribuicao` | `PR_COTA_SUBSCR_DISTRIB` | número | Percentual das cotas subscritas na categoria Cotistas de Distribuidores do Fundo. | % | 2015 a 2024 |
| `numero_cotistas_subscritas_outro` | `NR_COTST_SUBSCR_OUTRO` | inteiro | Número de cotistas subscritores na categoria Outros Tipos de Cotistas Não Relacionados. | cotistas | 2015 a 2024 |
| `percentual_cota_subscritas_outro` | `PR_COTA_SUBSCR_OUTRO` | número | Percentual das cotas subscritas na categoria Outros Tipos de Cotistas Não Relacionados. | % | 2015 a 2024 |
| `numero_total_cotistas_subscritas` | `NR_TOTAL_COTST_SUBSCR` | inteiro | Número total de cotistas subscritores. | cotistas | 2015 a 2024 |
| `percentual_total_cota_subscritas` | `PR_TOTAL_COTA_SUBSCR` | número | Percentual total das cotas subscritas. | % | 2015 a 2024 |
| `classe_cota` | `CLASSE_COTA` | texto | Classe de cotas. | — | 2015 a 2024 |
| `numero_cotistas_subscritas_classe` | `NR_COTST_SUBSCR_CLASSE` | inteiro | Número de cotistas subscritores na classe. | cotistas | 2015 a 2024 |
| `quantidade_cota_subscritas_classe` | `QT_COTA_SUBSCR_CLASSE` | decimal | Quantidade de cotas subscritas na classe. | cotas | 2015 a 2024 |
| `quantidade_cota_integralizado_classe` | `QT_COTA_INTEGR_CLASSE` | decimal | Quantidade de cotas integralizadas na classe. | cotas | 2015 a 2024 |
| `valor_quota_classe` | `VL_QUOTA_CLASSE` | decimal | Valor da cota da classe. | R$ por cota | 2015 a 2024 |
| `direito_polit_classe` | `DIREITO_POLIT_CLASSE` | lógico | Indica se a classe de cotas possui direitos políticos especiais. | — | 2015 a 2024 |
| `direito_economico_classe` | `DIREITO_ECON_CLASSE` | lógico | Indica se a classe de cotas possui distintos direitos econômico-financeiros. | — | 2015 a 2024 |
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. Só na tabela inf_quadrimestral_fip. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | 2015 a 2024 |

## No lake
- Dataset `cvm/fip-inf`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fip-inf.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 55 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fip-inf.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Datas de competência no futuro.** O arquivo quadrimestral de 2026, coletado em 2026-11-16, traz 2 linhas com `data_competencia` = 2026-12-31 (ainda não ocorrida); trate-as como erro de preenchimento ou entrega antecipada.
- **Último trimestre no arquivo quadrimestral.** O arquivo quadrimestral de 2024 traz 156 linhas de `data_competencia` = 2024-03-31 (o último trimestre, entregue no layout anterior), seguidas de 2024-04-30, 2024-08-31 e 2024-12-31 (2.177, 2.258 e 2.230 linhas).
- **Duas séries, duas tabelas.** Para a série contínua de 2010 a 2026, junte `inf_trimestral_fip` e `inf_quadrimestral_fip` pelas colunas em comum e lembre que a periodicidade mudou.
- **Linhas repetidas.** O quadrimestral de 2026 tem 6 linhas inteiramente repetidas; remova duplicatas antes de contar fundos.

- **Linhas repetidas.** No arquivo mais recente convertido há linhas inteiramente repetidas em: `inf_quadrimestral_fip` (6). Remova as duplicatas antes de contar ou somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 55 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Fundos informantes por data de competência no informe quadrimestral.

```python
import duckdb

duckdb.sql("""
    SELECT data_competencia, count(DISTINCT cnpj) AS fundos
    FROM read_parquet('lake/cvm/fip-inf/**/*inf_quadrimestral_fip_*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fip-doc-inf_trimestral
- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fip-doc-inf_quadrimestral
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIP/DOC/INF_QUADRIMESTRAL/
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIP/DOC/INF_TRIMESTRAL/
