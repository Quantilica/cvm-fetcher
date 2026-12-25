---
dataset:
  id: securit-ots
  fonte: cvm
  titulo: "Securitizadoras: Documentos: Informe Mensal de Outros Títulos de Securitização (CVM)"
  resumo: "Informe mensal das emissões de securitização de outros títulos (Suplemento G da Resolução CVM 60; os que não são CRI nem CRA): dados gerais da emissão, ativo e passivo, classes e séries, cedentes e devedores, derivativos, desembolsos, direitos creditórios e fluxo de caixa, em oito tabelas. É o par do [`securit-cri`](securit-cri.md) e do [`securit-cra`](securit-cra.md) para os demais títulos."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_ots
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_ots"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização semanal para os informes dos últimos cinco anos"
  cobertura: {inicio: 2023-06, fim: em-curso}
  unidade: "o informe mensal de um título de securitização (tabela geral e de ativo e passivo) ou uma linha de classe, cedente, devedor ou desembolso do informe"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (mês de referência, `data_referencia_documento`; os arquivos são anuais e os dados começam em 2023-06)"}
  formato_bruto: "ZIP anual com oito CSV (ponto e vírgula, ISO-8859-1 ou UTF-8) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 174}
  unidades_de_medida:
    versao: "versão do documento"
    ativo: "sem unidade definida pela fonte"
    valor_direitos_creditorios: "R$"
    valor_creditos_a_vencer_sem_parcelas_atraso: "R$"
    valor_creditos_a_vencer_com_parcelas_atraso: "R$"
    valor_creditos_vencidos: "R$"
    valor_reducao_valor_recuperacao: "R$"
    valor_caixa_equivalentes: "R$"
    valor_caixa_titulos_publicos_federais: "R$"
    quantidade_caixa_cotas_fundos: "unidades"
    valor_caixa_operacoes_compromissadas: "R$"
    valor_caixa_outros: "R$"
    valor_ativo_derivativos: "R$"
    valor_ativo_contratos_termo: "R$"
    valor_ativo_futuros: "R$"
    valor_ativo_opcoes: "R$"
    valor_ativo_swap: "R$"
    valor_outros_ativos: "R$"
    valor_passivo: "R$"
    valor_passivo_derivativos: "R$"
    valor_passivo_contratos_termo: "R$"
    valor_passivo_futuros: "R$"
    valor_passivo_opcoes: "R$"
    valor_passivo_swap: "R$"
    valor_atualizado_emissao: "R$"
    valor_reducao_valor_emissao: "R$"
    valor_outros_passivos: "R$"
    percentual: "%"
    numero_serie: "unidades"
    quantidade_certificados: "unidades"
    valor_certificados: "R$"
    valor_rendimentos: "R$"
    valor_amortizacoes: "R$"
    rentabilidade: "sem unidade definida pela fonte"
    indice_subordinacao_minimo: "sem unidade definida pela fonte"
    indice_subordinacao_data_base: "sem unidade definida pela fonte"
    valor_mercado_termo_juros: "R$"
    valor_mercado_termo_commodities: "R$"
    valor_mercado_termo_cambio: "R$"
    valor_mercado_termo_outros: "R$"
    valor_futuros_juros: "R$"
    valor_futuros_commodities: "R$"
    valor_futuros_cambio: "R$"
    valor_futuros_outros: "R$"
    valor_opcoes_juros: "R$"
    valor_opcoes_commodities: "R$"
    valor_opcoes_cambio: "R$"
    valor_opcoes_outros: "R$"
    valor_swap_juros: "R$"
    valor_swap_commodities: "R$"
    valor_swap_cambio: "R$"
    valor_swap_outros: "R$"
    valor_pagamento_despesas: "R$"
    valor_pagamento_despesas_ate30dias: "R$"
    valor_pagamento_despesas_31a60dias: "R$"
    valor_pagamento_despesas_61a90dias: "R$"
    valor_pagamento_despesas_91a120dias: "R$"
    valor_pagamento_despesas_121a150dias: "R$"
    valor_pagamento_despesas_151a180dias: "R$"
    valor_pagamento_despesas_181a360dias: "R$"
    valor_pagamento_despesas_acima361dias: "R$"
    valor_pagamento_investidores: "R$"
    valor_pagamento_investidores_ate30dias: "R$"
    valor_pagamento_investidores_31a60dias: "R$"
    valor_pagamento_investidores_61a90dias: "R$"
    valor_pagamento_investidores_91a120dias: "R$"
    valor_pagamento_investidores_121a150dias: "R$"
    valor_pagamento_investidores_151a180dias: "R$"
    valor_pagamento_investidores_181a360dias: "R$"
    valor_pagamento_investidores_acima361dias: "R$"
    valor_parcelas_atraso: "R$"
    valor_a_vencer: "R$"
    valor_a_vencer_ate30dias: "R$"
    valor_a_vencer_31a60dias: "R$"
    valor_a_vencer_61a90dias: "R$"
    valor_a_vencer_91a120dias: "R$"
    valor_a_vencer_121a150dias: "R$"
    valor_a_vencer_151a180dias: "R$"
    valor_a_vencer_181a360dias: "R$"
    valor_a_vencer_acima361dias: "R$"
    valor_nao_pagos: "R$"
    valor_nao_pagos_ate30dias: "R$"
    valor_nao_pagos_31a60dias: "R$"
    valor_nao_pagos_61a90dias: "R$"
    valor_nao_pagos_91a120dias: "R$"
    valor_nao_pagos_121a150dias: "R$"
    valor_nao_pagos_151a180dias: "R$"
    valor_nao_pagos_181a360dias: "R$"
    valor_nao_pagos_acima361dias: "R$"
    valor_pre_pagamentos: "R$"
    valor_pre_pagamento_lastro: "R$"
    valor_dividas_emissor_securitizadora: "R$"
    percentual_coobrigacao_cedentes: "%"
    percentual_outras_garantias: "%"
    percentual_garantias_exceto_coobrigacao: "%"
    valor_relacao_total_emissao: "R$"
    valor_maior_devedor: "R$"
    valor_cinco_maiores_devedores: "R$"
    valor_dez_maiores_devedores: "R$"
    valor_vinte_maiores_devedores: "R$"
    valor_maior_cedente: "R$"
    valor_cinco_maiores_cedentes: "R$"
    valor_dez_maiores_cedentes: "R$"
    valor_vinte_maiores_cedentes: "R$"
    valor_recebimentos_creditos: "R$"
    valor_pagamentos_despesas: "R$"
    valor_pagamentos_senior: "R$"
    valor_pagamentos_senior_amortizacao_principal: "R$"
    valor_pagamentos_senior_juros: "R$"
    valor_pagamentos_subordinada_mezanino: "R$"
    valor_pagamentos_subordinada_mezanino_amortizacao_principal: "R$"
    valor_pagamentos_subordinada_mezanino_juros: "R$"
    valor_pagamentos_subordinada_junior: "R$"
    valor_pagamentos_subordinada_junior_amortizacao_principal: "R$"
    valor_pagamentos_subordinada_junior_juros: "R$"
    valor_recebimentos_alienacao_caixa: "R$"
    valor_aquisicao_caixa: "R$"
    valor_aquisicao_novos_creditos: "R$"
    valor_outros_recebimentos: "R$"
    valor_outros_pagamentos: "R$"
    variacao_liquida_caixa: "sem unidade definida pela fonte"
    numero_emissao: "unidades"
    quantidade_series: "unidades"
    total_quantidade_valores_mobiliarios: "sem unidade definida pela fonte"
    total_valor_valores_mobiliarios: "R$"
    total_rendimentos_distribuidos: "sem unidade definida pela fonte"
    total_amortizacoes: "sem unidade definida pela fonte"
    valor_patrimonio_liquido_emissao: "R$"
  dados_pessoais:
    - {coluna: documento_cedente_devedor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras:
    - {desde: 2023-06, mudanca: "primeiros informes de outros títulos de securitização (Suplemento G da Resolução CVM 60); o arquivo de 2023 começa em 2023-06-30"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Securitizadoras: Documentos: Informe Mensal de Outros Títulos de Securitização

## Resumo

Informe mensal das emissões de securitização de outros títulos (Suplemento G da Resolução CVM 60; os que não são CRI nem CRA): dados gerais da emissão, ativo e passivo, classes e séries, cedentes e devedores, derivativos, desembolsos, direitos creditórios e fluxo de caixa, em oito tabelas. É o par do [`securit-cri`](securit-cri.md) e do [`securit-cra`](securit-cra.md) para os demais títulos.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/securit-ots` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_ots |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_ots |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização semanal para os informes dos últimos cinco anos |
| Cobertura | 2023-06 a em-curso |
| Unidade (uma linha) | o informe mensal de um título de securitização (tabela geral e de ativo e passivo) ou uma linha de classe, cedente, devedor ou desembolso do informe |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (mês de referência, `data_referencia_documento`; os arquivos são anuais e os dados começam em 2023-06) |
| Formato bruto | ZIP anual com oito CSV (ponto e vírgula, ISO-8859-1 ou UTF-8) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 174 |
| Unidades de medida | `versao`: versão do documento; `ativo`: sem unidade definida pela fonte; `valor_direitos_creditorios`: R$; `valor_creditos_a_vencer_sem_parcelas_atraso`: R$; `valor_creditos_a_vencer_com_parcelas_atraso`: R$; `valor_creditos_vencidos`: R$; `valor_reducao_valor_recuperacao`: R$; `valor_caixa_equivalentes`: R$; `valor_caixa_titulos_publicos_federais`: R$; `quantidade_caixa_cotas_fundos`: unidades; `valor_caixa_operacoes_compromissadas`: R$; `valor_caixa_outros`: R$; `valor_ativo_derivativos`: R$; `valor_ativo_contratos_termo`: R$; `valor_ativo_futuros`: R$; `valor_ativo_opcoes`: R$; `valor_ativo_swap`: R$; `valor_outros_ativos`: R$; `valor_passivo`: R$; `valor_passivo_derivativos`: R$; `valor_passivo_contratos_termo`: R$; `valor_passivo_futuros`: R$; `valor_passivo_opcoes`: R$; `valor_passivo_swap`: R$; `valor_atualizado_emissao`: R$; `valor_reducao_valor_emissao`: R$; `valor_outros_passivos`: R$; `percentual`: %; `numero_serie`: unidades; `quantidade_certificados`: unidades; `valor_certificados`: R$; `valor_rendimentos`: R$; `valor_amortizacoes`: R$; `rentabilidade`: sem unidade definida pela fonte; `indice_subordinacao_minimo`: sem unidade definida pela fonte; `indice_subordinacao_data_base`: sem unidade definida pela fonte; `valor_mercado_termo_juros`: R$; `valor_mercado_termo_commodities`: R$; `valor_mercado_termo_cambio`: R$; `valor_mercado_termo_outros`: R$; `valor_futuros_juros`: R$; `valor_futuros_commodities`: R$; `valor_futuros_cambio`: R$; `valor_futuros_outros`: R$; `valor_opcoes_juros`: R$; `valor_opcoes_commodities`: R$; `valor_opcoes_cambio`: R$; `valor_opcoes_outros`: R$; `valor_swap_juros`: R$; `valor_swap_commodities`: R$; `valor_swap_cambio`: R$; `valor_swap_outros`: R$; `valor_pagamento_despesas`: R$; `valor_pagamento_despesas_ate30dias`: R$; `valor_pagamento_despesas_31a60dias`: R$; `valor_pagamento_despesas_61a90dias`: R$; `valor_pagamento_despesas_91a120dias`: R$; `valor_pagamento_despesas_121a150dias`: R$; `valor_pagamento_despesas_151a180dias`: R$; `valor_pagamento_despesas_181a360dias`: R$; `valor_pagamento_despesas_acima361dias`: R$; `valor_pagamento_investidores`: R$; `valor_pagamento_investidores_ate30dias`: R$; `valor_pagamento_investidores_31a60dias`: R$; `valor_pagamento_investidores_61a90dias`: R$; `valor_pagamento_investidores_91a120dias`: R$; `valor_pagamento_investidores_121a150dias`: R$; `valor_pagamento_investidores_151a180dias`: R$; `valor_pagamento_investidores_181a360dias`: R$; `valor_pagamento_investidores_acima361dias`: R$; `valor_parcelas_atraso`: R$; `valor_a_vencer`: R$; `valor_a_vencer_ate30dias`: R$; `valor_a_vencer_31a60dias`: R$; `valor_a_vencer_61a90dias`: R$; `valor_a_vencer_91a120dias`: R$; `valor_a_vencer_121a150dias`: R$; `valor_a_vencer_151a180dias`: R$; `valor_a_vencer_181a360dias`: R$; `valor_a_vencer_acima361dias`: R$; `valor_nao_pagos`: R$; `valor_nao_pagos_ate30dias`: R$; `valor_nao_pagos_31a60dias`: R$; `valor_nao_pagos_61a90dias`: R$; `valor_nao_pagos_91a120dias`: R$; `valor_nao_pagos_121a150dias`: R$; `valor_nao_pagos_151a180dias`: R$; `valor_nao_pagos_181a360dias`: R$; `valor_nao_pagos_acima361dias`: R$; `valor_pre_pagamentos`: R$; `valor_pre_pagamento_lastro`: R$; `valor_dividas_emissor_securitizadora`: R$; `percentual_coobrigacao_cedentes`: %; `percentual_outras_garantias`: %; `percentual_garantias_exceto_coobrigacao`: %; `valor_relacao_total_emissao`: R$; `valor_maior_devedor`: R$; `valor_cinco_maiores_devedores`: R$; `valor_dez_maiores_devedores`: R$; `valor_vinte_maiores_devedores`: R$; `valor_maior_cedente`: R$; `valor_cinco_maiores_cedentes`: R$; `valor_dez_maiores_cedentes`: R$; `valor_vinte_maiores_cedentes`: R$; `valor_recebimentos_creditos`: R$; `valor_pagamentos_despesas`: R$; `valor_pagamentos_senior`: R$; `valor_pagamentos_senior_amortizacao_principal`: R$; `valor_pagamentos_senior_juros`: R$; `valor_pagamentos_subordinada_mezanino`: R$; `valor_pagamentos_subordinada_mezanino_amortizacao_principal`: R$; `valor_pagamentos_subordinada_mezanino_juros`: R$; `valor_pagamentos_subordinada_junior`: R$; `valor_pagamentos_subordinada_junior_amortizacao_principal`: R$; `valor_pagamentos_subordinada_junior_juros`: R$; `valor_recebimentos_alienacao_caixa`: R$; `valor_aquisicao_caixa`: R$; `valor_aquisicao_novos_creditos`: R$; `valor_outros_recebimentos`: R$; `valor_outros_pagamentos`: R$; `variacao_liquida_caixa`: sem unidade definida pela fonte; `numero_emissao`: unidades; `quantidade_series`: unidades; `total_quantidade_valores_mobiliarios`: sem unidade definida pela fonte; `total_valor_valores_mobiliarios`: R$; `total_rendimentos_distribuidos`: sem unidade definida pela fonte; `total_amortizacoes`: sem unidade definida pela fonte; `valor_patrimonio_liquido_emissao`: R$ |
| Dados pessoais | `documento_cedente_devedor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | 2023-06: primeiros informes de outros títulos de securitização (Suplemento G da Resolução CVM 60); o arquivo de 2023 começa em 2023-06-30 |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_ots). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/SECURIT/DOC/INF_MENSAL_OTS/DADOS/`.
- O catálogo do fetcher lista 4 arquivo(s): de `inf_mensal_ots_2023.zip` a `inf_mensal_ots_2026.zip`.
- A pasta `INF_MENSAL_OTS` fica ao lado de `INF_MENSAL_CRA` e `INF_MENSAL_CRI` e tem o mesmo desenho de tabelas do CRI (mesmo prefixo de colunas).
- No bruto, o arquivo fica em `securit-ots/securit-ots_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os 4 arquivos (0,1 a 0,6 MB) foram baixados e convertidos inteiros em 2026-12-25: 32 Parquet e 59.428 linhas, iguais às do bruto; a segunda execução pulou os 32.

## Conteúdo

- Unidade de análise: o informe mensal de um título de securitização (tabela geral e de ativo e passivo) ou uma linha de classe, cedente, devedor ou desembolso do informe.
- Informes: 5.668 na tabela geral (459 em 2023, 1.068 em 2024, 1.847 em 2025 e 2.294 em 2026), de 2023-06-30 a 2026-11-30, de 28 a 42 securitizadoras por ano e de 80 a 263 certificados; a versão chega a 4. Os lastros são `Título de Dívida` (3.415), `Direitos Creditórios` (2.088) e `Créditos` (165).
- Cedentes e devedores: 2.694 linhas de `Cedente` (51 documentos distintos) e 2.733 de `Devedor` (85 documentos distintos).

- Este dataset reúne 8 tabela(s) (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `inf_mensal_ots_ativo_passivo` | 0 | 2.294 | 5.668 | ativo, caixa, derivativos e passivo da emissão |
| `inf_mensal_ots_cedente_devedor` | 0 | 2.168 | 5.427 | cedentes e devedores e o percentual de cada um |
| `inf_mensal_ots_classe` | 0 | 9.209 | 19.993 | as classes e séries de títulos: quantidade, valor, rendimentos, amortizações e rentabilidade |
| `inf_mensal_ots_derivativos` | 0 | 2.294 | 5.668 | valores de mercado de derivativos por tipo (termo, futuros, opções e swaps) |
| `inf_mensal_ots_desembolso` | 0 | 2.294 | 5.668 | pagamentos de despesas e a investidores por faixa de prazo |
| `inf_mensal_ots_direitos_creditorios` | 0 | 2.294 | 5.668 | direitos creditórios a vencer, vencidos e não pagos por faixa de prazo, pré-pagamentos e concentração |
| `inf_mensal_ots_fluxo_caixa` | 0 | 2.294 | 5.668 | recebimentos, pagamentos por classe e aquisições do período |
| `inf_mensal_ots_geral` | 0 | 2.294 | 5.668 | dados gerais da emissão: securitizadora, agente fiduciário, lastro, retenção de risco, classificação e contingências |

- Não há uma chave única comum às tabelas.

## Variáveis

<!-- gerado:legenda-variaveis -->

Cada linha é uma coluna do Parquet do lake, na ordem do arquivo.

- **Coluna no lake**: o nome gravado no arquivo, já padronizado. **Na fonte**: o cabeçalho com que a fonte publica a coluna.
- **Tipo**: o tipo declarado no contrato de colunas. O valor é convertido na carga e gravado já com esse tipo (`texto`, `inteiro`, `decimal`, `número`, `data`, `data e hora`, `hora` ou `lógico`); `decimal` guarda o valor exato, sem arredondamento de ponto flutuante. As datas e horas são lidas no formato da fonte e gravadas no padrão do lake.
- **Nulos**: o campo vazio e os marcadores de ausência que o contrato declara (as sentinelas) viram nulo. O valor que não converte ao tipo também vira nulo e é contado no rodapé do Parquet; se passa do limite do contrato, a carga falha em vez de gravar dado ruim.
- **Unidade / códigos**: a unidade de medida da coluna ou o significado dos códigos; `—` quando o contrato não informa.
- **Período**: o primeiro e o último período, nas partições do lake, em que a coluna aparece; `—` quando o dataset não tem partição de período.

<!-- /gerado:legenda-variaveis -->

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj_securitizadora` | `CNPJ_Securitizadora` | texto | CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2023 a 2026 |
| `codigo_identificacao_certificado` | `Codigo_Identificacao_Certificado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: código identificacao certificado. | — | 2023 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2023 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento. | versão do documento | 2023 a 2026 |
| `ativo` | `Ativo` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo. Só na tabela inf_mensal_ots_ativo_passivo. | sem unidade definida pela fonte | 2023 a 2026 |
| `valor_direitos_creditorios` | `Direitos_Creditorios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor direitos creditorios. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_creditos_a_vencer_sem_parcelas_atraso` | `Creditos_A_Vencer_Sem_Parcelas_Atraso` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor creditos a vencer sem parcelas atraso. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_creditos_a_vencer_com_parcelas_atraso` | `Creditos_A_Vencer_Com_Parcelas_Atraso` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor creditos a vencer com parcelas atraso. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_creditos_vencidos` | `Creditos_Vencidos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor creditos vencidos. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_reducao_valor_recuperacao` | `Reducao_Valor_Recuperacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor reducao valor recuperacao. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_caixa_equivalentes` | `Caixa_Equivalentes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor caixa equivalentes. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_caixa_titulos_publicos_federais` | `Caixa_Titulos_Publicos_Federais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor caixa titulos publicos federais. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `quantidade_caixa_cotas_fundos` | `Caixa_Cotas_Fundos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade caixa cotas fundos. Só na tabela inf_mensal_ots_ativo_passivo. | unidades | 2023 a 2026 |
| `valor_caixa_operacoes_compromissadas` | `Caixa_Operacoes_Compromissadas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor caixa operações compromissadas. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_caixa_outros` | `Caixa_Outros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor caixa outros. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_ativo_derivativos` | `Ativo_Derivativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo derivativos. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_ativo_contratos_termo` | `Ativo_Contratos_Termo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo contratos termo. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_ativo_futuros` | `Ativo_Futuros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo futuros. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_ativo_opcoes` | `Ativo_Opcoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo opcoes. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_ativo_swap` | `Ativo_Swap` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo swap. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_outros_ativos` | `Outros_Ativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor outros ativos. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_passivo` | `Passivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor passivo. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_passivo_derivativos` | `Passivo_Derivativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor passivo derivativos. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_passivo_contratos_termo` | `Passivo_Contratos_Termo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor passivo contratos termo. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_passivo_futuros` | `Passivo_Futuros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor passivo futuros. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_passivo_opcoes` | `Passivo_Opcoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor passivo opcoes. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_passivo_swap` | `Passivo_Swap` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor passivo swap. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_atualizado_emissao` | `Valor_Atualizado_Emissao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor atualizado emissão. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_reducao_valor_emissao` | `Reducao_Valor_Emissao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor reducao valor emissão. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `valor_outros_passivos` | `Outros_Passivos` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor outros passivos. Só na tabela inf_mensal_ots_ativo_passivo. | R$ | 2023 a 2026 |
| `tipo` | `Tipo` | texto | Tipo. Só na tabela inf_mensal_ots_cedente_devedor. | — | 2023 a 2026 |
| `documento_cedente_devedor` | `CNPJ` | texto | CNPJ, CPF ou texto livre que a fonte grava para o cedente ou o devedor (a coluna `tipo` diz qual dos dois), exatamente como a fonte publica: sem limpeza nem conversão, com e sem máscara, e com valores que não são documento (`0`, `.`, `N/A`, números de outros tamanhos). Só na tabela inf_mensal_ots_cedente_devedor. Só na tabela inf_mensal_ots_cedente_devedor. | — | 2023 a 2026 |
| `percentual` | `Percentual` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual. Só na tabela inf_mensal_ots_cedente_devedor. | % | 2023 a 2026 |
| `classe` | `Classe` | texto | Classe. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `numero_serie` | `Numero_Serie` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: número serie. Só na tabela inf_mensal_ots_classe. | unidades | 2023 a 2026 |
| `tipo_oferta` | `Tipo_Oferta` | texto | Tipo da Oferta: se primária, secundária ou mista. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `codigo_negociacao_mercado_secundario` | `Codigo_Negociacao_Mercado_Secundario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: código negociação mercado secundário. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `codigo_isin` | `Codigo_ISIN` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: código isin. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `data_vencimento` | `Data_Vencimento` | data | Data de Vencimento. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `situacao` | `Situacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situação. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `total_integralizado` | `Total_Integralizado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: total integralizado. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `taxa_juros` | `Taxa_Juros` | texto | Taxa de juros. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `pagamento_periodicidade` | `Pagamento_Periodicidade` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento periodicidade. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `pagamento_mes_base` | `Pagamento_Mes_Base` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento mes base. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `quantidade_certificados` | `Quantidade_Certificados` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade certificados. Só na tabela inf_mensal_ots_classe. | unidades | 2023 a 2026 |
| `valor_certificados` | `Valor_Certificados` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor certificados. Só na tabela inf_mensal_ots_classe. | R$ | 2023 a 2026 |
| `valor_rendimentos` | `Rendimentos` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor rendimentos. Só na tabela inf_mensal_ots_classe. | R$ | 2023 a 2026 |
| `valor_amortizacoes` | `Amortizacoes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor amortizacoes. Só na tabela inf_mensal_ots_classe. | R$ | 2023 a 2026 |
| `rentabilidade` | `Rentabilidade` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: rentabilidade. Só na tabela inf_mensal_ots_classe. | sem unidade definida pela fonte | 2023 a 2026 |
| `classificacao_risco_atualizacao` | `Classificacao_Risco_Atual` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: classificação risco atualizacao. Só na tabela inf_mensal_ots_classe. | — | 2023 a 2026 |
| `indice_subordinacao_minimo` | `Indice_Subordinacao_Minimo` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: índice subordinacao minimo. Só na tabela inf_mensal_ots_classe. | sem unidade definida pela fonte | 2023 a 2026 |
| `indice_subordinacao_data_base` | `Indice_Subordinacao_Data_Base` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: índice subordinacao data base. Só na tabela inf_mensal_ots_classe. | sem unidade definida pela fonte | 2023 a 2026 |
| `valor_mercado_termo_juros` | `Mercado_Termo_Juros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor mercado termo juros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_mercado_termo_commodities` | `Mercado_Termo_Commodities` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor mercado termo commodities. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_mercado_termo_cambio` | `Mercado_Termo_Cambio` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor mercado termo cambio. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_mercado_termo_outros` | `Mercado_Termo_Outros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor mercado termo outros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_futuros_juros` | `Futuros_Juros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor futuros juros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_futuros_commodities` | `Futuros_Commodities` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor futuros commodities. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_futuros_cambio` | `Futuros_Cambio` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor futuros cambio. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_futuros_outros` | `Futuros_Outros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor futuros outros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_opcoes_juros` | `Opcoes_Juros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor opcoes juros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_opcoes_commodities` | `Opcoes_Commodities` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor opcoes commodities. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_opcoes_cambio` | `Opcoes_Cambio` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor opcoes cambio. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_opcoes_outros` | `Opcoes_Outros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor opcoes outros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_swap_juros` | `Swap_Juros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor swap juros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_swap_commodities` | `Swap_Commodities` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor swap commodities. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_swap_cambio` | `Swap_Cambio` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor swap cambio. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_swap_outros` | `Swap_Outros` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor swap outros. Só na tabela inf_mensal_ots_derivativos. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas` | `Pagamento_Despesas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_ate30dias` | `Pagamento_Despesas_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas ate30dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_31a60dias` | `Pagamento_Despesas_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas 31a60dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_61a90dias` | `Pagamento_Despesas_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas 61a90dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_91a120dias` | `Pagamento_Despesas_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas 91a120dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_121a150dias` | `Pagamento_Despesas_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas 121a150dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_151a180dias` | `Pagamento_Despesas_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas 151a180dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_181a360dias` | `Pagamento_Despesas_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas 181a360dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_despesas_acima361dias` | `Pagamento_Despesas_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento despesas acima361dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores` | `Pagamento_Investidores` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_ate30dias` | `Pagamento_Investidores_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores ate30dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_31a60dias` | `Pagamento_Investidores_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores 31a60dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_61a90dias` | `Pagamento_Investidores_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores 61a90dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_91a120dias` | `Pagamento_Investidores_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores 91a120dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_121a150dias` | `Pagamento_Investidores_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores 121a150dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_151a180dias` | `Pagamento_Investidores_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores 151a180dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_181a360dias` | `Pagamento_Investidores_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores 181a360dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_pagamento_investidores_acima361dias` | `Pagamento_Investidores_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamento investidores acima361dias. Só na tabela inf_mensal_ots_desembolso. | R$ | 2023 a 2026 |
| `valor_parcelas_atraso` | `Parcelas_Atraso` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor parcelas atraso. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `concentracao` | `Concentracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: concentracao. Só na tabela inf_mensal_ots_direitos_creditorios. | — | 2023 a 2026 |
| `valor_a_vencer` | `A_Vencer` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_ate30dias` | `A_Vencer_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer ate30dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_31a60dias` | `A_Vencer_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer 31a60dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_61a90dias` | `A_Vencer_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer 61a90dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_91a120dias` | `A_Vencer_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer 91a120dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_121a150dias` | `A_Vencer_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer 121a150dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_151a180dias` | `A_Vencer_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer 151a180dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_181a360dias` | `A_Vencer_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer 181a360dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_a_vencer_acima361dias` | `A_Vencer_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor a vencer acima361dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos` | `Nao_Pagos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_ate30dias` | `Nao_Pagos_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos ate30dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_31a60dias` | `Nao_Pagos_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos 31a60dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_61a90dias` | `Nao_Pagos_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos 61a90dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_91a120dias` | `Nao_Pagos_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos 91a120dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_121a150dias` | `Nao_Pagos_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos 121a150dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_151a180dias` | `Nao_Pagos_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos 151a180dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_181a360dias` | `Nao_Pagos_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos 181a360dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_nao_pagos_acima361dias` | `Nao_Pagos_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nao pagos acima361dias. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_pre_pagamentos` | `Pre_Pagamentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pre pagamentos. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_pre_pagamento_lastro` | `Pre_Pagamento_Lastro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pre pagamento lastro. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `pre_pagamento_impacto` | `Pre_Pagamento_Impacto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pre pagamento impacto. Só na tabela inf_mensal_ots_direitos_creditorios. | — | 2023 a 2026 |
| `valor_dividas_emissor_securitizadora` | `Dividas_Emissor_Securitizadora` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor dividas emissor securitizadora. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `percentual_coobrigacao_cedentes` | `Percentual_Coobrigacao_Cedentes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual coobrigacao cedentes. Só na tabela inf_mensal_ots_direitos_creditorios. | % | 2023 a 2026 |
| `percentual_outras_garantias` | `Percentual_Outras_Garantias` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual outras garantias. Só na tabela inf_mensal_ots_direitos_creditorios. | % | 2023 a 2026 |
| `percentual_garantias_exceto_coobrigacao` | `Percentual_Garantias_Exceto_Coobrigacao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual garantias exceto coobrigacao. Só na tabela inf_mensal_ots_direitos_creditorios. | % | 2023 a 2026 |
| `periodicidade_avaliacao_garantias` | `Periodicidade_Avaliacao_Garantias` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: periodicidade avaliação garantias. Só na tabela inf_mensal_ots_direitos_creditorios. | — | 2023 a 2026 |
| `duration_carteira` | `Duration_Carteira` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: duration carteira. Só na tabela inf_mensal_ots_direitos_creditorios. | — | 2023 a 2026 |
| `valor_relacao_total_emissao` | `Relacao_Total_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor relacao total emissão. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `outras_consideracoes` | `Outras_Consideracoes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras consideracoes. Só na tabela inf_mensal_ots_direitos_creditorios. | — | 2023 a 2026 |
| `valor_maior_devedor` | `Maior_Devedor` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor maior devedor. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_cinco_maiores_devedores` | `Cinco_Maiores_Devedores` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor cinco maiores devedores. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_dez_maiores_devedores` | `Dez_Maiores_Devedores` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor dez maiores devedores. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_vinte_maiores_devedores` | `Vinte_Maiores_Devedores` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor vinte maiores devedores. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_maior_cedente` | `Maior_Cedente` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor maior cedente. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_cinco_maiores_cedentes` | `Cinco_Maiores_Cedentes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor cinco maiores cedentes. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_dez_maiores_cedentes` | `Dez_Maiores_Cedentes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor dez maiores cedentes. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_vinte_maiores_cedentes` | `Vinte_Maiores_Cedentes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor vinte maiores cedentes. Só na tabela inf_mensal_ots_direitos_creditorios. | R$ | 2023 a 2026 |
| `valor_recebimentos_creditos` | `Recebimentos_Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor recebimentos creditos. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_despesas` | `Pagamentos_Despesas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos despesas. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_senior` | `Pagamentos_Classe_Senior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos senior. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_senior_amortizacao_principal` | `Pagamentos_Classe_Senior_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos senior amortizacao principal. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_senior_juros` | `Pagamentos_Classe_Senior_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos senior juros. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_subordinada_mezanino` | `Pagamentos_Classe_Subordinada_Mezanino` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos subordinada mezanino. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_subordinada_mezanino_amortizacao_principal` | `Pagamentos_Classe_Subordinada_Mezanino_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos subordinada mezanino amortizacao principal. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_subordinada_mezanino_juros` | `Pagamentos_Classe_Subordinada_Mezanino_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos subordinada mezanino juros. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_subordinada_junior` | `Pagamentos_Classe_Subordinada_Junior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos subordinada junior. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_subordinada_junior_amortizacao_principal` | `Pagamentos_Classe_Subordinada_Junior_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos subordinada junior amortizacao principal. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_pagamentos_subordinada_junior_juros` | `Pagamentos_Classe_Subordinada_Junior_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos subordinada junior juros. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_recebimentos_alienacao_caixa` | `Recebimentos_Alienacao_Caixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor recebimentos alienacao caixa. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_aquisicao_caixa` | `Aquisicao_Caixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor aquisicao caixa. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_aquisicao_novos_creditos` | `Aquisicao_Novos_Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor aquisicao novos creditos. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_outros_recebimentos` | `Outros_Recebimentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor outros recebimentos. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `valor_outros_pagamentos` | `Outros_Pagamentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor outros pagamentos. Só na tabela inf_mensal_ots_fluxo_caixa. | R$ | 2023 a 2026 |
| `variacao_liquida_caixa` | `Variacao_Liquida_Caixa` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: variacao liquida caixa. Só na tabela inf_mensal_ots_fluxo_caixa. | sem unidade definida pela fonte | 2023 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `companhia_securitizadora` | `Companhia_Securitizadora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: companhia securitizadora. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `descricao_titulo_securitizacao` | `Descricao_Titulo_Securitizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descrição titulo securitizacao. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `relativo_spe` | `Relativo_SPE` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: relativo spe. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `agente_fiduciario` | `Agente_Fiduciario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: agente fiduciario. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `custodiante_registradora` | `Custodiante_Registradora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: custodiante registradora. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `instituicao_regime_fiduciario` | `Instituicao_Regime_Fiduciario` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: instituicao regime fiduciario. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `revolvencia` | `Revolvencia` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: revolvencia. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `numero_emissao` | `Numero_Emissao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: número emissão. Só na tabela inf_mensal_ots_geral. | unidades | 2023 a 2026 |
| `nome_emissao` | `Nome_Emissao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome emissão. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `quantidade_series` | `Quantidade_Series` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade series. Só na tabela inf_mensal_ots_geral. | unidades | 2023 a 2026 |
| `data_emissao` | `Data_Emissao` | data | Data de Emissão. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `tipo_lastro` | `Tipo_Lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo lastro. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `detalhamento_lastro` | `Detalhamento_Lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: detalhamento lastro. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `segmento_economico_lastro` | `Segmento_Economico_Lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: segmento economico lastro. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `principais_caracteristicas_lastro` | `Principais_Caracteristicas_Lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: principais caracteristicas lastro. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `sobrecolateralizacao` | `Sobrecolateralizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sobrecolateralizacao. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `outras_caracteristicas` | `Outras_Caracteristicas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras caracteristicas. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `tipo_retencao_risco` | `Tipo_Retencao_Risco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo retencao risco. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `retentor_risco` | `Retentor_Risco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: retentor risco. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `total_quantidade_valores_mobiliarios` | `Total_Quantidade_Valores_Mobiliarios` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: total quantidade valores mobiliarios. Só na tabela inf_mensal_ots_geral. | sem unidade definida pela fonte | 2023 a 2026 |
| `total_valor_valores_mobiliarios` | `Total_Valor_Valores_Mobiliarios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total valor valores mobiliarios. Só na tabela inf_mensal_ots_geral. | R$ | 2023 a 2026 |
| `total_rendimentos_distribuidos` | `Total_Rendimentos_Distribuidos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total rendimentos distribuidos. Só na tabela inf_mensal_ots_geral. | sem unidade definida pela fonte | 2023 a 2026 |
| `total_amortizacoes` | `Total_Amortizacoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total amortizacoes. Só na tabela inf_mensal_ots_geral. | sem unidade definida pela fonte | 2023 a 2026 |
| `agencia_classificadora` | `Agencia_Classificadora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: agencia classificadora. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `data_classificacao_risco` | `Data_Classificacao_Risco` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data classificação risco. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `recomposicao_indice` | `Recomposicao_Indice` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: recomposicao índice. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `valor_patrimonio_liquido_emissao` | `Patrimonio_Liquido_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor patrimônio líquido emissão. Só na tabela inf_mensal_ots_geral. | R$ | 2023 a 2026 |
| `desempenho_emissao` | `Desempenho_Emissao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: desempenho emissão. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `contingencias_principais_fatos` | `Contingencias_Principais_Fatos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: contingencias principais fatos. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `contingencias_valores_envolvidos` | `Contingencias_Valores_Envolvidos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: contingencias valores envolvidos. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |
| `outras_contigencias_relevantes` | `Outras_Contigencias_Relevantes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras contigencias relevantes. Só na tabela inf_mensal_ots_geral. | — | 2023 a 2026 |

## No lake
- Dataset `cvm/securit-ots`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/securit-ots.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 174 colunas: é a união das colunas das 8 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`securit-ots.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Versões.** Cada documento reapresentado traz uma linha com `versao` maior: escolha a maior `versao` por `codigo_identificacao_certificado` e `data_referencia_documento`. Na tabela geral há 1 combinação de certificado, mês e versão repetida.
- **`documento_cedente_devedor` fica como a fonte publica.** A coluna mistura CNPJ (com e sem máscara), CPF e texto (`0`, `.`, `N/A`, `-`, CNPJ truncado como `04.931.019/00`); o contrato não a limpa nem a converte, e não é chave de cruzamento. `tipo` diz se é `Cedente` ou `Devedor`.
- **Texto livre.** `taxa_juros`, `duration_carteira`, `sobrecolateralizacao` e várias colunas de descrição têm `.` e `N/A` como marcadores de ausência (até 4,4% das linhas); o lake preserva o texto.
- **Mesmo desenho do CRI.** Para somar com o `securit-cri` e o `securit-cra`, junte pelas colunas de mesmo nome; os identificadores (`codigo_identificacao_certificado`) são os do certificado, e o ISIN está em `codigo_isin`.
- **Dados pessoais.** `documento_cedente_devedor` traz o CNPJ ou CPF dos cedentes e devedores; no recorte baixado só há CNPJ e marcadores de ausência, mas a fonte não garante que não haja CPF (pessoa física) em outros meses.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Informes por ano e securitizadoras distintas.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS informes, count(DISTINCT cnpj_securitizadora) AS securitizadoras
    FROM read_parquet('lake/cvm/securit-ots/ano=*/*__inf_mensal_ots_geral_*.parquet', hive_partitioning = true)
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_ots
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/SECURIT/DOC/INF_MENSAL_OTS/DADOS/
