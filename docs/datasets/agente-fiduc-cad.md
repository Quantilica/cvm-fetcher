---
dataset:
  id: agente-fiduc-cad
  fonte: cvm
  titulo: "Agentes Fiduciários: Informação Cadastral (CVM)"
  resumo: "Cadastro dos agentes fiduciários registrados na CVM (Resolução CVM 17), em duas tabelas: pessoas físicas e pessoas jurídicas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/agente_fiduc-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/agente_fiduc-cad"
  periodicidade: "diária (a CVM atualiza os arquivos todos os dias)"
  cobertura: {inicio: 2026-11, fim: em-curso}
  unidade: "um agente fiduciário (pessoa física ou jurídica)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 16}
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Agentes Fiduciários: Informação Cadastral

## Resumo

Cadastro dos agentes fiduciários registrados na CVM (Resolução CVM 17), em duas tabelas: pessoas físicas e pessoas jurídicas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/agente-fiduc-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/agente_fiduc-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/agente_fiduc-cad |
| Periodicidade | diária (a CVM atualiza os arquivos todos os dias) |
| Cobertura | 2026-11 a em-curso |
| Unidade (uma linha) | um agente fiduciário (pessoa física ou jurídica) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 16 |
| Unidades de medida | — |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/agente_fiduc-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/AGENTE_FIDUC/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo(s): de `cad_agente_fiduc.zip` a `cad_agente_fiduc.zip`. Em 2026-11-15 conferimos 2 arquivos Parquet convertidos de 1 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `agente-fiduc-cad/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um agente fiduciário (pessoa física ou jurídica).
- Este dataset reúne 2 tabelas (um CSV por tabela em cada ZIP), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<zip>__<csv>.parquet`:

| Tabela (nome do CSV sem o ano) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no maior arquivo) |
|---|---|---|---|
| `cad_agente_fiduc_pf` | 5 | 47 | não determinada |
| `cad_agente_fiduc_pj` | 15 | 71 | `cnpj`, `data_registro` |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Os arquivos de uma mesma competência ligam-se por identificador do documento ou do fundo (veja as colunas de cada tabela).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `data_registro` | `DT_REG` | data | Data de registro. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. | — | — |
| `situacao` | `SIT` | texto | Situação. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. | — | — |
| `nome_agente_fiduc` | `AGENTE_FIDUC` | texto | Nome do Agente Fiduciário. Só na tabela cad_agente_fiduc_pf. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Só na tabela cad_agente_fiduc_pj. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. Só na tabela cad_agente_fiduc_pj. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. Só na tabela cad_agente_fiduc_pj. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. Só na tabela cad_agente_fiduc_pj. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. Só na tabela cad_agente_fiduc_pj. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. Só na tabela cad_agente_fiduc_pj. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só na tabela cad_agente_fiduc_pj. | — | — |
| `nome_pais` | `PAIS` | texto | País. Só na tabela cad_agente_fiduc_pj. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Só na tabela cad_agente_fiduc_pj. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone` | `DDD_TEL` | texto | Código de DDD (Telefone). Só na tabela cad_agente_fiduc_pj. | — | — |
| `telefone` | `TEL` | texto | Telefone. Só na tabela cad_agente_fiduc_pj. | — | — |

## No lake
- Dataset `cvm/agente-fiduc-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/agente-fiduc-cad.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_REG` vira `data_registro`, `DT_CANCEL` vira `data_cancelamento`, `SIT` vira `situacao`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 16 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- O esquema de referência (`agente-fiduc-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Dados de contato e identificação.** Há colunas de endereço, telefone, e-mail ou CPF (`logradouro`, ...); parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 16 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cep` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Linhas por arquivo de origem (tabela) no dataset.

```python
import duckdb

duckdb.sql("""
    SELECT filename, count(*) AS linhas
    FROM read_parquet('lake/cvm/agente-fiduc-cad/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/agente_fiduc-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/AGENTE_FIDUC/CAD/
