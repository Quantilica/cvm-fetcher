---
dataset:
  id: cia-cad
  fonte: cvm
  titulo: "Cias Abertas: Informação Cadastral (CVM)"
  resumo: "Cadastro vigente das companhias abertas registradas na CVM: situação do registro, setor, controle acionário, auditor e dados de contato."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-cad"
  periodicidade: "diária (a CVM atualiza os arquivos todos os dias)"
  cobertura: {inicio: 2026-11, fim: em-curso}
  unidade: "uma companhia aberta registrada (ativa ou cancelada)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 47}
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: logradouro_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Cias Abertas: Informação Cadastral

## Resumo

Cadastro vigente das companhias abertas registradas na CVM: situação do registro, setor, controle acionário, auditor e dados de contato.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-cad |
| Periodicidade | diária (a CVM atualiza os arquivos todos os dias) |
| Cobertura | 2026-11 a em-curso |
| Unidade (uma linha) | uma companhia aberta registrada (ativa ou cancelada) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 47 |
| Unidades de medida | — |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `logradouro_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo(s): de `cad_cia_aberta.csv` a `cad_cia_aberta.csv`. Em 2026-11-15 conferimos 1 arquivos Parquet convertidos de 1 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `cia-cad/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: uma companhia aberta registrada (ativa ou cancelada).
- Uma tabela (`cad_cia_aberta`): 2.680 linhas no maior arquivo convertido; sem chave única determinada.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_CIA` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. | — | — |
| `data_constituicao` | `DT_CONST` | data | Data de constituição. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. | — | — |
| `motivo_cancelamento` | `MOTIVO_CANCEL` | texto | Motivo de cancelamento. | — | — |
| `situacao` | `SIT` | texto | Situação. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. | — | — |
| `codigo_cvm` | `CD_CVM` | texto | Código CVM. | — | — |
| `setor_atividade` | `SETOR_ATIV` | texto | Setor de atividade. | — | — |
| `tipo_mercado` | `TP_MERC` | texto | Tipo de mercado. | — | — |
| `categoria_registro` | `CATEG_REG` | texto | Categoria do registro. | — | — |
| `data_inicio_categoria` | `DT_INI_CATEG` | data | Data início da categoria do registro. | — | — |
| `situacao_emissor` | `SIT_EMISSOR` | texto | Descrição da situação do emissor. | — | — |
| `data_inicio_situacao_emissor` | `DT_INI_SIT_EMISSOR` | data | Data início da situação do emissor. | — | — |
| `controle_acionario` | `CONTROLE_ACIONARIO` | texto | Controle Acionário. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. | — | — |
| `nome_pais` | `PAIS` | texto | País. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone` | `DDD_TEL` | texto | Código de DDD (Telefone). | — | — |
| `telefone` | `TEL` | texto | Telefone. | — | — |
| `ddd_fax` | `DDD_FAX` | texto | Código de DDD (FAX). | — | — |
| `fax` | `FAX` | texto | FAX. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. | — | — |
| `tipo_responsavel` | `TP_RESP` | texto | Tipo de responsável. | — | — |
| `responsavel` | `RESP` | texto | Nome do Responsável. | — | — |
| `data_inicio_responsavel` | `DT_INI_RESP` | data | Data início de atuação do responsável. | — | — |
| `logradouro_responsavel` | `LOGRADOURO_RESP` | texto | Logradouro do responsável. | — | — |
| `complemento_responsavel` | `COMPL_RESP` | texto | Complemento de endereço do responsável. | — | — |
| `bairro_responsavel` | `BAIRRO_RESP` | texto | Bairro do responsável. | — | — |
| `nome_municipio_responsavel` | `MUN_RESP` | texto | Nome do município do responsável. | — | — |
| `sigla_uf_responsavel` | `UF_RESP` | texto | Unidade da Federação do responsável. | — | — |
| `nome_pais_responsavel` | `PAIS_RESP` | texto | País do responsável. | — | — |
| `cep_responsavel` | `CEP_RESP` | texto | CEP do endereço do responsável, só dígitos, com 8 posições (o conversor repõe os zeros à esquerda que a fonte não completa). Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone_responsavel` | `DDD_TEL_RESP` | texto | Código de DDD (Telefone) do responsável. | — | — |
| `telefone_responsavel` | `TEL_RESP` | texto | Telefone do responsável. | — | — |
| `ddd_fax_responsavel` | `DDD_FAX_RESP` | texto | Código de DDD (FAX) do responsável. | — | — |
| `fax_responsavel` | `FAX_RESP` | texto | FAX do responsável. | — | — |
| `email_responsavel` | `EMAIL_RESP` | texto | Endereço de e-mail do responsável. | — | — |
| `cnpj_auditor` | `CNPJ_AUDITOR` | texto | CNPJ do Auditor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_auditor` | `AUDITOR` | texto | Nome do Auditor. | — | — |

## No lake
- Dataset `cvm/cia-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-cad.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_CIA` vira `cnpj`, `CD_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 47 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- O esquema de referência (`cia-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- A CVM mantém no cadastro também as companhias com registro cancelado (`situacao` = `CANCELADA`: 1.917 de 2.680 em 2026-11-15); filtre pela situação antes de contar companhias em atividade.
- Esta tabela é o retrato do dia: não guarda histórico de mudanças de situação, setor ou auditor. Para uma série, guarde as versões do bruto.
- **Dados de contato e identificação.** Há colunas de endereço, telefone, e-mail ou CPF (`logradouro`, ...); parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cep`, `cep_responsavel`, `cnpj_auditor` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Companhias abertas por situação do registro.

```python
import duckdb

duckdb.sql("""
    SELECT situacao, count(*) AS companhias
    FROM read_parquet('lake/cvm/cia-cad/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/CAD/
