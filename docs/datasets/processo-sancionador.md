---
dataset:
  id: processo-sancionador
  fonte: cvm
  titulo: "Processos Sancionadores (CVM)"
  resumo: "Processos Administrativos Sancionadores (PAS) da CVM registrados no Sistema Sancionador Integrado que já alcançaram a fase de citação e envio de defesas, em duas tabelas: o processo (número, objeto, ementa, abertura, área de instrução, fase e subfase atuais e última movimentação) e os acusados de cada processo, com a situação de cada um."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/processo-sancionador
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/processo-sancionador"
  periodicidade: "diária (o portal declara que o conjunto é atualizado diariamente; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 2013-03, fim: em-curso}
  unidade: "um processo sancionador (tabela de processos) ou um acusado de um processo (tabela de acusados)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (processos abertos desde 2013-03-04, `data_abertura`; sem partição por período)"}
  formato_bruto: "ZIP com dois CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [numero_unico_processo], colunas: 12}
  dados_pessoais:
    - {coluna: nome_acusado, categoria: "nome de pessoa física ou denominação de pessoa jurídica (acusado ou interessado em processo)"}
    - {coluna: objeto, categoria: "texto livre que pode citar nomes de pessoas físicas"}
    - {coluna: ementa, categoria: "texto livre que pode citar nomes de pessoas físicas"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Processos Sancionadores

## Resumo

Processos Administrativos Sancionadores (PAS) da CVM registrados no Sistema Sancionador Integrado que já alcançaram a fase de citação e envio de defesas, em duas tabelas: o processo (número, objeto, ementa, abertura, área de instrução, fase e subfase atuais e última movimentação) e os acusados de cada processo, com a situação de cada um.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/processo-sancionador` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/processo-sancionador |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/processo-sancionador |
| Periodicidade | diária (o portal declara que o conjunto é atualizado diariamente; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 2013-03 a em-curso |
| Unidade (uma linha) | um processo sancionador (tabela de processos) ou um acusado de um processo (tabela de acusados) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (processos abertos desde 2013-03-04, `data_abertura`; sem partição por período) |
| Formato bruto | ZIP com dois CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | `numero_unico_processo` |
| Colunas | 12 |
| Unidades de medida | — |
| Dados pessoais | `nome_acusado` (nome de pessoa física ou denominação de pessoa jurídica (acusado ou interessado em processo)); `objeto` (texto livre que pode citar nomes de pessoas físicas); `ementa` (texto livre que pode citar nomes de pessoas físicas) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/processo-sancionador). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/PROCESSO/SANCIONADOR/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `processo_sancionador.zip`.
- O conjunto só traz os processos que já chegaram à fase "Citação e envio de defesas" (o portal): processos em investigação não aparecem.
- No bruto, o arquivo fica em `processo-sancionador/processo-sancionador@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (127 KB, 2 CSV) foi baixado e convertido inteiro em 2026-12-25: 2 Parquet e 2.768 linhas, iguais às do bruto.

## Conteúdo

- Unidade de análise: um processo sancionador (tabela de processos) ou um acusado de um processo (tabela de acusados).
- Processos: 609 linhas e 609 números únicos, abertos de 2013-03-04 a 2026-12-11, com última movimentação de 2021-08-30 a 2026-12-24; 336 estão `Finalizado`, 108 em `Citação e envio de defesas`, 96 em `Julgamento`, 41 em `Recurso CRSFN` e 28 em `Intimação após julgamento`. As áreas de instrução mais frequentes são `GEA-3` e `GEA-4` (95 cada), `GNA` (81), `GMA` (58) e `GER-3` (51).
- Acusados: 2.159 linhas de 609 processos e 1.672 nomes distintos, com situações de 2015-05-08 a 2026-12-23; as mais frequentes são `Acusado envia proposta de Termo de Compromisso` (386), `GCP intima acusado da absolvição em 1a instância` (381) e `GCP envia GRU para pagamento de multa` (336).
- `ementa` está vazia em 215 processos e `objeto` em 2.

- Este dataset reúne 2 tabela(s) (um arquivo por tabela), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `processo_sancionador` | 6 | 609 | 609 | o processo: número, objeto, ementa, abertura, área de instrução, fase e subfase, local e última movimentação |
| `processo_sancionador_acusado` | 0 | 2.159 | 2.159 | os acusados de cada processo e a situação de cada um |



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
| `objeto` | `Objeto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: objeto. Só na tabela processo_sancionador. | — | — |
| `ementa` | `Ementa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: ementa. Só na tabela processo_sancionador. | — | — |
| `data_abertura` | `Data_Abertura` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data abertura. Só na tabela processo_sancionador. | — | — |
| `componente_organizacional_instrucao` | `Componente_Organizacional_Instrucao` | texto | Componente Organizacional encarregado da instrução do processo. Só na tabela processo_sancionador. | — | — |
| `fase_atual` | `Fase_Atual` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: fase atual. Só na tabela processo_sancionador. | — | — |
| `subfase_atual` | `Subfase_Atual` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: subfase atual. Só na tabela processo_sancionador. | — | — |
| `local_atual` | `Local_Atual` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: local atual. Só na tabela processo_sancionador. | — | — |
| `data_ultima_movimentacao` | `Data_Ultima_Movimentacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data última movimentação. Só na tabela processo_sancionador. | — | — |
| `nome_acusado` | `Nome_Acusado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome acusado. Só na tabela processo_sancionador_acusado. | — | — |
| `situacao` | `Situacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situação. Só na tabela processo_sancionador_acusado. | — | — |
| `data_situacao` | `Data_Situacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data situação. Só na tabela processo_sancionador_acusado. | — | — |

## No lake
- Dataset `cvm/processo-sancionador`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/processo-sancionador.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 12 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`processo-sancionador.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dados pessoais.** `nome_acusado` traz o nome de acusados, pessoas físicas e jurídicas misturadas, sem o documento; `objeto` e `ementa` são texto livre que pode citar pessoas. Os processos são públicos e a CVM os publica assim; o fetcher e o lake preservam o que a fonte publica, sem filtrar, mas quem redistribui deve avaliar o uso (acusação não é condenação: veja `fase_atual` e a situação de cada acusado).
- **Acusado não tem documento.** Não há CPF nem CNPJ: juntar acusados com outras bases só é possível por nome, com risco de homônimos.
- **O arquivo muda todo dia.** Fase, local e situação evoluem; guarde as versões do bruto (carimbo `@AAAAMMDD`) para ver a evolução. O lake guarda só a mais recente.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Processos por fase atual.

```python
import duckdb

duckdb.sql("""
    SELECT fase_atual, count(*) AS processos
    FROM read_parquet('lake/cvm/processo-sancionador/processo-sancionador__processo_sancionador.parquet')
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/processo-sancionador
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/PROCESSO/SANCIONADOR/DADOS/
