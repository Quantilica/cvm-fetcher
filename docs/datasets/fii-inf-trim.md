---
dataset:
  id: fii-inf-trim
  fonte: cvm
  titulo: "FII: Documentos: Informe Trimestral Estruturado (CVM)"
  resumo: "Informe trimestral estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, ativos, imóveis, terrenos, aquisições e alienações, rentabilidade e resultado contábil e financeiro, em 16 tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fii-doc-inf_trimestral
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_trimestral"
  periodicidade: "anual (um arquivo por ano, com um informe por trimestre); o portal declara atualização semanal para os últimos cinco anos"
  cobertura: {inicio: 2016, fim: em-curso}
  unidade: "o informe trimestral de um FII em um trimestre e versão (nas tabelas gerais); um item de ativo, imóvel, terreno, aquisição ou alienação do informe (nas demais)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "trimestral (`Data_Referencia` costuma ser o fim do trimestre), em arquivos anuais"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 220}
  unidades_de_medida:
    versao: "versão do documento"
    numero_unidades: "unidades"
    percentual_imovel_total_investido: "%"
    percentual_terreno_total_investido: "%"
    percentual_terreno_patrimonio_liquido: "%"
    valor: "R$"
    percentual_receitas_fii: "%"
    percentual_imovel_patrimonio_liquido: "%"
    quantidade: "unidades"
    percentual_garantido_relativo: "%"
    percentual_vencimento_valor_total_faixa_ate_3meses: "%"
    percentual_vencimento_receita_fii_faixa_ate_3meses: "%"
    percentual_vencimento_valor_total_faixa_3a6meses: "%"
    percentual_vencimento_receita_fii_faixa_3a6meses: "%"
    percentual_vencimento_valor_total_faixa_6a9meses: "%"
    percentual_vencimento_receita_fii_faixa_6a9meses: "%"
    percentual_vencimento_valor_total_faixa_9a12meses: "%"
    percentual_vencimento_receita_fii_faixa_9a12meses: "%"
    percentual_vencimento_valor_total_faixa_12a15meses: "%"
    percentual_vencimento_receita_fii_faixa_12a15meses: "%"
    percentual_vencimento_valor_total_faixa_15a18meses: "%"
    percentual_vencimento_receita_fii_faixa_15a18meses: "%"
    percentual_vencimento_valor_total_faixa_18a21meses: "%"
    percentual_vencimento_receita_fii_faixa_18a21meses: "%"
    percentual_vencimento_valor_total_faixa_21a24meses: "%"
    percentual_vencimento_receita_fii_faixa_21a24meses: "%"
    percentual_vencimento_valor_total_faixa_24a27meses: "%"
    percentual_vencimento_receita_fii_faixa_24a27meses: "%"
    percentual_vencimento_valor_total_faixa_27a30meses: "%"
    percentual_vencimento_receita_fii_faixa_27a30meses: "%"
    percentual_vencimento_valor_total_faixa_30a33meses: "%"
    percentual_vencimento_receita_fii_faixa_30a33meses: "%"
    percentual_vencimento_valor_total_faixa_33a36meses: "%"
    percentual_vencimento_receita_fii_faixa_33a36meses: "%"
    percentual_vencimento_valor_total_faixa_acima_36meses: "%"
    percentual_vencimento_receita_fii_faixa_acima_36meses: "%"
    percentual_vencimento_valor_total_faixa_indeterminado: "%"
    percentual_vencimento_receita_fii_faixa_indeterminado: "%"
    percentual_indexador_valor_total_igpm: "%"
    percentual_indexador_receita_fii_igpm: "%"
    percentual_indexador_valor_total_inpc: "%"
    percentual_indexador_receita_fii_inpc: "%"
    percentual_indexador_valor_total_ipca: "%"
    percentual_indexador_receita_fii_ipca: "%"
    percentual_indexador_valor_total_incc: "%"
    percentual_indexador_receita_fii_incc: "%"
    valor_ativo_liquidez_valor_disponibilidades: "R$"
    valor_ativo_liquidez_valor_titulos_publicos: "R$"
    valor_ativo_liquidez_valor_titulos_privados: "R$"
    valor_ativo_liquidez_valor_fundos_renda_fixa: "R$"
    quantidade_cotas_emitidas: "cotas"
    percentual_vacancia: "%"
    percentual_inadimplencia: "%"
    percentual_locado: "%"
    percentual_vendido: "%"
    percentual_conclusao_obras_realizado: "%"
    percentual_conclusao_obras_previsto: "%"
    custo_construcao_realizado: "R$"
    custo_construcao_previsto: "R$"
    percentual_receita_imovel: "%"
    percentual_rentabilidade_efetiva_mes: "%"
    percentual_rentabilidade_auferida_ausencia_garantia: "%"
    receita_venda_estoque_contabil: "R$"
    receita_venda_estoque_financeiro: "R$"
    custo_estoque_contabil: "R$"
    custo_estoque_financeiro: "R$"
    valor_ajuste_realizacao_estoque_contabil: "R$"
    valor_ajuste_realizacao_estoque_financeiro: "R$"
    valor_outras_receitas_despesas_estoque_contabil: "R$"
    valor_outras_receitas_despesas_estoque_financeiro: "R$"
    valor_resultado_liquido_estoque_contabil: "R$"
    valor_resultado_liquido_estoque_financeiro: "R$"
    receita_aluguel_investimento_contabil: "R$"
    receita_aluguel_investimento_financeiro: "R$"
    despesa_manutencao_investimento_contabil: "R$"
    despesa_manutencao_investimento_financeiro: "R$"
    receita_venda_investimento_contabil: "R$"
    receita_venda_investimento_financeiro: "R$"
    custo_investimento_contabil: "R$"
    custo_investimento_financeiro: "R$"
    valor_ajuste_justo_investimento_contabil: "R$"
    valor_ajuste_justo_investimento_financeiro: "R$"
    valor_outras_receitas_despesas_investimento_contabil: "R$"
    valor_outras_receitas_despesas_investimento_financeiro: "R$"
    valor_resultado_liquido_renda_contabil: "R$"
    valor_resultado_liquido_renda_investimento_financeiro: "R$"
    receita_juros_tvm_contabil: "R$"
    receita_juros_tvm_financeiro: "R$"
    valor_ajuste_justo_tvm_contabil: "R$"
    valor_ajuste_justo_tvm_financeiro: "R$"
    valor_resultado_venda_tvm_contabil: "R$"
    valor_resultado_venda_tvm_financeiro: "R$"
    valor_outras_receitas_despesas_tvm_contabil: "R$"
    valor_outras_receitas_despesas_tvm_financeiro: "R$"
    valor_resultado_liquido_tvm_contabil: "R$"
    valor_resultado_liquido_tvm_financeiro: "R$"
    valor_resultado_liquido_total_contabil: "R$"
    valor_resultado_liquido_total_financeiro: "R$"
    receita_juros_aplicacao_contabil: "R$"
    receita_juros_aplicacao_financeiro: "R$"
    valor_ajuste_justo_aplicacao_contabil: "R$"
    valor_ajuste_justo_aplicacao_financeiro: "R$"
    valor_resultado_venda_aplicacao_contabil: "R$"
    valor_resultado_venda_aplicacao_financeiro: "R$"
    valor_outras_receitas_despesas_aplicacao_contabil: "R$"
    valor_outras_receitas_despesas_aplicacao_financeiro: "R$"
    valor_resultado_liquido_recurso_liquidez_contabil: "R$"
    valor_resultado_liquido_recurso_liquidez_financeiro: "R$"
    valor_resultado_liquido_derivativos_contabil: "R$"
    valor_resultado_liquido_derivativos_financeiro: "R$"
    taxa_administracao_contabil: "%"
    taxa_administracao_financeiro: "%"
    taxa_desempenho_contabil: "%"
    taxa_desempenho_financeiro: "%"
    despesa_consultoria_especializada_contabil: "R$"
    despesa_consultoria_especializada_financeiro: "R$"
    despesa_empresa_especializada_contabil: "R$"
    despesa_empresa_especializada_financeiro: "R$"
    despesa_formador_mercado_contabil: "R$"
    despesa_formador_mercado_financeiro: "R$"
    despesa_custodia_contabil: "R$"
    despesa_custodia_financeiro: "R$"
    despesa_auditoria_independente_contabil: "R$"
    despesa_auditoria_independente_financeiro: "R$"
    despesa_representantes_cotistas_contabil: "R$"
    despesa_representantes_cotistas_financeiro: "R$"
    taxa_imposto_contribuicao_contabil: "%"
    taxa_imposto_contribuicao_financeiro: "%"
    despesa_comissoes_emolumentos_contabil: "R$"
    despesa_comissoes_emolumentos_financeiro: "R$"
    despesa_honorarios_defesas_contabil: "R$"
    despesa_honorarios_defesas_financeiro: "R$"
    despesa_contratos_seguros_contabil: "R$"
    despesa_contratos_seguros_financeiro: "R$"
    despesa_avaliacoes_contabil: "R$"
    despesa_avaliacoes_financeiro: "R$"
    taxa_ingresso_saida_cotista_contabil: "%"
    taxa_ingresso_saida_cotista_financeiro: "%"
    despesa_registro_cartorio_contabil: "R$"
    despesa_registro_cartorio_financeiro: "R$"
    valor_outras_receitas_depesas_contabil: "R$"
    valor_outras_receitas_depesas_financeiro: "R$"
    total_receitas_despesas_contabil: "R$"
    total_receitas_despesas_financeiro: "R$"
    valor_resultado_trimestral_liquido_contabil: "R$"
    valor_resultado_trimestral_liquido_financeiro: "R$"
    valor_resultado_financeiro_liquido_acumulado: "R$"
    valor_resultado_financeiro_liquido_acumulado_95: "R$"
    lucro_contabil: "R$"
    valor_rendimentos_declarados: "R$"
    valor_rendimentos_pagos_antecipadamente: "R$"
    valor_rendimento_liquido_pagar: "R$"
    percentual_resultado_financeiro_liquido_declarado: "%"
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: bairro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone1, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone2, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone3, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# FII: Documentos: Informe Trimestral Estruturado

## Resumo

Informe trimestral estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, ativos, imóveis, terrenos, aquisições e alienações, rentabilidade e resultado contábil e financeiro, em 16 tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fii-inf-trim` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fii-doc-inf_trimestral |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_trimestral |
| Periodicidade | anual (um arquivo por ano, com um informe por trimestre); o portal declara atualização semanal para os últimos cinco anos |
| Cobertura | 2016 a em-curso |
| Unidade (uma linha) | o informe trimestral de um FII em um trimestre e versão (nas tabelas gerais); um item de ativo, imóvel, terreno, aquisição ou alienação do informe (nas demais) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: trimestral (`Data_Referencia` costuma ser o fim do trimestre), em arquivos anuais |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 220 |
| Unidades de medida | `versao`: versão do documento; `numero_unidades`: unidades; `percentual_imovel_total_investido`: %; `percentual_terreno_total_investido`: %; `percentual_terreno_patrimonio_liquido`: %; `valor`: R$; `percentual_receitas_fii`: %; `percentual_imovel_patrimonio_liquido`: %; `quantidade`: unidades; `percentual_garantido_relativo`: %; `percentual_vencimento_valor_total_faixa_ate_3meses`: %; `percentual_vencimento_receita_fii_faixa_ate_3meses`: %; `percentual_vencimento_valor_total_faixa_3a6meses`: %; `percentual_vencimento_receita_fii_faixa_3a6meses`: %; `percentual_vencimento_valor_total_faixa_6a9meses`: %; `percentual_vencimento_receita_fii_faixa_6a9meses`: %; `percentual_vencimento_valor_total_faixa_9a12meses`: %; `percentual_vencimento_receita_fii_faixa_9a12meses`: %; `percentual_vencimento_valor_total_faixa_12a15meses`: %; `percentual_vencimento_receita_fii_faixa_12a15meses`: %; `percentual_vencimento_valor_total_faixa_15a18meses`: %; `percentual_vencimento_receita_fii_faixa_15a18meses`: %; `percentual_vencimento_valor_total_faixa_18a21meses`: %; `percentual_vencimento_receita_fii_faixa_18a21meses`: %; `percentual_vencimento_valor_total_faixa_21a24meses`: %; `percentual_vencimento_receita_fii_faixa_21a24meses`: %; `percentual_vencimento_valor_total_faixa_24a27meses`: %; `percentual_vencimento_receita_fii_faixa_24a27meses`: %; `percentual_vencimento_valor_total_faixa_27a30meses`: %; `percentual_vencimento_receita_fii_faixa_27a30meses`: %; `percentual_vencimento_valor_total_faixa_30a33meses`: %; `percentual_vencimento_receita_fii_faixa_30a33meses`: %; `percentual_vencimento_valor_total_faixa_33a36meses`: %; `percentual_vencimento_receita_fii_faixa_33a36meses`: %; `percentual_vencimento_valor_total_faixa_acima_36meses`: %; `percentual_vencimento_receita_fii_faixa_acima_36meses`: %; `percentual_vencimento_valor_total_faixa_indeterminado`: %; `percentual_vencimento_receita_fii_faixa_indeterminado`: %; `percentual_indexador_valor_total_igpm`: %; `percentual_indexador_receita_fii_igpm`: %; `percentual_indexador_valor_total_inpc`: %; `percentual_indexador_receita_fii_inpc`: %; `percentual_indexador_valor_total_ipca`: %; `percentual_indexador_receita_fii_ipca`: %; `percentual_indexador_valor_total_incc`: %; `percentual_indexador_receita_fii_incc`: %; `valor_ativo_liquidez_valor_disponibilidades`: R$; `valor_ativo_liquidez_valor_titulos_publicos`: R$; `valor_ativo_liquidez_valor_titulos_privados`: R$; `valor_ativo_liquidez_valor_fundos_renda_fixa`: R$; `quantidade_cotas_emitidas`: cotas; `percentual_vacancia`: %; `percentual_inadimplencia`: %; `percentual_locado`: %; `percentual_vendido`: %; `percentual_conclusao_obras_realizado`: %; `percentual_conclusao_obras_previsto`: %; `custo_construcao_realizado`: R$; `custo_construcao_previsto`: R$; `percentual_receita_imovel`: %; `percentual_rentabilidade_efetiva_mes`: %; `percentual_rentabilidade_auferida_ausencia_garantia`: %; `receita_venda_estoque_contabil`: R$; `receita_venda_estoque_financeiro`: R$; `custo_estoque_contabil`: R$; `custo_estoque_financeiro`: R$; `valor_ajuste_realizacao_estoque_contabil`: R$; `valor_ajuste_realizacao_estoque_financeiro`: R$; `valor_outras_receitas_despesas_estoque_contabil`: R$; `valor_outras_receitas_despesas_estoque_financeiro`: R$; `valor_resultado_liquido_estoque_contabil`: R$; `valor_resultado_liquido_estoque_financeiro`: R$; `receita_aluguel_investimento_contabil`: R$; `receita_aluguel_investimento_financeiro`: R$; `despesa_manutencao_investimento_contabil`: R$; `despesa_manutencao_investimento_financeiro`: R$; `receita_venda_investimento_contabil`: R$; `receita_venda_investimento_financeiro`: R$; `custo_investimento_contabil`: R$; `custo_investimento_financeiro`: R$; `valor_ajuste_justo_investimento_contabil`: R$; `valor_ajuste_justo_investimento_financeiro`: R$; `valor_outras_receitas_despesas_investimento_contabil`: R$; `valor_outras_receitas_despesas_investimento_financeiro`: R$; `valor_resultado_liquido_renda_contabil`: R$; `valor_resultado_liquido_renda_investimento_financeiro`: R$; `receita_juros_tvm_contabil`: R$; `receita_juros_tvm_financeiro`: R$; `valor_ajuste_justo_tvm_contabil`: R$; `valor_ajuste_justo_tvm_financeiro`: R$; `valor_resultado_venda_tvm_contabil`: R$; `valor_resultado_venda_tvm_financeiro`: R$; `valor_outras_receitas_despesas_tvm_contabil`: R$; `valor_outras_receitas_despesas_tvm_financeiro`: R$; `valor_resultado_liquido_tvm_contabil`: R$; `valor_resultado_liquido_tvm_financeiro`: R$; `valor_resultado_liquido_total_contabil`: R$; `valor_resultado_liquido_total_financeiro`: R$; `receita_juros_aplicacao_contabil`: R$; `receita_juros_aplicacao_financeiro`: R$; `valor_ajuste_justo_aplicacao_contabil`: R$; `valor_ajuste_justo_aplicacao_financeiro`: R$; `valor_resultado_venda_aplicacao_contabil`: R$; `valor_resultado_venda_aplicacao_financeiro`: R$; `valor_outras_receitas_despesas_aplicacao_contabil`: R$; `valor_outras_receitas_despesas_aplicacao_financeiro`: R$; `valor_resultado_liquido_recurso_liquidez_contabil`: R$; `valor_resultado_liquido_recurso_liquidez_financeiro`: R$; `valor_resultado_liquido_derivativos_contabil`: R$; `valor_resultado_liquido_derivativos_financeiro`: R$; `taxa_administracao_contabil`: %; `taxa_administracao_financeiro`: %; `taxa_desempenho_contabil`: %; `taxa_desempenho_financeiro`: %; `despesa_consultoria_especializada_contabil`: R$; `despesa_consultoria_especializada_financeiro`: R$; `despesa_empresa_especializada_contabil`: R$; `despesa_empresa_especializada_financeiro`: R$; `despesa_formador_mercado_contabil`: R$; `despesa_formador_mercado_financeiro`: R$; `despesa_custodia_contabil`: R$; `despesa_custodia_financeiro`: R$; `despesa_auditoria_independente_contabil`: R$; `despesa_auditoria_independente_financeiro`: R$; `despesa_representantes_cotistas_contabil`: R$; `despesa_representantes_cotistas_financeiro`: R$; `taxa_imposto_contribuicao_contabil`: %; `taxa_imposto_contribuicao_financeiro`: %; `despesa_comissoes_emolumentos_contabil`: R$; `despesa_comissoes_emolumentos_financeiro`: R$; `despesa_honorarios_defesas_contabil`: R$; `despesa_honorarios_defesas_financeiro`: R$; `despesa_contratos_seguros_contabil`: R$; `despesa_contratos_seguros_financeiro`: R$; `despesa_avaliacoes_contabil`: R$; `despesa_avaliacoes_financeiro`: R$; `taxa_ingresso_saida_cotista_contabil`: %; `taxa_ingresso_saida_cotista_financeiro`: %; `despesa_registro_cartorio_contabil`: R$; `despesa_registro_cartorio_financeiro`: R$; `valor_outras_receitas_depesas_contabil`: R$; `valor_outras_receitas_depesas_financeiro`: R$; `total_receitas_despesas_contabil`: R$; `total_receitas_despesas_financeiro`: R$; `valor_resultado_trimestral_liquido_contabil`: R$; `valor_resultado_trimestral_liquido_financeiro`: R$; `valor_resultado_financeiro_liquido_acumulado`: R$; `valor_resultado_financeiro_liquido_acumulado_95`: R$; `lucro_contabil`: R$; `valor_rendimentos_declarados`: R$; `valor_rendimentos_pagos_antecipadamente`: R$; `valor_rendimento_liquido_pagar`: R$; `percentual_resultado_financeiro_liquido_declarado`: % |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone1` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone2` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone3` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fii-doc-inf_trimestral). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FII/DOC/INF_TRIMESTRAL/DADOS/`.
- O catálogo do fetcher lista 11 arquivo(s): de `inf_trimestral_fii_2016.zip` a `inf_trimestral_fii_2026.zip`.
- Em 2026-11-16 conferimos 48 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2016, 2021, 2026).
- No bruto, o arquivo fica em `fii-inf-trim/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe trimestral de um FII em um trimestre e versão (nas tabelas gerais); um item de ativo, imóvel, terreno, aquisição ou alienação do informe (nas demais).
- Particionado por `ano`; o catálogo cobre 2016 a 2026, e conferimos as amostras 2016, 2021, 2026.
- O arquivo de 2026 tem 3.885 informes em `inf_trimestral_fii_geral` (1.417 fundos, `data_referencia_documento` de 2026-01-31 a 2026-09-30); os de 2021 e 2016 têm 2.566 e 293. `versao` vai de 1 a 4 em 2026 (3.709 informes na versão 1).
- Este dataset reúne 16 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `inf_trimestral_fii_alienacao_imovel` | 12 | 1.362 | não determinada | alienações de imóveis no trimestre |
| `inf_trimestral_fii_alienacao_terreno` | 10 | 24 | não determinada | alienações de terrenos no trimestre |
| `inf_trimestral_fii_aquisicao_imovel` | 11 | 1.676 | não determinada | aquisições de imóveis no trimestre |
| `inf_trimestral_fii_aquisicao_terreno` | 9 | 302 | não determinada | aquisições de terrenos no trimestre |
| `inf_trimestral_fii_ativo` | 14 | 38.325 | não determinada | ativos financeiros detidos pelo fundo |
| `inf_trimestral_fii_ativo_garantia_rentabilidade` | 8 | 62 | não determinada | ativos com garantia de rentabilidade (garantidor e percentual garantido) |
| `inf_trimestral_fii_complemento` | 49 | 3.885 | `cnpj`, `data_referencia_documento` | informações complementares (políticas, prazos de vencimento e outras) |
| `inf_trimestral_fii_direito` | 7 | 257 | não determinada | direitos detidos (nome do ativo, valor e principais características) |
| `inf_trimestral_fii_geral` | 41 | 3.885 | `cnpj`, `data_encerramento_trimestre` | dados gerais do fundo e do administrador |
| `inf_trimestral_fii_imovel` | 20 | 18.212 | não determinada | imóveis da carteira, com endereço e características |
| `inf_trimestral_fii_imovel_desempenho` | 8 | 474 | não determinada | desempenho dos imóveis (justificativa de custo superior ao previsto) |
| `inf_trimestral_fii_imovel_renda_acabado_contrato` | 6 | 6.242 | não determinada | características contratuais dos imóveis para renda acabados |
| `inf_trimestral_fii_imovel_renda_acabado_inquilino` | 8 | 27.560 | não determinada | inquilinos dos imóveis para renda acabados (setor e percentual da receita) |
| `inf_trimestral_fii_rentabilidade_efetiva` | 7 | 360 | não determinada | rentabilidade efetiva mensal |
| `inf_trimestral_fii_resultado_contabil_financeiro` | 96 | 3.885 | `cnpj`, `data_referencia_documento` | resultado contábil e financeiro do trimestre (96 colunas) |
| `inf_trimestral_fii_terreno` | 9 | 1.531 | não determinada | terrenos da carteira |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_Fundo` / `CNPJ_Fundo_Classe` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_Fundo (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_Fundo_Classe (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2016 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2016 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2016 a 2026 |
| `endereco` | `Endereco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco. Presente em 6 das 16 tabelas do dataset. | — | 2016 a 2026 |
| `area` | `Area` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: area. Presente em 6 das 16 tabelas do dataset. Em metros quadrados, mas fica texto: quase todo valor é número com ponto decimal (`10.35`, ou o double impresso `1.1616e+006`), porém cerca de 20 linhas trazem vírgula decimal, unidade ou rótulo (`58,87 m²`, `Área (m2): 11.363,84`, `115,1900`), e uma coluna numérica só aceita um separador decimal; converter anularia esses valores (2,7% do arquivo de aquisição de imóveis de 2019). | — | 2016 a 2026 |
| `outras_caracteristicas_relevantes` | `Outras_Caracteristicas_Relevantes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras caracteristicas relevantes. Presente em 6 das 16 tabelas do dataset. | — | 2016 a 2026 |
| `nome_imovel` | `Nome_Imovel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome imovel. Só nas tabelas inf_trimestral_fii_alienacao_imovel, inf_trimestral_fii_aquisicao_imovel, inf_trimestral_fii_imovel, inf_trimestral_fii_imovel_renda_acabado_inquilino. | — | 2016 a 2026 |
| `numero_unidades` | `Numero_Unidades` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero unidades. Só nas tabelas inf_trimestral_fii_alienacao_imovel, inf_trimestral_fii_aquisicao_imovel, inf_trimestral_fii_imovel. | unidades | 2016 a 2026 |
| `percentual_imovel_total_investido` | `Percentual_Imovel_Total_Investido` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual imovel total investido. Só nas tabelas inf_trimestral_fii_alienacao_imovel, inf_trimestral_fii_aquisicao_imovel, inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `percentual_terreno_total_investido` | `Percentual_Terreno_Total_Investido` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual terreno total investido. Só nas tabelas inf_trimestral_fii_alienacao_terreno, inf_trimestral_fii_aquisicao_terreno, inf_trimestral_fii_terreno. | % | 2016 a 2026 |
| `percentual_terreno_patrimonio_liquido` | `Percentual_Terreno_PL` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual terreno pl. Só nas tabelas inf_trimestral_fii_alienacao_terreno, inf_trimestral_fii_aquisicao_terreno, inf_trimestral_fii_terreno. | % | 2016 a 2026 |
| `nome_ativo` | `Nome_Ativo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome ativo. Só nas tabelas inf_trimestral_fii_ativo, inf_trimestral_fii_ativo_garantia_rentabilidade, inf_trimestral_fii_direito. | — | 2016 a 2026 |
| `data_alienacao` | `Data_Alienacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data alienacao. Só nas tabelas inf_trimestral_fii_alienacao_imovel, inf_trimestral_fii_alienacao_terreno. | — | 2016 a 2026 |
| `valor` | `Valor` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor. Só nas tabelas inf_trimestral_fii_ativo, inf_trimestral_fii_direito. | R$ | 2016 a 2026 |
| `caracteristicas_contratuais` | `Caracteristicas_Contratuais` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: caracteristicas contratuais. Só nas tabelas inf_trimestral_fii_complemento, inf_trimestral_fii_imovel_renda_acabado_contrato. | — | 2016 a 2026 |
| `classe` | `Classe` | texto | Classe. Só nas tabelas inf_trimestral_fii_imovel, inf_trimestral_fii_imovel_desempenho. | — | 2016 a 2026 |
| `percentual_receitas_fii` | `Percentual_Receitas_FII` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual receitas fii. Só nas tabelas inf_trimestral_fii_imovel, inf_trimestral_fii_imovel_renda_acabado_inquilino. | % | 2016 a 2026 |
| `nome_endereco_imovel` | `Nome_Endereco_Imovel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome endereco imovel. Só nas tabelas inf_trimestral_fii_imovel_desempenho, inf_trimestral_fii_imovel_renda_acabado_contrato. | — | 2016 a 2026 |
| `percentual_imovel_patrimonio_liquido` | `Percentual_Imovel_PL` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual imovel pl. Só na tabela inf_trimestral_fii_alienacao_imovel. | % | 2016 a 2026 |
| `categoria` | `Categoria` | texto | Categoria. Só na tabela inf_trimestral_fii_aquisicao_imovel. | — | 2016 a 2026 |
| `tipo` | `Tipo` | texto | Tipo. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `nome_emissor` | `Emissor` | texto | Nome do Emissor. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `cnpj_emissor` | `CNPJ_Emissor` | texto | CNPJ do emissor. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `emissao` | `Emissao` | texto | Número da Emissão. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `serie` | `Serie` | texto | Número da Série. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `codigo_acao` | `Codigo_Acao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo acao. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `data_vencimento` | `Data_Vencimento` | data | Data de Vencimento. Só na tabela inf_trimestral_fii_ativo. | — | 2016 a 2026 |
| `quantidade` | `Quantidade` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade. Só na tabela inf_trimestral_fii_ativo. | unidades | 2016 a 2026 |
| `percentual_garantido_relativo` | `Percentual_Garantido_Relativo` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual garantido relativo. Só na tabela inf_trimestral_fii_ativo_garantia_rentabilidade. | % | 2016 a 2026 |
| `garantidor` | `Garantidor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: garantidor. Só na tabela inf_trimestral_fii_ativo_garantia_rentabilidade. | — | 2016 a 2026 |
| `principais_caracteristicas_garantia` | `Principais_Caracteristicas_Garantia` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: principais caracteristicas garantia. Só na tabela inf_trimestral_fii_ativo_garantia_rentabilidade. | — | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_ate_3meses` | `Percentual_Vencimento_Valor_Total_Faixa_Ate_3Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa ate 3meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_ate_3meses` | `Percentual_Vencimento_Receita_FII_Faixa_Ate_3Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa ate 3meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_3a6meses` | `Percentual_Vencimento_Valor_Total_Faixa_3a6Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 3a6meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_3a6meses` | `Percentual_Vencimento_Receita_FII_Faixa_3a6Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 3a6meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_6a9meses` | `Percentual_Vencimento_Valor_Total_Faixa_6a9Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 6a9meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_6a9meses` | `Percentual_Vencimento_Receita_FII_Faixa_6a9Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 6a9meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_9a12meses` | `Percentual_Vencimento_Valor_Total_Faixa_9a12Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 9a12meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_9a12meses` | `Percentual_Vencimento_Receita_FII_Faixa_9a12Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 9a12meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_12a15meses` | `Percentual_Vencimento_Valor_Total_Faixa_12a15Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 12a15meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_12a15meses` | `Percentual_Vencimento_Receita_FII_Faixa_12a15Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 12a15meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_15a18meses` | `Percentual_Vencimento_Valor_Total_Faixa_15a18Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 15a18meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_15a18meses` | `Percentual_Vencimento_Receita_FII_Faixa_15a18Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 15a18meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_18a21meses` | `Percentual_Vencimento_Valor_Total_Faixa_18a21Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 18a21meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_18a21meses` | `Percentual_Vencimento_Receita_FII_Faixa_18a21Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 18a21meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_21a24meses` | `Percentual_Vencimento_Valor_Total_Faixa_21a24Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 21a24meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_21a24meses` | `Percentual_Vencimento_Receita_FII_Faixa_21a24Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 21a24meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_24a27meses` | `Percentual_Vencimento_Valor_Total_Faixa_24a27Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 24a27meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_24a27meses` | `Percentual_Vencimento_Receita_FII_Faixa_24a27Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 24a27meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_27a30meses` | `Percentual_Vencimento_Valor_Total_Faixa_27a30Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 27a30meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_27a30meses` | `Percentual_Vencimento_Receita_FII_Faixa_27a30Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 27a30meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_30a33meses` | `Percentual_Vencimento_Valor_Total_Faixa_30a33Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 30a33meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_30a33meses` | `Percentual_Vencimento_Receita_FII_Faixa_30a33Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 30a33meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_33a36meses` | `Percentual_Vencimento_Valor_Total_Faixa_33a36Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa 33a36meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_33a36meses` | `Percentual_Vencimento_Receita_FII_Faixa_33a36Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa 33a36meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_acima_36meses` | `Percentual_Vencimento_Valor_Total_Faixa_Acima_36Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa acima 36meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_acima_36meses` | `Percentual_Vencimento_Receita_FII_Faixa_Acima_36Meses` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa acima 36meses. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_valor_total_faixa_indeterminado` | `Percentual_Vencimento_Valor_Total_Faixa_Indeterminado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento valor total faixa indeterminado. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_vencimento_receita_fii_faixa_indeterminado` | `Percentual_Vencimento_Receita_FII_Faixa_Indeterminado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vencimento receita fii faixa indeterminado. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_valor_total_igpm` | `Percentual_Indexador_Valor_Total_IGPM` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador valor total igpm. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_receita_fii_igpm` | `Percentual_Indexador_Receita_FII_IGPM` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador receita fii igpm. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_valor_total_inpc` | `Percentual_Indexador_Valor_Total_INPC` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador valor total inpc. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_receita_fii_inpc` | `Percentual_Indexador_Receita_FII_INPC` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador receita fii inpc. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_valor_total_ipca` | `Percentual_Indexador_Valor_Total_IPCA` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador valor total ipca. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_receita_fii_ipca` | `Percentual_Indexador_Receita_FII_IPCA` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador receita fii ipca. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_valor_total_incc` | `Percentual_Indexador_Valor_Total_INCC` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador valor total incc. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `percentual_indexador_receita_fii_incc` | `Percentual_Indexador_Receita_FII_INCC` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual indexador receita fii incc. Só na tabela inf_trimestral_fii_complemento. | % | 2016 a 2026 |
| `politica_contratacao_seguro_imovel_renda_acabado` | `Politica_Contratacao_Seguro_Imovel_Renda_Acabado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica contratacao seguro imovel renda acabado. Só na tabela inf_trimestral_fii_complemento. | — | 2016 a 2026 |
| `politica_contratacao_seguro_imovel_renda_construcao` | `Politica_Contratacao_Seguro_Imovel_Renda_Construcao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica contratacao seguro imovel renda construcao. Só na tabela inf_trimestral_fii_complemento. | — | 2016 a 2026 |
| `politica_contratacao_seguro_imovel_venda_acabado` | `Politica_Contratacao_Seguro_Imovel_Venda_Acabado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica contratacao seguro imovel venda acabado. Só na tabela inf_trimestral_fii_complemento. | — | 2016 a 2026 |
| `politica_contratacao_seguro_imovel_venda_construcao` | `Politica_Contratacao_Seguro_Imovel_Venda_Construcao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica contratacao seguro imovel venda construcao. Só na tabela inf_trimestral_fii_complemento. | — | 2016 a 2026 |
| `valor_ativo_liquidez_valor_disponibilidades` | `Ativo_Liquidez_Valor_Disponibilidades` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo liquidez valor disponibilidades. Só na tabela inf_trimestral_fii_complemento. | R$ | 2016 a 2026 |
| `valor_ativo_liquidez_valor_titulos_publicos` | `Ativo_Liquidez_Valor_Titulos_Publicos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo liquidez valor titulos publicos. Só na tabela inf_trimestral_fii_complemento. | R$ | 2016 a 2026 |
| `valor_ativo_liquidez_valor_titulos_privados` | `Ativo_Liquidez_Valor_Titulos_Privados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo liquidez valor titulos privados. Só na tabela inf_trimestral_fii_complemento. | R$ | 2016 a 2026 |
| `valor_ativo_liquidez_valor_fundos_renda_fixa` | `Ativo_Liquidez_Valor_Fundos_Renda_Fixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo liquidez valor fundos renda fixa. Só na tabela inf_trimestral_fii_complemento. | R$ | 2016 a 2026 |
| `principais_caracteristicas` | `Principais_Caracteristicas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: principais caracteristicas. Só na tabela inf_trimestral_fii_direito. | — | 2016 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `nome_fundo_classe` | `Nome_Fundo` / `Nome_Fundo_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome fundo. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `data_funcionamento` | `Data_Funcionamento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data funcionamento. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `publico_alvo` | `Publico_Alvo` | texto | Público-alvo. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `codigo_isin` | `Codigo_ISIN` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo isin. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `quantidade_cotas_emitidas` | `Quantidade_Cotas_Emitidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade cotas emitidas. Só na tabela inf_trimestral_fii_geral. | cotas | 2016 a 2026 |
| `fundo_exclusivo` | `Fundo_Exclusivo` | lógico | Indica se é fundo exclusivo. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `fundo_nao_listado_exclusivo` | `Fundo_Nao_Listado_Exclusivo` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: fundo nao listado exclusivo. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `cotistas_vinculo_familiar` | `Cotistas_Vinculo_Familiar` | lógico | Indica se os cotistas possuem vínculo familiar ou societário familiar. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `mandato` | `Mandato` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mandato. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `segmento_atuacao` | `Segmento_Atuacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: segmento atuacao. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `tipo_gestao` | `Tipo_Gestao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo gestao. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `prazo_duracao` | `Prazo_Duracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: prazo duracao. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `data_prazo_duracao` | `Data_Prazo_Duracao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data prazo duracao. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `encerramento_exercicio_social` | `Encerramento_Exercicio_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: encerramento exercicio social. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_bolsa` | `Mercado_Negociacao_Bolsa` | lógico | Indica se o mercado de negociação das cotas é Bolsa. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_mbo` | `Mercado_Negociacao_MBO` | lógico | Indica se o mercado de negociação das cotas é MBO. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_mb` | `Mercado_Negociacao_MB` | lógico | Indica se o mercado de negociação das cotas é MB. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `entidade_administradora_bvmf` | `Entidade_Administradora_BVMF` | lógico | Indica se a entidade administradora de mercado organizado é BVMF. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `entidade_administradora_cetip` | `Entidade_Administradora_CETIP` | lógico | Indica se a entidade administradora de mercado organizado é CETIP. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `nome_administrador` | `Nome_Administrador` | texto | Nome do administrador. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `cnpj_administrador` | `CNPJ_Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj administrador. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela inf_trimestral_fii_geral. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2016 a 2026 |
| `logradouro` | `Logradouro` | texto | Logradouro. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `numero` | `Numero` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: numero. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `complemento` | `Complemento` | texto | Complemento. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `bairro` | `Bairro` | texto | Bairro. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `nome_municipio` | `Cidade` | texto | Cidade. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `sigla_uf` | `Estado` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos e sem hífen, como a fonte publica: a CVM não completa os zeros à esquerda (um CEP que começa por 0 pode vir com 7 dígitos). Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `telefone1` | `Telefone1` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone1. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `telefone2` | `Telefone2` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone2. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `telefone3` | `Telefone3` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone3. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `site` | `Site` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: site. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `email` | `Email` | texto | Endereço de e-mail. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `data_encerramento_trimestre` | `Data_Encerramento_Trimestre` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data encerramento trimestre. Só na tabela inf_trimestral_fii_geral. | — | 2016 a 2026 |
| `tipo_fundo_classe` | `Tipo_Fundo_Classe` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. Só na tabela inf_trimestral_fii_geral. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é Tipo_Fundo_Classe: o tipo da classe). | — | 2016 a 2026 |
| `percentual_vacancia` | `Percentual_Vacancia` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vacancia. Só na tabela inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `percentual_inadimplencia` | `Percentual_Inadimplencia` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual inadimplencia. Só na tabela inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `percentual_locado` | `Percentual_Locado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual locado. Só na tabela inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `percentual_vendido` | `Percentual_Vendido` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual vendido. Só na tabela inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `percentual_conclusao_obras_realizado` | `Percentual_Conclusao_Obras_Realizado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual conclusao obras realizado. Só na tabela inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `percentual_conclusao_obras_previsto` | `Percentual_Conclusao_Obras_Previsto` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual conclusao obras previsto. Só na tabela inf_trimestral_fii_imovel. | % | 2016 a 2026 |
| `custo_construcao_realizado` | `Custo_Construcao_Realizado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: custo construcao realizado. Só na tabela inf_trimestral_fii_imovel. | R$ | 2016 a 2026 |
| `custo_construcao_previsto` | `Custo_Construcao_Previsto` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: custo construcao previsto. Só na tabela inf_trimestral_fii_imovel. | R$ | 2016 a 2026 |
| `justificativa_evolucao_inferior_previsto` | `Justificativa_Evolucao_Inferior_Previsto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: justificativa evolucao inferior previsto. Só na tabela inf_trimestral_fii_imovel_desempenho. | — | 2016 a 2026 |
| `justificativa_custo_superior_previsto` | `Justificativa_Custo_Superior_Previsto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: justificativa custo superior previsto. Só na tabela inf_trimestral_fii_imovel_desempenho. | — | 2016 a 2026 |
| `setor_atuacao` | `Setor_Atuacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: setor atuacao. Só na tabela inf_trimestral_fii_imovel_renda_acabado_inquilino. | — | 2016 a 2026 |
| `percentual_receita_imovel` | `Percentual_Receita_Imovel` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual receita imovel. Só na tabela inf_trimestral_fii_imovel_renda_acabado_inquilino. | % | 2016 a 2026 |
| `descricao_mes_referencia` | `Mes_Referencia` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mes referencia. Só na tabela inf_trimestral_fii_rentabilidade_efetiva. | — | 2016 a 2026 |
| `percentual_rentabilidade_efetiva_mes` | `Percentual_Rentabilidade_Efetiva_Mes` | número | Percentual de Rentabilidade Efetiva Mensal. Só na tabela inf_trimestral_fii_rentabilidade_efetiva. | % | 2016 a 2026 |
| `percentual_rentabilidade_auferida_ausencia_garantia` | `Percentual_Rentabilidade_Auferida_Ausencia_Garantia` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual rentabilidade auferida ausencia garantia. Só na tabela inf_trimestral_fii_rentabilidade_efetiva. | % | 2016 a 2026 |
| `receita_venda_estoque_contabil` | `Receita_Venda_Estoque_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita venda estoque contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_venda_estoque_financeiro` | `Receita_Venda_Estoque_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita venda estoque financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `custo_estoque_contabil` | `Custo_Estoque_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: custo estoque contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `custo_estoque_financeiro` | `Custo_Estoque_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: custo estoque financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_realizacao_estoque_contabil` | `Ajuste_Realizacao_Estoque_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste realizacao estoque contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_realizacao_estoque_financeiro` | `Ajuste_Realizacao_Estoque_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste realizacao estoque financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_estoque_contabil` | `Outras_Receitas_Despesas_Estoque_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas estoque contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_estoque_financeiro` | `Outras_Receitas_Despesas_Estoque_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas estoque financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_estoque_contabil` | `Resultado_Liquido_Estoque_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido estoque contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_estoque_financeiro` | `Resultado_Liquido_Estoque_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido estoque financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_aluguel_investimento_contabil` | `Receita_Aluguel_Investimento_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita aluguel investimento contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_aluguel_investimento_financeiro` | `Receita_Aluguel_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita aluguel investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_manutencao_investimento_contabil` | `Despesa_Manutencao_Investimento_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa manutencao investimento contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_manutencao_investimento_financeiro` | `Despesa_Manutencao_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa manutencao investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_venda_investimento_contabil` | `Receita_Venda_Investimento_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita venda investimento contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_venda_investimento_financeiro` | `Receita_Venda_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita venda investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `custo_investimento_contabil` | `Custo_Investimento_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: custo investimento contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `custo_investimento_financeiro` | `Custo_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: custo investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_justo_investimento_contabil` | `Ajuste_Justo_Investimento_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste justo investimento contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_justo_investimento_financeiro` | `Ajuste_Justo_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste justo investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_investimento_contabil` | `Outras_Receitas_Despesas_Investimento_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas investimento contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_investimento_financeiro` | `Outras_Receitas_Despesas_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_renda_contabil` | `Resultado_Liquido_Renda_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido renda contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_renda_investimento_financeiro` | `Resultado_Liquido_Renda_Investimento_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido renda investimento financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_juros_tvm_contabil` | `Receita_Juros_TVM_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita juros tvm contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_juros_tvm_financeiro` | `Receita_Juros_TVM_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: receita juros tvm financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_justo_tvm_contabil` | `Ajuste_Justo_TVM_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste justo tvm contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_justo_tvm_financeiro` | `Ajuste_Justo_TVM_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste justo tvm financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_venda_tvm_contabil` | `Resultado_Venda_TVM_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado venda tvm contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_venda_tvm_financeiro` | `Resultado_Venda_TVM_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado venda tvm financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_tvm_contabil` | `Outras_Receitas_Despesas_TVM_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas tvm contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_tvm_financeiro` | `Outras_Receitas_Despesas_TVM_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas tvm financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_tvm_contabil` | `Resultado_Liquido_TVM_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido tvm contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_tvm_financeiro` | `Resultado_Liquido_TVM_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido tvm financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_total_contabil` | `Resultado_Liquido_Total_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido total contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_total_financeiro` | `Resultado_Liquido_Total_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido total financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_juros_aplicacao_contabil` | `Receita_Juros_Aplicacao_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: receita juros aplicacao contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `receita_juros_aplicacao_financeiro` | `Receita_Juros_Aplicacao_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: receita juros aplicacao financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_justo_aplicacao_contabil` | `Ajuste_Justo_Aplicacao_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste justo aplicacao contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_ajuste_justo_aplicacao_financeiro` | `Ajuste_Justo_Aplicacao_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: ajuste justo aplicacao financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_venda_aplicacao_contabil` | `Resultado_Venda_Aplicacao_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado venda aplicacao contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_venda_aplicacao_financeiro` | `Resultado_Venda_Aplicacao_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado venda aplicacao financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_aplicacao_contabil` | `Outras_Receitas_Despesas_Aplicacao_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas aplicacao contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_despesas_aplicacao_financeiro` | `Outras_Receitas_Despesas_Aplicacao_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas despesas aplicacao financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_recurso_liquidez_contabil` | `Resultado_Liquido_Recurso_Liquidez_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido recurso liquidez contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_recurso_liquidez_financeiro` | `Resultado_Liquido_Recurso_Liquidez_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido recurso liquidez financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_derivativos_contabil` | `Resultado_Liquido_Derivativos_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido derivativos contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_liquido_derivativos_financeiro` | `Resultado_Liquido_Derivativos_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado liquido derivativos financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `taxa_administracao_contabil` | `Taxa_Administracao_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa administracao contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `taxa_administracao_financeiro` | `Taxa_Administracao_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa administracao financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `taxa_desempenho_contabil` | `Taxa_Desempenho_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa desempenho contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `taxa_desempenho_financeiro` | `Taxa_Desempenho_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa desempenho financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `despesa_consultoria_especializada_contabil` | `Despesa_Consultoria_Especializada_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa consultoria especializada contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_consultoria_especializada_financeiro` | `Despesa_Consultoria_Especializada_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa consultoria especializada financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_empresa_especializada_contabil` | `Despesa_Empresa_Especializada_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa empresa especializada contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_empresa_especializada_financeiro` | `Despesa_Empresa_Especializada_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa empresa especializada financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_formador_mercado_contabil` | `Despesa_Formador_Mercado_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa formador mercado contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_formador_mercado_financeiro` | `Despesa_Formador_Mercado_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa formador mercado financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_custodia_contabil` | `Despesa_Custodia_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa custodia contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_custodia_financeiro` | `Despesa_Custodia_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa custodia financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_auditoria_independente_contabil` | `Despesa_Auditoria_Independente_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa auditoria independente contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_auditoria_independente_financeiro` | `Despesa_Auditoria_Independente_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa auditoria independente financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_representantes_cotistas_contabil` | `Despesa_Representantes_Cotistas_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa representantes cotistas contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_representantes_cotistas_financeiro` | `Despesa_Representantes_Cotistas_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa representantes cotistas financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `taxa_imposto_contribuicao_contabil` | `Taxa_Imposto_Contribuicao_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa imposto contribuicao contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `taxa_imposto_contribuicao_financeiro` | `Taxa_Imposto_Contribuicao_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa imposto contribuicao financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `despesa_comissoes_emolumentos_contabil` | `Despesa_Comissoes_Emolumentos_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa comissoes emolumentos contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_comissoes_emolumentos_financeiro` | `Despesa_Comissoes_Emolumentos_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa comissoes emolumentos financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_honorarios_defesas_contabil` | `Despesa_Honorarios_Defesas_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa honorarios defesas contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_honorarios_defesas_financeiro` | `Despesa_Honorarios_Defesas_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa honorarios defesas financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_contratos_seguros_contabil` | `Despesa_Contratos_Seguros_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa contratos seguros contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_contratos_seguros_financeiro` | `Despesa_Contratos_Seguros_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa contratos seguros financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_avaliacoes_contabil` | `Despesa_Avaliacoes_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa avaliacoes contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_avaliacoes_financeiro` | `Despesa_Avaliacoes_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa avaliacoes financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `taxa_ingresso_saida_cotista_contabil` | `Taxa_Ingresso_Saida_Cotista_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa ingresso saida cotista contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `taxa_ingresso_saida_cotista_financeiro` | `Taxa_Ingresso_Saida_Cotista_Financeiro` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa ingresso saida cotista financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |
| `despesa_registro_cartorio_contabil` | `Despesa_Registro_Cartorio_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa registro cartorio contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `despesa_registro_cartorio_financeiro` | `Despesa_Registro_Cartorio_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: despesa registro cartorio financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_depesas_contabil` | `Outras_Receitas_Depesas_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas depesas contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_outras_receitas_depesas_financeiro` | `Outras_Receitas_Depesas_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras receitas depesas financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `total_receitas_despesas_contabil` | `Total_Receitas_Despesas_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total receitas despesas contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `total_receitas_despesas_financeiro` | `Total_Receitas_Despesas_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total receitas despesas financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_trimestral_liquido_contabil` | `Resultado_Trimestral_Liquido_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado trimestral liquido contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_trimestral_liquido_financeiro` | `Resultado_Trimestral_Liquido_Financeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado trimestral liquido financeiro. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_financeiro_liquido_acumulado` | `Resultado_Financeiro_Liquido_Acumulado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado financeiro liquido acumulado. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_resultado_financeiro_liquido_acumulado_95` | `Resultado_Financeiro_Liquido_Acumulado_95` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: resultado financeiro liquido acumulado 95. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `parcela_rendimento_retido` | `Parcela_Rendimento_Retido` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: parcela rendimento retido. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | — | 2016 a 2026 |
| `lucro_contabil` | `Lucro_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: lucro contabil. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_rendimentos_declarados` | `Rendimentos_Declarados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rendimentos declarados. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_rendimentos_pagos_antecipadamente` | `Rendimentos_Pagos_Antecipadamente` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rendimentos pagos antecipadamente. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `valor_rendimento_liquido_pagar` | `Rendimento_Liquido_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: rendimento liquido pagar. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | R$ | 2016 a 2026 |
| `percentual_resultado_financeiro_liquido_declarado` | `Percentual_Resultado_Financeiro_Liquido_Declarado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual resultado financeiro liquido declarado. Só na tabela inf_trimestral_fii_resultado_contabil_financeiro. | % | 2016 a 2026 |

## No lake
- Dataset `cvm/fii-inf-trim`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fii-inf-trim.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Fundo` vira `cnpj`, `Data_Referencia` vira `data_referencia_documento`, `Versao` vira `versao`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 219 colunas: é a união das colunas das 16 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fii-inf-trim.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Várias versões por fundo e trimestre.** O arquivo traz cada reapresentação (`versao`); para a posição vigente, escolha a maior `versao` de cada `cnpj` e `data_referencia_documento`.
- **Datas de referência fora do fim do trimestre.** Em `inf_trimestral_fii_geral` (arquivo de 2026), 14 das 3.885 linhas têm `data_referencia_documento` diferente do último dia do trimestre (2026-01-31, 2026-03-30 e 2026-06-20); a tabela traz também `data_encerramento_trimestre`, com valores como 2026-03-01 e 2026-06-03. Confira as duas datas antes de agrupar por trimestre.
- **Tabelas de itens repetem linhas.** As tabelas de imóveis, inquilinos e contratos têm linhas inteiramente repetidas (587 em `inf_trimestral_fii_imovel_renda_acabado_inquilino` e 210 em `..._contrato` no arquivo de 2026); remova duplicatas antes de contar.
- **`cnpj` e `cnpj_administrador` só com dígitos; `cnpj_emissor` misto.** `cnpj_emissor` mistura CNPJ com e sem máscara, com 13 e 12 dígitos (zero à esquerda perdido), textos como `PI não encontrado no 'De/Para PI Externo'` e `-`; fica como a fonte publica. `cep` mistura CEP de 8 e 9 dígitos (`045551-065`) e também fica como a fonte publica.
- **Texto com espaços nas pontas.** `nome_emissor`, `cnpj_emissor`, `nome_ativo`, `nome_imovel` e `endereco` têm espaços no início ou no fim de alguns valores; aplique `trim`.
- **Linhas repetidas.** No arquivo mais recente convertido há linhas inteiramente repetidas em: `inf_trimestral_fii_alienacao_imovel` (40), `inf_trimestral_fii_aquisicao_imovel` (13), `inf_trimestral_fii_imovel_renda_acabado_contrato` (210), `inf_trimestral_fii_imovel_renda_acabado_inquilino` (587). Remova as duplicatas antes de contar ou somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 219 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cnpj_administrador` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cnpj_emissor`, `cep` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Informes trimestrais por data de referência, só a última versão de cada fundo.

```python
import duckdb

duckdb.sql("""
    SELECT data_referencia_documento, count(DISTINCT cnpj) AS fundos
    FROM read_parquet('lake/cvm/fii-inf-trim/ano=2026/*__inf_trimestral_fii_geral_2026.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_trimestral
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FII/DOC/INF_TRIMESTRAL/
