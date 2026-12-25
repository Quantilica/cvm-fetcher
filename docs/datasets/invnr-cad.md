---
dataset:
  id: invnr-cad
  fonte: cvm
  titulo: "Representantes de Investidores Não Residentes: Informação Cadastral (CVM)"
  resumo: "Cadastro dos representantes de investidores não residentes (INVNR) registrados na CVM, em duas tabelas: as pessoas físicas (só nome, datas de registro e situação) e as pessoas jurídicas (denominação, situação, patrimônio líquido, endereço e contato)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/invnr-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/invnr-cad"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 1986-05, fim: em-curso}
  unidade: "um representante de investidores não residentes, pessoa física (tabela `pf`) ou jurídica (tabela `pj`)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 24}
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
    - {coluna: nome, categoria: "nome de pessoa física (representante, tabela `pf`)"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Representantes de Investidores Não Residentes: Informação Cadastral

## Resumo

Cadastro dos representantes de investidores não residentes (INVNR) registrados na CVM, em duas tabelas: as pessoas físicas (só nome, datas de registro e situação) e as pessoas jurídicas (denominação, situação, patrimônio líquido, endereço e contato).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/invnr-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/invnr-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/invnr-cad |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 1986-05 a em-curso |
| Unidade (uma linha) | um representante de investidores não residentes, pessoa física (tabela `pf`) ou jurídica (tabela `pj`) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 24 |
| Unidades de medida | `valor_patrimonio_liquido`: R$ |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `nome` (nome de pessoa física (representante, tabela `pf`)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/invnr-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/INVNR/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `cad_invnr_repres.zip`.
- No bruto, o arquivo fica em `invnr-cad/invnr-cad@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (76 KB, 2 CSV) foi baixado e convertido inteiro em 2026-12-25: 2 Parquet e 2.258 linhas, iguais às do bruto (2 `cep` com menos de 7 dígitos viraram nulo, `cast_nulls`).

## Conteúdo

- Unidade de análise: um representante de investidores não residentes, pessoa física (tabela `pf`) ou jurídica (tabela `pj`).
- Pessoas físicas: 1.370 linhas, todas `CANCELADA`, registradas de 1986-05-23 a 2014-07-11.
- Pessoas jurídicas: 888 linhas e 799 CNPJ distintos; 799 `CANCELADA`, 88 `EM FUNCIONAMENTO NORMAL` e 1 em `LIQUIDAÇÃO EXTRAJUDICIAL`; registradas de 1988-06-20 a 2026-08-13.

- Este dataset reúne 2 tabela(s) (um arquivo por tabela), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `cad_invnr_repres_pf` | 0 | 1.370 | 1.370 | representantes pessoas físicas: nome, datas de registro e de cancelamento e situação |
| `cad_invnr_repres_pj` | 22 | 888 | 888 | representantes pessoas jurídicas: denominação, situação, patrimônio líquido, endereço e contato |

- Não há uma chave única comum às tabelas.

## Variáveis

<!-- gerado:legenda-variaveis -->

Cada linha é uma coluna do Parquet do lake, na ordem do arquivo.

- **Coluna no lake**: o nome gravado no arquivo, já padronizado. **Na fonte**: o cabeçalho com que a fonte publica a coluna.
- **Tipo**: o tipo declarado no contrato de colunas. O valor é convertido na carga e gravado já com esse tipo (`texto`, `inteiro`, `decimal`, `número`, `data`, `data e hora`, `hora` ou `lógico`); `decimal` guarda o valor exato, sem arredondamento de ponto flutuante. As datas e horas são lidas no formato da fonte e gravadas no padrão do lake.
- **Nulos**: o campo vazio e os marcadores de ausência que o contrato declara (as sentinelas) viram nulo. O valor que não converte ao tipo também vira nulo e é contado no rodapé do Parquet; se passa do limite do contrato, a carga falha em vez de gravar dado ruim.
- **Unidade / códigos**: a unidade de medida da coluna ou o significado dos códigos; `—` quando o contrato não informa.
- **Período**: o primeiro e o último período, nas partições do lake, em que a coluna aparece; `—` quando o dataset não tem partição de período.

<!-- /gerado:legenda-variaveis -->

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome` | `NOME` | texto | Nome da Pessoa Física. Só na tabela cad_invnr_repres_pf. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. | — | — |
| `motivo_cancelamento` | `MOTIVO_CANCEL` | texto | Motivo de cancelamento. | — | — |
| `situacao` | `SIT` | texto | Situação. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. | — | — |
| `cnpj` | `CNPJ` | texto | Cadastro Nacional de Pessoas Jurídicas. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Só na tabela cad_invnr_repres_pj. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. Só na tabela cad_invnr_repres_pj. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. Só na tabela cad_invnr_repres_pj. | — | — |
| `controle_acionario` | `CONTROLE_ACIONARIO` | texto | Controle Acionário. Só na tabela cad_invnr_repres_pj. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. Só na tabela cad_invnr_repres_pj. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. Só na tabela cad_invnr_repres_pj. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. Só na tabela cad_invnr_repres_pj. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. Só na tabela cad_invnr_repres_pj. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. Só na tabela cad_invnr_repres_pj. | — | — |
| `sigla_uf` | `UF` | texto | Unidade da Federação. Só na tabela cad_invnr_repres_pj. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. Só na tabela cad_invnr_repres_pj. | — | — |
| `ddd_telefone` | `DDD_TEL` | texto | Código de DDD (Telefone). Só na tabela cad_invnr_repres_pj. | — | — |
| `telefone` | `TEL` | texto | Telefone. Só na tabela cad_invnr_repres_pj. | — | — |
| `ddd_fax` | `DDD_FAX` | texto | Código de DDD (FAX). Só na tabela cad_invnr_repres_pj. | — | — |
| `fax` | `FAX` | texto | FAX. Só na tabela cad_invnr_repres_pj. | — | — |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só na tabela cad_invnr_repres_pj. | R$ | — |
| `data_patrimonio_liquido` | `DT_PATRIM_LIQ` | data | Data do patrimônio líquido. Só na tabela cad_invnr_repres_pj. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. Só na tabela cad_invnr_repres_pj. | — | — |

## No lake
- Dataset `cvm/invnr-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/invnr-cad.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 24 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`invnr-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dados pessoais.** A tabela de pessoas físicas é só nome (`nome`) e datas: 1.370 nomes de pessoas físicas. O fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **O arquivo é o retrato do dia.** O histórico de situação só existe nas cópias do bruto que você guardar (cada versão tem o carimbo `@AAAAMMDD`); o lake guarda só a mais recente.
- **Colunas de outra tabela ficam fora.** A tabela `pf` só tem seis colunas e a `pj`, 23; o contrato é a união das duas.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Representantes pessoas jurídicas em funcionamento por UF.

```python
import duckdb

duckdb.sql("""
    SELECT sigla_uf, count(*) AS representantes
    FROM read_parquet('lake/cvm/invnr-cad/invnr-cad__cad_invnr_repres_pj.parquet')
    WHERE situacao = 'EM FUNCIONAMENTO NORMAL'
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/invnr-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/INVNR/CAD/DADOS/
