---
dataset:
  id: fie-balanco
  fonte: cvm
  titulo: "Fundos Estruturados: Documentos: Balanço Semestral (CVM)"
  resumo: "Balanço semestral dos fundos de investimento estruturados (FI-FGTS, FIIM, FIP, FMAI, FMIEE, FMP-FGTS, FMP-FGTS CL e FUNCINE): o saldo de cada conta do plano contábil (COSIF) de cada fundo, em 2005 a 2020 (série encerrada)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fie-doc-balanco
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balanco"
  periodicidade: "anual (um arquivo por ano, de 2005 a 2020; o portal declara atualização semanal dos últimos cinco anos, mas o espelho não tem arquivo depois de 2020)"
  cobertura: {inicio: 2005-09, fim: 2020-06}
  unidade: "o saldo de uma conta contábil de um fundo em uma data de competência (fim de semestre)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "semestral (a data de competência é o fim do semestre; o arquivo é anual)"}
  formato_bruto: "ZIP anual com um CSV (ponto e vírgula, ISO-8859-1) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [cnpj, data_competencia, plano_conta_balanco, codigo_conta_balanco], colunas: 6}
  unidades_de_medida:
    valor_saldo_balanco: "R$"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Fundos Estruturados: Documentos: Balanço Semestral

## Resumo

Balanço semestral dos fundos de investimento estruturados (FI-FGTS, FIIM, FIP, FMAI, FMIEE, FMP-FGTS, FMP-FGTS CL e FUNCINE): o saldo de cada conta do plano contábil (COSIF) de cada fundo, em 2005 a 2020 (série encerrada).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fie-balanco` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fie-doc-balanco |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balanco |
| Periodicidade | anual (um arquivo por ano, de 2005 a 2020; o portal declara atualização semanal dos últimos cinco anos, mas o espelho não tem arquivo depois de 2020) |
| Cobertura | 2005-09 a 2020-06 |
| Unidade (uma linha) | o saldo de uma conta contábil de um fundo em uma data de competência (fim de semestre) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: semestral (a data de competência é o fim do semestre; o arquivo é anual) |
| Formato bruto | ZIP anual com um CSV (ponto e vírgula, ISO-8859-1) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `cnpj`, `data_competencia`, `plano_conta_balanco`, `codigo_conta_balanco` |
| Colunas | 6 |
| Unidades de medida | `valor_saldo_balanco`: R$ |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fie-doc-balanco). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIE/DOC/BALANCO/DADOS/`.
- O catálogo do fetcher lista 16 arquivo(s): de `balanco_fie_2005.zip` a `balanco_fie_2020.zip` (série encerrada: o catálogo não gera anos depois de 2020).
- O arquivo de 2020 tem `Last-Modified` de 2026-12-19; os de 2005 a 2015, de 2022-05-09.
- No bruto, o arquivo fica em `fie-balanco/fie-balanco_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: três arquivos (2005, 2012 e 2020; 0,6 a 89 KB) foram baixados e convertidos inteiros em 2026-12-25: 3 Parquet e 21.371 linhas, iguais às do bruto; os outros 13 anos não foram baixados (limite do recorte).

## Conteúdo

- Unidade de análise: o saldo de uma conta contábil de um fundo em uma data de competência (fim de semestre).
- No recorte: 5.288 linhas em 2005 (119 fundos; datas de 2005-09-30 a 2005-12-31), 16.035 em 2012 (231; de 2012-02-29 a 2012-12-31) e 48 em 2020 (2 fundos; 2020-06-30), todas com o plano `COSIF` e 164 códigos de conta distintos.
- O tipo é `FIP` (16.650 linhas de 239 fundos), `FMP-FGTS` (3.506), `FMIEE` (650), `FMP-FGTS CL` (305), `FUNCINE` (219) e `FMAI` (41).
- Uma tabela, com 6 colunas; 21.371 linhas no recorte convertido (3 arquivo(s)).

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
| `tipo_fundo_classe` | `TP_FUNDO` | texto | Tipo de fundo. | — | 2005 a 2020 |
| `cnpj` | `CNPJ_FUNDO` | texto | CNPJ do fundo. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2005 a 2020 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2005 a 2020 |
| `plano_conta_balanco` | `PLANO_CONTA_BALANCO` | texto | Plano contábil utilizado no balanço. | — | 2005 a 2020 |
| `codigo_conta_balanco` | `CD_CONTA_BALANCO` | texto | Código da conta. | — | 2005 a 2020 |
| `valor_saldo_balanco` | `VL_SALDO_BALANCO` | decimal | Saldo da conta. | R$ | 2005 a 2020 |

## No lake
- Dataset `cvm/fie-balanco`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fie-balanco.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 6 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fie-balanco.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Série encerrada e esparsa.** O arquivo de 2020 tem só 48 linhas; os arquivos dos anos recentes não existem no espelho. Para balanços de fundos estruturados mais novos use o `fie-balancete`.
- **Datas de competência.** Não são só 30/06 e 31/12: 2005 começa em 2005-09-30 e 2012 tem datas de fevereiro a dezembro.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Fundos e contas por ano e tipo de fundo.

```python
import duckdb

duckdb.sql("""
    SELECT ano, tipo_fundo_classe, count(DISTINCT cnpj) AS fundos, count(*) AS linhas
    FROM read_parquet('lake/cvm/fie-balanco/ano=*/*.parquet', hive_partitioning = true)
    GROUP BY 1, 2
    ORDER BY 1, 4 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balanco
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIE/DOC/BALANCO/DADOS/
