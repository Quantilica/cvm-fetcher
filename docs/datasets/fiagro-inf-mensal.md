---
dataset:
  id: fiagro-inf-mensal
  fonte: cvm
  titulo: "FIAGRO: Documentos: Informe Mensal (CVM)"
  resumo: "Informe mensal dos Fundos de Investimento nas Cadeias Produtivas Agroindustriais (FIAGRO): dados gerais, cotistas, ativos, passivos, rentabilidade e demais itens do informe, por classe (133 colunas), e as subclasses de cotas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fiagro-doc-inf_mensal
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fiagro-doc-inf_mensal"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses"
  cobertura: {inicio: 2025-05, fim: em-curso}
  unidade: "o informe mensal de uma classe de cotas de FIAGRO (tabela principal) ou de uma subclasse (tabela `inf_mensal_fiagro_subclasse`)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (competência, `Data_Referencia`)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [], colunas: 138}
  unidades_de_medida:
    versao: "versão do documento"
    numero_cotistas: "cotistas"
    numero_cotistas_pessoa_natural: "cotistas"
    numero_cotistas_pessoa_juridica_nao_financeira: "cotistas"
    numero_cotistas_pessoa_juridica_financeira: "cotistas"
    numero_cotistas_investidor_nao_residente: "cotistas"
    numero_cotistas_entidade_previdencia_complementar_exceto_rpps: "cotistas"
    numero_cotistas_entidade_rpps: "cotistas"
    numero_cotistas_sociedade_seguradora_resseguradora: "cotistas"
    numero_cotistas_fundos_investimento: "cotistas"
    numero_cotistas_distribuidos_conta_ordem: "cotistas"
    numero_cotistas_outros_tipos: "cotistas"
    valor_ativo: "R$"
    valor_patrimonio_liquido: "R$"
    cotas_emitidas: "sem unidade definida pela fonte"
    valor_patrimonial_cotas: "R$"
    percentual_despesas_taxa_administracao: "%"
    percentual_despesas_taxa_gestao: "%"
    percentual_despesas_taxa_distribuicao: "%"
    valor_rentabilidade_efetiva_mes: "R$"
    valor_rentabilidade_patrimonial_mes: "R$"
    valor_dividend_yield_mes: "R$"
    percentual_amortizacao_cotas_mes: "%"
    total_necessidades_liquidez: "R$"
    valor_fundos_renda_fixa: "R$"
    valor_titulos_renda_fixa: "R$"
    total_investido: "R$"
    valor_imoveis_rurais: "R$"
    valor_participacoes_societarias: "R$"
    valor_ativos_financeiros_lato_sensu: "R$"
    valor_ativos_financeiros: "R$"
    valor_ativos_financeiros_emissao_if: "R$"
    valor_lca: "R$"
    valor_lci: "R$"
    valor_outros_ativos_emissao_if: "R$"
    valor_outros_ativos_financeiros: "R$"
    valor_valores_mobiliarios: "R$"
    valor_titulos_participacoes_societarias: "R$"
    quantidade_acoes_certificados_deposito: "ações"
    valor_outros_titulos_participacao: "R$"
    valor_titulos_divida_corporativa: "R$"
    valor_debentures: "R$"
    valor_debentures_conversiveis: "R$"
    valor_debentures_nao_conversiveis: "R$"
    valor_notas_comerciais: "R$"
    valor_notas_comerciais_curto_prazo: "R$"
    valor_notas_comerciais_longo_prazo: "R$"
    valor_outros_titulos_divida_corporativa: "R$"
    valor_titulos_credito: "R$"
    valor_cpr: "R$"
    valor_cpr_financeira: "R$"
    valor_cpr_fisica: "R$"
    valor_cdca: "R$"
    valor_cda_wa: "R$"
    valor_outros_titulos_credito_agronegocio: "R$"
    valor_titulos_credito_liquidacao_financeira: "R$"
    valor_devedor_pessoa_juridica_liquidacao_financeira: "R$"
    valor_devedor_pessoa_natural_liquidacao_financeira: "R$"
    valor_titulos_credito_liquidacao_fisica: "R$"
    valor_devedor_pessoa_juridica_liquidacao_fisica: "R$"
    valor_devedor_pessoa_natural_liquidacao_fisica: "R$"
    valor_demais_direitos_creditorios: "R$"
    valor_direitos_creditorios_agronegocio: "R$"
    valor_direitos_creditorios_imoveis_rurais: "R$"
    valor_titulos_securitizacao: "R$"
    valor_cra: "R$"
    valor_cri: "R$"
    valor_outros_titulos_securitizacao: "R$"
    quantidade_cotas_fundos_investimento: "cotas"
    valor_fif: "R$"
    valor_fidc: "R$"
    valor_fii: "R$"
    valor_fip: "R$"
    valor_fiim: "R$"
    valor_fiagro: "R$"
    valor_creditos_carbono_agronegocio: "R$"
    valor_creditos_descarbonizacao: "R$"
    valor_valores_receber: "R$"
    total_ativos_prazo_vencimento: "R$"
    valor_a_vencer: "R$"
    valor_a_vencer_ate30dias: "R$"
    valor_a_vencer_31a60dias: "R$"
    valor_a_vencer_61a90dias: "R$"
    valor_a_vencer_91a120dias: "R$"
    valor_a_vencer_121a180dias: "R$"
    valor_a_vencer_181a360dias: "R$"
    valor_a_vencer_361a720dias: "R$"
    valor_a_vencer_721a1080dias: "R$"
    valor_a_vencer_acima1080_dias: "R$"
    valor_vencidos: "R$"
    valor_vencidos_ate30dias: "R$"
    valor_vencidos_31a60dias: "R$"
    valor_vencidos_61a90dias: "R$"
    valor_vencidos_91a120dias: "R$"
    valor_vencidos_121a180dias: "R$"
    valor_vencidos_181a360dias: "R$"
    valor_vencidos_361a720dias: "R$"
    valor_vencidos_721a1080dias: "R$"
    valor_vencidos_acima1080dias: "R$"
    valor_rendimentos_distribuir: "R$"
    taxa_administracao_pagar: "%"
    taxa_gestao_pagar: "%"
    taxa_performance_pagar: "%"
    taxa_distribuicao_pagar: "%"
    valor_obrigacoes_aquisicao_ativos: "R$"
    valor_adiantamento_venda_ativos: "R$"
    valor_adiantamento_valores_receber: "R$"
    valor_instrumentos_financeiros_derivativos: "R$"
    valor_provisoes_contigencias: "R$"
    valor_outros_valores_pagar: "R$"
    total_passivo: "R$"
    numero_cotas: "cotas"
    valor_patrimonial_cota: "R$ por cota"
  dados_pessoais:
    - {coluna: email_administrador, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# FIAGRO: Documentos: Informe Mensal

## Resumo

Informe mensal dos Fundos de Investimento nas Cadeias Produtivas Agroindustriais (FIAGRO): dados gerais, cotistas, ativos, passivos, rentabilidade e demais itens do informe, por classe (133 colunas), e as subclasses de cotas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fiagro-inf-mensal` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fiagro-doc-inf_mensal |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fiagro-doc-inf_mensal |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses |
| Cobertura | 2025-05 a em-curso |
| Unidade (uma linha) | o informe mensal de uma classe de cotas de FIAGRO (tabela principal) ou de uma subclasse (tabela `inf_mensal_fiagro_subclasse`) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (competência, `Data_Referencia`) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 138 |
| Unidades de medida | `versao`: versão do documento; `numero_cotistas`: cotistas; `numero_cotistas_pessoa_natural`: cotistas; `numero_cotistas_pessoa_juridica_nao_financeira`: cotistas; `numero_cotistas_pessoa_juridica_financeira`: cotistas; `numero_cotistas_investidor_nao_residente`: cotistas; `numero_cotistas_entidade_previdencia_complementar_exceto_rpps`: cotistas; `numero_cotistas_entidade_rpps`: cotistas; `numero_cotistas_sociedade_seguradora_resseguradora`: cotistas; `numero_cotistas_fundos_investimento`: cotistas; `numero_cotistas_distribuidos_conta_ordem`: cotistas; `numero_cotistas_outros_tipos`: cotistas; `valor_ativo`: R$; `valor_patrimonio_liquido`: R$; `cotas_emitidas`: sem unidade definida pela fonte; `valor_patrimonial_cotas`: R$; `percentual_despesas_taxa_administracao`: %; `percentual_despesas_taxa_gestao`: %; `percentual_despesas_taxa_distribuicao`: %; `valor_rentabilidade_efetiva_mes`: R$; `valor_rentabilidade_patrimonial_mes`: R$; `valor_dividend_yield_mes`: R$; `percentual_amortizacao_cotas_mes`: %; `total_necessidades_liquidez`: R$; `valor_fundos_renda_fixa`: R$; `valor_titulos_renda_fixa`: R$; `total_investido`: R$; `valor_imoveis_rurais`: R$; `valor_participacoes_societarias`: R$; `valor_ativos_financeiros_lato_sensu`: R$; `valor_ativos_financeiros`: R$; `valor_ativos_financeiros_emissao_if`: R$; `valor_lca`: R$; `valor_lci`: R$; `valor_outros_ativos_emissao_if`: R$; `valor_outros_ativos_financeiros`: R$; `valor_valores_mobiliarios`: R$; `valor_titulos_participacoes_societarias`: R$; `quantidade_acoes_certificados_deposito`: ações; `valor_outros_titulos_participacao`: R$; `valor_titulos_divida_corporativa`: R$; `valor_debentures`: R$; `valor_debentures_conversiveis`: R$; `valor_debentures_nao_conversiveis`: R$; `valor_notas_comerciais`: R$; `valor_notas_comerciais_curto_prazo`: R$; `valor_notas_comerciais_longo_prazo`: R$; `valor_outros_titulos_divida_corporativa`: R$; `valor_titulos_credito`: R$; `valor_cpr`: R$; `valor_cpr_financeira`: R$; `valor_cpr_fisica`: R$; `valor_cdca`: R$; `valor_cda_wa`: R$; `valor_outros_titulos_credito_agronegocio`: R$; `valor_titulos_credito_liquidacao_financeira`: R$; `valor_devedor_pessoa_juridica_liquidacao_financeira`: R$; `valor_devedor_pessoa_natural_liquidacao_financeira`: R$; `valor_titulos_credito_liquidacao_fisica`: R$; `valor_devedor_pessoa_juridica_liquidacao_fisica`: R$; `valor_devedor_pessoa_natural_liquidacao_fisica`: R$; `valor_demais_direitos_creditorios`: R$; `valor_direitos_creditorios_agronegocio`: R$; `valor_direitos_creditorios_imoveis_rurais`: R$; `valor_titulos_securitizacao`: R$; `valor_cra`: R$; `valor_cri`: R$; `valor_outros_titulos_securitizacao`: R$; `quantidade_cotas_fundos_investimento`: cotas; `valor_fif`: R$; `valor_fidc`: R$; `valor_fii`: R$; `valor_fip`: R$; `valor_fiim`: R$; `valor_fiagro`: R$; `valor_creditos_carbono_agronegocio`: R$; `valor_creditos_descarbonizacao`: R$; `valor_valores_receber`: R$; `total_ativos_prazo_vencimento`: R$; `valor_a_vencer`: R$; `valor_a_vencer_ate30dias`: R$; `valor_a_vencer_31a60dias`: R$; `valor_a_vencer_61a90dias`: R$; `valor_a_vencer_91a120dias`: R$; `valor_a_vencer_121a180dias`: R$; `valor_a_vencer_181a360dias`: R$; `valor_a_vencer_361a720dias`: R$; `valor_a_vencer_721a1080dias`: R$; `valor_a_vencer_acima1080_dias`: R$; `valor_vencidos`: R$; `valor_vencidos_ate30dias`: R$; `valor_vencidos_31a60dias`: R$; `valor_vencidos_61a90dias`: R$; `valor_vencidos_91a120dias`: R$; `valor_vencidos_121a180dias`: R$; `valor_vencidos_181a360dias`: R$; `valor_vencidos_361a720dias`: R$; `valor_vencidos_721a1080dias`: R$; `valor_vencidos_acima1080dias`: R$; `valor_rendimentos_distribuir`: R$; `taxa_administracao_pagar`: %; `taxa_gestao_pagar`: %; `taxa_performance_pagar`: %; `taxa_distribuicao_pagar`: %; `valor_obrigacoes_aquisicao_ativos`: R$; `valor_adiantamento_venda_ativos`: R$; `valor_adiantamento_valores_receber`: R$; `valor_instrumentos_financeiros_derivativos`: R$; `valor_provisoes_contigencias`: R$; `valor_outros_valores_pagar`: R$; `total_passivo`: R$; `numero_cotas`: cotas; `valor_patrimonial_cota`: R$ por cota |
| Dados pessoais | `email_administrador` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fiagro-doc-inf_mensal). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIAGRO/DOC/INF_MENSAL/DADOS/`.
- O catálogo do fetcher lista 19 arquivo(s): de `inf_mensal_fiagro_202505.zip` a `inf_mensal_fiagro_202611.zip`.
- Em 2026-11-16 conferimos 6 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2025-05, 2026-02, 2026-10).
- No bruto, o arquivo fica em `fiagro-inf-mensal/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe mensal de uma classe de cotas de FIAGRO (tabela principal) ou de uma subclasse (tabela `inf_mensal_fiagro_subclasse`).
- Particionado por `ano` e `mes`; o catálogo cobre 2025-05 a 2026-11, e conferimos as amostras 2025-05, 2026-02, 2026-10.
- Os FIAGRO entraram no informe mensal em 2025-05: o arquivo de 2025-05 tem 3 classes, o de 2026-02 tem 226 e o de 2026-10 tem 317 linhas para 315 CNPJ (mais 721 linhas de subclasses). `versao` numera as reapresentações.
- Este dataset reúne 2 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `inf_mensal_fiagro` | 133 | 317 | `cnpj_classe`, `data_registro` | o informe por classe: dados gerais, cotistas por tipo, ativos, passivos, liquidez e rentabilidade |
| `inf_mensal_fiagro_subclasse` | 6 | 721 | não determinada | o valor patrimonial da cota por subclasse, com o nome da classe e da subclasse |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj_classe` | `CNPJ_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj classe. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2025-05 a 2026-11 |
| `nome_classe` | `Nome_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome classe. | — | 2025-05 a 2026-11 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2025-05 a 2026-11 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. Só na tabela inf_mensal_fiagro. | versão do documento | 2025-05 a 2026-11 |
| `classe_unica` | `Classe_Unica` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: classe unica. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `cnpj_administrador` | `CNPJ_Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj administrador. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela inf_mensal_fiagro. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2025-05 a 2026-11 |
| `nome_administrador` | `Nome_Administrador` | texto | Nome do administrador. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `data_registro` | `Data_Registro` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data registro. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `publico_alvo` | `Publico_Alvo` | texto | Público-alvo. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `codigo_isin` | `Codigo_ISIN` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo isin. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `cotistas_vinculo_familiar` | `Cotistas_Vinculo_Familiar` | lógico | Indica se os cotistas possuem vínculo familiar ou societário familiar. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `regra_anexo` | `Regra_Anexo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: regra anexo. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `classificacao_autorregulada` | `Classificacao_Autorregulada` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: classificacao autorregulada. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `prazo_duracao` | `Prazo_Duracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: prazo duracao. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `encerramento_exercicio_social` | `Encerramento_Exercicio_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: encerramento exercicio social. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `mercado_negociacao` | `Mercado_Negociacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado negociacao. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `entidade_administradora` | `Entidade_Administradora` | texto | Entidade administradora. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `email_administrador` | `Email_Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: email administrador. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `servico_atendimento_cotista` | `Servico_Atendimento_Cotista` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: servico atendimento cotista. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `site` | `Site` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: site. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `nome_gestor` | `Nome_Gestor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome gestor. Só na tabela inf_mensal_fiagro. | — | 2025-05 a 2026-11 |
| `cnpj_gestor` | `CNPJ_Gestor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj gestor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela inf_mensal_fiagro. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2025-05 a 2026-11 |
| `numero_cotistas` | `Numero_Cotistas` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_pessoa_natural` | `Numero_Cotistas_Pessoa_Natural` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas pessoa natural. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_pessoa_juridica_nao_financeira` | `Numero_Cotistas_Pessoa_Juridica_Nao_Financeira` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas pessoa juridica nao financeira. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_pessoa_juridica_financeira` | `Numero_Cotistas_Pessoa_Juridica_Financeira` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas pessoa juridica financeira. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_investidor_nao_residente` | `Numero_Cotistas_Investidor_Nao_Residente` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas investidor nao residente. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_entidade_previdencia_complementar_exceto_rpps` | `Numero_Cotistas_Entidade_Previdencia_Complementar_Exceto_RPPS` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas entidade previdencia complementar exceto rpps. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_entidade_rpps` | `Numero_Cotistas_Entidade_RPPS` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas entidade rpps. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_sociedade_seguradora_resseguradora` | `Numero_Cotistas_Sociedade_Seguradora_Resseguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas sociedade seguradora resseguradora. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_fundos_investimento` | `Numero_Cotistas_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas fundos investimento. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_distribuidos_conta_ordem` | `Numero_Cotistas_Distribuidos_Conta_Ordem` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas distribuidos conta ordem. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `numero_cotistas_outros_tipos` | `Numero_Cotistas_Outros_Tipos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotistas outros tipos. Só na tabela inf_mensal_fiagro. | cotistas | 2025-05 a 2026-11 |
| `valor_ativo` | `Valor_Ativo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor ativo. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_patrimonio_liquido` | `Patrimonio_Liquido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: patrimonio liquido. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `cotas_emitidas` | `Cotas_Emitidas` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: cotas emitidas. Só na tabela inf_mensal_fiagro. | sem unidade definida pela fonte | 2025-05 a 2026-11 |
| `valor_patrimonial_cotas` | `Valor_Patrimonial_Cotas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor patrimonial cotas. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `percentual_despesas_taxa_administracao` | `Percentual_Despesas_Taxa_Administracao` | número | Percentual de despesas com a taxa de administração em relação ao patrimônio líquido do mês. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `percentual_despesas_taxa_gestao` | `Percentual_Despesas_Taxa_Gestao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual despesas taxa gestao. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `percentual_despesas_taxa_distribuicao` | `Percentual_Despesas_Taxa_Distribuicao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual despesas taxa distribuicao. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `valor_rentabilidade_efetiva_mes` | `Rentabilidade_Efetiva_Mes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rentabilidade efetiva mes. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_rentabilidade_patrimonial_mes` | `Rentabilidade_Patrimonial_Mes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rentabilidade patrimonial mes. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_dividend_yield_mes` | `Dividend_Yield_Mes` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: dividend yield mes. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `percentual_amortizacao_cotas_mes` | `Percentual_Amortizacao_Cotas_Mes` | número | Percentual de amortizações de cotas do Mês de Referência. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `total_necessidades_liquidez` | `Total_Necessidades_Liquidez` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total necessidades liquidez. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_fundos_renda_fixa` | `Fundos_Renda_Fixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fundos renda fixa. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_renda_fixa` | `Titulos_Renda_Fixa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos renda fixa. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `total_investido` | `Total_Investido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total investido. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_imoveis_rurais` | `Imoveis_Rurais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: imoveis rurais. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_participacoes_societarias` | `Participacoes_Societarias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: participacoes societarias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_ativos_financeiros_lato_sensu` | `Ativos_Financeiros_Lato_Sensu` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativos financeiros lato sensu. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_ativos_financeiros` | `Ativos_Financeiros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativos financeiros. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_ativos_financeiros_emissao_if` | `Ativos_Financeiros_Emissao_IF` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: ativos financeiros emissao if. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_lca` | `LCA` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: lca. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_lci` | `LCI` | decimal | Letras de Crédito Imobiliário. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_outros_ativos_emissao_if` | `Outros_Ativos_Emissao_IF` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros ativos emissao if. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_outros_ativos_financeiros` | `Outros_Ativos_Financeiros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros ativos financeiros. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_valores_mobiliarios` | `Valores_Mobiliarios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valores mobiliarios. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_participacoes_societarias` | `Titulos_Participacoes_Societarias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos participacoes societarias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `quantidade_acoes_certificados_deposito` | `Acoes_Certificados_Deposito` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: acoes certificados deposito. Só na tabela inf_mensal_fiagro. | ações | 2025-05 a 2026-11 |
| `valor_outros_titulos_participacao` | `Outros_Titulos_Participacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros titulos participacao. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_divida_corporativa` | `Titulos_Divida_Corporativa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos divida corporativa. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_debentures` | `Debentures` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: debentures. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_debentures_conversiveis` | `Debentures_Conversiveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: debentures conversiveis. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_debentures_nao_conversiveis` | `Debentures_Nao_Conversiveis` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: debentures nao conversiveis. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_notas_comerciais` | `Notas_Comerciais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: notas comerciais. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_notas_comerciais_curto_prazo` | `Notas_Comerciais_Curto_Prazo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: notas comerciais curto prazo. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_notas_comerciais_longo_prazo` | `Notas_Comerciais_Longo_Prazo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: notas comerciais longo prazo. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_outros_titulos_divida_corporativa` | `Outros_Titulos_Divida_Corporativa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros titulos divida corporativa. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_credito` | `Valor_Titulos_Credito` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor titulos credito. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cpr` | `CPR` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cpr. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cpr_financeira` | `CPR_Financeira` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cpr financeira. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cpr_fisica` | `CPR_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cpr fisica. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cdca` | `CDCA` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cdca. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cda_wa` | `CDA_WA` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cda wa. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_outros_titulos_credito_agronegocio` | `Outros_Titulos_Credito_Agronegocio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros titulos credito agronegocio. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_credito_liquidacao_financeira` | `Titulos_Credito_Liquidacao_Financeira` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos credito liquidacao financeira. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_devedor_pessoa_juridica_liquidacao_financeira` | `Devedor_Pessoa_Juridica_Liquidacao_Financeira` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: devedor pessoa juridica liquidacao financeira. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_devedor_pessoa_natural_liquidacao_financeira` | `Devedor_Pessoa_Natural_Liquidacao_Financeira` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: devedor pessoa natural liquidacao financeira. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_credito_liquidacao_fisica` | `Titulos_Credito_Liquidacao_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos credito liquidacao fisica. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_devedor_pessoa_juridica_liquidacao_fisica` | `Devedor_Pessoa_Juridica_Liquidacao_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: devedor pessoa juridica liquidacao fisica. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_devedor_pessoa_natural_liquidacao_fisica` | `Devedor_Pessoa_Natural_Liquidacao_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: devedor pessoa natural liquidacao fisica. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_demais_direitos_creditorios` | `Demais_Direitos_Creditorios` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: demais direitos creditorios. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_direitos_creditorios_agronegocio` | `Direitos_Creditorios_Agronegocio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: direitos creditorios agronegocio. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_direitos_creditorios_imoveis_rurais` | `Direitos_Creditorios_Imoveis_Rurais` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: direitos creditorios imoveis rurais. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_titulos_securitizacao` | `Titulos_Securitizacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: titulos securitizacao. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cra` | `CRA` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cra. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_cri` | `CRI` | decimal | Certificado de Recebíveis Imobiliários. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_outros_titulos_securitizacao` | `Outros_Titulos_Securitizacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros titulos securitizacao. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `quantidade_cotas_fundos_investimento` | `Cotas_Fundos_Investimento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: cotas fundos investimento. Só na tabela inf_mensal_fiagro. | cotas | 2025-05 a 2026-11 |
| `valor_fif` | `FIF` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fif. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_fidc` | `FIDC` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fidc. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_fii` | `FII` | decimal | Fundo de Investimento Imobiliário. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_fip` | `FIP` | decimal | Fundo de Investimento em Participações. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_fiim` | `FIIM` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fiim. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_fiagro` | `FIAGRO` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: fiagro. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_creditos_carbono_agronegocio` | `Creditos_Carbono_Agronegocio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos carbono agronegocio. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_creditos_descarbonizacao` | `Creditos_Descarbonizacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: creditos descarbonizacao. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_valores_receber` | `Valores_Receber` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valores receber. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `total_ativos_prazo_vencimento` | `Total_Ativos_Prazo_Vencimento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total ativos prazo vencimento. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer` | `A_Vencer` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_ate30dias` | `A_Vencer_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer ate30dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_31a60dias` | `A_Vencer_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 31a60dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_61a90dias` | `A_Vencer_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 61a90dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_91a120dias` | `A_Vencer_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 91a120dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_121a180dias` | `A_Vencer_121a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 121a180dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_181a360dias` | `A_Vencer_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 181a360dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_361a720dias` | `A_Vencer_361a720Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 361a720dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_721a1080dias` | `A_Vencer_721a1080Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer 721a1080dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_a_vencer_acima1080_dias` | `A_Vencer_Acima1080_Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: a vencer acima1080 dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos` | `Vencidos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_ate30dias` | `Vencidos_Ate30Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos ate30dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_31a60dias` | `Vencidos_31a60Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 31a60dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_61a90dias` | `Vencidos_61a90Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 61a90dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_91a120dias` | `Vencidos_91a120Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 91a120dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_121a180dias` | `Vencidos_121a180Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 121a180dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_181a360dias` | `Vencidos_181a360Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 181a360dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_361a720dias` | `Vencidos_361a720Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 361a720dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_721a1080dias` | `Vencidos_721a1080Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos 721a1080dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_vencidos_acima1080dias` | `Vencidos_Acima1080Dias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: vencidos acima1080dias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_rendimentos_distribuir` | `Rendimentos_Distribuir` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: rendimentos distribuir. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `taxa_administracao_pagar` | `Taxa_Administracao_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa administracao pagar. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `taxa_gestao_pagar` | `Taxa_Gestao_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa gestao pagar. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `taxa_performance_pagar` | `Taxa_Performance_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa performance pagar. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `taxa_distribuicao_pagar` | `Taxa_Distribuicao_Pagar` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa distribuicao pagar. Só na tabela inf_mensal_fiagro. | % | 2025-05 a 2026-11 |
| `valor_obrigacoes_aquisicao_ativos` | `Obrigacoes_Aquisicao_Ativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: obrigacoes aquisicao ativos. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_adiantamento_venda_ativos` | `Adiantamento_Venda_Ativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: adiantamento venda ativos. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_adiantamento_valores_receber` | `Adiantamento_Valores_Receber` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: adiantamento valores receber. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_instrumentos_financeiros_derivativos` | `Instrumentos_Financeiros_Derivativos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: instrumentos financeiros derivativos. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_provisoes_contigencias` | `Provisoes_Contigencias` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: provisoes contigencias. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `valor_outros_valores_pagar` | `Outros_Valores_Pagar` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: outros valores pagar. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `total_passivo` | `Total_Passivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: total passivo. Só na tabela inf_mensal_fiagro. | R$ | 2025-05 a 2026-11 |
| `nome_subclasse` | `Nome_Subclasse` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome subclasse. Só na tabela inf_mensal_fiagro_subclasse. | — | 2025-05 a 2026-11 |
| `numero_cotas` | `Numero_Cotas` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero cotas. Só na tabela inf_mensal_fiagro_subclasse. | cotas | 2025-05 a 2026-11 |
| `valor_patrimonial_cota` | `Valor_Patrimonial_Cota` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor patrimonial cota. Só na tabela inf_mensal_fiagro_subclasse. | R$ por cota | 2025-05 a 2026-11 |

## No lake
- Dataset `cvm/fiagro-inf-mensal`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fiagro-inf-mensal.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Classe` vira `cnpj_classe`, `Nome_Classe` vira `nome_classe`, `Data_Referencia` vira `data_referencia_documento`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 136 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fiagro-inf-mensal.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **CNPJ sem máscara.** `cnpj_classe`, `cnpj_administrador` e `cnpj_gestor` já vinham sem máscara; o contrato mantém os 14 dígitos (zero à esquerda reposto, se faltar).
- **Reapresentações.** Uma classe pode ter mais de uma linha na mesma competência (`versao`, `data_entrega`); escolha a maior `versao` antes de somar.
- **Texto com espaços nas pontas.** `nome_gestor` traz espaços no início ou no fim de alguns valores; aplique `trim` antes de agrupar.
- **Competência como data do primeiro dia do mês.** `data_referencia_documento` vem como `AAAA-MM-01` (por exemplo, 2026-10-01 no arquivo de 2026-10), não como o último dia do mês.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 136 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj_classe`, `cnpj_administrador`, `cnpj_gestor` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Classes de valor_fiagro informadas por mês, só a última versão de cada classe e competência.

```python
import duckdb

duckdb.sql("""
    SELECT ano, mes, count(DISTINCT cnpj_classe) AS classes
    FROM read_parquet('lake/cvm/fiagro-inf-mensal/**/inf_mensal_fiagro_20*__inf_mensal_fiagro_20*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fiagro-doc-inf_mensal
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIAGRO/DOC/INF_MENSAL/
