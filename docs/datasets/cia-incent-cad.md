---
dataset:
  id: cia-incent-cad
  fonte: cvm
  titulo: "Cias Incentivadas: Informação Cadastral (CVM)"
  resumo: "Cadastro das companhias incentivadas (registradas ou não) na CVM: CNPJ, se a companhia é registrada, datas de registro, constituição e cancelamento, situação, setor, controle acionário, endereço, responsável e auditor. Uma linha por companhia (registro)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_incent-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_incent-cad"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 1977-07, fim: em-curso}
  unidade: "uma companhia incentivada"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 47}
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
    - {coluna: responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: logradouro_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: bairro_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_fax_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: fax_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email_responsavel, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Cias Incentivadas: Informação Cadastral

## Resumo

Cadastro das companhias incentivadas (registradas ou não) na CVM: CNPJ, se a companhia é registrada, datas de registro, constituição e cancelamento, situação, setor, controle acionário, endereço, responsável e auditor. Uma linha por companhia (registro).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-incent-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_incent-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_incent-cad |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 1977-07 a em-curso |
| Unidade (uma linha) | uma companhia incentivada |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 47 |
| Unidades de medida | — |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `logradouro_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_fax_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `fax_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email_responsavel` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_incent-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_INCENT/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `cad_cia_incent.csv`.
- No bruto, o arquivo fica em `cia-incent-cad/cia-incent-cad@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (1,3 MB, 3.570 linhas) foi baixado e convertido inteiro em 2026-12-25; as 3.570 linhas do CSV estão no Parquet (26 `cep` e 7 `cep_responsavel` com menos de 7 dígitos viraram nulo, `cast_nulls`).

## Conteúdo

- Unidade de análise: uma companhia incentivada.
- 3.570 linhas e 2.994 CNPJ distintos; registros de 1977-07-20 a 2026-06-26; 2.135 são de companhias registradas (`S`) e 1.435 de não registradas (`N`); 3.548 estão `CANCELADA`, 18 `ATIVO` e 3 em `FASE OPERACIONAL`.
- Uma tabela, com 47 colunas; 3.570 linhas no recorte convertido (1 arquivo(s)).

## Variáveis

<!-- gerado:legenda-variaveis -->

Cada linha é uma coluna do Parquet do lake, na ordem do arquivo.

- **Coluna no lake**: o nome gravado no arquivo, já padronizado. **Na fonte**: o cabeçalho com que a fonte publica a coluna.
- **Tipo**: o tipo declarado no contrato de colunas. O valor é convertido na carga e gravado já com esse tipo (`texto`, `inteiro`, `decimal`, `número`, `data`, `data e hora`, `hora` ou `lógico`); `decimal` guarda o valor exato, sem arredondamento de ponto flutuante. As datas e horas são lidas no formato da fonte e gravadas no padrão do lake.
- **Nulos**: o campo vazio e os marcadores de ausência que o contrato declara (as sentinelas) viram nulo. O valor que não converte ao tipo também vira nulo e é contado no rodapé do Parquet; se passa do limite do contrato, a carga falha em vez de gravar dado ruim.
- **Período**: o primeiro e o último período, nas partições do lake, em que a coluna aparece; `—` quando o dataset não tem partição de período.

<!-- /gerado:legenda-variaveis -->

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ` | texto | Cadastro Nacional de Pessoas Jurídicas. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `companhia_incentivada_registrada` | `ST_CIA_INCENT_REG` | lógico | Indica se cia incentivada é registrada ou não. | — | — |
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
| `sigla_uf` | `UF` | texto | Unidade da Federação. | — | — |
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
| `cep_responsavel` | `CEP_RESP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone_responsavel` | `DDD_TEL_RESP` | texto | Código de DDD (Telefone) do responsável. | — | — |
| `telefone_responsavel` | `TEL_RESP` | texto | Telefone do responsável. | — | — |
| `ddd_fax_responsavel` | `DDD_FAX_RESP` | texto | Código de DDD (FAX) do responsável. | — | — |
| `fax_responsavel` | `FAX_RESP` | texto | FAX do responsável. | — | — |
| `email_responsavel` | `EMAIL_RESP` | texto | Endereço de e-mail do responsável. | — | — |
| `cnpj_auditor` | `CNPJ_AUDITOR` | texto | CNPJ do Auditor. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_auditor` | `AUDITOR` | texto | Nome do Auditor. | — | — |

## No lake
- Dataset `cvm/cia-incent-cad`, sem partição; um arquivo Parquet por CSV, com o nome `cia-incent-cad.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-incent-cad.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 47 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`cia-incent-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **O arquivo é o retrato do dia.** O histórico de situação só existe nas cópias do bruto que você guardar (cada versão tem o carimbo `@AAAAMMDD`); o lake guarda só a mais recente.
- **Dados de contato e de pessoas.** O cadastro traz endereço, telefone, e-mail e nome de responsáveis; parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **CNPJ repetido.** 3.570 linhas para 2.994 CNPJ (402 CNPJ aparecem mais de uma vez): uma companhia pode ter mais de um registro.
- **Colunas vazias.** `categoria_registro` e `data_inicio_categoria` não estão preenchidas em nenhuma das 3.570 linhas e `responsavel`, só em 2.100.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Companhias incentivadas por situação e registro.

```python
import duckdb

duckdb.sql("""
    SELECT situacao, companhia_incentivada_registrada, count(*) AS companhias
    FROM read_parquet('lake/cvm/cia-incent-cad/cia-incent-cad.parquet')
    GROUP BY 1, 2
    ORDER BY 3 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_incent-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_INCENT/CAD/DADOS/
