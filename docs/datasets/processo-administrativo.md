---
dataset:
  id: processo-administrativo
  fonte: cvm
  titulo: "Processos Administrativos (CVM)"
  resumo: "Processos administrativos instaurados na CVM e cadastrados no Sistema SEI! com nível de acesso público, em duas tabelas: o processo (número, data de geração, unidade geradora, tipo, situação e unidade em que está aberto) e os interessados de cada processo (nome)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/processo-administrativo
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/processo-administrativo"
  periodicidade: "semanal (o portal declara que o conjunto é atualizado semanalmente; o arquivo foi regravado em 2026-12-21)"
  cobertura: {inicio: 2002-03, fim: em-curso}
  unidade: "um processo administrativo (tabela de processos) ou um interessado em um processo (tabela de interessados)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (processos gerados desde 2002-03-14, `data_geracao`; sem partição por período)"}
  formato_bruto: "ZIP com dois CSV (ponto e vírgula, ISO-8859-1) no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 7}
  dados_pessoais:
    - {coluna: nome_interessado, categoria: "nome de pessoa física ou denominação de pessoa jurídica (acusado ou interessado em processo)"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Processos Administrativos

## Resumo

Processos administrativos instaurados na CVM e cadastrados no Sistema SEI! com nível de acesso público, em duas tabelas: o processo (número, data de geração, unidade geradora, tipo, situação e unidade em que está aberto) e os interessados de cada processo (nome).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/processo-administrativo` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/processo-administrativo |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/processo-administrativo |
| Periodicidade | semanal (o portal declara que o conjunto é atualizado semanalmente; o arquivo foi regravado em 2026-12-21) |
| Cobertura | 2002-03 a em-curso |
| Unidade (uma linha) | um processo administrativo (tabela de processos) ou um interessado em um processo (tabela de interessados) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (processos gerados desde 2002-03-14, `data_geracao`; sem partição por período) |
| Formato bruto | ZIP com dois CSV (ponto e vírgula, ISO-8859-1) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 7 |
| Unidades de medida | — |
| Dados pessoais | `nome_interessado` (nome de pessoa física ou denominação de pessoa jurídica (acusado ou interessado em processo)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/processo-administrativo). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/PROCESSO/ADMINISTRATIVO/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `processo_administrativo.zip`.
- O dicionário de dados do conjunto só descreve o número do processo; as demais colunas não têm descrição na CVM.
- No bruto, o arquivo fica em `processo-administrativo/processo-administrativo@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (3,7 MB, 2 CSV) foi baixado e convertido inteiro em 2026-12-25: 2 Parquet e 308.458 linhas, iguais às do bruto.

## Conteúdo

- Unidade de análise: um processo administrativo (tabela de processos) ou um interessado em um processo (tabela de interessados).
- Processos: 148.960 linhas e 146.604 números distintos, gerados de 2002-03-14 a 2026-12-17; 129.251 `Concluído` e 19.709 `Aberto`. As unidades geradoras mais frequentes são `GEARC` (68.283), `GAIN` (9.552), `GME` (5.155), `GIFI` (4.869) e `GOI-2` (4.724). O tipo (`tipo_completo`) traz a classe e o assunto, como `Finanças: ...` (70.462), `Supervisão: ...` (20.132) e `Registro: ...` (19.257).
- Interessados: 159.498 linhas de 115.823 processos e 63.764 nomes distintos.

- Este dataset reúne 2 tabela(s) (um arquivo por tabela), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `processo_administrativo` | 5 | 148.960 | 148.960 | o processo: número, data de geração, unidade geradora, tipo, situação e unidade de andamento |
| `processo_administrativo_interessado` | 0 | 159.498 | 159.498 | os interessados em cada processo (nome) |

- Não há uma chave única comum às tabelas.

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
| `numero_unico_processo` | `NUP` | texto | Número Único de Protocolo ou Número Único de Processo. | — | — |
| `data_geracao` | `Data_Geracao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data geracao. Só na tabela processo_administrativo. | — | — |
| `unidade_geradora` | `Unidade_Geradora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: unidade geradora. Só na tabela processo_administrativo. | — | — |
| `tipo_completo` | `Tipo_Completo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo completo. Só na tabela processo_administrativo. | — | — |
| `situacao` | `Situacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situação. Só na tabela processo_administrativo. | — | — |
| `unidade_andamento_aberto` | `Unidade_Andamento_Aberto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: unidade andamento aberto. Só na tabela processo_administrativo. | — | — |
| `nome_interessado` | `Nome_Interessado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome interessado. Só na tabela processo_administrativo_interessado. | — | — |

## No lake
- Dataset `cvm/processo-administrativo`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/processo-administrativo.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 7 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`processo-administrativo.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dados pessoais.** `nome_interessado` traz o nome dos interessados, pessoas físicas e jurídicas misturadas, sem o documento; o fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **O número do processo nem sempre é um número.** 766 das 148.960 linhas têm em `numero_unico_processo` um texto fora do formato `NNNNN.NNNNNN/AAAA-DD` (por exemplo `0 Comunicados Crowdfunding 2020` ou um valor com `: ` na frente); a coluna fica como a fonte publica, e há números repetidos (148.960 linhas para 146.604 números).
- **Colunas sem dicionário.** Só o número do processo tem descrição na CVM; as demais descrições do contrato são pelo nome da coluna.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Processos abertos por unidade geradora.

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geradora, count(*) AS processos
    FROM read_parquet('lake/cvm/processo-administrativo/processo-administrativo__processo_administrativo.parquet')
    WHERE situacao = 'Aberto'
    GROUP BY 1
    ORDER BY 2 DESC
    LIMIT 10
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/processo-administrativo
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/PROCESSO/ADMINISTRATIVO/DADOS/
