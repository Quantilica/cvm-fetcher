---
dataset:
  id: fii-inf-anual
  fonte: cvm
  titulo: "FII: Documentos: Informe Anual Estruturado (CVM)"
  resumo: "Informe anual estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, administração, prestadores de serviço, diretores, representantes de cotistas, distribuição de cotistas, ativos e processos, em 13 tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fii-doc-inf_anual
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_anual"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização semanal para os últimos cinco anos"
  cobertura: {inicio: 2016, fim: em-curso}
  unidade: "o informe anual de um FII (nas tabelas gerais); um item do informe (diretor, representante, ativo, prestador, processo) nas demais"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (arquivo por ano de referência)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 176}
  unidades_de_medida:
    versao: "versão do documento"
    valor_pago_ano_referencia: "R$"
    percentual_patrimonio_contabil: "%"
    percentual_patrimonio_valor_mercado: "%"
    quantidade_cotas_fii_detidas: "cotas"
    quantidade_cotas_fii_compradas: "cotas"
    quantidade_cotas_fii_vendidas: "cotas"
    valor_envolvido: "R$"
    valor: "R$"
    percentual_valorizacao_desvalorizacao: "%"
    numero_cotistas_faixa_ate_5: "cotistas"
    numero_cotas_detidas_faixa_ate_5: "cotas"
    percentual_cotas_detidas_faixa_ate_5: "%"
    percentual_detido_pessoa_fisica_faixa_ate_5: "%"
    percentual_detido_pessoa_juridica_faixa_ate_5: "%"
    numero_cotistas_faixa_5a10: "cotistas"
    numero_cotas_detidas_faixa_5a10: "cotas"
    percentual_cotas_detidas_faixa_5a10: "%"
    percentual_detido_pessoa_fisica_faixa_5a10: "%"
    percentual_detido_pessoa_juridica_faixa_5a10: "%"
    numero_cotistas_faixa_10a15: "cotistas"
    numero_cotas_detidas_faixa_10a15: "cotas"
    percentual_cotas_detidas_faixa_10a15: "%"
    percentual_detido_pessoa_fisica_faixa_10a15: "%"
    percentual_detido_pessoa_juridica_faixa_10a15: "%"
    numero_cotistas_faixa_15a20: "cotistas"
    numero_cotas_detidas_faixa_15a20: "cotas"
    percentual_cotas_detidas_faixa_15a20: "%"
    percentual_detido_pessoa_fisica_faixa_15a20: "%"
    percentual_detido_pessoa_juridica_faixa_15a20: "%"
    numero_cotistas_faixa_20a30: "cotistas"
    numero_cotas_detidas_faixa_20a30: "cotas"
    percentual_cotas_detidas_faixa_20a30: "%"
    percentual_detido_pessoa_fisica_faixa_20a30: "%"
    percentual_detido_pessoa_juridica_faixa_20a30: "%"
    numero_cotistas_faixa_30a40: "cotistas"
    numero_cotas_detidas_faixa_30a40: "cotas"
    percentual_cotas_detidas_faixa_30a40: "%"
    percentual_detido_pessoa_fisica_faixa_30a40: "%"
    percentual_detido_pessoa_juridica_faixa_30a40: "%"
    numero_cotistas_faixa_40a50: "cotistas"
    numero_cotas_detidas_faixa_40a50: "cotas"
    percentual_cotas_detidas_faixa_40a50: "%"
    percentual_detido_pessoa_fisica_faixa_40a50: "%"
    percentual_detido_pessoa_juridica_faixa_40a50: "%"
    numero_cotistas_faixa_acima_50: "cotistas"
    numero_cotas_detidas_faixa_acima_50: "cotas"
    percentual_cotas_detidas_faixa_acima_50: "%"
    percentual_detido_pessoa_fisica_faixa_acima_50: "%"
    percentual_detido_pessoa_juridica_faixa_acima_50: "%"
    quantidade_cotas_emitidas: "cotas"
    valor_causa: "R$"
    idade: "ano"
  dados_pessoais:
    - {coluna: nome_diretor_responsavel, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: nome_diretor_representante, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: nome_representante, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: endereco_gestor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_gestor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_custodiante, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_custodiante, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_auditor_independente, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_auditor_independente, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_formador_mercado, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_formador_mercado, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_distribuidor_cotas, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_distribuidor_cotas, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_consultor_especializado, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_consultor_especializado, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_empresa_locacao, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_empresa_locacao, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_fisico_documentos_assembleia_geral, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco_eletronico_documentos_assembleia_geral, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: bairro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone1, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone2, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone3, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: endereco, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# FII: Documentos: Informe Anual Estruturado

## Resumo

Informe anual estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, administração, prestadores de serviço, diretores, representantes de cotistas, distribuição de cotistas, ativos e processos, em 13 tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fii-inf-anual` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fii-doc-inf_anual |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_anual |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização semanal para os últimos cinco anos |
| Cobertura | 2016 a em-curso |
| Unidade (uma linha) | o informe anual de um FII (nas tabelas gerais); um item do informe (diretor, representante, ativo, prestador, processo) nas demais |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (arquivo por ano de referência) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 176 |
| Unidades de medida | `versao`: versão do documento; `valor_pago_ano_referencia`: R$; `percentual_patrimonio_contabil`: %; `percentual_patrimonio_valor_mercado`: %; `quantidade_cotas_fii_detidas`: cotas; `quantidade_cotas_fii_compradas`: cotas; `quantidade_cotas_fii_vendidas`: cotas; `valor_envolvido`: R$; `valor`: R$; `percentual_valorizacao_desvalorizacao`: %; `numero_cotistas_faixa_ate_5`: cotistas; `numero_cotas_detidas_faixa_ate_5`: cotas; `percentual_cotas_detidas_faixa_ate_5`: %; `percentual_detido_pessoa_fisica_faixa_ate_5`: %; `percentual_detido_pessoa_juridica_faixa_ate_5`: %; `numero_cotistas_faixa_5a10`: cotistas; `numero_cotas_detidas_faixa_5a10`: cotas; `percentual_cotas_detidas_faixa_5a10`: %; `percentual_detido_pessoa_fisica_faixa_5a10`: %; `percentual_detido_pessoa_juridica_faixa_5a10`: %; `numero_cotistas_faixa_10a15`: cotistas; `numero_cotas_detidas_faixa_10a15`: cotas; `percentual_cotas_detidas_faixa_10a15`: %; `percentual_detido_pessoa_fisica_faixa_10a15`: %; `percentual_detido_pessoa_juridica_faixa_10a15`: %; `numero_cotistas_faixa_15a20`: cotistas; `numero_cotas_detidas_faixa_15a20`: cotas; `percentual_cotas_detidas_faixa_15a20`: %; `percentual_detido_pessoa_fisica_faixa_15a20`: %; `percentual_detido_pessoa_juridica_faixa_15a20`: %; `numero_cotistas_faixa_20a30`: cotistas; `numero_cotas_detidas_faixa_20a30`: cotas; `percentual_cotas_detidas_faixa_20a30`: %; `percentual_detido_pessoa_fisica_faixa_20a30`: %; `percentual_detido_pessoa_juridica_faixa_20a30`: %; `numero_cotistas_faixa_30a40`: cotistas; `numero_cotas_detidas_faixa_30a40`: cotas; `percentual_cotas_detidas_faixa_30a40`: %; `percentual_detido_pessoa_fisica_faixa_30a40`: %; `percentual_detido_pessoa_juridica_faixa_30a40`: %; `numero_cotistas_faixa_40a50`: cotistas; `numero_cotas_detidas_faixa_40a50`: cotas; `percentual_cotas_detidas_faixa_40a50`: %; `percentual_detido_pessoa_fisica_faixa_40a50`: %; `percentual_detido_pessoa_juridica_faixa_40a50`: %; `numero_cotistas_faixa_acima_50`: cotistas; `numero_cotas_detidas_faixa_acima_50`: cotas; `percentual_cotas_detidas_faixa_acima_50`: %; `percentual_detido_pessoa_fisica_faixa_acima_50`: %; `percentual_detido_pessoa_juridica_faixa_acima_50`: %; `quantidade_cotas_emitidas`: cotas; `valor_causa`: R$; `idade`: ano |
| Dados pessoais | `nome_diretor_responsavel` (nome de pessoa física (diretor, responsável ou representante)); `nome_diretor_representante` (nome de pessoa física (diretor, responsável ou representante)); `nome_representante` (nome de pessoa física (diretor, responsável ou representante)); `endereco_gestor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_gestor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_custodiante` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_custodiante` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_auditor_independente` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_auditor_independente` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_formador_mercado` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_formador_mercado` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_distribuidor_cotas` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_distribuidor_cotas` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_consultor_especializado` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_consultor_especializado` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_empresa_locacao` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_empresa_locacao` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_fisico_documentos_assembleia_geral` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco_eletronico_documentos_assembleia_geral` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone1` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone2` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone3` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `endereco` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fii-doc-inf_anual). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FII/DOC/INF_ANUAL/DADOS/`.
- O catálogo do fetcher lista 11 arquivo(s): de `inf_anual_fii_2016.zip` a `inf_anual_fii_2026.zip`.
- Em 2026-11-16 conferimos 36 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2016, 2021, 2026).
- No bruto, o arquivo fica em `fii-inf-anual/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe anual de um FII (nas tabelas gerais); um item do informe (diretor, representante, ativo, prestador, processo) nas demais.
- Particionado por `ano`; o catálogo cobre 2016 a 2026, e conferimos as amostras 2016, 2021, 2026.
- O arquivo de 2026 tem 416 informes em `inf_anual_fii_geral` (um por fundo, `cnpj` único), o de 2021 tem 660 e o de 2016 tem 260; as tabelas `ativo_*`, `processo*` e `experiencia_profissional` têm várias linhas por fundo (26.835 em `ativo_transacao`, no arquivo de 2026).
- Este dataset reúne 13 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `inf_anual_fii_ativo_adquirido` | 8 | 4.908 | não determinada | ativos adquiridos |
| `inf_anual_fii_ativo_transacao` | 10 | 26.835 | não determinada | transações com ativos |
| `inf_anual_fii_ativo_valor_contabil` | 8 | 8.722 | não determinada | valor contábil dos ativos |
| `inf_anual_fii_complemento` | 53 | 660 | `cnpj` | gestor, custodiante, auditor, formador de mercado e demais prestadores, com CNPJ, endereço e telefone (53 colunas) |
| `inf_anual_fii_diretor_responsavel` | 16 | 660 | `cnpj` | diretor responsável (nome, CPF, e-mail e cotas detidas) |
| `inf_anual_fii_distribuicao_cotistas` | 44 | 660 | `cnpj` | distribuição de cotistas por faixa de cotas e por tipo de cotista |
| `inf_anual_fii_experiencia_profissional` | 10 | 1.202 | `cnpj`, `periodo` | experiência profissional do diretor |
| `inf_anual_fii_geral` | 39 | 660 | `cnpj` | dados gerais do fundo e do administrador |
| `inf_anual_fii_prestador_servico` | 8 | 86 | `cnpj` | prestadores de serviço |
| `inf_anual_fii_processo` | 13 | 558 | não determinada | processos judiciais e administrativos |
| `inf_anual_fii_processo_semelhante` | 7 | 178 | não determinada | processos semelhantes |
| `inf_anual_fii_representante_cotista` | 21 | 25 | `cnpj`, `cpf` | representante de cotistas (nome, CPF, e-mail) |
| `inf_anual_fii_representante_cotista_fundo` | 8 | 30 | não determinada | fundos em que o representante atua |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_Fundo` / `CNPJ_Fundo_Classe` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_Fundo (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_Fundo_Classe (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2016 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2016 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2016 a 2026 |
| `email` | `Email` | texto | Endereço de e-mail. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_geral, inf_anual_fii_representante_cotista. | — | 2016 a 2026 |
| `nome_ativo` | `Nome_Ativo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome ativo. Só nas tabelas inf_anual_fii_ativo_adquirido, inf_anual_fii_ativo_valor_contabil. | — | 2016 a 2026 |
| `valor_pago_ano_referencia` | `Valor_Pago_Ano_Referencia` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor pago ano referencia. Só nas tabelas inf_anual_fii_complemento, inf_anual_fii_representante_cotista. | R$ | 2016 a 2026 |
| `percentual_patrimonio_contabil` | `Percentual_Patrimonio_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual patrimonio contabil. Só nas tabelas inf_anual_fii_complemento, inf_anual_fii_representante_cotista. | % | 2016 a 2026 |
| `percentual_patrimonio_valor_mercado` | `Percentual_Patrimonio_Valor_Mercado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual patrimonio valor mercado. Só nas tabelas inf_anual_fii_complemento, inf_anual_fii_representante_cotista. | % | 2016 a 2026 |
| `idade` | `Idade` | inteiro | Idade. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. A fonte traz o número, às vezes seguido de `anos` (`41 anos`, `40 Anos`, `43 ANOS`), e o sufixo é removido; `N/A` e `-` (idade não informada) viram nulo. | ano | 2016 a 2026 |
| `cpf` | `CPF` | texto | Cadastro de Pessoas Físicas. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | — | 2016 a 2026 |
| `profissao` | `Profissao` | texto | Profissão. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | — | 2016 a 2026 |
| `formacao_academica` | `Formacao_Academica` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: formacao academica. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | — | 2016 a 2026 |
| `quantidade_cotas_fii_detidas` | `Quantidade_Cotas_FII_Detidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade cotas fii detidas. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | cotas | 2016 a 2026 |
| `quantidade_cotas_fii_compradas` | `Quantidade_Cotas_FII_Compradas` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade cotas fii compradas. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | cotas | 2016 a 2026 |
| `quantidade_cotas_fii_vendidas` | `Quantidade_Cotas_FII_Vendidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade cotas fii vendidas. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | cotas | 2016 a 2026 |
| `condenacao_criminal` | `Condenacao_Criminal` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: condenacao criminal. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | — | 2016 a 2026 |
| `condenacao_processo_cvm` | `Condenacao_Processo_CVM` | texto | Condenação em processo administrativo da CVM. Só nas tabelas inf_anual_fii_diretor_responsavel, inf_anual_fii_representante_cotista. | — | 2016 a 2026 |
| `nome_fundo_classe` | `Nome_Fundo` / `Nome_Fundo_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome fundo. Só nas tabelas inf_anual_fii_geral, inf_anual_fii_representante_cotista_fundo. | — | 2016 a 2026 |
| `numero_processo` | `Numero_Processo` | texto | Número do Processo Administrativo. Só nas tabelas inf_anual_fii_processo, inf_anual_fii_processo_semelhante. | — | 2016 a 2026 |
| `nome_representante` | `Nome_Representante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome representante. Só nas tabelas inf_anual_fii_representante_cotista, inf_anual_fii_representante_cotista_fundo. | — | 2016 a 2026 |
| `data_eleicao` | `Data_Eleicao` | data | Data da eleição. Só nas tabelas inf_anual_fii_representante_cotista, inf_anual_fii_representante_cotista_fundo. | — | 2016 a 2026 |
| `termino_mandato` | `Termino_Mandato` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: termino mandato. Só nas tabelas inf_anual_fii_representante_cotista, inf_anual_fii_representante_cotista_fundo. | — | 2016 a 2026 |
| `objetivos` | `Objetivos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: objetivos. Só na tabela inf_anual_fii_ativo_adquirido. | — | 2016 a 2026 |
| `montante_investido` | `Montante_Investido` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: montante investido. Só na tabela inf_anual_fii_ativo_adquirido. | — | 2016 a 2026 |
| `origem_recursos` | `Origem_Recursos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: origem recursos. Só na tabela inf_anual_fii_ativo_adquirido. | — | 2016 a 2026 |
| `ativo_negociado` | `Ativo_Negociado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo negociado. Só na tabela inf_anual_fii_ativo_transacao. | — | 2016 a 2026 |
| `natureza_transacao` | `Natureza_Transacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: natureza transacao. Só na tabela inf_anual_fii_ativo_transacao. | — | 2016 a 2026 |
| `data_transacao` | `Data_Transacao` | data | Data da transação. Só na tabela inf_anual_fii_ativo_transacao. | — | 2016 a 2026 |
| `valor_envolvido` | `Valor_Envolvido` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor envolvido. Só na tabela inf_anual_fii_ativo_transacao. | R$ | 2016 a 2026 |
| `data_assembleia` | `Data_Assembleia` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data assembleia. Só na tabela inf_anual_fii_ativo_transacao. | — | 2016 a 2026 |
| `contraparte` | `Contraparte` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: contraparte. Só na tabela inf_anual_fii_ativo_transacao. | — | 2016 a 2026 |
| `valor` | `Valor` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: valor. Só na tabela inf_anual_fii_ativo_valor_contabil. | R$ | 2016 a 2026 |
| `valor_justo` | `Valor_Justo` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: valor justo. Só na tabela inf_anual_fii_ativo_valor_contabil. `S` é verdadeiro e `N`, falso. | — | 2016 a 2026 |
| `percentual_valorizacao_desvalorizacao` | `Percentual_Valorizacao_Desvalorizacao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual valorizacao desvalorizacao. Só na tabela inf_anual_fii_ativo_valor_contabil. | % | 2016 a 2026 |
| `nome_gestor` | `Nome_Gestor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome gestor. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_gestor` | `CNPJ_Gestor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj gestor. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_gestor` | `Endereco_Gestor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco gestor. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_gestor` | `Telefone_Gestor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone gestor. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_custodiante` | `Nome_Custodiante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome custodiante. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_custodiante` | `CNPJ_Custodiante` | texto | CNPJ do Custodiante. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_custodiante` | `Endereco_Custodiante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco custodiante. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_custodiante` | `Telefone_Custodiante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone custodiante. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_auditor_independente` | `Nome_Auditor_Independente` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome auditor independente. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_auditor_independente` | `CNPJ_Auditor_Independente` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj auditor independente. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_auditor_independente` | `Endereco_Auditor_Independente` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco auditor independente. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_auditor_independente` | `Telefone_Auditor_Independente` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone auditor independente. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_formador_mercado` | `Nome_Formador_Mercado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome formador mercado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_formador_mercado` | `CNPJ_Formador_Mercado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj formador mercado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_formador_mercado` | `Endereco_Formador_Mercado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco formador mercado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_formador_mercado` | `Telefone_Formador_Mercado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone formador mercado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_distribuidor_cotas` | `Nome_Distribuidor_Cotas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome distribuidor cotas. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_distribuidor_cotas` | `CNPJ_Distribuidor_Cotas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj distribuidor cotas. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_distribuidor_cotas` | `Endereco_Distribuidor_Cotas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco distribuidor cotas. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_distribuidor_cotas` | `Telefone_Distribuidor_Cotas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone distribuidor cotas. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_consultor_especializado` | `Nome_Consultor_Especializado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome consultor especializado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_consultor_especializado` | `CNPJ_Consultor_Especializado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj consultor especializado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_consultor_especializado` | `Endereco_Consultor_Especializado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco consultor especializado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_consultor_especializado` | `Telefone_Consultor_Especializado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone consultor especializado. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_empresa_locacao` | `Nome_Empresa_Locacao` | texto | Nome da Empresa Especializada para administrar as locações. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `cnpj_empresa_locacao` | `CNPJ_Empresa_Locacao` | texto | CNPJ da Empresa Especializada para administrar as locações. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_empresa_locacao` | `Endereco_Empresa_Locacao` | texto | Endereço da Empresa Especializada para administrar as locações. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `telefone_empresa_locacao` | `Telefone_Empresa_Locacao` | texto | Telefone da Empresa Especializada para administrar as locações. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `programa_investimentos_exercicio_seguinte` | `Programa_Investimentos_Exercicio_Seguinte` | texto | Programa de investimentos para os exercícios seguintes. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `resultado_exercicio_findo` | `Resultado_Exercicio_Findo` | texto | Análise do administrador sobre o resultado do fundo no exercício findo. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `conjuntura_economica_periodo_findo` | `Conjuntura_Economica_Periodo_Findo` | texto | Análise do administrador sobre a conjuntura econômica do segmento do mercado imobiliário de atuação relativo ao período findo. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `perspectiva_periodo_seguinte` | `Perspectiva_Periodo_Seguinte` | texto | Análise do administrador sobre a perspectiva para o período seguinte com base na composição da carteira. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `criterios_avaliacao` | `Criterios_Avaliacao` | texto | Critérios utilizados na avaliação dos ativos imobiliários do FII. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `analise_impacto_perda_processos_sigilosos` | `Analise_Impacto_Perda_Processos_Sigilosos` | texto | Análise dos impactos em caso de perda e valores envolvidos relacionados aos processos judiciais sigilosos relevantes. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_fisico_documentos_assembleia_geral` | `Endereco_Fisico_Documentos_Assembleia_Geral` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco fisico documentos assembleia geral. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `endereco_eletronico_documentos_assembleia_geral` | `Endereco_Eletronico_Documentos_Assembleia_Geral` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco eletronico documentos assembleia geral. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `meio_comunicacao_cotistas` | `Meio_Comunicacao_Cotistas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: meio comunicacao cotistas. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `regras_participacao_cotistas_assembleia_geral` | `Regras_Participacao_Cotistas_Assembleia_Geral` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: regras participacao cotistas assembleia geral. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `pratica_assembleia_meio_eletronico` | `Pratica_Assembleia_Meio_Eletronico` | texto | Práticas para a realização de assembleia por meio eletrônico. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `politica_remuneracao` | `Politica_Remuneracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica remuneracao. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `politica_divulgacao_fato_relevante` | `Politica_Divulgacao_Fato_Relevante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica divulgacao fato relevante. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `politica_negociacao_cotas` | `Politica_Negociacao_Cotas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica negociacao cotas. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `politica_exercicio_direito_voto` | `Politica_Exercicio_Direito_Voto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: politica exercicio direito voto. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `responsaveis_politica_divulgacao` | `Responsaveis_Politica_Divulgacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: responsaveis politica divulgacao. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `regras_prazos_chamada_capital` | `Regras_Prazos_Chamada_Capital` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: regras prazos chamada capital. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `link_download_anexo` | `Link_Download_Anexo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: link download anexo. Só na tabela inf_anual_fii_complemento. | — | 2016 a 2026 |
| `nome_diretor_responsavel` | `Nome_Diretor_Responsavel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome diretor responsavel. Só na tabela inf_anual_fii_diretor_responsavel. | — | 2016 a 2026 |
| `data_inicio` | `Data_Inicio` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio. Só na tabela inf_anual_fii_diretor_responsavel. | — | 2016 a 2026 |
| `numero_cotistas_faixa_ate_5` | `Numero_Cotistas_Faixa_Ate_5` | decimal | Número de cotistas (Faixa de distribuição: até 5% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_ate_5` | `Numero_Cotas_Detidas_Faixa_Ate_5` | número | Número de cotas detidas (Faixa de distribuição: até 5% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_ate_5` | `Percentual_Cotas_Detidas_Faixa_Ate_5` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: até 5% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_ate_5` | `Percentual_Detido_PF_Faixa_Ate_5` | número | Percentual detido por PF (Faixa de distribuição: até 5% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_ate_5` | `Percentual_Detido_PJ_Faixa_Ate_5` | número | Percentual detido por PJ (Faixa de distribuição: até 5% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_5a10` | `Numero_Cotistas_Faixa_5a10` | decimal | Número de cotistas (Faixa de distribuição: acima de 5% até 10% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_5a10` | `Numero_Cotas_Detidas_Faixa_5a10` | decimal | Número de cotas detidas (Faixa de distribuição: acima de 5% até 10% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_5a10` | `Percentual_Cotas_Detidas_Faixa_5a10` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 5% até 10% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_5a10` | `Percentual_Detido_PF_Faixa_5a10` | número | Percentual detido por PF (Faixa de distribuição: acima de 5% até 10% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_5a10` | `Percentual_Detido_PJ_Faixa_5a10` | número | Percentual detido por PJ (Faixa de distribuição: acima de 5% até 10% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_10a15` | `Numero_Cotistas_Faixa_10a15` | inteiro | Número de cotistas (Faixa de distribuição: acima de 10% até 15% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_10a15` | `Numero_Cotas_Detidas_Faixa_10a15` | decimal | Número de cotas detidas (Faixa de distribuição: acima de 10% até 15% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_10a15` | `Percentual_Cotas_Detidas_Faixa_10a15` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 10% até 15% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_10a15` | `Percentual_Detido_PF_Faixa_10a15` | número | Percentual detido por PF (Faixa de distribuição: acima de 10% até 15% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_10a15` | `Percentual_Detido_PJ_Faixa_10a15` | número | Percentual detido por PJ (Faixa de distribuição: acima de 10% até 15% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_15a20` | `Numero_Cotistas_Faixa_15a20` | inteiro | Número de cotistas (Faixa de distribuição: acima de 15% até 20% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_15a20` | `Numero_Cotas_Detidas_Faixa_15a20` | decimal | Número de cotas detidas (Faixa de distribuição: acima de 15% até 20% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_15a20` | `Percentual_Cotas_Detidas_Faixa_15a20` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 15% até 20% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_15a20` | `Percentual_Detido_PF_Faixa_15a20` | número | Percentual detido por PF (Faixa de distribuição: acima de 15% até 20% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_15a20` | `Percentual_Detido_PJ_Faixa_15a20` | número | Percentual detido por PJ (Faixa de distribuição: acima de 15% até 20% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_20a30` | `Numero_Cotistas_Faixa_20a30` | decimal | Número de cotistas (Faixa de distribuição: acima de 20% até 30% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_20a30` | `Numero_Cotas_Detidas_Faixa_20a30` | decimal | Número de cotas detidas (Faixa de distribuição: acima de 20% até 30% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_20a30` | `Percentual_Cotas_Detidas_Faixa_20a30` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 20% até 30% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_20a30` | `Percentual_Detido_PF_Faixa_20a30` | número | Percentual detido por PF (Faixa de distribuição: acima de 20% até 30% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_20a30` | `Percentual_Detido_PJ_Faixa_20a30` | número | Percentual detido por PJ (Faixa de distribuição: acima de 20% até 30% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_30a40` | `Numero_Cotistas_Faixa_30a40` | inteiro | Número de cotistas (Faixa de distribuição: acima de 30% até 40% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_30a40` | `Numero_Cotas_Detidas_Faixa_30a40` | número | Número de cotas detidas (Faixa de distribuição: acima de 30% até 40% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_30a40` | `Percentual_Cotas_Detidas_Faixa_30a40` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 30% até 40% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_30a40` | `Percentual_Detido_PF_Faixa_30a40` | número | Percentual detido por PF (Faixa de distribuição: acima de 30% até 40% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_30a40` | `Percentual_Detido_PJ_Faixa_30a40` | número | Percentual detido por PJ (Faixa de distribuição: acima de 30% até 40% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_40a50` | `Numero_Cotistas_Faixa_40a50` | inteiro | Número de cotistas (Faixa de distribuição: acima de 40% até 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_40a50` | `Numero_Cotas_Detidas_Faixa_40a50` | número | Número de cotas detidas (Faixa de distribuição: acima de 40% até 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_40a50` | `Percentual_Cotas_Detidas_Faixa_40a50` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 40% até 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_40a50` | `Percentual_Detido_PF_Faixa_40a50` | número | Percentual detido por PF (Faixa de distribuição: acima de 40% até 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_40a50` | `Percentual_Detido_PJ_Faixa_40a50` | número | Percentual detido por PJ (Faixa de distribuição: acima de 40% até 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `numero_cotistas_faixa_acima_50` | `Numero_Cotistas_Faixa_Acima_50` | decimal | Número de cotistas (Faixa de distribuição: acima de 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotistas | 2016 a 2026 |
| `numero_cotas_detidas_faixa_acima_50` | `Numero_Cotas_Detidas_Faixa_Acima_50` | decimal | Número de cotas detidas (Faixa de distribuição: acima de 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | cotas | 2016 a 2026 |
| `percentual_cotas_detidas_faixa_acima_50` | `Percentual_Cotas_Detidas_Faixa_Acima_50` | número | Percentual de cotas detido em relação ao total emitido (Faixa de distribuição: acima de 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_fisica_faixa_acima_50` | `Percentual_Detido_PF_Faixa_Acima_50` | número | Percentual detido por PF (Faixa de distribuição: acima de 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `percentual_detido_pessoa_juridica_faixa_acima_50` | `Percentual_Detido_PJ_Faixa_Acima_50` | número | Percentual detido por PJ (Faixa de distribuição: acima de 50% das cotas). Só na tabela inf_anual_fii_distribuicao_cotistas. | % | 2016 a 2026 |
| `nome_diretor_representante` | `Nome_Diretor_Representante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome diretor representante. Só na tabela inf_anual_fii_experiencia_profissional. | — | 2016 a 2026 |
| `funcao` | `Funcao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: funcao. Só na tabela inf_anual_fii_experiencia_profissional. | — | 2016 a 2026 |
| `nome_empresa` | `Nome_Empresa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome empresa. Só na tabela inf_anual_fii_experiencia_profissional. | — | 2016 a 2026 |
| `periodo` | `Periodo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: periodo. Só na tabela inf_anual_fii_experiencia_profissional. | — | 2016 a 2026 |
| `cargo_funcao` | `Cargo_Funcao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cargo funcao. Só na tabela inf_anual_fii_experiencia_profissional. | — | 2016 a 2026 |
| `atividade_principal` | `Atividade_Principal` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: atividade principal. Só na tabela inf_anual_fii_experiencia_profissional. | — | 2016 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `data_funcionamento` | `Data_Funcionamento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data funcionamento. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `publico_alvo` | `Publico_Alvo` | texto | Público-alvo. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `codigo_isin` | `Codigo_ISIN` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo isin. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `quantidade_cotas_emitidas` | `Quantidade_Cotas_Emitidas` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade cotas emitidas. Só na tabela inf_anual_fii_geral. | cotas | 2016 a 2026 |
| `fundo_exclusivo` | `Fundo_Exclusivo` | lógico | Indica se é fundo exclusivo. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `cotistas_vinculo_familiar` | `Cotistas_Vinculo_Familiar` | lógico | Indica se os cotistas possuem vínculo familiar ou societário familiar. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `mandato` | `Mandato` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mandato. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `segmento_atuacao` | `Segmento_Atuacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: segmento atuacao. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `tipo_gestao` | `Tipo_Gestao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo gestao. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `prazo_duracao` | `Prazo_Duracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: prazo duracao. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `data_prazo_duracao` | `Data_Prazo_Duracao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data prazo duracao. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `encerramento_exercicio_social` | `Encerramento_Exercicio_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: encerramento exercicio social. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_bolsa` | `Mercado_Negociacao_Bolsa` | lógico | Indica se o mercado de negociação das cotas é Bolsa. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_mbo` | `Mercado_Negociacao_MBO` | lógico | Indica se o mercado de negociação das cotas é MBO. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `mercado_negociacao_mb` | `Mercado_Negociacao_MB` | lógico | Indica se o mercado de negociação das cotas é MB. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `entidade_administradora_bvmf` | `Entidade_Administradora_BVMF` | lógico | Indica se a entidade administradora de mercado organizado é BVMF. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `entidade_administradora_cetip` | `Entidade_Administradora_CETIP` | lógico | Indica se a entidade administradora de mercado organizado é CETIP. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `nome_administrador` | `Nome_Administrador` | texto | Nome do administrador. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `cnpj_administrador` | `CNPJ_Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj administrador. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `logradouro` | `Logradouro` | texto | Logradouro. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `numero` | `Numero` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: numero. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `complemento` | `Complemento` | texto | Complemento. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `bairro` | `Bairro` | texto | Bairro. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `nome_municipio` | `Cidade` | texto | Cidade. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `sigla_uf` | `Estado` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos e sem hífen, como a fonte publica: a CVM não completa os zeros à esquerda (um CEP que começa por 0 pode vir com 7 dígitos). Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `telefone1` | `Telefone1` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone1. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `telefone2` | `Telefone2` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone2. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `telefone3` | `Telefone3` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: telefone3. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `site` | `Site` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: site. Só na tabela inf_anual_fii_geral. | — | 2016 a 2026 |
| `tipo_fundo_classe` | `Tipo_Fundo_Classe` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. Só na tabela inf_anual_fii_geral. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é Tipo_Fundo_Classe: o tipo da classe). | — | 2016 a 2026 |
| `nome_prestador` | `Nome_Prestador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome prestador. Só na tabela inf_anual_fii_prestador_servico. | — | 2016 a 2026 |
| `cnpj_prestador` | `CNPJ_Prestador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj prestador. Só na tabela inf_anual_fii_prestador_servico. | — | 2016 a 2026 |
| `endereco` | `Endereco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco. Só na tabela inf_anual_fii_prestador_servico. | — | 2016 a 2026 |
| `telefone` | `Telefone` | texto | Telefone. Só na tabela inf_anual_fii_prestador_servico. | — | 2016 a 2026 |
| `juizo` | `Juizo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: juizo. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `instancia` | `Instancia` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: instancia. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `data_instauracao` | `Data_Instauracao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data instauracao. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `valor_causa` | `Valor_Causa` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor causa. Só na tabela inf_anual_fii_processo. | R$ | 2016 a 2026 |
| `partes_processo` | `Partes_Processo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: partes processo. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `chance_perda` | `Chance_Perda` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: chance perda. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `principais_fatos` | `Principais_Fatos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: principais fatos. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `analise_impacto_perda` | `Analise_Impacto_Perda` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: analise impacto perda. Só na tabela inf_anual_fii_processo. | — | 2016 a 2026 |
| `valores` | `Valores` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: valores. Só na tabela inf_anual_fii_processo_semelhante. | — | 2016 a 2026 |
| `causa_contingencia` | `Causa_Contingencia` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: causa contingencia. Só na tabela inf_anual_fii_processo_semelhante. | — | 2016 a 2026 |
| `forma_remuneracao` | `Forma_Remuneracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: forma remuneracao. Só na tabela inf_anual_fii_representante_cotista. | — | 2016 a 2026 |

## No lake
- Dataset `cvm/fii-inf-anual`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fii-inf-anual.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Fundo` vira `cnpj`, `Data_Referencia` vira `data_referencia_documento`, `Versao` vira `versao`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 175 colunas: é a união das colunas das 13 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fii-inf-anual.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **cpf em formatos diferentes.** `cpf` em `inf_anual_fii_diretor_responsavel` (arquivo de 2026) vem com máscara em 249 valores, só com 11 dígitos em 130, com 10 dígitos em 24 e com 9 em 4 (zeros à esquerda perdidos na origem), além de poucos outros formatos; a coluna é sempre texto no lake (até a versão 0.6.2, em `inf_anual_fii_representante_cotista` ela vinha como inteiro nos arquivos de alguns anos). Normalize (`regexp_replace(cpf::VARCHAR, '\D', '', 'g')` e `lpad(..., 11, '0')`) antes de usar.
- **CNPJ de prestadores misto.** `cnpj_gestor`, `cnpj_custodiante`, `cnpj_auditor_independente` e `cnpj_administrador` misturam valores com e sem máscara (por exemplo, 22% com máscara e 63% só com dígitos em `cnpj_gestor`); normalize antes de juntar.
- **Tabelas de ativos com linhas repetidas.** `inf_anual_fii_ativo_transacao` (158), `ativo_valor_contabil` (32) e `ativo_adquirido` (6) têm linhas inteiramente repetidas no arquivo de 2026; remova duplicatas antes de somar.
- **Dados pessoais.** Há nome, cpf, e-mail e telefone de diretores e representantes de cotistas, e endereço e telefone de prestadores. O fetcher e o lake preservam o que a fonte publica.
- **Linhas repetidas.** No arquivo mais recente convertido há linhas inteiramente repetidas em: `inf_anual_fii_ativo_adquirido` (6), `inf_anual_fii_ativo_transacao` (158), `inf_anual_fii_ativo_valor_contabil` (32). Remova as duplicatas antes de contar ou somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 175 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf`, `cnpj_gestor`, `cnpj_custodiante`, `cnpj_auditor_independente`, `cnpj_formador_mercado`, `cnpj_distribuidor_cotas`, `cnpj_consultor_especializado`, `cnpj_empresa_locacao`, `cnpj_administrador`, `cep`, `cnpj_prestador` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Fundos com informe anual por ano de arquivo (a coluna do CNPJ mudou de nome entre arquivos).

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(DISTINCT coalesce(cnpj, cnpj)) AS fundos
    FROM read_parquet('lake/cvm/fii-inf-anual/**/*__inf_anual_fii_geral_*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-inf_anual
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FII/DOC/INF_ANUAL/
