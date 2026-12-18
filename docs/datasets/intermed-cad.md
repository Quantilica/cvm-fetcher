---
dataset:
  id: intermed-cad
  fonte: cvm
  titulo: "Participantes Intermediários: Informação Cadastral (CVM)"
  resumo: "Cadastro dos participantes intermediários registrados na CVM (bancos, corretoras, distribuidoras, cooperativas de crédito, custodiantes, escrituradores e outros), em duas tabelas: o cadastro do participante e os responsáveis indicados por cada um."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/intermed-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/intermed-cad"
  periodicidade: "diária (o portal declara atualização diária; o arquivo foi regravado em 2026-11-14)"
  cobertura: {inicio: 2026-11, fim: em-curso}
  unidade: "um participante intermediário (na tabela de cadastro) ou um responsável de um participante (na tabela de responsáveis)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 32}
  unidades_de_medida:
    valor_patrimonio_liquido: "R$"
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: bairro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_fax, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: fax, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: responsavel, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: email_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Participantes Intermediários: Informação Cadastral

## Resumo

Cadastro dos participantes intermediários registrados na CVM (bancos, corretoras, distribuidoras, cooperativas de crédito, custodiantes, escrituradores e outros), em duas tabelas: o cadastro do participante e os responsáveis indicados por cada um.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/intermed-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/intermed-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/intermed-cad |
| Periodicidade | diária (o portal declara atualização diária; o arquivo foi regravado em 2026-11-14) |
| Cobertura | 2026-11 a em-curso |
| Unidade (uma linha) | um participante intermediário (na tabela de cadastro) ou um responsável de um participante (na tabela de responsáveis) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 32 |
| Unidades de medida | `valor_patrimonio_liquido`: R$ |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `responsavel` (nome de pessoa física (diretor, responsável ou representante)); `email_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/intermed-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/INTERMED/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo(s): `cad_intermed.zip`.
- Em 2026-11-16 conferimos 2 arquivos Parquet convertidos de 1 arquivo(s) de origem (amostra: cadastro único, sem período).
- No bruto, o arquivo fica em `intermed-cad/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um participante intermediário (na tabela de cadastro) ou um responsável de um participante (na tabela de responsáveis).
- O cadastro traz 2.354 participantes no arquivo convertido: 1.846 com situação `CANCELADA`, 507 `EM FUNCIONAMENTO NORMAL` e 1 em `LIQUIDAÇÃO EXTRAJUDICIAL`. O tipo de participante (`tipo_participacao`) tem 12 valores, entre eles distribuidoras (690), cooperativas de crédito (481), corretoras (375) e custodiantes de valores mobiliários (297).
- Este dataset reúne 2 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `cad_intermed` | 28 | 2.354 | `cnpj`, `data_inicio_situacao`, `codigo_cvm` | o cadastro de cada participante, com situação, endereço e patrimônio líquido |
| `cad_intermed_resp` | 8 | 5.581 | não determinada | os responsáveis indicados por participante (diretores e contatos), um por linha |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_participacao` | `TP_PARTIC` | texto | Tipo de participante. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. Só na tabela cad_intermed. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. Só na tabela cad_intermed. | — | — |
| `motivo_cancelamento` | `MOTIVO_CANCEL` | texto | Motivo de cancelamento. Só na tabela cad_intermed. | — | — |
| `situacao` | `SIT` | texto | Situação. Só na tabela cad_intermed. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. Só na tabela cad_intermed. | — | — |
| `codigo_cvm` | `CD_CVM` | texto | Código CVM. Só na tabela cad_intermed. | — | — |
| `setor_atividade` | `SETOR_ATIV` | texto | Setor de atividade. Só na tabela cad_intermed. | — | — |
| `controle_acionario` | `CONTROLE_ACIONARIO` | texto | Controle Acionário. Só na tabela cad_intermed. | — | — |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só na tabela cad_intermed. | R$ | — |
| `data_patrimonio_liquido` | `DT_PATRIM_LIQ` | data | Data do patrimônio líquido. Só na tabela cad_intermed. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. Só na tabela cad_intermed. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. Só na tabela cad_intermed. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. Só na tabela cad_intermed. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. Só na tabela cad_intermed. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. Só na tabela cad_intermed. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só na tabela cad_intermed. | — | — |
| `nome_pais` | `PAIS` | texto | País. Só na tabela cad_intermed. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Só na tabela cad_intermed. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone` | `DDD_TEL` | texto | Código de DDD (Telefone). Só na tabela cad_intermed. | — | — |
| `telefone` | `TEL` | texto | Telefone. Só na tabela cad_intermed. | — | — |
| `ddd_fax` | `DDD_FAX` | texto | Código de DDD (FAX). Só na tabela cad_intermed. | — | — |
| `fax` | `FAX` | texto | FAX. Só na tabela cad_intermed. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. Só na tabela cad_intermed. | — | — |
| `site_web` | `SITE_WEB` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: site web. Só na tabela cad_intermed. | — | — |
| `tipo_responsavel` | `TP_RESP` | texto | Tipo de responsável. Só na tabela cad_intermed_resp. | — | — |
| `responsavel` | `RESP` | texto | Nome do Responsável. Só na tabela cad_intermed_resp. | — | — |
| `data_inicio_responsavel` | `DT_INI_RESP` | data | Data início de atuação do responsável. Só na tabela cad_intermed_resp. | — | — |
| `email_responsavel` | `EMAIL_RESP` | texto | Endereço de e-mail do responsável. Só na tabela cad_intermed_resp. | — | — |

## No lake
- Dataset `cvm/intermed-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/intermed-cad.columns.toml`, empacotado com o fetcher): nomes por extenso (`VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`, `CD_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 32 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- O esquema de referência (`intermed-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Cadastro com cancelados.** A maior parte das linhas é de participantes cancelados; filtre `situacao = 'EM FUNCIONAMENTO NORMAL'` para o conjunto ativo. O arquivo é o retrato do último dia útil: o histórico de situação só existe nas cópias que você guardar.
- **Responsáveis.** A tabela `cad_intermed_resp` repete `tipo_participacao`, `cnpj` e `denominacao_social` do participante em cada linha e tem uma linha por responsável; `tipo_responsavel` é nulo em 1.787 das 5.581 linhas (contatos sem tipo informado).
- **Dados de contato e identificação.** O cadastro traz endereço, telefone, e-mail e nome de responsáveis (`responsavel`, `email_responsavel`); parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 32 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cep` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Participantes ativos por tipo.

```python
import duckdb

duckdb.sql("""
    SELECT tipo_participacao, count(*) AS participantes
    FROM read_parquet('lake/cvm/intermed-cad/cad_intermed__cad_intermed.parquet')
    WHERE situacao = 'EM FUNCIONAMENTO NORMAL'
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/intermed-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/INTERMED/CAD/
