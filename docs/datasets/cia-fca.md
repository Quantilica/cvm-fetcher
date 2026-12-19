---
dataset:
  id: cia-fca
  fonte: cvm
  titulo: "Cias Abertas: Documentos: Formulário Cadastral (FCA) - Conjunto de dad (CVM)"
  resumo: "Formulário Cadastral (FCA) das companhias abertas: dados gerais, endereços, auditor, escriturador, valores mobiliários, canais de divulgação e outros dados cadastrais, em tabelas separadas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fca
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fca"
  periodicidade: "anual (um arquivo por ano; a CVM atualiza todos os dias)"
  cobertura: {inicio: 2010, fim: em-curso}
  unidade: "um documento FCA entregue, ou um item cadastral dentro dele (conforme a tabela)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (ano de entrega)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 83}
  unidades_de_medida:
    versao: "versão do documento"
    dia_encerramento_exercicio_social: "dia"
    mes_encerramento_exercicio_social: "mês"
  dados_pessoais:
    - {coluna: cpf_cnpj_auditor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_responsavel_tecnico, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddi_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Cias Abertas: Documentos: Formulário Cadastral (FCA) - Conjunto de dad

## Resumo

Formulário Cadastral (FCA) das companhias abertas: dados gerais, endereços, auditor, escriturador, valores mobiliários, canais de divulgação e outros dados cadastrais, em tabelas separadas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-fca` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-doc-fca |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fca |
| Periodicidade | anual (um arquivo por ano; a CVM atualiza todos os dias) |
| Cobertura | 2010 a em-curso |
| Unidade (uma linha) | um documento FCA entregue, ou um item cadastral dentro dele (conforme a tabela) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (ano de entrega) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 83 |
| Unidades de medida | `versao`: versão do documento; `dia_encerramento_exercicio_social`: dia; `mes_encerramento_exercicio_social`: mês |
| Dados pessoais | `cpf_cnpj_auditor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_responsavel_tecnico` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddi_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-doc-fca). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/FCA/DADOS/`.
- O catálogo do fetcher lista 17 arquivo(s): de `fca_cia_aberta_2010.zip` a `fca_cia_aberta_2026.zip`. Em 2026-11-15 conferimos 60 arquivos Parquet convertidos de 6 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `cia-fca/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um documento FCA entregue, ou um item cadastral dentro dele (conforme a tabela).
- Particionado por `ano`; anos convertidos: 2010 a 2026.
- Este dataset reúne 10 tabelas (um CSV por tabela em cada ZIP), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<zip>__<csv>.parquet`:

| Tabela (nome do CSV sem o ano) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no maior arquivo) |
|---|---|---|---|
| `fca_cia_aberta` | 9 | 1.993 | `codigo_documento` |
| `fca_cia_aberta_auditor` | 15 | 1.069 | não determinada |
| `fca_cia_aberta_canal_divulgacao` | 7 | 1.520 | não determinada |
| `fca_cia_aberta_departamento_acionistas` | 23 | 721 | não determinada |
| `fca_cia_aberta_dri` | 26 | 1.012 | não determinada |
| `fca_cia_aberta_endereco` | 21 | 1.543 | não determinada |
| `fca_cia_aberta_escriturador` | 24 | 552 | `cnpj`, `cnpj_escriturador` |
| `fca_cia_aberta_geral` | 26 | 766 | `codigo_documento` |
| `fca_cia_aberta_pais_estrangeiro_negociacao` | 7 | 111 | não determinada |
| `fca_cia_aberta_valor_mobiliario` | 18 | 1.010 | não determinada |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Os arquivos de uma mesma competência ligam-se por identificador do documento ou do fundo (veja as colunas de cada tabela).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_CIA` / `CNPJ_Companhia` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `data_referencia_documento` | `DT_REFER` / `Data_Referencia` | data | Data de referência do documento. | — | 2010 a 2026 |
| `versao` | `VERSAO` / `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2010 a 2026 |
| `codigo_documento` | `ID_DOC` / `ID_Documento` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. | — | 2010 a 2026 |
| `nome_empresarial` | `Nome_Empresarial` | texto | Nome da empresa. Presente em 9 das 10 tabelas do dataset. | — | 2010 a 2026 |
| `sigla_uf` | `Sigla_UF` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Presente em 5 das 10 tabelas do dataset. | — | 2010 a 2026 |
| `nome_pais` | `Pais` | texto | País. Presente em 5 das 10 tabelas do dataset. | — | 2010 a 2026 |
| `tipo_endereco` | `Tipo_Endereco` | texto | Tipo de endereço. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `logradouro` | `Logradouro` | texto | Logradouro. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `complemento` | `Complemento` | texto | Complemento. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `bairro` | `Bairro` | texto | Bairro. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `nome_municipio` | `Cidade` | texto | Cidade. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `ddi_telefone` | `DDI_Telefone` | texto | Código de DDI (Telefone). Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `ddd_telefone` | `DDD_Telefone` | texto | Código de DDD (Telefone). Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `telefone` | `Telefone` | texto | Telefone. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `ddi_fax` | `DDI_Fax` | texto | DDI fax. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `ddd_fax` | `DDD_Fax` | texto | Código de DDD (FAX). Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `fax` | `Fax` | texto | FAX. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `email` | `Email` | texto | Endereço de e-mail. Só nas tabelas fca_cia_aberta_departamento_acionistas, fca_cia_aberta_dri, fca_cia_aberta_endereco, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `codigo_cvm` | `CD_CVM` / `Codigo_CVM` | texto | Código CVM. Só nas tabelas fca_cia_aberta, fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_inicio_atuacao` | `Data_Inicio_Atuacao` | data | Data de início de atuação. Só nas tabelas fca_cia_aberta_dri, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `data_fim_atuacao` | `Data_Fim_Atuacao` | data | Data fim de atuação. Só nas tabelas fca_cia_aberta_dri, fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `nome_companhia` | `DENOM_CIA` | texto | Nome empresarial da companhia. Só na tabela fca_cia_aberta. | — | 2010 a 2026 |
| `categoria_documento` | `CATEG_DOC` | texto | Categoria do documento. Só na tabela fca_cia_aberta. | — | 2010 a 2026 |
| `data_recebimento` | `DT_RECEB` | data | Data da recebimento do documento. Só na tabela fca_cia_aberta. | — | 2010 a 2026 |
| `link_documento` | `LINK_DOC` | texto | Endereço para download do documento. Só na tabela fca_cia_aberta. | — | 2010 a 2026 |
| `nome_auditor` | `Auditor` | texto | Nome do Auditor. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `cpf_cnpj_auditor` | `CPF_CNPJ_Auditor` | texto | CPF/CNPJ do auditor. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `codigo_cvm_auditor` | `Codigo_CVM_Auditor` | texto | Código CVM do auditor. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `origem_auditor` | `Origem_Auditor` | texto | Nacionalidade do auditor. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_inicio_atuacao_auditor` | `Data_Inicio_Atuacao_Auditor` | data | Data de início de atuação do auditor. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_fim_atuacao_auditor` | `Data_Fim_Atuacao_Auditor` | data | Data fim de atuação do auditor. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `responsavel_tecnico` | `Responsavel_Tecnico` | texto | Responsável técnico. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `cpf_responsavel_tecnico` | `CPF_Responsavel_Tecnico` | texto | CPF do responsável técnico. Só dígitos, com 11 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_inicio_atuacao_responsavel_tecnico` | `Data_Inicio_Atuacao_Responsavel_Tecnico` | data | Data de início de atuação do responsável técnico. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_fim_atuacao_responsavel_tecnico` | `Data_Fim_Atuacao_Responsavel_Tecnico` | data | Data fim de atuação do responsável técnico. Só na tabela fca_cia_aberta_auditor. | — | 2010 a 2026 |
| `canal_divulgacao` | `Canal_Divulgacao` | texto | Canal de Divulgação. Só na tabela fca_cia_aberta_canal_divulgacao. | — | 2010 a 2026 |
| `contato` | `Contato` | texto | Contato. Só na tabela fca_cia_aberta_departamento_acionistas. | — | 2010 a 2026 |
| `data_inicio_contato` | `Data_Inicio_Contato` | data | Data de início do contato. Só na tabela fca_cia_aberta_departamento_acionistas. | — | 2010 a 2026 |
| `data_fim_contato` | `Data_Fim_Contato` | data | Data fim do contato. Só na tabela fca_cia_aberta_departamento_acionistas. | — | 2010 a 2026 |
| `tipo_responsavel` | `Tipo_Responsavel` | texto | Tipo de responsável. Só na tabela fca_cia_aberta_dri. | — | 2010 a 2026 |
| `responsavel` | `Responsavel` | texto | Responsável. Só na tabela fca_cia_aberta_dri. | — | 2010 a 2026 |
| `cpf_responsavel` | `CPF_Responsavel` | texto | CPF do responsável. Só na tabela fca_cia_aberta_dri. | — | 2010 a 2026 |
| `nome_uf` | `UF` | texto | Unidade da Federação por extenso (`São Paulo`; também `Brasil`), como a fonte publica, sem sigla. Só na tabela fca_cia_aberta_dri. | — | 2010 a 2026 |
| `caixa_postal` | `Caixa_Postal` | texto | Caixa Postal. Só na tabela fca_cia_aberta_endereco. | — | 2010 a 2026 |
| `escriturador` | `Escriturador` | texto | Escriturador. Só na tabela fca_cia_aberta_escriturador. | — | 2010 a 2026 |
| `cnpj_escriturador` | `CNPJ_Escriturador` | texto | CNPJ do Escriturador. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fca_cia_aberta_escriturador. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `data_nome_empresarial` | `Data_Nome_Empresarial` | data | Data do nome empresarial. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `nome_empresarial_anterior` | `Nome_Empresarial_Anterior` | texto | Nome anterior da empresa. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_constituicao` | `Data_Constituicao` | data | Data da constituição. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_registro_cvm` | `Data_Registro_CVM` | data | Data de registro na CVM. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `categoria_registro_cvm` | `Categoria_Registro_CVM` | texto | Categoria do registro na CVM. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_categoria_registro_cvm` | `Data_Categoria_Registro_CVM` | data | Data da categoria do registro na CVM. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `situacao_registro_cvm` | `Situacao_Registro_CVM` | texto | Situação do registro na CVM. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_situacao_registro_cvm` | `Data_Situacao_Registro_CVM` | data | Data da situação do registro na CVM. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `pais_origem` | `Pais_Origem` | texto | País de origem. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `pais_custodia_valores_mobiliarios` | `Pais_Custodia_Valores_Mobiliarios` | texto | Pais de custódia dos valores mobiliários. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `setor_atividade` | `Setor_Atividade` | texto | Setor de Atividade. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `descricao_atividade` | `Descricao_Atividade` | texto | Descrição da atividade. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `situacao_emissor` | `Situacao_Emissor` | texto | Situação do emissor. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_situacao_emissor` | `Data_Situacao_Emissor` | data | Data da situação do emissor. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `especie_controle_acionario` | `Especie_Controle_Acionario` | texto | Espécie de controle acionário. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_especie_controle_acionario` | `Data_Especie_Controle_Acionario` | data | Data da espécie do controle acionário. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `dia_encerramento_exercicio_social` | `Dia_Encerramento_Exercicio_Social` | inteiro | Dia de encerramento do exercício social. Só na tabela fca_cia_aberta_geral. | dia | 2010 a 2026 |
| `mes_encerramento_exercicio_social` | `Mes_Encerramento_Exercicio_Social` | inteiro | Mês de encerramento do exercício social. Só na tabela fca_cia_aberta_geral. | mês | 2010 a 2026 |
| `data_alteracao_exercicio_social` | `Data_Alteracao_Exercicio_Social` | data | Data de alteração do exercício social. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `pagina_web` | `Pagina_Web` | texto | Página Web. Só na tabela fca_cia_aberta_geral. | — | 2010 a 2026 |
| `data_admissao_negociacao` | `Data_Admissao_Negociacao` | data | Data de admissão para negociação. Só na tabela fca_cia_aberta_pais_estrangeiro_negociacao. | — | 2010 a 2026 |
| `valor_mobiliario` | `Valor_Mobiliario` | texto | Valor mobiliário. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `sigla_classe_acao_preferencial` | `Sigla_Classe_Acao_Preferencial` | texto | Sigla da classe de ação preferencial. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `classe_acao_preferencial` | `Classe_Acao_Preferencial` | texto | Classe de ação preferencial. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `codigo_negociacao` | `Codigo_Negociacao` | texto | Código de negociação (ticker). Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `composicao_bdr_unit` | `Composicao_BDR_Unit` | texto | Composição de BDR Unit. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `nome_mercado` | `Mercado` | texto | Nome do Mercado. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `sigla_entidade_administradora` | `Sigla_Entidade_Administradora` | texto | Sigla da entidade administradora. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `entidade_administradora` | `Entidade_Administradora` | texto | Entidade administradora. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `data_inicio_negociacao` | `Data_Inicio_Negociacao` | data | Data de início da negociação. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `data_fim_negociacao` | `Data_Fim_Negociacao` | data | Data fim da negociação. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `segmento` | `Segmento` | texto | Segmento. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `data_inicio_listagem` | `Data_Inicio_Listagem` | data | Data de início de listagem. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |
| `data_fim_listagem` | `Data_Fim_Listagem` | data | Data fim de listagem. Só na tabela fca_cia_aberta_valor_mobiliario. | — | 2010 a 2026 |

## No lake
- Dataset `cvm/cia-fca`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-fca.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_CIA` vira `cnpj`, `DT_REFER` vira `data_referencia_documento`, `CD_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 82 colunas: é a união das colunas das 10 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`cia-fca.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- O FCA é reentregue com frequência: o mesmo `cnpj` pode ter várias versões no mesmo ano (`versao`); use a maior para o retrato mais recente.
- **Dados de contato e identificação.** Há colunas de endereço, telefone, e-mail ou CPF (`cpf_cnpj_auditor`, ...); parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 82 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cep`, `cpf_responsavel_tecnico`, `cnpj_escriturador` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf_cnpj_auditor`, `cpf_responsavel` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Linhas por ano nos arquivos convertidos.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/cvm/cia-fca/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fca
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/FCA/
