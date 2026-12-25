---
dataset:
  id: fie-balancete
  fonte: cvm
  titulo: "Fundos Estruturados: Documentos: Balancete (CVM)"
  resumo: "Balancete mensal dos fundos estruturados (FAPI, FIIM, FMAI, FMP-FGTS e FMP-FGTS CL): o saldo de cada conta do plano contábil (COFI) de cada fundo ou classe, no fim de cada mês, desde 2024-01. É a continuação do [`fie-balancete-historico`](fie-balancete-historico.md), que traz o mesmo balancete em arquivos anuais de 2005 a 2023."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fie-doc-balancete
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balancete"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses"
  cobertura: {inicio: 2024-01, fim: em-curso}
  unidade: "o saldo de uma conta contábil de um fundo (ou classe) em um mês"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (arquivo por mês; `data_competencia` é o último dia do mês)"}
  formato_bruto: "ZIP mensal com um CSV (ponto e vírgula, ISO-8859-1) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [cnpj, tipo_fundo_classe, data_competencia, plano_conta_balancete, codigo_conta_balancete], colunas: 6}
  unidades_de_medida:
    valor_saldo_balancete: "R$"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Fundos Estruturados: Documentos: Balancete

## Resumo

Balancete mensal dos fundos estruturados (FAPI, FIIM, FMAI, FMP-FGTS e FMP-FGTS CL): o saldo de cada conta do plano contábil (COFI) de cada fundo ou classe, no fim de cada mês, desde 2024-01. É a continuação do [`fie-balancete-historico`](fie-balancete-historico.md), que traz o mesmo balancete em arquivos anuais de 2005 a 2023.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fie-balancete` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fie-doc-balancete |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balancete |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses |
| Cobertura | 2024-01 a em-curso |
| Unidade (uma linha) | o saldo de uma conta contábil de um fundo (ou classe) em um mês |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (arquivo por mês; `data_competencia` é o último dia do mês) |
| Formato bruto | ZIP mensal com um CSV (ponto e vírgula, ISO-8859-1) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `cnpj`, `tipo_fundo_classe`, `data_competencia`, `plano_conta_balancete`, `codigo_conta_balancete` |
| Colunas | 6 |
| Unidades de medida | `valor_saldo_balancete`: R$ |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fie-doc-balancete). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIE/DOC/BALANCETE/DADOS/`.
- O catálogo do fetcher lista 36 arquivo(s) em 2026-12-25: de `balancete_fie_202401.zip` a `balancete_fie_202612.zip` (o do mês corrente ainda pode não existir).
- O portal declara os balancetes dos últimos doze meses, atualizados semanalmente, e o histórico desde 2005 em arquivos não sujeitos à política de atualização (`HIST/`).
- No bruto, o arquivo fica em `fie-balancete/fie-balancete_AAAA-MM@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: três arquivos (2024-01, 2025-06 e 2026-11; 62 a 145 KB) foram baixados e convertidos inteiros em 2026-12-25: 3 Parquet e 45.579 linhas, iguais às do bruto; os outros 32 meses não foram baixados (limite do recorte).

## Conteúdo

- Unidade de análise: o saldo de uma conta contábil de um fundo (ou classe) em um mês.
- No recorte: 9.858 linhas em 2024-01 (111 fundos e classes, 222 contas), 12.848 em 2025-06 (148 e 216) e 22.873 em 2026-11 (262 e 235). Todas usam o plano `COFI`.
- O tipo é `CLASSES FIIM` (28.091), `FIIM` (14.066), `CLASSE FIF/FAPI` (2.012) e `FAPI` (1.410): os fundos de índice de mercado (FIIM) e os de aposentadoria programada (FAPI) e suas classes.
- O mesmo CNPJ pode aparecer com dois tipos (`FAPI` e `CLASSE FIF/FAPI`, o fundo e a classe de cotas que o sucede) e com os mesmos saldos: em 2025-06, 110 pares de linhas só diferem no tipo. A chave é `cnpj`, `tipo_fundo_classe`, `data_competencia`, `plano_conta_balancete` e `codigo_conta_balancete`, única nos 3 arquivos.
- Uma tabela, com 6 colunas; 45.579 linhas no recorte convertido (3 arquivo(s)).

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
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo de fundo/classe. | — | 2024-01 a 2026-11 |
| `cnpj` | `CNPJ_FUNDO_CLASSE` | texto | CNPJ do fundo/classe. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2024-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2024-01 a 2026-11 |
| `plano_conta_balancete` | `PLANO_CONTA_BALCTE` | texto | Plano contábil utilizado no balancete. | — | 2024-01 a 2026-11 |
| `codigo_conta_balancete` | `CD_CONTA_BALCTE` | texto | Código da conta. | — | 2024-01 a 2026-11 |
| `valor_saldo_balancete` | `VL_SALDO_BALCTE` | decimal | Saldo da conta. | R$ | 2024-01 a 2026-11 |

## No lake
- Dataset `cvm/fie-balancete`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fie-balancete.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 6 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fie-balancete.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dois datasets para a série inteira.** De 2005 a 2023 os dados estão no `fie-balancete-historico` (`ano=`); de 2024-01 em diante, aqui (`ano=`/`mes=`). Os nomes das colunas da fonte mudaram com a RCVM 175 (`TP_FUNDO` e `CNPJ_FUNDO` viraram `TP_FUNDO_CLASSE` e `CNPJ_FUNDO_CLASSE`) e as duas formas são a mesma coluna do lake.
- **Plano de contas.** `plano_conta_balancete` é `COFI` neste dataset; o histórico usa `COSIF` até 2014 e `COFI` depois. Compare contas só dentro do mesmo plano.
- **Reapresentação.** A CVM reenvia os últimos doze meses toda semana: o arquivo de um mês pode mudar até o mês ser fechado.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Saldo total por tipo de fundo ou classe em 2026-11 (some só contas do mesmo nível do plano).

```python
import duckdb

duckdb.sql("""
    SELECT tipo_fundo_classe, count(DISTINCT cnpj) AS fundos, count(*) AS contas
    FROM read_parquet('lake/cvm/fie-balancete/ano=2026/mes=11/*.parquet')
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-doc-balancete
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIE/DOC/BALANCETE/DADOS/
