---
dataset:
  id: securit-cri
  fonte: cvm
  titulo: "Securitizadoras: Documentos: Demonstrações Financeiras e Informe Mensal de CRI (CVM)"
  resumo: "Securitização de Certificados de Recebíveis Imobiliários (CRI): as demonstrações financeiras anuais dos certificados (`dfin_cri`) e o informe mensal de cada CRI (`inf_mensal_cri`), em doze tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/securit-doc-dfin_cri
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-dfin_cri"
  periodicidade: "anual (um arquivo por ano, com um informe por mês); o portal declara atualização semanal para os últimos cinco anos"
  cobertura: {inicio: 2018, fim: em-curso}
  unidade: "uma demonstração financeira entregue (em `dfin_cri`) ou o informe mensal de um certificado em uma competência e versão (nas tabelas `inf_mensal_cri_*`)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (informe, `Data_Referencia` no primeiro dia do mês) e anual (demonstrações financeiras), em arquivos anuais"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 264}
  unidades_de_medida:
    versao: "versão do documento"
    valor: "R$"
    valor_ativo: "R$"
    valor_ativo_circulante: "R$"
    valor_ativo_circulante_disponibilidades: "R$"
    valor_ativo_circulante_aplicacoes: "R$"
    valor_ativo_circulante_creditos: "R$"
    valor_ativo_circulante_outros: "R$"
    valor_ativo_nao_circulante: "R$"
    valor_ativo_nao_circulante_aplicacoes: "R$"
    valor_ativo_nao_circulante_creditos: "R$"
    valor_ativo_nao_circulante_outros: "R$"
    valor_creditos: "R$"
    valor_creditos_a_vencer_sem_parcelas_atraso: "R$"
    valor_creditos_a_vencer_com_parcelas_atraso: "R$"
    valor_creditos_vencidos: "R$"
    valor_reducao_valor_recuperacao: "R$"
    valor_caixa_equivalentes: "R$"
    valor_caixa_titulos_publicos_federais: "R$"
    quantidade_caixa_cotas_fundos: "cotas"
    valor_caixa_operacoes_compromissadas: "R$"
    valor_caixa_outros: "R$"
    valor_ativo_derivativos: "R$"
    valor_ativo_contratos_termo: "R$"
    valor_ativo_futuros: "R$"
    valor_ativo_opcoes: "R$"
    valor_ativo_swap: "R$"
    valor_outros_ativos: "R$"
    valor_passivo: "R$"
    valor_passivo_circulante: "R$"
    valor_passivo_circulante_valores_mobiliarios: "R$"
    valor_passivo_circulante_outros: "R$"
    valor_passivo_nao_circulante: "R$"
    valor_passivo_nao_circulante_valores_mobiliarios: "R$"
    valor_passivo_nao_circulante_outros: "R$"
    valor_passivo_derivativos: "R$"
    valor_passivo_contratos_termo: "R$"
    valor_passivo_futuros: "R$"
    valor_passivo_opcoes: "R$"
    valor_passivo_swap: "R$"
    valor_atualizado_emissao: "R$"
    valor_reducao_valor_emissao: "R$"
    valor_outros_passivos: "R$"
    valor_companhia_securitizadora_emissora: "R$"
    total_recebimentos: "R$"
    valor_pagamentos_despesas_comissoes: "R$"
    valor_senior_pagamentos: "R$"
    valor_senior_amortizacao_principal: "R$"
    valor_senior_juros: "R$"
    valor_subordinada_pagamentos: "R$"
    valor_subordinada_amortizacao_principal: "R$"
    valor_subordinada_juros: "R$"
    valor_outros_pagamentos_recebimentos: "R$"
    valor_suficiencia_insuficiencia_caixa: "R$"
    valor_premio_subordinacao: "R$"
    valor_securitizadora: "R$"
    valor_fundo_despesa: "R$"
    valor_fundo_reforco: "R$"
    valor_outros_valores: "R$"
    valor_pagamentos_contratuais: "R$"
    valor_pagamentos_contratuais_senior: "R$"
    valor_pagamentos_contratuais_subordinada: "R$"
    valor_creditos_vinculados: "R$"
    valor_creditos_vinculados_prazo_vencimento_ate30dias: "R$"
    valor_creditos_vinculados_prazo_vencimento_31a60dias: "R$"
    valor_creditos_vinculados_prazo_vencimento_61a90dias: "R$"
    valor_creditos_vinculados_prazo_vencimento_91a120dias: "R$"
    valor_creditos_vinculados_prazo_vencimento_121a150dias: "R$"
    valor_creditos_vinculados_prazo_vencimento_151a180dias: "R$"
    valor_creditos_vinculados_prazo_vencimento_acima180dias: "R$"
    valor_creditos_vinculados_inadimplentes: "R$"
    valor_creditos_vinculados_inadimplentes_ate30dias: "R$"
    valor_creditos_vinculados_inadimplentes_31a60dias: "R$"
    valor_creditos_vinculados_inadimplentes_61a90dias: "R$"
    valor_creditos_vinculados_inadimplentes_91a120dias: "R$"
    valor_creditos_vinculados_inadimplentes_121a150dias: "R$"
    valor_creditos_vinculados_inadimplentes_151a180dias: "R$"
    valor_creditos_vinculados_inadimplentes_acima180dias: "R$"
    valor_creditos_vinculados_pagos: "R$"
    valor_creditos_vinculados_pagos_ate30dias: "R$"
    valor_creditos_vinculados_pagos_31a60dias: "R$"
    valor_creditos_vinculados_pagos_61a90dias: "R$"
    valor_creditos_vinculados_pagos_91a120dias: "R$"
    valor_creditos_vinculados_pagos_121a150dias: "R$"
    valor_creditos_vinculados_pagos_151a180dias: "R$"
    valor_creditos_vinculados_pagos_acima180dias: "R$"
    numero_serie: "séries"
    quantidade: "unidades"
    total_integralizado: "R$"
    quantidade_certificados: "unidades"
    valor_certificados: "R$"
    valor_rendimentos: "R$"
    valor_amortizacoes: "R$"
    rentabilidade: "sem unidade definida pela fonte"
    nivel_subordinacao: "sem unidade definida pela fonte"
    indice_subordinacao_minimo: "sem unidade definida pela fonte"
    indice_subordinacao_data_base: "sem unidade definida pela fonte"
    valor_parcelas_atraso: "R$"
    valor_creditos_natureza_economica: "R$"
    valor_creditos_incorporacao_imobiliaria: "R$"
    valor_creditos_alugueis: "R$"
    valor_creditos_aquisicao_imoveis: "R$"
    valor_creditos_loteamento: "R$"
    valor_creditos_multipropriedade: "R$"
    valor_creditos_home_equity: "R$"
    valor_creditos_outros: "R$"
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
    percentual_risco_cedentes: "%"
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
    quantidade_series: "séries"
    valor_aquisicao_credito: "R$"
    anos_duration_carteira: "sem unidade definida pela fonte"
    meses_duration_carteira: "sem unidade definida pela fonte"
    valor_retentor_risco: "R$"
    valor_patrimonio_liquido_emissao: "R$"
    percentual: "%"
  dados_pessoais:
    - {coluna: documento_cedente_devedor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: nome, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Securitizadoras: Documentos: Demonstrações Financeiras e Informe Mensal de CRI

## Resumo

Securitização de Certificados de Recebíveis Imobiliários (CRI): as demonstrações financeiras anuais dos certificados (`dfin_cri`) e o informe mensal de cada CRI (`inf_mensal_cri`), em doze tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/securit-cri` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/securit-doc-dfin_cri |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-dfin_cri |
| Periodicidade | anual (um arquivo por ano, com um informe por mês); o portal declara atualização semanal para os últimos cinco anos |
| Cobertura | 2018 a em-curso |
| Unidade (uma linha) | uma demonstração financeira entregue (em `dfin_cri`) ou o informe mensal de um certificado em uma competência e versão (nas tabelas `inf_mensal_cri_*`) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (informe, `Data_Referencia` no primeiro dia do mês) e anual (demonstrações financeiras), em arquivos anuais |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 264 |
| Unidades de medida | `versao`: versão do documento; `valor`: R$; `valor_ativo`: R$; `valor_ativo_circulante`: R$; `valor_ativo_circulante_disponibilidades`: R$; `valor_ativo_circulante_aplicacoes`: R$; `valor_ativo_circulante_creditos`: R$; `valor_ativo_circulante_outros`: R$; `valor_ativo_nao_circulante`: R$; `valor_ativo_nao_circulante_aplicacoes`: R$; `valor_ativo_nao_circulante_creditos`: R$; `valor_ativo_nao_circulante_outros`: R$; `valor_creditos`: R$; `valor_creditos_a_vencer_sem_parcelas_atraso`: R$; `valor_creditos_a_vencer_com_parcelas_atraso`: R$; `valor_creditos_vencidos`: R$; `valor_reducao_valor_recuperacao`: R$; `valor_caixa_equivalentes`: R$; `valor_caixa_titulos_publicos_federais`: R$; `quantidade_caixa_cotas_fundos`: cotas; `valor_caixa_operacoes_compromissadas`: R$; `valor_caixa_outros`: R$; `valor_ativo_derivativos`: R$; `valor_ativo_contratos_termo`: R$; `valor_ativo_futuros`: R$; `valor_ativo_opcoes`: R$; `valor_ativo_swap`: R$; `valor_outros_ativos`: R$; `valor_passivo`: R$; `valor_passivo_circulante`: R$; `valor_passivo_circulante_valores_mobiliarios`: R$; `valor_passivo_circulante_outros`: R$; `valor_passivo_nao_circulante`: R$; `valor_passivo_nao_circulante_valores_mobiliarios`: R$; `valor_passivo_nao_circulante_outros`: R$; `valor_passivo_derivativos`: R$; `valor_passivo_contratos_termo`: R$; `valor_passivo_futuros`: R$; `valor_passivo_opcoes`: R$; `valor_passivo_swap`: R$; `valor_atualizado_emissao`: R$; `valor_reducao_valor_emissao`: R$; `valor_outros_passivos`: R$; `valor_companhia_securitizadora_emissora`: R$; `total_recebimentos`: R$; `valor_pagamentos_despesas_comissoes`: R$; `valor_senior_pagamentos`: R$; `valor_senior_amortizacao_principal`: R$; `valor_senior_juros`: R$; `valor_subordinada_pagamentos`: R$; `valor_subordinada_amortizacao_principal`: R$; `valor_subordinada_juros`: R$; `valor_outros_pagamentos_recebimentos`: R$; `valor_suficiencia_insuficiencia_caixa`: R$; `valor_premio_subordinacao`: R$; `valor_securitizadora`: R$; `valor_fundo_despesa`: R$; `valor_fundo_reforco`: R$; `valor_outros_valores`: R$; `valor_pagamentos_contratuais`: R$; `valor_pagamentos_contratuais_senior`: R$; `valor_pagamentos_contratuais_subordinada`: R$; `valor_creditos_vinculados`: R$; `valor_creditos_vinculados_prazo_vencimento_ate30dias`: R$; `valor_creditos_vinculados_prazo_vencimento_31a60dias`: R$; `valor_creditos_vinculados_prazo_vencimento_61a90dias`: R$; `valor_creditos_vinculados_prazo_vencimento_91a120dias`: R$; `valor_creditos_vinculados_prazo_vencimento_121a150dias`: R$; `valor_creditos_vinculados_prazo_vencimento_151a180dias`: R$; `valor_creditos_vinculados_prazo_vencimento_acima180dias`: R$; `valor_creditos_vinculados_inadimplentes`: R$; `valor_creditos_vinculados_inadimplentes_ate30dias`: R$; `valor_creditos_vinculados_inadimplentes_31a60dias`: R$; `valor_creditos_vinculados_inadimplentes_61a90dias`: R$; `valor_creditos_vinculados_inadimplentes_91a120dias`: R$; `valor_creditos_vinculados_inadimplentes_121a150dias`: R$; `valor_creditos_vinculados_inadimplentes_151a180dias`: R$; `valor_creditos_vinculados_inadimplentes_acima180dias`: R$; `valor_creditos_vinculados_pagos`: R$; `valor_creditos_vinculados_pagos_ate30dias`: R$; `valor_creditos_vinculados_pagos_31a60dias`: R$; `valor_creditos_vinculados_pagos_61a90dias`: R$; `valor_creditos_vinculados_pagos_91a120dias`: R$; `valor_creditos_vinculados_pagos_121a150dias`: R$; `valor_creditos_vinculados_pagos_151a180dias`: R$; `valor_creditos_vinculados_pagos_acima180dias`: R$; `numero_serie`: séries; `quantidade`: unidades; `total_integralizado`: R$; `quantidade_certificados`: unidades; `valor_certificados`: R$; `valor_rendimentos`: R$; `valor_amortizacoes`: R$; `rentabilidade`: sem unidade definida pela fonte; `nivel_subordinacao`: sem unidade definida pela fonte; `indice_subordinacao_minimo`: sem unidade definida pela fonte; `indice_subordinacao_data_base`: sem unidade definida pela fonte; `valor_parcelas_atraso`: R$; `valor_creditos_natureza_economica`: R$; `valor_creditos_incorporacao_imobiliaria`: R$; `valor_creditos_alugueis`: R$; `valor_creditos_aquisicao_imoveis`: R$; `valor_creditos_loteamento`: R$; `valor_creditos_multipropriedade`: R$; `valor_creditos_home_equity`: R$; `valor_creditos_outros`: R$; `valor_a_vencer`: R$; `valor_a_vencer_ate30dias`: R$; `valor_a_vencer_31a60dias`: R$; `valor_a_vencer_61a90dias`: R$; `valor_a_vencer_91a120dias`: R$; `valor_a_vencer_121a150dias`: R$; `valor_a_vencer_151a180dias`: R$; `valor_a_vencer_181a360dias`: R$; `valor_a_vencer_acima361dias`: R$; `valor_nao_pagos`: R$; `valor_nao_pagos_ate30dias`: R$; `valor_nao_pagos_31a60dias`: R$; `valor_nao_pagos_61a90dias`: R$; `valor_nao_pagos_91a120dias`: R$; `valor_nao_pagos_121a150dias`: R$; `valor_nao_pagos_151a180dias`: R$; `valor_nao_pagos_181a360dias`: R$; `valor_nao_pagos_acima361dias`: R$; `valor_pre_pagamentos`: R$; `valor_pre_pagamento_lastro`: R$; `valor_dividas_emissor_securitizadora`: R$; `percentual_risco_cedentes`: %; `percentual_outras_garantias`: %; `percentual_garantias_exceto_coobrigacao`: %; `valor_relacao_total_emissao`: R$; `valor_maior_devedor`: R$; `valor_cinco_maiores_devedores`: R$; `valor_dez_maiores_devedores`: R$; `valor_vinte_maiores_devedores`: R$; `valor_maior_cedente`: R$; `valor_cinco_maiores_cedentes`: R$; `valor_dez_maiores_cedentes`: R$; `valor_vinte_maiores_cedentes`: R$; `valor_mercado_termo_juros`: R$; `valor_mercado_termo_commodities`: R$; `valor_mercado_termo_cambio`: R$; `valor_mercado_termo_outros`: R$; `valor_futuros_juros`: R$; `valor_futuros_commodities`: R$; `valor_futuros_cambio`: R$; `valor_futuros_outros`: R$; `valor_opcoes_juros`: R$; `valor_opcoes_commodities`: R$; `valor_opcoes_cambio`: R$; `valor_opcoes_outros`: R$; `valor_swap_juros`: R$; `valor_swap_commodities`: R$; `valor_swap_cambio`: R$; `valor_swap_outros`: R$; `valor_pagamento_despesas`: R$; `valor_pagamento_despesas_ate30dias`: R$; `valor_pagamento_despesas_31a60dias`: R$; `valor_pagamento_despesas_61a90dias`: R$; `valor_pagamento_despesas_91a120dias`: R$; `valor_pagamento_despesas_121a150dias`: R$; `valor_pagamento_despesas_151a180dias`: R$; `valor_pagamento_despesas_181a360dias`: R$; `valor_pagamento_despesas_acima361dias`: R$; `valor_pagamento_investidores`: R$; `valor_pagamento_investidores_ate30dias`: R$; `valor_pagamento_investidores_31a60dias`: R$; `valor_pagamento_investidores_61a90dias`: R$; `valor_pagamento_investidores_91a120dias`: R$; `valor_pagamento_investidores_121a150dias`: R$; `valor_pagamento_investidores_151a180dias`: R$; `valor_pagamento_investidores_181a360dias`: R$; `valor_pagamento_investidores_acima361dias`: R$; `valor_recebimentos_creditos`: R$; `valor_pagamentos_despesas`: R$; `valor_pagamentos_senior`: R$; `valor_pagamentos_senior_amortizacao_principal`: R$; `valor_pagamentos_senior_juros`: R$; `valor_pagamentos_subordinada_mezanino`: R$; `valor_pagamentos_subordinada_mezanino_amortizacao_principal`: R$; `valor_pagamentos_subordinada_mezanino_juros`: R$; `valor_pagamentos_subordinada_junior`: R$; `valor_pagamentos_subordinada_junior_amortizacao_principal`: R$; `valor_pagamentos_subordinada_junior_juros`: R$; `valor_recebimentos_alienacao_caixa`: R$; `valor_aquisicao_caixa`: R$; `valor_aquisicao_novos_creditos`: R$; `valor_outros_recebimentos`: R$; `valor_outros_pagamentos`: R$; `variacao_liquida_caixa`: sem unidade definida pela fonte; `numero_emissao`: unidades; `quantidade_series`: séries; `valor_aquisicao_credito`: R$; `anos_duration_carteira`: sem unidade definida pela fonte; `meses_duration_carteira`: sem unidade definida pela fonte; `valor_retentor_risco`: R$; `valor_patrimonio_liquido_emissao`: R$; `percentual`: % |
| Dados pessoais | `documento_cedente_devedor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `nome` (nome de pessoa física (diretor, responsável ou representante)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/securit-doc-dfin_cri, https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_cri). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/SECURIT/DOC/DFIN_CRI/DADOS/`, `https://dados.cvm.gov.br/dados/SECURIT/DOC/INF_MENSAL_CRI/DADOS/`.
- O catálogo do fetcher lista 17 arquivo(s), em 2 séries: `dfin_cri` (de `dfin_cri_2018.csv` a `dfin_cri_2026.csv`); `inf_mensal_cri` (de `inf_mensal_cri_2019.zip` a `inf_mensal_cri_2026.zip`).
- Em 2026-11-16 conferimos 22 arquivos Parquet convertidos de 5 arquivo(s) de origem (amostra: 2018, 2019, 2026).
- No bruto, o arquivo fica em `securit-cri/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: uma demonstração financeira entregue (em `dfin_cri`) ou o informe mensal de um certificado em uma competência e versão (nas tabelas `inf_mensal_cri_*`).
- Particionado por `ano`; o catálogo cobre 2018 a 2026, e conferimos as amostras 2018, 2019, 2026.
- O informe mensal de 2026 tem 21.350 linhas em `inf_mensal_cri_geral` (2.668 certificados, competências 2026-01 a 2026-10) e o de 2019 tem 3.897 (2019-09 a 2019-12): a série mensal começa em 2019-09. `versao` vai de 1 a 4 em 2026 (18.298 linhas na versão 1, 2.614 na 2, 432 na 3 e 6 na 4).
- `dfin_cri` tem 1.244 demonstrações em 2026, 592 em 2019 e 22 em 2018 (`data_referencia_documento` de 2018-12-31 em diante).
- O conjunto de tabelas mudou ao longo do tempo: `inf_mensal_cri_carteira_modificacao` e `inf_mensal_cri_responsavel` só existem no arquivo de 2019 da amostra, e `inf_mensal_cri_cedente_devedor`, só no de 2026.
- Este dataset reúne 12 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `dfin_cri` | 9 | 1.244 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | o índice das demonstrações financeiras: emissora, certificado, data, versão, parecer do auditor e link do documento |
| `inf_mensal_cri_ativo_passivo` | 65 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | ativo e passivo da emissão (65 colunas) |
| `inf_mensal_cri_carteira` | 29 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | créditos vinculados por faixa de prazo de vencimento |
| `inf_mensal_cri_carteira_modificacao` | 7 | 8.468 | não determinada | eventos de modificação da carteira, com justificativa (só nos arquivos antigos, como o de 2019) |
| `inf_mensal_cri_cedente_devedor` | 7 | 33.250 | `codigo_identificacao_certificado`, `data_referencia_documento`, `tipo`, `documento_cedente_devedor` | cedentes e devedores, com o percentual de cada um (só nos arquivos recentes, como o de 2026) |
| `inf_mensal_cri_classe` | 28 | 42.782 | não determinada | classes e séries do certificado |
| `inf_mensal_cri_creditos` | 51 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | créditos por natureza econômica e por tipo (incorporação, aluguéis e outros) |
| `inf_mensal_cri_derivativos` | 20 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | operações com derivativos |
| `inf_mensal_cri_desembolso` | 22 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | pagamentos previstos por faixa de prazo |
| `inf_mensal_cri_fluxo_caixa` | 21 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | recebimentos e pagamentos do mês, por classe |
| `inf_mensal_cri_geral` | 44 | 21.350 | `codigo_identificacao_certificado`, `data_referencia_documento`, `versao` | dados gerais da emissão e do certificado (44 colunas) |
| `inf_mensal_cri_responsavel` | 6 | 4.152 | não determinada | responsáveis pelo informe, com nome e cargo (só nos arquivos antigos, como o de 2019) |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj_emissora` | `CNPJ_Emissora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj emissora. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2018 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2018 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2018 a 2026 |
| `codigo_identificacao_certificado` | `Codigo_Identificacao_Certificado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo identificacao certificado. | — | 2018 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só nas tabelas dfin_cri, inf_mensal_cri_geral. | — | 2018 a 2026 |
| `valor` | `Valor` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor. Só nas tabelas inf_mensal_cri_carteira_modificacao, inf_mensal_cri_classe. | R$ | 2018 a 2026 |
| `nome_emissora` | `Nome_Emissora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome emissora. Só na tabela dfin_cri. | — | 2018 a 2026 |
| `nome_certificado` | `Nome_Certificado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome certificado. Só na tabela dfin_cri. | — | 2018 a 2026 |
| `link_download` | `Link_Download` | texto | Endereço para download do documento. Só na tabela dfin_cri. | — | 2018 a 2026 |
| `parecer_auditor` | `Parecer_Auditor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: parecer auditor. Só na tabela dfin_cri. | — | 2018 a 2026 |
| `valor_ativo` | `Ativo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_circulante` | `Ativo_Circulante` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo circulante. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_circulante_disponibilidades` | `Ativo_Circulante_Disponibilidades` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo circulante disponibilidades. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_circulante_aplicacoes` | `Ativo_Circulante_Aplicacoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo circulante aplicacoes. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_circulante_creditos` | `Ativo_Circulante_Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo circulante creditos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_circulante_outros` | `Ativo_Circulante_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo circulante outros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_nao_circulante` | `Ativo_Nao_Circulante` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo nao circulante. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_nao_circulante_aplicacoes` | `Ativo_Nao_Circulante_Aplicacoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo nao circulante aplicacoes. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_nao_circulante_creditos` | `Ativo_Nao_Circulante_Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo nao circulante creditos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_nao_circulante_outros` | `Ativo_Nao_Circulante_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo nao circulante outros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_creditos` | `Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_creditos_a_vencer_sem_parcelas_atraso` | `Creditos_A_Vencer_Sem_Parcelas_Atraso` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos a vencer sem parcelas atraso. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_creditos_a_vencer_com_parcelas_atraso` | `Creditos_A_Vencer_Com_Parcelas_Atraso` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos a vencer com parcelas atraso. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_creditos_vencidos` | `Creditos_Vencidos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vencidos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_reducao_valor_recuperacao` | `Reducao_Valor_Recuperacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: reducao valor recuperacao. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_caixa_equivalentes` | `Caixa_Equivalentes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: caixa equivalentes. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_caixa_titulos_publicos_federais` | `Caixa_Titulos_Publicos_Federais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: caixa titulos publicos federais. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `quantidade_caixa_cotas_fundos` | `Caixa_Cotas_Fundos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: caixa cotas fundos. Só na tabela inf_mensal_cri_ativo_passivo. | cotas | 2018 a 2026 |
| `valor_caixa_operacoes_compromissadas` | `Caixa_Operacoes_Compromissadas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: caixa operacoes compromissadas. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_caixa_outros` | `Caixa_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: caixa outros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_derivativos` | `Ativo_Derivativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo derivativos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_contratos_termo` | `Ativo_Contratos_Termo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo contratos termo. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_futuros` | `Ativo_Futuros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo futuros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_opcoes` | `Ativo_Opcoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo opcoes. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_ativo_swap` | `Ativo_Swap` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo swap. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_outros_ativos` | `Outros_Ativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros ativos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo` | `Passivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_circulante` | `Passivo_Circulante` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo circulante. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_circulante_valores_mobiliarios` | `Passivo_Circulante_Valores_Mobiliarios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo circulante valores mobiliarios. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_circulante_outros` | `Passivo_Circulante_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo circulante outros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_nao_circulante` | `Passivo_Nao_Circulante` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo nao circulante. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_nao_circulante_valores_mobiliarios` | `Passivo_Nao_Circulante_Valores_Mobiliarios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo nao circulante valores mobiliarios. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_nao_circulante_outros` | `Passivo_Nao_Circulante_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo nao circulante outros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_derivativos` | `Passivo_Derivativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo derivativos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_contratos_termo` | `Passivo_Contratos_Termo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo contratos termo. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_futuros` | `Passivo_Futuros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo futuros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_opcoes` | `Passivo_Opcoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo opcoes. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_passivo_swap` | `Passivo_Swap` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo swap. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_atualizado_emissao` | `Valor_Atualizado_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor atualizado emissao. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_reducao_valor_emissao` | `Reducao_Valor_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: reducao valor emissao. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_outros_passivos` | `Outros_Passivos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros passivos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_companhia_securitizadora_emissora` | `Companhia_Securitizadora_Emissora` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: companhia securitizadora emissora. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `total_recebimentos` | `Total_Recebimentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total recebimentos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_pagamentos_despesas_comissoes` | `Pagamentos_Despesas_Comissoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos despesas comissoes. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_senior_pagamentos` | `Senior_Pagamentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: senior pagamentos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_senior_amortizacao_principal` | `Senior_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: senior amortizacao principal. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_senior_juros` | `Senior_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: senior juros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_subordinada_pagamentos` | `Subordinada_Pagamentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: subordinada pagamentos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_subordinada_amortizacao_principal` | `Subordinada_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: subordinada amortizacao principal. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_subordinada_juros` | `Subordinada_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: subordinada juros. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_outros_pagamentos_recebimentos` | `Outros_Pagamentos_Recebimentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros pagamentos recebimentos. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_suficiencia_insuficiencia_caixa` | `Suficiencia_Insuficiencia_Caixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: suficiencia insuficiencia caixa. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_premio_subordinacao` | `Premio_Subordinacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: premio subordinacao. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_securitizadora` | `Valor_Securitizadora` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor securitizadora. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_fundo_despesa` | `Valor_Fundo_Despesa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor fundo despesa. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_fundo_reforco` | `Valor_Fundo_Reforco` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor fundo reforco. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_outros_valores` | `Outros_Valores` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros valores. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `descricao_outros_valores` | `Descricao_Outros_Valores` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao outros valores. Só na tabela inf_mensal_cri_ativo_passivo. | — | 2018 a 2026 |
| `valor_pagamentos_contratuais` | `Valor_Pagamentos_Contratuais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos contratuais. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_pagamentos_contratuais_senior` | `Valor_Pagamentos_Contratuais_Senior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos contratuais senior. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_pagamentos_contratuais_subordinada` | `Valor_Pagamentos_Contratuais_Subordinada` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pagamentos contratuais subordinada. Só na tabela inf_mensal_cri_ativo_passivo. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados` | `Creditos_Vinculados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_ate30dias` | `Creditos_Vinculados_Prazo_Vencimento_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento ate30dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_31a60dias` | `Creditos_Vinculados_Prazo_Vencimento_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento 31a60dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_61a90dias` | `Creditos_Vinculados_Prazo_Vencimento_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento 61a90dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_91a120dias` | `Creditos_Vinculados_Prazo_Vencimento_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento 91a120dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_121a150dias` | `Creditos_Vinculados_Prazo_Vencimento_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento 121a150dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_151a180dias` | `Creditos_Vinculados_Prazo_Vencimento_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento 151a180dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_prazo_vencimento_acima180dias` | `Creditos_Vinculados_Prazo_Vencimento_Acima180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados prazo vencimento acima180dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes` | `Creditos_Vinculados_Inadimplentes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_ate30dias` | `Creditos_Vinculados_Inadimplentes_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes ate30dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_31a60dias` | `Creditos_Vinculados_Inadimplentes_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes 31a60dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_61a90dias` | `Creditos_Vinculados_Inadimplentes_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes 61a90dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_91a120dias` | `Creditos_Vinculados_Inadimplentes_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes 91a120dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_121a150dias` | `Creditos_Vinculados_Inadimplentes_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes 121a150dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_151a180dias` | `Creditos_Vinculados_Inadimplentes_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes 151a180dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_inadimplentes_acima180dias` | `Creditos_Vinculados_Inadimplentes_Acima180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados inadimplentes acima180dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos` | `Creditos_Vinculados_Pagos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_ate30dias` | `Creditos_Vinculados_Pagos_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos ate30dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_31a60dias` | `Creditos_Vinculados_Pagos_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos 31a60dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_61a90dias` | `Creditos_Vinculados_Pagos_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos 61a90dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_91a120dias` | `Creditos_Vinculados_Pagos_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos 91a120dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_121a150dias` | `Creditos_Vinculados_Pagos_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos 121a150dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_151a180dias` | `Creditos_Vinculados_Pagos_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos 151a180dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `valor_creditos_vinculados_pagos_acima180dias` | `Creditos_Vinculados_Pagos_Acima180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos vinculados pagos acima180dias. Só na tabela inf_mensal_cri_carteira. | R$ | 2018 a 2026 |
| `creditos_processo_liquidacao` | `Creditos_Processo_Liquidacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos processo liquidacao. Só na tabela inf_mensal_cri_carteira. | — | 2018 a 2026 |
| `evento` | `Evento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: evento. Só na tabela inf_mensal_cri_carteira_modificacao. | — | 2018 a 2026 |
| `justificativa` | `Justificativa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: justificativa. Só na tabela inf_mensal_cri_carteira_modificacao. | — | 2018 a 2026 |
| `classe` | `Classe` | texto | Classe. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `numero_serie` | `Numero_Serie` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero serie. Só na tabela inf_mensal_cri_classe. | séries | 2018 a 2026 |
| `tipo_oferta` | `Tipo_Oferta` | texto | Tipo da Oferta: se primária, secundária ou mista. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `codigo_cetip` | `Codigo_CETIP` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo cetip. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `codigo_isin` | `Codigo_ISIN` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo isin. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `quantidade` | `Quantidade` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade. Só na tabela inf_mensal_cri_classe. | unidades | 2018 a 2026 |
| `data_vencimento` | `Data_Vencimento` | data | Data de Vencimento. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `taxas_indexadores` | `Taxas_Indexadores` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: taxas indexadores. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `situacao` | `Situacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situacao. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `total_integralizado` | `Total_Integralizado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total integralizado. Só na tabela inf_mensal_cri_classe. | R$ | 2018 a 2026 |
| `taxa_juros` | `Taxa_Juros` | texto | Taxa de juros. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `pagamento_periodicidade` | `Pagamento_Periodicidade` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento periodicidade. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `pagamento_mes_base` | `Pagamento_Mes_Base` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento mes base. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `quantidade_certificados` | `Quantidade_Certificados` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade certificados. Só na tabela inf_mensal_cri_classe. | unidades | 2018 a 2026 |
| `valor_certificados` | `Valor_Certificados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor certificados. Só na tabela inf_mensal_cri_classe. | R$ | 2018 a 2026 |
| `valor_rendimentos` | `Rendimentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rendimentos. Só na tabela inf_mensal_cri_classe. | R$ | 2018 a 2026 |
| `valor_amortizacoes` | `Amortizacoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: amortizacoes. Só na tabela inf_mensal_cri_classe. | R$ | 2018 a 2026 |
| `rentabilidade` | `Rentabilidade` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: rentabilidade. Só na tabela inf_mensal_cri_classe. | sem unidade definida pela fonte | 2018 a 2026 |
| `classificacao_risco_atualizacao` | `Classificacao_Risco_Atual` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: classificacao risco atual. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `nivel_subordinacao` | `Nivel_Subordinacao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: nivel subordinacao. Só na tabela inf_mensal_cri_classe. | sem unidade definida pela fonte | 2018 a 2026 |
| `periodicidade_amortizacao` | `Periodicidade_Amortizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: periodicidade amortizacao. Só na tabela inf_mensal_cri_classe. | — | 2018 a 2026 |
| `indice_subordinacao_minimo` | `Indice_Subordinacao_Minimo` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: indice subordinacao minimo. Só na tabela inf_mensal_cri_classe. | sem unidade definida pela fonte | 2018 a 2026 |
| `indice_subordinacao_data_base` | `Indice_Subordinacao_Data_Base` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: indice subordinacao data base. Só na tabela inf_mensal_cri_classe. | sem unidade definida pela fonte | 2018 a 2026 |
| `valor_parcelas_atraso` | `Parcelas_Atraso` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: parcelas atraso. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `concentracao` | `Concentracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: concentracao. Só na tabela inf_mensal_cri_creditos. | — | 2018 a 2026 |
| `valor_creditos_natureza_economica` | `Creditos_Natureza_Economica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos natureza economica. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_incorporacao_imobiliaria` | `Creditos_Incorporacao_Imobiliaria` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos incorporacao imobiliaria. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_alugueis` | `Creditos_Alugueis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos alugueis. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_aquisicao_imoveis` | `Creditos_Aquisicao_Imoveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos aquisicao imoveis. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_loteamento` | `Creditos_Loteamento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos loteamento. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_multipropriedade` | `Creditos_Multipropriedade` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos multipropriedade. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_home_equity` | `Creditos_Home_Equity` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos home equity. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_creditos_outros` | `Creditos_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos outros. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer` | `A_Vencer` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_ate30dias` | `A_Vencer_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer ate30dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_31a60dias` | `A_Vencer_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 31a60dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_61a90dias` | `A_Vencer_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 61a90dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_91a120dias` | `A_Vencer_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 91a120dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_121a150dias` | `A_Vencer_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 121a150dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_151a180dias` | `A_Vencer_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 151a180dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_181a360dias` | `A_Vencer_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 181a360dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_a_vencer_acima361dias` | `A_Vencer_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer acima361dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos` | `Nao_Pagos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_ate30dias` | `Nao_Pagos_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos ate30dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_31a60dias` | `Nao_Pagos_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos 31a60dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_61a90dias` | `Nao_Pagos_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos 61a90dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_91a120dias` | `Nao_Pagos_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos 91a120dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_121a150dias` | `Nao_Pagos_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos 121a150dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_151a180dias` | `Nao_Pagos_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos 151a180dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_181a360dias` | `Nao_Pagos_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos 181a360dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_nao_pagos_acima361dias` | `Nao_Pagos_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: nao pagos acima361dias. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_pre_pagamentos` | `Pre_Pagamentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pre pagamentos. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_pre_pagamento_lastro` | `Pre_Pagamento_Lastro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pre pagamento lastro. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `pre_pagamento_impacto` | `Pre_Pagamento_Impacto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pre pagamento impacto. Só na tabela inf_mensal_cri_creditos. | — | 2018 a 2026 |
| `valor_dividas_emissor_securitizadora` | `Dividas_Emissor_Securitizadora` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: dividas emissor securitizadora. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `percentual_risco_cedentes` | `Percentual_Risco_Cedentes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual risco cedentes. Só na tabela inf_mensal_cri_creditos. | % | 2018 a 2026 |
| `percentual_outras_garantias` | `Percentual_Outras_Garantias` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual outras garantias. Só na tabela inf_mensal_cri_creditos. | % | 2018 a 2026 |
| `percentual_garantias_exceto_coobrigacao` | `Percentual_Garantias_Exceto_Coobrigacao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual garantias exceto coobrigacao. Só na tabela inf_mensal_cri_creditos. | % | 2018 a 2026 |
| `periodicidade_avaliacao_garantias` | `Periodicidade_Avaliacao_Garantias` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: periodicidade avaliacao garantias. Só na tabela inf_mensal_cri_creditos. | — | 2018 a 2026 |
| `duration_carteira` | `Duration_Carteira` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: duration carteira. Só na tabela inf_mensal_cri_creditos. | — | 2018 a 2026 |
| `valor_relacao_total_emissao` | `Relacao_Total_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: relacao total emissao. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `outras_consideracoes` | `Outras_Consideracoes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras consideracoes. Só na tabela inf_mensal_cri_creditos. | — | 2018 a 2026 |
| `valor_maior_devedor` | `Maior_Devedor` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: maior devedor. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_cinco_maiores_devedores` | `Cinco_Maiores_Devedores` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cinco maiores devedores. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_dez_maiores_devedores` | `Dez_Maiores_Devedores` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: dez maiores devedores. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_vinte_maiores_devedores` | `Vinte_Maiores_Devedores` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vinte maiores devedores. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_maior_cedente` | `Maior_Cedente` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: maior cedente. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_cinco_maiores_cedentes` | `Cinco_Maiores_Cedentes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cinco maiores cedentes. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_dez_maiores_cedentes` | `Dez_Maiores_Cedentes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: dez maiores cedentes. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_vinte_maiores_cedentes` | `Vinte_Maiores_Cedentes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vinte maiores cedentes. Só na tabela inf_mensal_cri_creditos. | R$ | 2018 a 2026 |
| `valor_mercado_termo_juros` | `Mercado_Termo_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado termo juros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_mercado_termo_commodities` | `Mercado_Termo_Commodities` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado termo commodities. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_mercado_termo_cambio` | `Mercado_Termo_Cambio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado termo cambio. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_mercado_termo_outros` | `Mercado_Termo_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado termo outros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_futuros_juros` | `Futuros_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: futuros juros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_futuros_commodities` | `Futuros_Commodities` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: futuros commodities. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_futuros_cambio` | `Futuros_Cambio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: futuros cambio. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_futuros_outros` | `Futuros_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: futuros outros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_opcoes_juros` | `Opcoes_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: opcoes juros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_opcoes_commodities` | `Opcoes_Commodities` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: opcoes commodities. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_opcoes_cambio` | `Opcoes_Cambio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: opcoes cambio. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_opcoes_outros` | `Opcoes_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: opcoes outros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_swap_juros` | `Swap_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: swap juros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_swap_commodities` | `Swap_Commodities` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: swap commodities. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_swap_cambio` | `Swap_Cambio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: swap cambio. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_swap_outros` | `Swap_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: swap outros. Só na tabela inf_mensal_cri_derivativos. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas` | `Pagamento_Despesas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_ate30dias` | `Pagamento_Despesas_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas ate30dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_31a60dias` | `Pagamento_Despesas_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas 31a60dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_61a90dias` | `Pagamento_Despesas_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas 61a90dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_91a120dias` | `Pagamento_Despesas_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas 91a120dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_121a150dias` | `Pagamento_Despesas_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas 121a150dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_151a180dias` | `Pagamento_Despesas_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas 151a180dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_181a360dias` | `Pagamento_Despesas_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas 181a360dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_despesas_acima361dias` | `Pagamento_Despesas_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento despesas acima361dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores` | `Pagamento_Investidores` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_ate30dias` | `Pagamento_Investidores_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores ate30dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_31a60dias` | `Pagamento_Investidores_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores 31a60dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_61a90dias` | `Pagamento_Investidores_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores 61a90dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_91a120dias` | `Pagamento_Investidores_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores 91a120dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_121a150dias` | `Pagamento_Investidores_121a150Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores 121a150dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_151a180dias` | `Pagamento_Investidores_151a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores 151a180dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_181a360dias` | `Pagamento_Investidores_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores 181a360dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_pagamento_investidores_acima361dias` | `Pagamento_Investidores_Acima361Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamento investidores acima361dias. Só na tabela inf_mensal_cri_desembolso. | R$ | 2018 a 2026 |
| `valor_recebimentos_creditos` | `Recebimentos_Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: recebimentos creditos. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_despesas` | `Pagamentos_Despesas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos despesas. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_senior` | `Pagamentos_Classe_Senior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe senior. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_senior_amortizacao_principal` | `Pagamentos_Classe_Senior_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe senior amortizacao principal. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_senior_juros` | `Pagamentos_Classe_Senior_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe senior juros. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_subordinada_mezanino` | `Pagamentos_Classe_Subordinada_Mezanino` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe subordinada mezanino. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_subordinada_mezanino_amortizacao_principal` | `Pagamentos_Classe_Subordinada_Mezanino_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe subordinada mezanino amortizacao principal. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_subordinada_mezanino_juros` | `Pagamentos_Classe_Subordinada_Mezanino_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe subordinada mezanino juros. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_subordinada_junior` | `Pagamentos_Classe_Subordinada_Junior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe subordinada junior. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_subordinada_junior_amortizacao_principal` | `Pagamentos_Classe_Subordinada_Junior_Amortizacao_Principal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe subordinada junior amortizacao principal. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_pagamentos_subordinada_junior_juros` | `Pagamentos_Classe_Subordinada_Junior_Juros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: pagamentos classe subordinada junior juros. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_recebimentos_alienacao_caixa` | `Recebimentos_Alienacao_Caixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: recebimentos alienacao caixa. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_aquisicao_caixa` | `Aquisicao_Caixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: aquisicao caixa. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_aquisicao_novos_creditos` | `Aquisicao_Novos_Creditos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: aquisicao novos creditos. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_outros_recebimentos` | `Outros_Recebimentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros recebimentos. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `valor_outros_pagamentos` | `Outros_Pagamentos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros pagamentos. Só na tabela inf_mensal_cri_fluxo_caixa. | R$ | 2018 a 2026 |
| `variacao_liquida_caixa` | `Variacao_Liquida_Caixa` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: variacao liquida caixa. Só na tabela inf_mensal_cri_fluxo_caixa. | sem unidade definida pela fonte | 2018 a 2026 |
| `numero_emissao` | `Numero_Emissao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero emissao. Só na tabela inf_mensal_cri_geral. | unidades | 2018 a 2026 |
| `nome_emissao` | `Nome_Emissao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome emissao. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `quantidade_series` | `Quantidade_Series` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade series. Só na tabela inf_mensal_cri_geral. | séries | 2018 a 2026 |
| `data_emissao` | `Data_Emissao` | data | Data de Emissão. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `companhia_emissora` | `Companhia_Emissora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: companhia emissora. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `instituicao_regime_fiduciario` | `Instituicao_Regime_Fiduciario` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: instituicao regime fiduciario. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `agente_fiduciario` | `Agente_Fiduciario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: agente fiduciario. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `cnpj_agente_fiduciario` | `CNPJ_Agente_Fiduciario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj agente fiduciario. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela inf_mensal_cri_geral. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2018 a 2026 |
| `nome_custodiante` | `Custodiante` | texto | Nome do Custodiante. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `cnpj_custodiante` | `CNPJ_Custodiante` | texto | CNPJ do Custodiante. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `segmento_creditos_vinculados` | `Segmento_Creditos_Vinculados` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: segmento creditos vinculados. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `valor_aquisicao_credito` | `Valor_Aquisicao_Credito` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor aquisicao credito. Só na tabela inf_mensal_cri_geral. | R$ | 2018 a 2026 |
| `taxas_medias_indexadores_creditos_vinculados` | `Taxas_Medias_Indexadores_Creditos_Vinculados` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: taxas medias indexadores creditos vinculados. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `anos_duration_carteira` | `Anos_Duration_Carteira` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: anos duration carteira. Só na tabela inf_mensal_cri_geral. | sem unidade definida pela fonte | 2018 a 2026 |
| `meses_duration_carteira` | `Meses_Duration_Carteira` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: meses duration carteira. Só na tabela inf_mensal_cri_geral. | sem unidade definida pela fonte | 2018 a 2026 |
| `forma_calculo_duration` | `Forma_Calculo_Duration` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: forma calculo duration. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `tipos_garantias_coobrigacao_securitizadora` | `Tipos_Garantias_Coobrigacao_Securitizadora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipos garantias coobrigacao securitizadora. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `tipos_garantias_coobrigacao_terceiros` | `Tipos_Garantias_Coobrigacao_Terceiros` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipos garantias coobrigacao terceiros. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `indice_ltv` | `Indice_LTV` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: indice ltv. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `data_ltv` | `Data_LTV` | data | Data da avaliação da relação entre o valor do crédito e o do imóvel em garantia (LTV). A fonte traz um ano digitado errado (por exemplo 31/12/019) em menos de 1% das linhas de alguns arquivos; esse valor vira nulo e entra na contagem do rodapé (quantilica.cast_nulls). Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `tipo_lastro` | `Tipo_Lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo lastro. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `detalhamento_lastro` | `Detalhamento_Lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: detalhamento lastro. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `sobrecolateralizacao` | `Sobrecolateralizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sobrecolateralizacao. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `outras_caracteristicas_emissao` | `Outras_Caracteristicas_Emissao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras caracteristicas emissao. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `tipo_retencao_risco` | `Tipo_Retencao_Risco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo retencao risco. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `valor_retentor_risco` | `Retentor_Risco` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: retentor risco. Só na tabela inf_mensal_cri_geral. | R$ | 2018 a 2026 |
| `agencia_classificadora` | `Agencia_Classificadora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: agencia classificadora. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `cnpj_agencia_classificadora` | `CNPJ_Agencia_Classificadora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj agencia classificadora. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `data_ultima_classificacao` | `Data_Ultima_Classificacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data ultima classificacao. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `recomposicao_indice` | `Recomposicao_Indice` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: recomposicao indice. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `impacto_eventos_pre_pagamento` | `Impacto_Eventos_Pre_Pagamento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: impacto eventos pre pagamento. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `analise_impacto_eventos_pre_pagamento` | `Analise_Impacto_Eventos_Pre_Pagamento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: analise impacto eventos pre pagamento. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `analise_impacto_outros_eventos` | `Analise_Impacto_Outros_Eventos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: analise impacto outros eventos. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `analise_impacto_demais_fatos` | `Analise_Impacto_Demais_Fatos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: analise impacto demais fatos. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `valor_patrimonio_liquido_emissao` | `Patrimonio_Liquido_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: patrimonio liquido emissao. Só na tabela inf_mensal_cri_geral. | R$ | 2018 a 2026 |
| `desempenho_emissao` | `Desempenho_Emissao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: desempenho emissao. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `contingencias_principais_fatos` | `Contingencias_Principais_Fatos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: contingencias principais fatos. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `contingencias_valores_envolvidos` | `Contingencias_Valores_Envolvidos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: contingencias valores envolvidos. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `outras_contigencias_relevantes` | `Outras_Contigencias_Relevantes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras contigencias relevantes. Só na tabela inf_mensal_cri_geral. | — | 2018 a 2026 |
| `nome` | `Nome` | texto | Nome da Pessoa Física. Só na tabela inf_mensal_cri_responsavel. | — | 2018 a 2026 |
| `cargo` | `Cargo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cargo. Só na tabela inf_mensal_cri_responsavel. | — | 2018 a 2026 |
| `tipo` | `Tipo` | texto | Tipo. Só na tabela inf_mensal_cri_cedente_devedor. | — | 2018 a 2026 |
| `documento_cedente_devedor` | `CNPJ` | texto | CNPJ, CPF ou texto livre que a fonte grava para o cedente ou o devedor (a coluna `tipo` diz qual dos dois), exatamente como a fonte publica: sem limpeza nem conversão, com e sem máscara, e com valores que não são documento (`0`, `Não há`, números de outros tamanhos). Só na tabela inf_mensal_cri_cedente_devedor. | — | 2018 a 2026 |
| `percentual` | `Percentual` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual. Só na tabela inf_mensal_cri_cedente_devedor. | % | 2018 a 2026 |

## No lake
- Dataset `cvm/securit-cri`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/securit-cri.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Emissora` vira `cnpj_emissora`, `Data_Referencia` vira `data_referencia_documento`, `Versao` vira `versao`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 263 colunas: é a união das colunas das 12 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`securit-cri.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Várias versões por certificado e competência.** O arquivo traz cada reapresentação (`versao`); para a posição vigente, escolha a maior `versao` de cada `codigo_identificacao_certificado` e `data_referencia_documento`. A chave com `versao` é única na maioria das tabelas.
- **`documento_cedente_devedor` não é só CNPJ.** Em `inf_mensal_cri_cedente_devedor` (arquivo de 2026), de 33.250 linhas, 12.922 têm 14 dígitos, 14 têm 15, 10.011 têm 1 dígito (valor de preenchimento) e 912 vêm sem dígitos; a máscara é inconsistente. Valide o tamanho antes de tratar como CNPJ ou CPF.
- **Muitas colunas quase vazias e de tipo instável.** 34 colunas de `inf_mensal_cri_ativo_passivo` e 25 de `inf_mensal_cri_carteira` têm mais de 98% de nulos no arquivo de 2026; os tipos mudam entre arquivos (veja o item de tipos abaixo).
- **Competência como primeiro dia do mês.** `data_referencia_documento` vem como `AAAA-MM-01` nos informes mensais.
- **Linhas repetidas.** No arquivo mais recente convertido há linhas inteiramente repetidas em: `inf_mensal_cri_classe` (136). Remova as duplicatas antes de contar ou somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 263 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj_emissora`, `cnpj_agente_fiduciario` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cnpj_custodiante`, `cnpj_agencia_classificadora`, `cnpj` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Certificados distintos informados por mês em 2026.

```python
import duckdb

duckdb.sql("""
    SELECT data_referencia_documento, count(DISTINCT codigo_identificacao_certificado) AS certificados
    FROM read_parquet('lake/cvm/securit-cri/ano=2026/*__inf_mensal_cri_geral_2026.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-dfin_cri
- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/securit-doc-inf_mensal_cri
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/SECURIT/DOC/DFIN_CRI/
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/SECURIT/DOC/INF_MENSAL_CRI/
