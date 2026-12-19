---
dataset:
  id: fii-inf-mensal
  fonte: cvm
  titulo: "FII: Documentos: Informe Mensal Estruturado (CVM)"
  resumo: "Informe mensal estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, cotistas e ativos e passivos por fundo e competência, em três tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal"
  periodicidade: "anual (um arquivo por ano, com um informe por mês); o portal declara atualização semanal para os últimos cinco anos"
  cobertura: {inicio: 2016, fim: em-curso}
  unidade: "o informe mensal de um FII em uma competência e versão"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (competência, `Data_Referencia`), em arquivos anuais"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 113}
  unidades_de_medida:
    versao: "versão do documento"
    quantidade_cotas_emitidas: "cotas"
    total_necessidades_liquidez: "R$"
    valor_disponibilidades: "R$"
    valor_titulos_publicos: "R$"
    valor_titulos_privados: "R$"
    valor_fundos_renda_fixa: "R$"
    total_investido: "R$"
    valor_direitos_bens_imoveis: "R$"
    valor_terrenos: "R$"
    valor_imoveis_renda_acabados: "R$"
    valor_imoveis_renda_construcao: "R$"
    valor_imoveis_venda_acabados: "R$"
    valor_imoveis_venda_construcao: "R$"
    valor_outros_direitos_reais: "R$"
    quantidade_acoes: "ações"
    valor_debentures: "R$"
    valor_bonus_subscricao: "R$"
    valor_certificados_deposito_valores_mobiliarios: "R$"
    valor_cedulas_debentures: "R$"
    quantidade_fundo_acoes: "ações"
    valor_fip: "R$"
    valor_fii: "R$"
    valor_fdic: "R$"
    quantidade_outras_cotas_fi: "cotas"
    valor_notas_promissorias: "R$"
    quantidade_acoes_sociedades_atividades_fii: "ações"
    quantidade_cotas_sociedades_atividades_fii: "cotas"
    valor_cri: "R$"
    valor_letras_hipotecarias: "R$"
    valor_lci: "R$"
    valor_letras_imobiliarias_garantidas: "R$"
    valor_outros_valores_mobliarios: "R$"
    valor_valores_receber: "R$"
    valor_contas_receber_aluguel: "R$"
    valor_contas_receber_venda_imoveis: "R$"
    valor_outros_valores_receber: "R$"
    valor_rendimentos_distribuir: "R$"
    taxa_administracao_pagar: "%"
    taxa_performance_pagar: "%"
    valor_obrigacoes_aquisicao_imoveis: "R$"
    valor_adiantamento_venda_imoveis: "R$"
    valor_adiantamento_alugueis: "R$"
    valor_obrigacoes_securitizacao_recebiveis: "R$"
    valor_instrumentos_financeiros_derivativos: "R$"
    valor_provisoes_contigencias: "R$"
    valor_outros_valores_pagar: "R$"
    total_passivo: "R$"
    valor_cri_cra: "R$"
    valor_lci_lca: "R$"
    total_numero_cotistas: "R$"
    numero_cotistas_pessoa_fisica: "cotistas"
    numero_cotistas_pessoa_juridica_nao_financeira: "cotistas"
    numero_cotistas_banco_comercial: "cotistas"
    numero_cotistas_corretora_distribuidora: "cotistas"
    numero_cotistas_outras_pessoas_juridicas_financeira: "cotistas"
    numero_cotistas_investidores_nao_residentes: "cotistas"
    numero_cotistas_entidade_aberta_previdencia_complementar: "cotistas"
    numero_cotistas_entidade_fechada_previdencia_complementar: "cotistas"
    numero_cotistas_regime_proprio_previdencia_servidores_publicos: "cotistas"
    numero_cotistas_sociedade_seguradora_resseguradora: "cotistas"
    numero_cotistas_sociedade_capitalizacao_arrendamento_mercantil: "cotistas"
    numero_cotistas_fii: "cotistas"
    numero_cotistas_outros_fundos: "cotistas"
    numero_cotistas_distribuidores_fundo: "cotistas"
    numero_cotistas_outros_tipos: "cotistas"
    valor_ativo: "R$"
    valor_patrimonio_liquido: "R$"
    valor_patrimonial_cotas: "R$"
    percentual_despesas_taxa_administracao: "%"
    percentual_despesas_agente_custodiante: "%"
    percentual_rentabilidade_efetiva_mes: "%"
    percentual_rentabilidade_patrimonial_mes: "%"
    percentual_dividend_yield_mes: "%"
    percentual_amortizacao_cotas_mes: "%"
    cepac: "R$"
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

# FII: Documentos: Informe Mensal Estruturado

## Resumo

Informe mensal estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, cotistas e ativos e passivos por fundo e competência, em três tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fii-inf-mensal` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal |
| Periodicidade | anual (um arquivo por ano, com um informe por mês); o portal declara atualização semanal para os últimos cinco anos |
| Cobertura | 2016 a em-curso |
| Unidade (uma linha) | o informe mensal de um FII em uma competência e versão |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (competência, `Data_Referencia`), em arquivos anuais |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 113 |
| Unidades de medida | `versao`: versão do documento; `quantidade_cotas_emitidas`: cotas; `total_necessidades_liquidez`: R$; `valor_disponibilidades`: R$; `valor_titulos_publicos`: R$; `valor_titulos_privados`: R$; `valor_fundos_renda_fixa`: R$; `total_investido`: R$; `valor_direitos_bens_imoveis`: R$; `valor_terrenos`: R$; `valor_imoveis_renda_acabados`: R$; `valor_imoveis_renda_construcao`: R$; `valor_imoveis_venda_acabados`: R$; `valor_imoveis_venda_construcao`: R$; `valor_outros_direitos_reais`: R$; `quantidade_acoes`: ações; `valor_debentures`: R$; `valor_bonus_subscricao`: R$; `valor_certificados_deposito_valores_mobiliarios`: R$; `valor_cedulas_debentures`: R$; `quantidade_fundo_acoes`: ações; `valor_fip`: R$; `valor_fii`: R$; `valor_fdic`: R$; `quantidade_outras_cotas_fi`: cotas; `valor_notas_promissorias`: R$; `quantidade_acoes_sociedades_atividades_fii`: ações; `quantidade_cotas_sociedades_atividades_fii`: cotas; `valor_cri`: R$; `valor_letras_hipotecarias`: R$; `valor_lci`: R$; `valor_letras_imobiliarias_garantidas`: R$; `valor_outros_valores_mobliarios`: R$; `valor_valores_receber`: R$; `valor_contas_receber_aluguel`: R$; `valor_contas_receber_venda_imoveis`: R$; `valor_outros_valores_receber`: R$; `valor_rendimentos_distribuir`: R$; `taxa_administracao_pagar`: %; `taxa_performance_pagar`: %; `valor_obrigacoes_aquisicao_imoveis`: R$; `valor_adiantamento_venda_imoveis`: R$; `valor_adiantamento_alugueis`: R$; `valor_obrigacoes_securitizacao_recebiveis`: R$; `valor_instrumentos_financeiros_derivativos`: R$; `valor_provisoes_contigencias`: R$; `valor_outros_valores_pagar`: R$; `total_passivo`: R$; `valor_cri_cra`: R$; `valor_lci_lca`: R$; `total_numero_cotistas`: R$; `numero_cotistas_pessoa_fisica`: cotistas; `numero_cotistas_pessoa_juridica_nao_financeira`: cotistas; `numero_cotistas_banco_comercial`: cotistas; `numero_cotistas_corretora_distribuidora`: cotistas; `numero_cotistas_outras_pessoas_juridicas_financeira`: cotistas; `numero_cotistas_investidores_nao_residentes`: cotistas; `numero_cotistas_entidade_aberta_previdencia_complementar`: cotistas; `numero_cotistas_entidade_fechada_previdencia_complementar`: cotistas; `numero_cotistas_regime_proprio_previdencia_servidores_publicos`: cotistas; `numero_cotistas_sociedade_seguradora_resseguradora`: cotistas; `numero_cotistas_sociedade_capitalizacao_arrendamento_mercantil`: cotistas; `numero_cotistas_fii`: cotistas; `numero_cotistas_outros_fundos`: cotistas; `numero_cotistas_distribuidores_fundo`: cotistas; `numero_cotistas_outros_tipos`: cotistas; `valor_ativo`: R$; `valor_patrimonio_liquido`: R$; `valor_patrimonial_cotas`: R$; `percentual_despesas_taxa_administracao`: %; `percentual_despesas_agente_custodiante`: %; `percentual_rentabilidade_efetiva_mes`: %; `percentual_rentabilidade_patrimonial_mes`: %; `percentual_dividend_yield_mes`: %; `percentual_amortizacao_cotas_mes`: %; `cepac`: R$ |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone1` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone2` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone3` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FII/DOC/INF_MENSAL/DADOS/`.
- O catálogo do fetcher lista 11 arquivo(s): de `inf_mensal_fii_2016.zip` a `inf_mensal_fii_2026.zip`.
- Em 2026-11-16 conferimos 9 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2016, 2021, 2026).
- No bruto, o arquivo fica em `fii-inf-mensal/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe mensal de um FII em uma competência e versão.
- Particionado por `ano`; o catálogo cobre 2016 a 2026, e conferimos as amostras 2016, 2021, 2026.
- O arquivo de 2026 tem 13.103 linhas em cada tabela, 1.446 fundos e competências de 2026-01 a 2026-10 (`data_referencia_documento` de 2026-01-01 a 2026-10-01). Os arquivos de 2016 e 2021 têm 368 e 7.568 linhas.
- Este dataset reúne 3 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `inf_mensal_fii_ativo_passivo` | 53 | 13.103 | não determinada | ativos e passivos do fundo (disponibilidades, títulos, cotas de fundos, imóveis e obrigações) |
| `inf_mensal_fii_complemento` | 31 | 13.103 | não determinada | cotistas por tipo e demais informações complementares |
| `inf_mensal_fii_geral` | 39 | 13.103 | não determinada | dados gerais do fundo e do administrador, por competência |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_Fundo` / `CNPJ_Fundo_Classe` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_Fundo (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_Fundo_Classe (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2016 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2016 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2016 a 2026 |
| `quantidade_cotas_emitidas` | `Cotas_Emitidas` / `Quantidade_Cotas_Emitidas` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: cotas emitidas. Só nas tabelas inf_mensal_fii_complemento, inf_mensal_fii_geral. | cotas | 2016 a 2026 |
| `total_necessidades_liquidez` | `Total_Necessidades_Liquidez` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total necessidades liquidez. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_disponibilidades` | `Disponibilidades` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: disponibilidades. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_titulos_publicos` | `Titulos_Publicos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos publicos. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_titulos_privados` | `Titulos_Privados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos privados. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_fundos_renda_fixa` | `Fundos_Renda_Fixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fundos renda fixa. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `total_investido` | `Total_Investido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total investido. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_direitos_bens_imoveis` | `Direitos_Bens_Imoveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: direitos bens imoveis. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_terrenos` | `Terrenos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: terrenos. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_imoveis_renda_acabados` | `Imoveis_Renda_Acabados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: imoveis renda acabados. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_imoveis_renda_construcao` | `Imoveis_Renda_Construcao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: imoveis renda construcao. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_imoveis_venda_acabados` | `Imoveis_Venda_Acabados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: imoveis venda acabados. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_imoveis_venda_construcao` | `Imoveis_Venda_Construcao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: imoveis venda construcao. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_outros_direitos_reais` | `Outros_Direitos_Reais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros direitos reais. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `quantidade_acoes` | `Acoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: acoes. Só na tabela inf_mensal_fii_ativo_passivo. | ações | 2016 a 2026 |
| `valor_debentures` | `Debentures` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: debentures. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_bonus_subscricao` | `Bonus_Subscricao` | decimal | Bônus de Subscrição, seus cupons, direitos, recibos de subscrição e certificados de desdobramentos. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_certificados_deposito_valores_mobiliarios` | `Certificados_Deposito_Valores_Mobiliarios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: certificados deposito valores mobiliarios. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_cedulas_debentures` | `Cedulas_Debentures` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cedulas debentures. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `quantidade_fundo_acoes` | `Fundo_Acoes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fundo acoes. Só na tabela inf_mensal_fii_ativo_passivo. | ações | 2016 a 2026 |
| `valor_fip` | `FIP` | decimal | Fundo de Investimento em Participações. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_fii` | `FII` | decimal | Fundo de Investimento Imobiliário. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_fdic` | `FDIC` | decimal | Fundo de Investimento em Direitos Creditórios. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `quantidade_outras_cotas_fi` | `Outras_Cotas_FI` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outras cotas fi. Só na tabela inf_mensal_fii_ativo_passivo. | cotas | 2016 a 2026 |
| `valor_notas_promissorias` | `Notas_Promissorias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: notas promissorias. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `quantidade_acoes_sociedades_atividades_fii` | `Acoes_Sociedades_Atividades_FII` | decimal | Ações de Sociedades cujo único propósito se enquadra entre as atividades permitidas aos FII. Só na tabela inf_mensal_fii_ativo_passivo. | ações | 2016 a 2026 |
| `quantidade_cotas_sociedades_atividades_fii` | `Cotas_Sociedades_Atividades_FII` | decimal | Cotas de Sociedades que se enquadre entre as atividades permitidas aos FII. Só na tabela inf_mensal_fii_ativo_passivo. | cotas | 2016 a 2026 |
| `cepac` | `CEPAC` | decimal | Certificados de Potencial Adicional de Construção, em reais (como as demais linhas do ativo). Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_cri` | `CRI` | decimal | Certificado de Recebíveis Imobiliários. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_letras_hipotecarias` | `Letras_Hipotecarias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: letras hipotecarias. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_lci` | `LCI` | decimal | Letras de Crédito Imobiliário. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_letras_imobiliarias_garantidas` | `LIG` | decimal | Letra Imobiliária Garantida. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_outros_valores_mobliarios` | `Outros_Valores_Mobliarios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros valores mobliarios. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_valores_receber` | `Valores_Receber` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valores receber. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_contas_receber_aluguel` | `Contas_Receber_Aluguel` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: contas receber aluguel. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_contas_receber_venda_imoveis` | `Contas_Receber_Venda_Imoveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: contas receber venda imoveis. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_outros_valores_receber` | `Outros_Valores_Receber` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros valores receber. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_rendimentos_distribuir` | `Rendimentos_Distribuir` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rendimentos distribuir. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `taxa_administracao_pagar` | `Taxa_Administracao_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa administracao pagar. Só na tabela inf_mensal_fii_ativo_passivo. | % | 2016 a 2026 |
| `taxa_performance_pagar` | `Taxa_Performance_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa performance pagar. Só na tabela inf_mensal_fii_ativo_passivo. | % | 2016 a 2026 |
| `valor_obrigacoes_aquisicao_imoveis` | `Obrigacoes_Aquisicao_Imoveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: obrigacoes aquisicao imoveis. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_adiantamento_venda_imoveis` | `Adiantamento_Venda_Imoveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: adiantamento venda imoveis. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_adiantamento_alugueis` | `Adiantamento_Alugueis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: adiantamento alugueis. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_obrigacoes_securitizacao_recebiveis` | `Obrigacoes_Securitizacao_Recebiveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: obrigacoes securitizacao recebiveis. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_instrumentos_financeiros_derivativos` | `Instrumentos_Financeiros_Derivativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: instrumentos financeiros derivativos. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_provisoes_contigencias` | `Provisoes_Contigencias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: provisoes contigencias. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_outros_valores_pagar` | `Outros_Valores_Pagar` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros valores pagar. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `total_passivo` | `Total_Passivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total passivo. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_cri_cra` | `CRI_CRA` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cri cra. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `valor_lci_lca` | `LCI_LCA` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: lci lca. Só na tabela inf_mensal_fii_ativo_passivo. | R$ | 2016 a 2026 |
| `data_informacao_numero_cotistas` | `Data_Informacao_Numero_Cotistas` | data | Data da Informação sobre detalhamento do número de cotistas. Só na tabela inf_mensal_fii_complemento. | — | 2016 a 2026 |
| `total_numero_cotistas` | `Total_Numero_Cotistas` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: total numero cotistas. Só na tabela inf_mensal_fii_complemento. | R$ | 2016 a 2026 |
| `numero_cotistas_pessoa_fisica` | `Numero_Cotistas_Pessoa_Fisica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas pessoa fisica. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_pessoa_juridica_nao_financeira` | `Numero_Cotistas_Pessoa_Juridica_Nao_Financeira` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas pessoa juridica nao financeira. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_banco_comercial` | `Numero_Cotistas_Banco_Comercial` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas banco comercial. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_corretora_distribuidora` | `Numero_Cotistas_Corretora_Distribuidora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas corretora distribuidora. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_outras_pessoas_juridicas_financeira` | `Numero_Cotistas_Outras_Pessoas_Juridicas_Financeira` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas outras pessoas juridicas financeira. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_investidores_nao_residentes` | `Numero_Cotistas_Investidores_Nao_Residentes` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas investidores nao residentes. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_entidade_aberta_previdencia_complementar` | `Numero_Cotistas_Entidade_Aberta_Previdencia_Complementar` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas entidade aberta previdencia complementar. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_entidade_fechada_previdencia_complementar` | `Numero_Cotistas_Entidade_Fechada_Previdência_Complementar` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas entidade fechada previdencia complementar. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_regime_proprio_previdencia_servidores_publicos` | `Numero_Cotistas_Regime_Proprio_Previdencia_Servidores_Publicos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas regime proprio previdencia servidores publicos. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_sociedade_seguradora_resseguradora` | `Numero_Cotistas_Sociedade_Seguradora_Resseguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas sociedade seguradora resseguradora. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_sociedade_capitalizacao_arrendamento_mercantil` | `Numero_Cotistas_Sociedade_Capitalizacao_Arrendamento_Mercantil` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas sociedade capitalizacao arrendamento mercantil. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_fii` | `Numero_Cotistas_FII` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas fii. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_outros_fundos` | `Numero_Cotistas_Outros_Fundos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas outros fundos. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_distribuidores_fundo` | `Numero_Cotistas_Distribuidores_Fundo` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas distribuidores fundo. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `numero_cotistas_outros_tipos` | `Numero_Cotistas_Outros_Tipos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas outros tipos. Só na tabela inf_mensal_fii_complemento. | cotistas | 2016 a 2026 |
| `valor_ativo` | `Valor_Ativo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo. Só na tabela inf_mensal_fii_complemento. | R$ | 2016 a 2026 |
| `valor_patrimonio_liquido` | `Patrimonio_Liquido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: patrimonio liquido. Só na tabela inf_mensal_fii_complemento. | R$ | 2016 a 2026 |
| `valor_patrimonial_cotas` | `Valor_Patrimonial_Cotas` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor patrimonial cotas. Só na tabela inf_mensal_fii_complemento. | R$ | 2016 a 2026 |
| `percentual_despesas_taxa_administracao` | `Percentual_Despesas_Taxa_Administracao` | número | Percentual de despesas com a taxa de administração em relação ao patrimônio líquido do mês. Só na tabela inf_mensal_fii_complemento. | % | 2016 a 2026 |
| `percentual_despesas_agente_custodiante` | `Percentual_Despesas_Agente_Custodiante` | número | Percentual de despesas com o agente custodiante em relação ao patrimônio líquido do mês. Só na tabela inf_mensal_fii_complemento. | % | 2016 a 2026 |
| `percentual_rentabilidade_efetiva_mes` | `Percentual_Rentabilidade_Efetiva_Mes` | número | Percentual de Rentabilidade Efetiva Mensal. Só na tabela inf_mensal_fii_complemento. | % | 2016 a 2026 |
| `percentual_rentabilidade_patrimonial_mes` | `Percentual_Rentabilidade_Patrimonial_Mes` | número | Percentual de Rentabilidade Patrimonial do Mês de Referência. Só na tabela inf_mensal_fii_complemento. | % | 2016 a 2026 |
| `percentual_dividend_yield_mes` | `Percentual_Dividend_Yield_Mes` | número | Percentual de Dividend Yield do Mês de Referência. Só na tabela inf_mensal_fii_complemento. | % | 2016 a 2026 |
| `percentual_amortizacao_cotas_mes` | `Percentual_Amortizacao_Cotas_Mes` | número | Percentual de amortizações de cotas do Mês de Referência. Só na tabela inf_mensal_fii_complemento. | % | 2016 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `nome_fundo_classe` | `Nome_Fundo` / `Nome_Fundo_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome fundo. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `data_funcionamento` | `Data_Funcionamento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data funcionamento. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `publico_alvo` | `Publico_Alvo` | texto | Público-alvo. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `codigo_isin` | `Codigo_ISIN` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo isin. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `fundo_exclusivo` | `Fundo_Exclusivo` | lógico | Indica se é fundo exclusivo. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `cotistas_vinculo_familiar` | `Cotistas_Vinculo_Familiar` | lógico | Indica se os cotistas possuem vínculo familiar ou societário familiar. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `mandato` | `Mandato` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mandato. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `segmento_atuacao` | `Segmento_Atuacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: segmento atuacao. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `tipo_gestao` | `Tipo_Gestao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo gestao. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `prazo_duracao` | `Prazo_Duracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: prazo duracao. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `data_prazo_duracao` | `Data_Prazo_Duracao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data prazo duracao. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `encerramento_exercicio_social` | `Encerramento_Exercicio_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: encerramento exercicio social. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_bolsa` | `Mercado_Negociacao_Bolsa` | lógico | Indica se o mercado de negociação das cotas é Bolsa. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_mbo` | `Mercado_Negociacao_MBO` | lógico | Indica se o mercado de negociação das cotas é MBO. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_mb` | `Mercado_Negociacao_MB` | lógico | Indica se o mercado de negociação das cotas é MB. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `entidade_administradora_bvmf` | `Entidade_Administradora_BVMF` | lógico | Indica se a entidade administradora de mercado organizado é BVMF. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `entidade_administradora_cetip` | `Entidade_Administradora_CETIP` | lógico | Indica se a entidade administradora de mercado organizado é CETIP. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `nome_administrador` | `Nome_Administrador` | texto | Nome do administrador. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `cnpj_administrador` | `CNPJ_Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj administrador. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `logradouro` | `Logradouro` | texto | Logradouro. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `numero_logradouro` | `Numero` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: numero. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `complemento` | `Complemento` | texto | Complemento. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `bairro` | `Bairro` | texto | Bairro. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `nome_municipio` | `Cidade` | texto | Cidade. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `sigla_uf` | `Estado` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos e sem hífen, como a fonte publica: a CVM não completa os zeros à esquerda (um CEP que começa por 0 pode vir com 7 dígitos). Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `telefone1` | `Telefone1` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone1. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `telefone2` | `Telefone2` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone2. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `telefone3` | `Telefone3` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone3. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `site` | `Site` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: site. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `email` | `Email` | texto | Endereço de e-mail. Só na tabela inf_mensal_fii_geral. | — | 2016 a 2026 |
| `tipo_fundo_classe` | `Tipo_Fundo_Classe` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. Só na tabela inf_mensal_fii_geral. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é Tipo_Fundo_Classe: o tipo da classe). | — | 2016 a 2026 |

## No lake
- Dataset `cvm/fii-inf-mensal`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fii-inf-mensal.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Fundo` vira `cnpj`, `Data_Referencia` vira `data_referencia_documento`, `Versao` vira `versao`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 112 colunas: é a união das colunas das 3 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fii-inf-mensal.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Várias versões por fundo e competência.** O arquivo traz cada reapresentação: em 2026, `versao` vai de 1 a 6 em `inf_mensal_fii_geral` (12.251 linhas na versão 1 e 797 na 2). Para a posição vigente, escolha a maior `versao` de cada `cnpj` e `data_referencia_documento`.
- **Competência como primeiro dia do mês.** `data_referencia_documento` vem como `AAAA-MM-01` (a competência de outubro é 2026-10-01), não como o último dia do mês.
- **`cnpj_administrador` como a fonte publica.** `cnpj` sai só com dígitos; `cnpj_administrador` já vinha sem máscara, mas 7 valores são nomes de empresa (por exemplo `PLANNER CORRETORA DE`), por isso o contrato não aplica a limpeza de dígitos a ele (viraria nulo).
- **Mudança de layout entre arquivos.** O arquivo de 2016 (não regravado) traz `cnpj` em vez de `cnpj`; `inf_mensal_fii_ativo_passivo` tem 50 colunas em 2016 e 52 em 2021 e 2026, e `inf_mensal_fii_geral` passa de 36 para 37. Coalesça as colunas ao ler vários anos.
- **Linhas repetidas.** No arquivo mais recente convertido há linhas inteiramente repetidas em: `inf_mensal_fii_ativo_passivo` (2), `inf_mensal_fii_complemento` (2). Remova as duplicatas antes de contar ou somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 112 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cnpj_administrador`, `cep` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Fundos distintos informados por competência, com a última versão de cada uma.

```python
import duckdb

duckdb.sql("""
    SELECT data_referencia_documento, count(DISTINCT cnpj) AS fundos
    FROM read_parquet('lake/cvm/fii-inf-mensal/ano=2026/*__inf_mensal_fii_geral_2026.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FII/DOC/INF_MENSAL/
