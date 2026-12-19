---
dataset:
  id: fi-perfil
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Perfil Mensal (CVM)"
  resumo: "Perfil mensal dos fundos de investimento (ICVM 555): o número de cotistas e a participação no patrimônio por tipo de investidor, a liquidez, os principais comitentes e emissores, os cenários de estresse e outras características da carteira, com 108 colunas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-perfil_mensal
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-perfil_mensal"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal (os arquivos recentes foram regravados em 2026-11-14)"
  cobertura: {inicio: 2019-01, fim: em-curso}
  unidade: "o perfil mensal de um fundo ou classe em um mês"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (fim do mês, `DT_COMPTC`)"}
  formato_bruto: "CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [CNPJ_FUNDO_CLASSE], colunas: 109}
  unidades_de_medida:
    versao: "versão do documento"
    numero_cotistas_pessoa_fisica_pb: "cotistas"
    numero_cotistas_pessoa_fisica_varejo: "cotistas"
    numero_cotistas_pessoa_juridica_nao_financeira_pb: "cotistas"
    numero_cotistas_pessoa_juridica_nao_financeira_varejo: "cotistas"
    numero_cotistas_banco: "cotistas"
    numero_cotistas_corretora_distribuicao: "cotistas"
    numero_cotistas_pessoa_juridica_financeira: "cotistas"
    numero_cotistas_invnr: "cotistas"
    numero_cotistas_eapc: "cotistas"
    numero_cotistas_efpc: "cotistas"
    numero_cotistas_rpps: "cotistas"
    numero_cotistas_seguradora: "cotistas"
    numero_cotistas_capitalizacao: "cotistas"
    numero_cotistas_fi_clube: "cotistas"
    numero_cotistas_distribuicao: "cotistas"
    numero_cotistas_outro: "cotistas"
    percentual_pl_cotistas_pessoa_fisica_pb: "%"
    percentual_pl_cotistas_pessoa_fisica_varejo: "%"
    percentual_pl_cotistas_pessoa_juridica_nao_financeira_pb: "%"
    percentual_pl_cotistas_pessoa_juridica_nao_financeira_varejo: "%"
    percentual_pl_cotistas_banco: "%"
    percentual_pl_cotistas_corretora_distribuicao: "%"
    percentual_pl_cotistas_pessoa_juridica_financeira: "%"
    percentual_pl_cotistas_invnr: "%"
    percentual_pl_cotistas_eapc: "%"
    percentual_pl_cotistas_efpc: "%"
    percentual_pl_cotistas_rpps: "%"
    percentual_pl_cotistas_seguradora: "%"
    percentual_pl_cotistas_capitalizacao: "%"
    percentual_pl_cotistas_fi_clube: "%"
    percentual_pl_cotistas_distribuicao: "%"
    percentual_pl_cotistas_outro: "%"
    percentual_var_carteira: "%"
    prazo_carteira_titulo: "sem unidade definida pela fonte"
    valor_contrato_compra_dolar: "R$"
    valor_contrato_venda_dolar: "R$"
    percentual_variacao_diaria_cota: "%"
    percentual_variacao_diaria_cota_estresse: "%"
    percentual_variacao_diaria_patrimonio_liquido_taxa_anual: "%"
    percentual_variacao_diaria_patrimonio_liquido_taxa_cambio: "%"
    percentual_variacao_diaria_patrimonio_liquido_ibovespa: "%"
    percentual_variacao_diaria_outro: "%"
    percentual_colateral_derivativos: "%"
    valor_fator_risco_nocional_long_ibovespa: "R$"
    valor_fator_risco_nocional_long_juros: "R$"
    valor_fator_risco_nocional_long_cupom: "R$"
    valor_fator_risco_nocional_long_dolar: "R$"
    valor_fator_risco_nocional_long_outro: "R$"
    valor_fator_risco_nocional_short_ibovespa: "R$"
    valor_fator_risco_nocional_short_juros: "R$"
    valor_fator_risco_nocional_short_cupom: "R$"
    valor_fator_risco_nocional_short_dolar: "R$"
    valor_fator_risco_nocional_short_outro: "R$"
    percentual_comitente_1: "%"
    percentual_comitente_2: "%"
    percentual_comitente_3: "%"
    percentual_ativo_emissor_ligado: "%"
    percentual_emissor_1: "%"
    percentual_emissor_2: "%"
    percentual_emissor_3: "%"
    percentual_ativo_credito_privado: "%"
    valor_cota_taxa_performance: "R$ por cota"
    valor_direito_distribuicao: "R$"
    percentual_cotistas_entidade_previd_complemento: "%"
    percentual_patrimonio_liquido_maior_cotistas: "%"
    numero_dias_cinquenta_por_cento: "dias"
    numero_dias_cem_por_cento: "dias"
    percentual_patrimonio_liquido_convertido_caixa: "%"
  dados_pessoais:
    - {coluna: cpf_cnpj_comitente_1, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_comitente_2, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_comitente_3, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_emissor_1, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_emissor_2, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_emissor_3, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras:
    - {desde: 2023-12, mudanca: "`CNPJ_FUNDO` vira `CNPJ_FUNDO_CLASSE` e entra `TP_FUNDO_CLASSE` (adaptação à Resolução CVM 175)"}
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Perfil Mensal

## Resumo

Perfil mensal dos fundos de investimento (ICVM 555): o número de cotistas e a participação no patrimônio por tipo de investidor, a liquidez, os principais comitentes e emissores, os cenários de estresse e outras características da carteira, com 108 colunas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-perfil` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-perfil_mensal |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-perfil_mensal |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal (os arquivos recentes foram regravados em 2026-11-14) |
| Cobertura | 2019-01 a em-curso |
| Unidade (uma linha) | o perfil mensal de um fundo ou classe em um mês |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (fim do mês, `DT_COMPTC`) |
| Formato bruto | CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `CNPJ_FUNDO_CLASSE` |
| Colunas | 109 |
| Unidades de medida | `versao`: versão do documento; `numero_cotistas_pessoa_fisica_pb`: cotistas; `numero_cotistas_pessoa_fisica_varejo`: cotistas; `numero_cotistas_pessoa_juridica_nao_financeira_pb`: cotistas; `numero_cotistas_pessoa_juridica_nao_financeira_varejo`: cotistas; `numero_cotistas_banco`: cotistas; `numero_cotistas_corretora_distribuicao`: cotistas; `numero_cotistas_pessoa_juridica_financeira`: cotistas; `numero_cotistas_invnr`: cotistas; `numero_cotistas_eapc`: cotistas; `numero_cotistas_efpc`: cotistas; `numero_cotistas_rpps`: cotistas; `numero_cotistas_seguradora`: cotistas; `numero_cotistas_capitalizacao`: cotistas; `numero_cotistas_fi_clube`: cotistas; `numero_cotistas_distribuicao`: cotistas; `numero_cotistas_outro`: cotistas; `percentual_pl_cotistas_pessoa_fisica_pb`: %; `percentual_pl_cotistas_pessoa_fisica_varejo`: %; `percentual_pl_cotistas_pessoa_juridica_nao_financeira_pb`: %; `percentual_pl_cotistas_pessoa_juridica_nao_financeira_varejo`: %; `percentual_pl_cotistas_banco`: %; `percentual_pl_cotistas_corretora_distribuicao`: %; `percentual_pl_cotistas_pessoa_juridica_financeira`: %; `percentual_pl_cotistas_invnr`: %; `percentual_pl_cotistas_eapc`: %; `percentual_pl_cotistas_efpc`: %; `percentual_pl_cotistas_rpps`: %; `percentual_pl_cotistas_seguradora`: %; `percentual_pl_cotistas_capitalizacao`: %; `percentual_pl_cotistas_fi_clube`: %; `percentual_pl_cotistas_distribuicao`: %; `percentual_pl_cotistas_outro`: %; `percentual_var_carteira`: %; `prazo_carteira_titulo`: sem unidade definida pela fonte; `valor_contrato_compra_dolar`: R$; `valor_contrato_venda_dolar`: R$; `percentual_variacao_diaria_cota`: %; `percentual_variacao_diaria_cota_estresse`: %; `percentual_variacao_diaria_patrimonio_liquido_taxa_anual`: %; `percentual_variacao_diaria_patrimonio_liquido_taxa_cambio`: %; `percentual_variacao_diaria_patrimonio_liquido_ibovespa`: %; `percentual_variacao_diaria_outro`: %; `percentual_colateral_derivativos`: %; `valor_fator_risco_nocional_long_ibovespa`: R$; `valor_fator_risco_nocional_long_juros`: R$; `valor_fator_risco_nocional_long_cupom`: R$; `valor_fator_risco_nocional_long_dolar`: R$; `valor_fator_risco_nocional_long_outro`: R$; `valor_fator_risco_nocional_short_ibovespa`: R$; `valor_fator_risco_nocional_short_juros`: R$; `valor_fator_risco_nocional_short_cupom`: R$; `valor_fator_risco_nocional_short_dolar`: R$; `valor_fator_risco_nocional_short_outro`: R$; `percentual_comitente_1`: %; `percentual_comitente_2`: %; `percentual_comitente_3`: %; `percentual_ativo_emissor_ligado`: %; `percentual_emissor_1`: %; `percentual_emissor_2`: %; `percentual_emissor_3`: %; `percentual_ativo_credito_privado`: %; `valor_cota_taxa_performance`: R$ por cota; `valor_direito_distribuicao`: R$; `percentual_cotistas_entidade_previd_complemento`: %; `percentual_patrimonio_liquido_maior_cotistas`: %; `numero_dias_cinquenta_por_cento`: dias; `numero_dias_cem_por_cento`: dias; `percentual_patrimonio_liquido_convertido_caixa`: % |
| Dados pessoais | `cpf_cnpj_comitente_1` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_comitente_2` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_comitente_3` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_emissor_1` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_emissor_2` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_emissor_3` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | 2023-12: `CNPJ_FUNDO` vira `CNPJ_FUNDO_CLASSE` e entra `TP_FUNDO_CLASSE` (adaptação à Resolução CVM 175) |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-perfil_mensal). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/PERFIL_MENSAL/DADOS/`.
- O catálogo do fetcher lista 95 arquivo(s): de `perfil_mensal_fi_201901.csv` a `perfil_mensal_fi_202611.csv`.
- Em 2026-11-16 conferimos 3 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2019-01, 2022-12, 2026-10).
- No bruto, o arquivo fica em `fi-perfil/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o perfil mensal de um fundo ou classe em um mês.
- Particionado por `ano` e `mes`; o catálogo cobre 2019-01 a 2026-11, e conferimos as amostras 2019-01, 2022-12, 2026-10.
- Os arquivos amostrados têm 11.620 linhas em 2019-01, 24.392 em 2022-12 e 15.692 em 2026-10; `cnpj` (em 2019-01 e 2022-12, `cnpj`) é único em cada arquivo (uma linha por fundo ou classe por mês), e `versao` registra a versão do documento.
- As colunas `NR_COTST_*` contam cotistas por tipo (pessoa física e jurídica, banco, corretora, investidor não residente, previdência, seguradora e outros) e as `PR_PL_COTST_*` dão a parcela do patrimônio líquido de cada tipo.
- Uma tabela, com 108 colunas; o maior arquivo convertido tem 24.392 linhas. Chave candidata (única no arquivo mais recente convertido): `cnpj`.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2019-01 a 2026-11 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2019-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2019-01 a 2026-11 |
| `versao` | `VERSAO` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2019-01 a 2026-11 |
| `numero_cotistas_pessoa_fisica_pb` | `NR_COTST_PF_PB` | inteiro | Número de clientes cotistas do tipo Pessoa Física Private Banking. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_pessoa_fisica_varejo` | `NR_COTST_PF_VAREJO` | inteiro | Número de clientes cotistas do tipo Pessoa Física Varejo. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_pessoa_juridica_nao_financeira_pb` | `NR_COTST_PJ_NAO_FINANC_PB` | inteiro | Número de clientes cotistas do tipo Pessoa Jurídica Não-Financeira Private Banking. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_pessoa_juridica_nao_financeira_varejo` | `NR_COTST_PJ_NAO_FINANC_VAREJO` | inteiro | Número de clientes cotistas do tipo Pessoa Jurídica Não-Financeira Varejo. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_banco` | `NR_COTST_BANCO` | inteiro | Número de clientes cotistas do tipo Banco Comercial. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_corretora_distribuicao` | `NR_COTST_CORRETORA_DISTRIB` | inteiro | Número de clientes cotistas do tipo Corretora ou Distribuidora. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_pessoa_juridica_financeira` | `NR_COTST_PJ_FINANC` | inteiro | Número de clientes cotistas do tipo Outras Pessoas Jurídicas Financeiras. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_invnr` | `NR_COTST_INVNR` | inteiro | Número de clientes cotistas do tipo Investidores Não Residentes. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_eapc` | `NR_COTST_EAPC` | inteiro | Número de clientes cotistas do tipo Entidade Aberta de Previdência Complementar. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_efpc` | `NR_COTST_EFPC` | inteiro | Número de clientes cotistas do tipo Entidade Fechada de Previdência Complementar. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_rpps` | `NR_COTST_RPPS` | inteiro | Número de clientes cotistas do tipo Regime Próprio de Previdência dos Servidores Públicos. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_seguradora` | `NR_COTST_SEGUR` | inteiro | Número de clientes cotistas do tipo Sociedade Seguradora ou Resseguradora. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_capitalizacao` | `NR_COTST_CAPITALIZ` | inteiro | Número de clientes cotistas do tipo Sociedade de Capitalização e de Arrendamento Mercantil. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_fi_clube` | `NR_COTST_FI_CLUBE` | inteiro | Número de clientes cotistas do tipo Fundos e Clubes de Investimento. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_distribuicao` | `NR_COTST_DISTRIB` | inteiro | Número de clientes cotistas de Distribuidores do Fundo. | cotistas | 2019-01 a 2026-11 |
| `numero_cotistas_outro` | `NR_COTST_OUTRO` | inteiro | Número de clientes cotistas de outros tipos não relacionados. | cotistas | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_pessoa_fisica_pb` | `PR_PL_COTST_PF_PB` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Pessoa Física Private Banking. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_pessoa_fisica_varejo` | `PR_PL_COTST_PF_VAREJO` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Pessoa Física Varejo. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_pessoa_juridica_nao_financeira_pb` | `PR_PL_COTST_PJ_NAO_FINANC_PB` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Pessoa Jurídica Não-Financeira Private Banking. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_pessoa_juridica_nao_financeira_varejo` | `PR_PL_COTST_PJ_NAO_FINANC_VAREJO` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Pessoa Jurídica Não-Financeira Varejo. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_banco` | `PR_PL_COTST_BANCO` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Banco Comercial. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_corretora_distribuicao` | `PR_PL_COTST_CORRETORA_DISTRIB` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Corretora ou Distribuidora. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_pessoa_juridica_financeira` | `PR_PL_COTST_PJ_FINANC` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Outras Pessoas Jurídicas Financeiras. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_invnr` | `PR_PL_COTST_INVNR` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Investidores Não Residentes. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_eapc` | `PR_PL_COTST_EAPC` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Entidade Aberta de Previdência Complementar. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_efpc` | `PR_PL_COTST_EFPC` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Entidade Fechada de Previdência Complementar. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_rpps` | `PR_PL_COTST_RPPS` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Regime Próprio de Previdência dos Servidores Públicos. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_seguradora` | `PR_PL_COTST_SEGUR` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Sociedade Seguradora ou Resseguradora. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_capitalizacao` | `PR_PL_COTST_CAPITALIZ` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Sociedade de Capitalização e de Arrendamento Mercantil. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_fi_clube` | `PR_PL_COTST_FI_CLUBE` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas do tipo Fundos e Clubes de Investimento. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_distribuicao` | `PR_PL_COTST_DISTRIB` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas de Distribuidores do Fundo. | % | 2019-01 a 2026-11 |
| `percentual_pl_cotistas_outro` | `PR_PL_COTST_OUTRO` | número | Percentual do Patrimônio Líquido do fundo detido por clientes cotistas de outros tipos não relacionados. | % | 2019-01 a 2026-11 |
| `voto_administrador_assembleia` | `VOTO_ADMIN_ASSEMB` | texto | Resumo do teor dos votos proferidos pelo administrador ou por seus representantes, nas assembleias gerais e especiais das companhias nas quais o fundo detenha participação. | — | 2019-01 a 2026-11 |
| `justificativa_voto_administrador_assembleia` | `JUSTIF_VOTO_ADMIN_ASSEMB` | texto | Justificativa teor dos votos proferidos pelo administrador ou por seus representantes, ou as razões sumárias para a sua abstenção ou não comparecimento à assembleia geral. | — | 2019-01 a 2026-11 |
| `percentual_var_carteira` | `PR_VAR_CARTEIRA` | número | VAR (Valor em Risco) da carteira, calculado para 21 dias úteis e 95% de confiança (em % do PL). | % | 2019-01 a 2026-11 |
| `modalidade_var` | `MOD_VAR` | texto | Classe de modelos utilizada para o cálculo do VAR (Valor em Risco). | — | 2019-01 a 2026-11 |
| `prazo_carteira_titulo` | `PRAZO_CARTEIRA_TITULO` | decimal | Prazo médio em meses da carteira de títulos do fundo, no último dia útil do mês de referência (em meses e de acordo com a metodologia regulamentada pela SRF). | sem unidade definida pela fonte | 2019-01 a 2026-11 |
| `deliberacao_assembleia` | `DELIB_ASSEMB` | texto | Resumo das principais deliberações aprovadas em assembleia geral de cotistas. | — | 2019-01 a 2026-11 |
| `valor_contrato_compra_dolar` | `VL_CONTRATO_COMPRA_DOLAR` | decimal | Valor total dos contratos de compra de US$ liquidados no mês. | R$ | 2019-01 a 2026-11 |
| `valor_contrato_venda_dolar` | `VL_CONTRATO_VENDA_DOLAR` | decimal | Valor total dos contratos de venda de US$ liquidados no mês. | R$ | 2019-01 a 2026-11 |
| `percentual_variacao_diaria_cota` | `PR_VARIACAO_DIARIA_COTA` | número | Variação diária percentual esperada para o valor da cota do fundo no cenário escolhido. | % | 2019-01 a 2026-11 |
| `fpr` | `FPR` | texto | Fator primitivo de risco (IBOVESPA, JUROS-PRE, CUPOM CAMBIAL, DOLAR, Outros). | — | 2019-01 a 2026-11 |
| `cenario_fpr_ibovespa` | `CENARIO_FPR_IBOVESPA` | texto | Cenário utilizado (Fator primitivo de risco IBOVESPA). | — | 2019-01 a 2026-11 |
| `cenario_fpr_juros` | `CENARIO_FPR_JUROS` | texto | Cenário utilizado (Fator primitivo de risco JUROS). | — | 2019-01 a 2026-11 |
| `cenario_fpr_cupom` | `CENARIO_FPR_CUPOM` | texto | Cenário utilizado (Fator primitivo de risco CUPOM CAMBIAL). | — | 2019-01 a 2026-11 |
| `cenario_fpr_dolar` | `CENARIO_FPR_DOLAR` | texto | Cenário utilizado (Fator primitivo de risco DOLAR). | — | 2019-01 a 2026-11 |
| `cenario_fpr_outro` | `CENARIO_FPR_OUTRO` | texto | Cenário utilizado (Fator primitivo de risco Outros). | — | 2019-01 a 2026-11 |
| `percentual_variacao_diaria_cota_estresse` | `PR_VARIACAO_DIARIA_COTA_ESTRESSE` | número | Variação diária percentual esperada para o valor da cota do fundo no pior cenário de estresse definido pelo seu administrador. | % | 2019-01 a 2026-11 |
| `percentual_variacao_diaria_patrimonio_liquido_taxa_anual` | `PR_VARIACAO_DIARIA_PL_TAXA_ANUAL` | número | Variação diária percentual esperada para o patrimônio do fundo caso ocorra uma variação negativa de 1% na taxa anual de juros. | % | 2019-01 a 2026-11 |
| `percentual_variacao_diaria_patrimonio_liquido_taxa_cambio` | `PR_VARIACAO_DIARIA_PL_TAXA_CAMBIO` | número | Variação diária percentual esperada para o patrimônio do fundo caso ocorra uma variação negativa de 1% na taxa de cambio (US$/Real). | % | 2019-01 a 2026-11 |
| `percentual_variacao_diaria_patrimonio_liquido_ibovespa` | `PR_VARIACAO_DIARIA_PL_IBOVESPA` | número | Variação diária percentual esperada para o patrimônio do fundo caso ocorra uma variação negativa de 1% no preço das ações (IBOVESPA). | % | 2019-01 a 2026-11 |
| `fator_risco_outro` | `FATOR_RISCO_OUTRO` | texto | Fator de risco dos outros tipos de fatores que não sejam juros, câmbio ou bolsa. | — | 2019-01 a 2026-11 |
| `percentual_variacao_diaria_outro` | `PR_VARIACAO_DIARIA_OUTRO` | número | Variação diária percentual esperada para o patrimônio do fundo caso ocorra uma variação negativa de 1% no principal fator de risco a que o fundo está exposto, caso não seja juros, câmbio ou bolsa. | % | 2019-01 a 2026-11 |
| `percentual_colateral_derivativos` | `PR_COLATERAL_DERIV` | número | Valor do Colateral depositado como garantia dos contratos derivativos de balcão mantidos pelo fundo (em % do PL). | % | 2019-01 a 2026-11 |
| `fator_risco_nocional` | `FATOR_RISCO_NOCIONAL` | texto | Fator de risco nocional (IBOVESPA, JUROS-PRE, CUPOM CAMBIAL, DOLAR, Outros). | — | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_long_ibovespa` | `VL_FATOR_RISCO_NOCIONAL_LONG_IBOVESPA` | decimal | Valor do fator de risco nocional Long (Fator de risco nocional IBOVESPA). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_long_juros` | `VL_FATOR_RISCO_NOCIONAL_LONG_JUROS` | decimal | Valor do fator de risco nocional Long (Fator de risco nocional JUROS). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_long_cupom` | `VL_FATOR_RISCO_NOCIONAL_LONG_CUPOM` | decimal | Valor do fator de risco nocional Long (Fator de risco nocional CUPOM CAMBIAL). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_long_dolar` | `VL_FATOR_RISCO_NOCIONAL_LONG_DOLAR` | decimal | Valor do fator de risco nocional Long (Fator de risco nocional DOLAR). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_long_outro` | `VL_FATOR_RISCO_NOCIONAL_LONG_OUTRO` | decimal | Valor do fator de risco nocional Long (Fator de risco nocional Outros). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_short_ibovespa` | `VL_FATOR_RISCO_NOCIONAL_SHORT_IBOVESPA` | decimal | Valor do fator de risco nocional Short (Fator de risco nocional IBOVESPA). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_short_juros` | `VL_FATOR_RISCO_NOCIONAL_SHORT_JUROS` | decimal | Valor do fator de risco nocional Short (Fator de risco nocional JUROS). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_short_cupom` | `VL_FATOR_RISCO_NOCIONAL_SHORT_CUPOM` | decimal | Valor do fator de risco nocional Short (Fator de risco nocional CUPOM CAMBIAL). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_short_dolar` | `VL_FATOR_RISCO_NOCIONAL_SHORT_DOLAR` | decimal | Valor do fator de risco nocional Short (Fator de risco nocional DOLAR). | R$ | 2019-01 a 2026-11 |
| `valor_fator_risco_nocional_short_outro` | `VL_FATOR_RISCO_NOCIONAL_SHORT_OUTRO` | decimal | Valor do fator de risco nocional Short (Fator de risco nocional Outros). | R$ | 2019-01 a 2026-11 |
| `tipo_pessoa_comitente_1` | `PF_PJ_COMITENTE_1` | texto | Tipo de pessoa do comitente. | — | 2019-01 a 2026-11 |
| `cpf_cnpj_comitente_1` | `CPF_CNPJ_COMITENTE_1` | texto | CNPJ do comitente. | — | 2019-01 a 2026-11 |
| `comitente_ligado_1` | `COMITENTE_LIGADO_1` | lógico | Indica se o comitente é parte relacionada ao administrador ou gestor do fundo. | — | 2019-01 a 2026-11 |
| `percentual_comitente_1` | `PR_COMITENTE_1` | número | Valor da parte do comitente (em % do PL). | % | 2019-01 a 2026-11 |
| `tipo_pessoa_comitente_2` | `PF_PJ_COMITENTE_2` | texto | Tipo de pessoa do comitente. | — | 2019-01 a 2026-11 |
| `cpf_cnpj_comitente_2` | `CPF_CNPJ_COMITENTE_2` | texto | CNPJ do comitente. | — | 2019-01 a 2026-11 |
| `comitente_ligado_2` | `COMITENTE_LIGADO_2` | lógico | Indica se o comitente é parte relacionada ao administrador ou gestor do fundo. | — | 2019-01 a 2026-11 |
| `percentual_comitente_2` | `PR_COMITENTE_2` | número | Valor da parte do comitente (em % do PL). | % | 2019-01 a 2026-11 |
| `tipo_pessoa_comitente_3` | `PF_PJ_COMITENTE_3` | texto | Tipo de pessoa do comitente. | — | 2019-01 a 2026-11 |
| `cpf_cnpj_comitente_3` | `CPF_CNPJ_COMITENTE_3` | texto | CNPJ do comitente. | — | 2019-01 a 2026-11 |
| `comitente_ligado_3` | `COMITENTE_LIGADO_3` | lógico | Indica se o comitente é parte relacionada ao administrador ou gestor do fundo. | — | 2019-01 a 2026-11 |
| `percentual_comitente_3` | `PR_COMITENTE_3` | número | Valor da parte do comitente (em % do PL). | % | 2019-01 a 2026-11 |
| `percentual_ativo_emissor_ligado` | `PR_ATIVO_EMISSOR_LIGADO` | número | Valor total dos ativos de emissão de partes relacionadas em estoque (em % do PL). | % | 2019-01 a 2026-11 |
| `tipo_pessoa_emissor_1` | `PF_PJ_EMISSOR_1` | texto | Tipo de pessoa do emissor. | — | 2019-01 a 2026-11 |
| `cpf_cnpj_emissor_1` | `CPF_CNPJ_EMISSOR_1` | texto | CNPJ do emissor. | — | 2019-01 a 2026-11 |
| `emissor_ligado_1` | `EMISSOR_LIGADO_1` | lógico | Indica se o emissor é parte relacionada ao administrador ou gestor do fundo. | — | 2019-01 a 2026-11 |
| `percentual_emissor_1` | `PR_EMISSOR_1` | número | Valor da parte do emissor (em % do PL). | % | 2019-01 a 2026-11 |
| `tipo_pessoa_emissor_2` | `PF_PJ_EMISSOR_2` | texto | Tipo de pessoa do emissor. | — | 2019-01 a 2026-11 |
| `cpf_cnpj_emissor_2` | `CPF_CNPJ_EMISSOR_2` | texto | CNPJ do emissor. | — | 2019-01 a 2026-11 |
| `emissor_ligado_2` | `EMISSOR_LIGADO_2` | lógico | Indica se o emissor é parte relacionada ao administrador ou gestor do fundo. | — | 2019-01 a 2026-11 |
| `percentual_emissor_2` | `PR_EMISSOR_2` | número | Valor da parte do emissor (em % do PL). | % | 2019-01 a 2026-11 |
| `tipo_pessoa_emissor_3` | `PF_PJ_EMISSOR_3` | texto | Tipo de pessoa do emissor. | — | 2019-01 a 2026-11 |
| `cpf_cnpj_emissor_3` | `CPF_CNPJ_EMISSOR_3` | texto | CNPJ do emissor. | — | 2019-01 a 2026-11 |
| `emissor_ligado_3` | `EMISSOR_LIGADO_3` | lógico | Indica se o emissor é parte relacionada ao administrador ou gestor do fundo. | — | 2019-01 a 2026-11 |
| `percentual_emissor_3` | `PR_EMISSOR_3` | número | Valor da parte do emissor (em % do PL). | % | 2019-01 a 2026-11 |
| `percentual_ativo_credito_privado` | `PR_ATIVO_CRED_PRIV` | número | Valor do total de ativos de crédito privado em estoque (em % do PL). | % | 2019-01 a 2026-11 |
| `vedacao_taxa_performance` | `VEDAC_TAXA_PERFM` | lógico | Indica se é vedada no regulamento a cobrança de taxa de performance quando o valor da cota do fundo for inferior ao seu valor por ocasião da última cobrança efetuada. | — | 2019-01 a 2026-11 |
| `data_cota_taxa_performance` | `DT_COTA_TAXA_PERFM` | data | Data da cota de fundo quando da última cobrança de taxa de performance efetuada. | — | 2019-01 a 2026-11 |
| `valor_cota_taxa_performance` | `VL_COTA_TAXA_PERFM` | decimal | Valor da cota de fundo quando da última cobrança de taxa de performance efetuada. | R$ por cota | 2019-01 a 2026-11 |
| `valor_direito_distribuicao` | `VL_DIREITO_DISTRIB` | decimal | Montante distribuído diretamente aos clientes, referente a direitos a dividendos, juros sobre capital próprio ou outros rendimentos. | R$ | 2019-01 a 2026-11 |
| `numero_cotistas_entidade_previd_complemento` | `NR_COTST_ENTID_PREVID_COMPL` | texto | Número de cotistas de entidade de previdência complementar. | — | 2019-01 a 2026-11 |
| `percentual_cotistas_entidade_previd_complemento` | `PR_COTST_ENTID_PREVID_COMPL` | número | Percentual de Cotistas de Entidade de Previdência Complementar. | % | 2019-01 a 2026-11 |
| `percentual_patrimonio_liquido_maior_cotistas` | `PR_PATRIM_LIQ_MAIOR_COTST` | número | Percentual patrimônio líquido do maior cotista. | % | 2019-01 a 2026-11 |
| `numero_dias_cinquenta_por_cento` | `NR_DIA_CINQU_PERC` | inteiro | Número de dias cinquenta percentual. | dias | 2019-01 a 2026-11 |
| `numero_dias_cem_por_cento` | `NR_DIA_CEM_PERC` | inteiro | Número de dias cem percentual. | dias | 2019-01 a 2026-11 |
| `situacao_liquidez` | `ST_LIQDEZ` | texto | Indica liquidez. | — | 2019-01 a 2026-11 |
| `percentual_patrimonio_liquido_convertido_caixa` | `PR_PATRIM_LIQ_CONVTD_CAIXA` | número | Percentual patrimônio líquido convertido em caixa. | % | 2019-01 a 2026-11 |
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | 2019-01 a 2026-11 |

## No lake
- Dataset `cvm/fi-perfil`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-perfil.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `CNPJ_FUNDO` vira `cnpj`, `DENOM_SOCIAL` vira `denominacao_social`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 107 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-perfil.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Troca de coluna de identificação em 2023-12.** Até 2023-11 o CNPJ está em `cnpj`; de 2023-12 em diante, em `cnpj`, com `tipo_fundo_classe`. Coalesça as duas colunas ao ler vários meses.
- **Colunas quase vazias.** `numero_cotistas_entidade_previd_complemento`, `percentual_cotistas_entidade_previd_complemento`, `numero_dias_cinquenta_por_cento`, `numero_dias_cem_por_cento` e `situacao_liquidez` têm mais de 98% de nulos no arquivo de 2026-10; as colunas `numero_cotistas_eapc` e `numero_cotistas_efpc` (previdência aberta e fechada) existem desde 2019-01.
- **Comitentes e emissores.** `CPF_CNPJ_COMITENTE_*` e `CPF_CNPJ_EMISSOR_*` trazem CNPJ com máscara; há poucos CPF de pessoa física misturados (uma linha com 11 dígitos em cada arquivo amostrado). O fetcher e o lake preservam o que a fonte publica.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf_cnpj_comitente_1`, `cpf_cnpj_comitente_2`, `cpf_cnpj_comitente_3`, `cpf_cnpj_emissor_1`, `cpf_cnpj_emissor_2`, `cpf_cnpj_emissor_3` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Número médio de cotistas pessoa física (varejo e private) por tipo de fundo em 2026-10.

```python
import duckdb

duckdb.sql("""
    SELECT tipo_fundo_classe, count(*) AS classes, round(avg(numero_cotistas_pessoa_fisica_varejo + numero_cotistas_pessoa_fisica_pb)) AS cotistas_pf_medio
    FROM read_parquet('lake/cvm/fi-perfil/ano=2026/mes=10/*.parquet')
    GROUP BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-perfil_mensal
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/PERFIL_MENSAL/
