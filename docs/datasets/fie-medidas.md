---
dataset:
  id: fie-medidas
  fonte: cvm
  titulo: "Fundos Estruturados: Medidas (CVM)"
  resumo: "Medidas dos fundos estruturados (FIP, FIDC, FII e outros): o patrimônio líquido e o número de cotistas de cada fundo ou classe no fim de cada mês, em um CSV por mês desde 2017-01."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fie-medidas
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-medidas"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses"
  cobertura: {inicio: 2017-01, fim: em-curso}
  unidade: "o patrimônio líquido e o número de cotistas de um fundo (ou classe) em um mês"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (arquivo por mês; `data_competencia` é o último dia do mês)"}
  formato_bruto: "CSV mensal (ponto e vírgula, ISO-8859-1) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [cnpj, data_competencia], colunas: 6}
  unidades_de_medida:
    valor_patrimonio_liquido: "R$"
    numero_cotistas: "unidades"
  dados_pessoais: nenhum
  eras:
    - {desde: 2017-01, mudanca: "o número de cotistas vem em branco em parte dos fundos nos primeiros arquivos (302 de 888 linhas em 2017-01)"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Fundos Estruturados: Medidas

## Resumo

Medidas dos fundos estruturados (FIP, FIDC, FII e outros): o patrimônio líquido e o número de cotistas de cada fundo ou classe no fim de cada mês, em um CSV por mês desde 2017-01.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fie-medidas` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fie-medidas |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-medidas |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses |
| Cobertura | 2017-01 a em-curso |
| Unidade (uma linha) | o patrimônio líquido e o número de cotistas de um fundo (ou classe) em um mês |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (arquivo por mês; `data_competencia` é o último dia do mês) |
| Formato bruto | CSV mensal (ponto e vírgula, ISO-8859-1) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `cnpj`, `data_competencia` |
| Colunas | 6 |
| Unidades de medida | `valor_patrimonio_liquido`: R$; `numero_cotistas`: unidades |
| Dados pessoais | nenhum |
| Eras | 2017-01: o número de cotistas vem em branco em parte dos fundos nos primeiros arquivos (302 de 888 linhas em 2017-01) |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fie-medidas). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIE/MEDIDAS/DADOS/`.
- O catálogo do fetcher lista 120 arquivo(s) em 2026-12-25: de `medidas_mes_fie_201701.csv` a `medidas_mes_fie_202612.csv` (o do mês corrente ainda pode não existir).
- O portal declara as medidas dos últimos doze meses atualizadas semanalmente e o histórico desde 2017-01. O dicionário traz a coluna `NR_COTST` como `numeric 33/0` e o espelho tem também uma cópia em CSV do dicionário (`meta_medidas_mes_fie.csv`).
- No bruto, o arquivo fica em `fie-medidas/fie-medidas_AAAA-MM@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: três arquivos (2017-01, 2021-06 e 2026-11; 0,1 a 0,8 MB) foram baixados e convertidos inteiros em 2026-12-25: 3 Parquet e 10.092 linhas, iguais às do bruto; os outros 117 meses não foram baixados (limite do recorte).

## Conteúdo

- Unidade de análise: o patrimônio líquido e o número de cotistas de um fundo (ou classe) em um mês.
- No recorte: 888 linhas em 2017-01, 3.197 em 2021-06 e 6.007 em 2026-11, uma por fundo ou classe (`cnpj` único em cada mês). Em 2017-01: `FIDC` (586), `F.I.I.` (301) e `FIP` (1); em 2026-11, `Classes - FIDC` (4.564), `Classes - FII` (1.394), `FIDC` (34) e `F.I.I.` (15).
- O patrimônio líquido tem 91 valores negativos no recorte; em 2017-01 o número de cotistas está em branco em 302 das 888 linhas.
- Uma tabela, com 6 colunas; 10.092 linhas no recorte convertido (3 arquivo(s)).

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
| `tipo_fundo_classe` | `TP_FUNDO` | texto | Tipo de fundo. | — | 2017-01 a 2026-11 |
| `cnpj` | `CNPJ_FUNDO` | texto | CNPJ do fundo. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2017-01 a 2026-11 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2017-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2017-01 a 2026-11 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. | R$ | 2017-01 a 2026-11 |
| `numero_cotistas` | `NR_COTST` | inteiro | Número de cotistas. | unidades | 2017-01 a 2026-11 |

## No lake
- Dataset `cvm/fie-medidas`, particionado por `ano` e `mes`; um arquivo Parquet por CSV, com o nome `<arquivo>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fie-medidas.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 6 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fie-medidas.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Nomes de tipo mudam.** `FIDC` e `F.I.I.` (até a RCVM 175) viram `Classes - FIDC` e `Classes - FII`; some só depois de uniformizar o tipo.
- **Tipos nos meses baixados.** O portal diz "FIP, FIDC, FII, etc.": em 2017-01 há `FIDC`, `F.I.I.` e `FIP`; em 2021-06, também `FUNCINE` (8 linhas); em 2026-11, só `Classes - FIDC`, `Classes - FII`, `FIDC` e `F.I.I.`.
- **Cotistas em branco.** `numero_cotistas` é nulo em 34% das linhas de 2017-01 e nunca nulo nos outros dois meses baixados.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Patrimônio líquido total e fundos por tipo em 2026-11.

```python
import duckdb

duckdb.sql("""
    SELECT tipo_fundo_classe, count(*) AS fundos, sum(valor_patrimonio_liquido) AS pl, sum(numero_cotistas) AS cotistas
    FROM read_parquet('lake/cvm/fie-medidas/ano=2026/mes=11/*.parquet')
    GROUP BY 1
    ORDER BY 3 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fie-medidas
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIE/MEDIDAS/DADOS/
