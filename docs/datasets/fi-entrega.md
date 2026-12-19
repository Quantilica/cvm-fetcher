---
dataset:
  id: fi-entrega
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Entrega (CVM)"
  resumo: "Registro das entregas de documentos pelos fundos de investimento à CVM: o tipo de documento, a competência, o momento da entrega e se a entrega está ativa, em duas tabelas (documentos periódicos e eventuais, e documentos diários)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-entrega
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-entrega"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização diária para os dois meses mais recentes e semanal para os demais"
  cobertura: {inicio: 2025-01, fim: em-curso}
  unidade: "uma entrega de documento de um fundo, classe ou subclasse"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (arquivo por mês); a data e a hora da entrega estão em `Data_Hora_Entrega`"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [], colunas: 13}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Entrega

## Resumo

Registro das entregas de documentos pelos fundos de investimento à CVM: o tipo de documento, a competência, o momento da entrega e se a entrega está ativa, em duas tabelas (documentos periódicos e eventuais, e documentos diários).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-entrega` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-entrega |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-entrega |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização diária para os dois meses mais recentes e semanal para os demais |
| Cobertura | 2025-01 a em-curso |
| Unidade (uma linha) | uma entrega de documento de um fundo, classe ou subclasse |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (arquivo por mês); a data e a hora da entrega estão em `Data_Hora_Entrega` |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 13 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-entrega). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/ENTREGA/DADOS/`.
- O catálogo do fetcher lista 23 arquivo(s): de `fi_entrega_documento_202501.zip` a `fi_entrega_documento_202611.zip`.
- Em 2026-11-16 conferimos 4 arquivos Parquet convertidos de 2 arquivo(s) de origem (amostra: 2025-01, 2026-10).
- No bruto, o arquivo fica em `fi-entrega/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: uma entrega de documento de um fundo, classe ou subclasse.
- Particionado por `ano` e `mes`; o catálogo cobre 2025-01 a 2026-11, e conferimos as amostras 2025-01, 2026-10.
- Em 2026-10, `fi_entrega_documento` tem 85.804 linhas e `fi_entrega_documento_diario` 1.395.474. Os tipos mais frequentes de `tipo_documento` na primeira tabela são `CDA` (29.563), `BALANCETE` (24.028), `PERFIL` (16.792) e `INF MENS FIDC` (4.565) no arquivo de 2026-10, e `DIÁRIO FUNDOS` na segunda.
- `codigo_documento` identifica o documento entregue; `ativo` assume `S` ou `N` e o dicionário da CVM não o descreve; no arquivo diário de 2026-10, para um mesmo fundo, tipo de documento e competência com mais de uma entrega, o padrão dominante é uma só entrega `S` e as demais `N` (535.912 + 316.431 linhas `N` contra 543.131 `S`).
- Este dataset reúne 2 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `fi_entrega_documento` | 11 | 114.558 | `codigo_subclasse`, `codigo_documento` | documentos periódicos e eventuais (CDA, balancete, perfil, lâmina, regulamento e outros) |
| `fi_entrega_documento_diario` | 11 | 1.395.474 | `codigo_subclasse`, `codigo_documento` | documentos diários (informe diário), um por dia de competência |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_fundo_classe` | `Tipo_Fundo_Classe` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é Tipo_Fundo_Classe: o tipo da classe). | — | 2025-01 a 2026-12 |
| `cnpj` | `CNPJ_Fundo_Classe` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_classe` (a coluna da fonte é CNPJ_Fundo_Classe: o CNPJ da classe de cotas). | — | 2025-01 a 2026-12 |
| `codigo_subclasse` | `ID_Subclasse` | texto | Identificador da subclasse. | — | 2025-01 a 2026-12 |
| `tipo_documento` | `Tipo_Documento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo documento. | — | 2025-01 a 2026-12 |
| `data_inicio_competencia` | `Data_Inicio_Competencia` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio competencia. | — | 2025-01 a 2026-12 |
| `data_fim_competencia` | `Data_Fim_Competencia` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data fim competencia. | — | 2025-01 a 2026-12 |
| `codigo_documento` | `ID_Documento` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. | — | 2025-01 a 2026-12 |
| `data_hora_entrega` | `Data_Hora_Entrega` | data e hora | Sem descrição no dicionário da CVM; pelo nome da coluna: data hora entrega. | — | 2025-01 a 2026-12 |
| `tipo_apresentacao` | `Tipo_Apresentacao` | texto | Tipo de Apresentação. | — | 2025-01 a 2026-12 |
| `ativo` | `Ativo` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo. | — | 2025-01 a 2026-12 |
| `sistema_origem` | `Sistema_Origem` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sistema origem. | — | 2025-01 a 2026-12 |

## No lake
- Dataset `cvm/fi-entrega`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-entrega.columns.toml`, empacotado com o fetcher): nomes por extenso (`Tipo_Fundo_Classe` vira `tipo_fundo_classe`, `CNPJ_Fundo_Classe` vira `cnpj`, `ID_Subclasse` vira `codigo_subclasse`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 11 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-entrega.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **CNPJ com 14 dígitos; a fonte perde o zero à esquerda.** A fonte publica `cnpj` sem máscara e, em cerca de 2,6% dos registros, sem os zeros à esquerda (13, 12 ou 11 dígitos); o conversor repõe os zeros até 14 posições.
- **Reapresentações.** Uma competência pode ter várias entregas (`tipo_apresentacao`: apresentação ou reapresentação); `ativo` (lógico; `S`/`N` na fonte) marca com verdadeiro a entrega que prevalece e com falso as demais (o dicionário da CVM não o descreve; é o padrão observado no arquivo de 2026-10). Filtre `ativo` antes de contar entregas.
- **Janela de doze meses.** O portal publica os últimos doze meses e arquivos históricos desde 2021; o catálogo do fetcher parte de 2025-01 e lista 23 arquivos.
- **`codigo_subclasse` quase sempre vazio.** A coluna é nula em mais de 98% das linhas da tabela de documentos: a entrega é por fundo ou classe, raramente por subclasse.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 11 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Entregas por tipo de documento e mês, só as ativas.

```python
import duckdb

duckdb.sql("""
    SELECT ano, mes, tipo_documento, count(*) AS entregas
    FROM read_parquet('lake/cvm/fi-entrega/**/fi_entrega_documento_20*__fi_entrega_documento_20*.parquet', hive_partitioning = true, union_by_name = true)
    WHERE ativo
    GROUP BY ALL
    ORDER BY ano, mes, entregas DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-entrega
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/ENTREGA/
