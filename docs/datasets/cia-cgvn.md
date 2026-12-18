---
dataset:
  id: cia-cgvn
  fonte: cvm
  titulo: "Cias Abertas: Documentos: Informe do Código de Governança (ICBGC) - Co (CVM)"
  resumo: "Informe do Código Brasileiro de Governança Corporativa (ICBGC, 'pratique ou explique'): a adoção, por cada companhia aberta, das práticas recomendadas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-doc-cgvn
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-cgvn"
  periodicidade: "anual (um arquivo por ano de referência; a CVM atualiza o do ano corrente todos os dias)"
  cobertura: {inicio: 2018, fim: em-curso}
  unidade: "um informe de governança de uma companhia aberta, ou uma prática dentro do informe (conforme a tabela)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (ano de referência)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 19}
  unidades_de_medida:
    versao: "versão do documento"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Cias Abertas: Documentos: Informe do Código de Governança (ICBGC) - Co

## Resumo

Informe do Código Brasileiro de Governança Corporativa (ICBGC, 'pratique ou explique'): a adoção, por cada companhia aberta, das práticas recomendadas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-cgvn` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-doc-cgvn |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-cgvn |
| Periodicidade | anual (um arquivo por ano de referência; a CVM atualiza o do ano corrente todos os dias) |
| Cobertura | 2018 a em-curso |
| Unidade (uma linha) | um informe de governança de uma companhia aberta, ou uma prática dentro do informe (conforme a tabela) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (ano de referência) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 19 |
| Unidades de medida | `versao`: versão do documento |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-doc-cgvn). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/CGVN/DADOS/`.
- O catálogo do fetcher lista 9 arquivo(s): de `cgvn_cia_aberta_2018.zip` a `cgvn_cia_aberta_2026.zip`. Em 2026-11-15 conferimos 12 arquivos Parquet convertidos de 6 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `cia-cgvn/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um informe de governança de uma companhia aberta, ou uma prática dentro do informe (conforme a tabela).
- Particionado por `ano`; anos convertidos: 2018 a 2026.
- Este dataset reúne 2 tabelas (um CSV por tabela em cada ZIP), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<zip>__<csv>.parquet`:

| Tabela (nome do CSV sem o ano) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no maior arquivo) |
|---|---|---|---|
| `cgvn_cia_aberta` | 12 | 449 | `codigo_documento` |
| `cgvn_cia_aberta_praticas` | 11 | 23.544 | `codigo_documento`, `codigo_item` |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Os arquivos de uma mesma competência ligam-se por identificador do documento ou do fundo (veja as colunas de cada tabela).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_Companhia` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2018 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2018 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2018 a 2026 |
| `nome_empresarial` | `Nome_Empresarial` | texto | Nome da empresa. | — | 2018 a 2026 |
| `codigo_documento` | `ID_Documento` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. | — | 2018 a 2026 |
| `codigo_cvm` | `Codigo_CVM` | texto | Código CVM. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `categoria` | `Categoria` | texto | Categoria. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `link_download` | `Link_Download` | texto | Endereço para download do documento. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `data_inicio_exercicio_social` | `Data_Inicio_Exercicio_Social` | data | Data de início do Exercício Social. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `data_fim_exercicio_social` | `Data_Fim_Exercicio_Social` | data | Data fim do Exercício Social. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `motivo_reapresentacao` | `Motivo_Reapresentacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: motivo reapresentacao. Só na tabela cgvn_cia_aberta. | — | 2018 a 2026 |
| `codigo_item` | `ID_Item` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id item. Só na tabela cgvn_cia_aberta_praticas. | — | 2018 a 2026 |
| `capitulo` | `Capitulo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: capitulo. Só na tabela cgvn_cia_aberta_praticas. | — | 2018 a 2026 |
| `principio` | `Principio` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: principio. Só na tabela cgvn_cia_aberta_praticas. | — | 2018 a 2026 |
| `pratica_recomendada` | `Pratica_Recomendada` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pratica recomendada. Só na tabela cgvn_cia_aberta_praticas. | — | 2018 a 2026 |
| `pratica_adotada` | `Pratica_Adotada` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pratica adotada. Só na tabela cgvn_cia_aberta_praticas. | — | 2018 a 2026 |
| `explicacao` | `Explicacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: explicacao. Só na tabela cgvn_cia_aberta_praticas. | — | 2018 a 2026 |

## No lake
- Dataset `cvm/cia-cgvn`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-cgvn.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Companhia` vira `cnpj`, `Data_Referencia` vira `data_referencia_documento`, `Versao` vira `versao`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 18 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`cia-cgvn.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 18 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Linhas por ano nos arquivos convertidos.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/cvm/cia-cgvn/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-cgvn
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/CGVN/
