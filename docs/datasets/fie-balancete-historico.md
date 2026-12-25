---
dataset:
  id: fie-balancete-historico
  fonte: cvm
  titulo: "Fundos Estruturados: Documentos: Balancete, histórico anual (CVM)"
  resumo: "Balancete dos fundos estruturados (FAPI, FIIM, FMAI, FMP-FGTS e FMP-FGTS CL) nos arquivos anuais que a CVM publica de 2005 a 2023, anteriores ao balancete mensal do [`fie-balancete`](fie-balancete.md) (que começa em 2024-01): o saldo de cada conta do plano contábil (COSIF até 2014 e COFI depois) de cada fundo, no fim de cada mês."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fie-doc-balancete
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balancete"
  periodicidade: "anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização"
  cobertura: {inicio: 2005-01, fim: 2023-12}
  unidade: "o saldo de uma conta contábil de um fundo em um mês"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (os 12 meses do ano no mesmo arquivo; `data_competencia` é o último dia do mês)"}
  formato_bruto: "ZIP anual com um CSV (ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 6}
  unidades_de_medida:
    valor_saldo_balancete: "R$"
  dados_pessoais: nenhum
  eras:
    - {desde: 2005-01, mudanca: "plano de contas COSIF (arquivo de 2005); no arquivo de 2014 há 16.925 linhas COSIF e 97.649 COFI e no de 2023, só COFI; o ano da troca fica entre 2005 e 2014 e não foi conferido"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Fundos Estruturados: Documentos: Balancete, histórico anual

## Resumo

Balancete dos fundos estruturados (FAPI, FIIM, FMAI, FMP-FGTS e FMP-FGTS CL) nos arquivos anuais que a CVM publica de 2005 a 2023, anteriores ao balancete mensal do [`fie-balancete`](fie-balancete.md) (que começa em 2024-01): o saldo de cada conta do plano contábil (COSIF até 2014 e COFI depois) de cada fundo, no fim de cada mês.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fie-balancete-historico` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fie-doc-balancete |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balancete |
| Periodicidade | anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização |
| Cobertura | 2005-01 a 2023-12 |
| Unidade (uma linha) | o saldo de uma conta contábil de um fundo em um mês |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (os 12 meses do ano no mesmo arquivo; `data_competencia` é o último dia do mês) |
| Formato bruto | ZIP anual com um CSV (ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 6 |
| Unidades de medida | `valor_saldo_balancete`: R$ |
| Dados pessoais | nenhum |
| Eras | 2005-01: plano de contas COSIF (arquivo de 2005); no arquivo de 2014 há 16.925 linhas COSIF e 97.649 COFI e no de 2023, só COFI; o ano da troca fica entre 2005 e 2014 e não foi conferido |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fie-doc-balancete). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIE/DOC/BALANCETE/DADOS/HIST/`.
- O catálogo do fetcher lista 19 arquivo(s): de `balancete_fie_2005.zip` a `balancete_fie_2023.zip`.
- O portal descreve a pasta `HIST` como "histórico desde 2005 (arquivos não sujeitos à política de atualização)"; os ZIPs têm `Last-Modified` de 2025-02-02.
- Grupo à parte do `fie-balancete` porque a partição é só por `ano` (ZIP anual).
- No bruto, o arquivo fica em `fie-balancete-historico/fie-balancete-historico_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: três arquivos (2005, 2014 e 2023; 0,6 a 0,7 MB) foram baixados e convertidos inteiros em 2026-12-25: 3 Parquet e 319.593 linhas, iguais às do bruto; os outros 16 anos não foram baixados (limite do recorte).

## Conteúdo

- Unidade de análise: o saldo de uma conta contábil de um fundo em um mês.
- No recorte: 91.575 linhas em 2005 (126 fundos e 215 contas), 114.574 em 2014 (121 e 460) e 113.444 em 2023 (113 e 237); 12 competências (um fim de mês cada) por ano.
- O tipo é `FMP-FGTS` (155.185), `FIIM` (116.359), `FAPI` (34.164), `FMP-FGTS CL` (11.487) e `FMAI` (2.398). 60.380 das 319.593 linhas têm saldo negativo.
- Uma tabela, com 6 colunas; 319.593 linhas no recorte convertido (3 arquivo(s)).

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
| `tipo_fundo_classe` | `TP_FUNDO` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo fundo classe. | — | 2005 a 2023 |
| `cnpj` | `CNPJ_FUNDO` | texto | CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2005 a 2023 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2005 a 2023 |
| `plano_conta_balancete` | `PLANO_CONTA_BALCTE` | texto | Plano contábil utilizado no balancete. | — | 2005 a 2023 |
| `codigo_conta_balancete` | `CD_CONTA_BALCTE` | texto | Código da conta. | — | 2005 a 2023 |
| `valor_saldo_balancete` | `VL_SALDO_BALCTE` | decimal | Saldo da conta. | R$ | 2005 a 2023 |

## No lake
- Dataset `cvm/fie-balancete-historico`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fie-balancete-historico.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 6 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fie-balancete-historico.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dois datasets para a série inteira.** Até 2023-12 os dados estão aqui (`ano=`); de 2024-01 em diante, no `fie-balancete` (`ano=`/`mes=`). Neste dataset a coluna do tipo vem de `TP_FUNDO` e a do CNPJ, de `CNPJ_FUNDO`.
- **Dois planos de contas.** 2005 é só `COSIF`; 2014 tem `COSIF` e `COFI`; 2023, só `COFI`. Os códigos de conta mudam com o plano. A chave `cnpj`, `data_competencia`, `plano_conta_balancete` e `codigo_conta_balancete` é única em 2005 e 2014, mas em 2023 um único CNPJ tem 300 chaves repetidas (600 linhas, de 2023-04 a 2023-10) com saldos diferentes: não há chave única garantida.
- **O arquivo anual é um retrato fechado.** Reapresentações posteriores dos fundos não aparecem aqui.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Contas e saldos por ano e plano de contas.

```python
import duckdb

duckdb.sql("""
    SELECT ano, plano_conta_balancete, count(*) AS linhas, count(DISTINCT cnpj) AS fundos
    FROM read_parquet('lake/cvm/fie-balancete-historico/ano=*/*.parquet', hive_partitioning = true)
    GROUP BY 1, 2
    ORDER BY 1, 2
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balancete
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIE/DOC/BALANCETE/DADOS/HIST/
