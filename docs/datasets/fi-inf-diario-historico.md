---
dataset:
  id: fi-inf-diario-historico
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Informe Diário, histórico anual (CVM)"
  resumo: "Informe diário dos fundos de investimento nos arquivos anuais que a CVM publica para os anos de 2000 a 2020, anteriores ao informe mensal em ZIP do `fi-inf-diario` (que começa em 2021-01): o valor total da carteira, o valor da cota, o patrimônio líquido, a captação e o resgate do dia e o número de cotistas de cada fundo em cada dia útil, em uma tabela. É a continuação para trás do [`fi-inf-diario`](fi-inf-diario.md)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario"
  periodicidade: "anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização"
  cobertura: {inicio: 2000-01, fim: 2020-12}
  unidade: "o informe de um fundo em um dia útil (cota, patrimônio líquido, captação, resgate e cotistas)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "diária (data de competência, `DT_COMPTC`)"}
  formato_bruto: "ZIP anual com um CSV (ponto e vírgula, ASCII ou ISO-8859-1): um CSV por ano em 2000 e um por mês de 2010 em diante, na subpasta `HIST` do espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [cnpj, data_competencia], colunas: 9}
  unidades_de_medida:
    valor_total: "R$"
    valor_quota: "R$"
    valor_patrimonio_liquido: "R$"
    valor_captacao_dia: "R$"
    valor_resgate_dia: "R$"
    numero_cotistas: "cotistas"
  dados_pessoais: nenhum
  eras:
    - {desde: 2000-01, mudanca: "arquivos de 2000 a 2004 trazem o tipo do fundo (`TP_FUNDO`); de 2005 a 2018 a coluna não existe"}
    - {desde: 2019-01, mudanca: "parte dos arquivos de 2019 e todos a partir de 2020-04 voltam a ter o tipo do fundo (`TP_FUNDO`)"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Fundos de Investimento: Documentos: Informe Diário, histórico anual

## Resumo

Informe diário dos fundos de investimento nos arquivos anuais que a CVM publica para os anos de 2000 a 2020, anteriores ao informe mensal em ZIP do `fi-inf-diario` (que começa em 2021-01): o valor total da carteira, o valor da cota, o patrimônio líquido, a captação e o resgate do dia e o número de cotistas de cada fundo em cada dia útil, em uma tabela. É a continuação para trás do [`fi-inf-diario`](fi-inf-diario.md).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-inf-diario-historico` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-inf_diario |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario |
| Periodicidade | anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização |
| Cobertura | 2000-01 a 2020-12 |
| Unidade (uma linha) | o informe de um fundo em um dia útil (cota, patrimônio líquido, captação, resgate e cotistas) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: diária (data de competência, `DT_COMPTC`) |
| Formato bruto | ZIP anual com um CSV (ponto e vírgula, ASCII ou ISO-8859-1): um CSV por ano em 2000 e um por mês de 2010 em diante, na subpasta `HIST` do espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `cnpj`, `data_competencia` |
| Colunas | 9 |
| Unidades de medida | `valor_total`: R$; `valor_quota`: R$; `valor_patrimonio_liquido`: R$; `valor_captacao_dia`: R$; `valor_resgate_dia`: R$; `numero_cotistas`: cotistas |
| Dados pessoais | nenhum |
| Eras | 2000-01: arquivos de 2000 a 2004 trazem o tipo do fundo (`TP_FUNDO`); de 2005 a 2018 a coluna não existe; 2019-01: parte dos arquivos de 2019 e todos a partir de 2020-04 voltam a ter o tipo do fundo (`TP_FUNDO`) |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-inf_diario). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/INF_DIARIO/DADOS/HIST/`.
- O catálogo do fetcher lista 21 arquivo(s): de `inf_diario_fi_2000.zip` a `inf_diario_fi_2020.zip`.
- A pasta mensal `.../INF_DIARIO/DADOS/` (a do `fi-inf-diario`) começa em `inf_diario_fi_202101.zip`; os dois conjuntos não se repetem: o último dia deste é 2020-12-31 e o primeiro do `fi-inf-diario` é 2021-01.
- O portal descreve a pasta `HIST` como "histórico desde 2000 (arquivos não sujeitos à política de atualização)": a CVM não reenvia esses arquivos todo dia, como faz com os dos últimos meses. O catálogo, por isso, não marca nenhuma entrada como publicação pendente.
- É um grupo à parte do `fi-inf-diario` porque a partição é só por `ano` (o ZIP é anual); pôr `ano=` e `ano=`/`mes=` na mesma pasta do lake quebraria a leitura.
- No bruto, o arquivo fica em `fi-inf-diario-historico/fi-inf-diario-historico_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os arquivos de 2000, 2010 e 2020 foram baixados e convertidos inteiros em 2026-12-25 (25 Parquet, 6.782.178 linhas, iguais às do bruto); os cabeçalhos dos outros 18 anos (2001 a 2009 e 2011 a 2019) foram lidos por requisição parcial à central do ZIP, sem baixar o arquivo, e todos têm só colunas do contrato (8 ou 9 colunas).

## Conteúdo

- Unidade de análise: o informe de um fundo em um dia útil (cota, patrimônio líquido, captação, resgate e cotistas).
- Particionado só por `ano`. Cada ZIP anual traz um CSV por mês (a partir de 2010) ou um só (2000); todos saem como Parquet separados, `fi-inf-diario-historico_<ano>__inf_diario_fi_<AAAAMM>.parquet`.
- No recorte convertido: 256 linhas e 6 CNPJ em 2000; 2.290.533 linhas e 10.468 CNPJ em 2010; 4.491.389 linhas e 20.434 CNPJ em 2020 (de 369 mil a 423 mil linhas por mês). O par (`cnpj`, `data_competencia`) não se repete nos três anos.
- A coluna `valor_quota` vem com até 12 casas decimais e `valor_total` pode estar vazia (190 linhas em 2010 e todas em 2000).
- Uma tabela, com 8 colunas; 6.782.178 linhas no recorte convertido (25 arquivo(s)).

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
| `tipo_fundo_classe` | `TP_FUNDO` | texto | Tipo do fundo, como a fonte publica (a coluna TP_FUNDO; só existe nos arquivos de 2000 a 2004 e nos de parte de 2019 em diante; nos de 2005 a 2018 a coluna não existe). No `fi-cad` corresponde a `tipo_fundo`. | — | 2000 a 2020 |
| `cnpj` | `CNPJ_FUNDO` | texto | CNPJ do fundo, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Corresponde a `cnpj_fundo` do `fi-cad`. | — | 2000 a 2020 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2000 a 2020 |
| `valor_total` | `VL_TOTAL` | decimal | Valor total da carteira. | R$ | 2000 a 2020 |
| `valor_quota` | `VL_QUOTA` | decimal | Valor da cota. | R$ por cota | 2000 a 2020 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. | R$ | 2000 a 2020 |
| `valor_captacao_dia` | `CAPTC_DIA` | decimal | Captação do dia. | R$ | 2000 a 2020 |
| `valor_resgate_dia` | `RESG_DIA` | decimal | Resgate no dia. | R$ | 2000 a 2020 |
| `numero_cotistas` | `NR_COTST` | inteiro | Número de cotistas. | cotistas | 2000 a 2020 |

## No lake
- Dataset `cvm/fi-inf-diario-historico`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-inf-diario-historico.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 9 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-inf-diario-historico.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dois datasets para a série inteira.** Até 2020-12 os dados estão aqui (`ano=`); de 2021-01 em diante, no `fi-inf-diario` (`ano=`/`mes=`). Leia os dois e junte pelas colunas, sem usar `mes`: a data é `data_competencia`. A coluna do tipo do fundo existe só em parte dos arquivos (ver Eras) e o `fi-inf-diario` a tem como `tipo_fundo_classe`.
- **O arquivo anual é um retrato fechado.** Os ZIPs de `HIST` não estão sujeitos à política de atualização; reapresentações posteriores dos fundos não aparecem aqui.
- **Patrimônio líquido negativo.** 773 linhas de 2020 têm `valor_patrimonio_liquido` negativo; o fetcher e o lake preservam o que a fonte publica.
- **`valor_total` vazio.** Em 2000 todas as linhas e, em 2010, 190 linhas estão sem o valor total da carteira (campo vazio na fonte).
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Patrimônio líquido total informado por ano e número de fundos distintos, nos anos convertidos.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(DISTINCT cnpj) AS fundos, sum(valor_patrimonio_liquido) AS pl
    FROM read_parquet('lake/cvm/fi-inf-diario-historico/**/*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/INF_DIARIO/DADOS/HIST/
