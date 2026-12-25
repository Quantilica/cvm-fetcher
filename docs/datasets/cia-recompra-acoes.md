---
dataset:
  id: cia-recompra-acoes
  fonte: cvm
  titulo: "Cias Abertas: Eventos Societários Especiais: Programa de Recompra de Ações (CVM)"
  resumo: "Programas de recompra de ações de companhias abertas, em andamento e encerrados: a companhia, a data de deliberação e o prazo final, a finalidade e a quantidade de ações autorizadas (ordinárias e preferenciais), em três tabelas: o programa, as corretoras (intermediárias) contratadas e as quantidades por tipo e classe de ação."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-eventos-recompra_acoes
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-eventos-recompra_acoes"
  periodicidade: "diária (o portal declara que os arquivos são atualizados diariamente; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 1997-01, fim: em-curso}
  unidade: "um programa de recompra (tabela de programas), uma corretora contratada para um programa (intermediários) ou uma quantidade por tipo e classe de ação de um programa (quantidades)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (programas deliberados desde 1997-01-10, `data_deliberacao`; sem partição por período)"}
  formato_bruto: "ZIP com três CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [codigo_programa], colunas: 17}
  unidades_de_medida:
    quantidade_acoes_ordinarias: "ações"
    quantidade_acoes_preferenciais: "ações"
    quantidade_circulacao: "ações"
    quantidade_operacao: "ações"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Cias Abertas: Eventos Societários Especiais: Programa de Recompra de Ações

## Resumo

Programas de recompra de ações de companhias abertas, em andamento e encerrados: a companhia, a data de deliberação e o prazo final, a finalidade e a quantidade de ações autorizadas (ordinárias e preferenciais), em três tabelas: o programa, as corretoras (intermediárias) contratadas e as quantidades por tipo e classe de ação.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-recompra-acoes` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-eventos-recompra_acoes |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-eventos-recompra_acoes |
| Periodicidade | diária (o portal declara que os arquivos são atualizados diariamente; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 1997-01 a em-curso |
| Unidade (uma linha) | um programa de recompra (tabela de programas), uma corretora contratada para um programa (intermediários) ou uma quantidade por tipo e classe de ação de um programa (quantidades) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (programas deliberados desde 1997-01-10, `data_deliberacao`; sem partição por período) |
| Formato bruto | ZIP com três CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | `codigo_programa` |
| Colunas | 17 |
| Unidades de medida | `quantidade_acoes_ordinarias`: ações; `quantidade_acoes_preferenciais`: ações; `quantidade_circulacao`: ações; `quantidade_operacao`: ações |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-eventos-recompra_acoes). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/EVENTOS/RECOMPRA_ACOES/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `cia_aberta_recompra_acoes.zip`.
- O arquivo único traz todos os programas desde o primeiro (`codigo_programa` 1, deliberado em 1997-11) até o do dia; não há arquivos por ano.
- No bruto, o arquivo fica em `cia-recompra-acoes/cia-recompra-acoes@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (88 KB) foi baixado e convertido inteiro em 2026-12-25: 3 Parquet e 8.747 linhas, iguais às do bruto; a segunda execução pulou os 3.

## Conteúdo

- Unidade de análise: um programa de recompra (tabela de programas), uma corretora contratada para um programa (intermediários) ou uma quantidade por tipo e classe de ação de um programa (quantidades).
- Programas: 1.953 linhas e 1.953 `codigo_programa` distintos, de 358 companhias; deliberados de 1997-01-10 a 2026-12-17; 1.852 `Encerrado` e 101 `Em Andamento`; `tipo_operacao` é `Compra` em 1.647, `Venda` em 4 e vazio em 302 (os programas antigos).
- Intermediários: 4.375 linhas, de 1.554 programas e 117 corretoras.
- Quantidades: 2.419 linhas, 1.543 programas com ações `ORDINÁRIAS` e 858 com `PREFERENCIAIS`.

- Este dataset reúne 3 tabela(s) (um arquivo por tabela), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `cia_aberta_recompra_acoes` | 5 | 1.953 | 1.953 | o programa: companhia, deliberação, prazo final, situação, tipo de operação, motivo, finalidade e quantidades autorizadas |
| `cia_aberta_recompra_acoes_intermediarios` | 0 | 4.375 | 4.375 | as corretoras contratadas por programa |
| `cia_aberta_recompra_acoes_quantidades` | 0 | 2.419 | 2.419 | as quantidades por tipo e classe de ação de cada programa (em circulação e na operação) |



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
| `codigo_programa` | `ID_Programa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: código programa. | — | — |
| `cnpj` | `CNPJ_Companhia` | texto | CNPJ da companhia. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `nome_companhia` | `Nome_Companhia` | texto | Nome da Companhia. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `data_deliberacao` | `Data_Deliberacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data deliberação. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `data_final_prazo` | `Data_Final_Prazo` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data final prazo. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `situacao` | `Situacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situação. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `tipo_operacao` | `Tipo_Operacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo operação. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `motivo` | `Motivo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: motivo. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `finalidade_compra` | `Finalidade_Compra` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: finalidade compra. Só na tabela cia_aberta_recompra_acoes. | — | — |
| `quantidade_acoes_ordinarias` | `Quantidade_Acoes_Ordinarias` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade ações ordinárias. Só na tabela cia_aberta_recompra_acoes. | ações | — |
| `quantidade_acoes_preferenciais` | `Quantidade_Acoes_Preferenciais` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade ações preferenciais. Só na tabela cia_aberta_recompra_acoes. | ações | — |
| `cnpj_intermediario` | `CNPJ_Intermediario` | texto | CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Só na tabela cia_aberta_recompra_acoes_intermediarios. | — | — |
| `intermediario` | `Intermediario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: intermediário. Só na tabela cia_aberta_recompra_acoes_intermediarios. | — | — |
| `tipo_acao` | `Tipo_Acao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo ação. Só na tabela cia_aberta_recompra_acoes_quantidades. | — | — |
| `classe_acao` | `Classe_Acao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: classe ação. Só na tabela cia_aberta_recompra_acoes_quantidades. | — | — |
| `quantidade_circulacao` | `Quantidade_Circulacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade circulacao. Só na tabela cia_aberta_recompra_acoes_quantidades. | ações | — |
| `quantidade_operacao` | `Quantidade_Operacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade operação. Só na tabela cia_aberta_recompra_acoes_quantidades. | ações | — |

## No lake
- Dataset `cvm/cia-recompra-acoes`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-recompra-acoes.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 17 colunas: é a união das colunas das 3 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`cia-recompra-acoes.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Programas antigos têm menos campos.** Em 410 programas a quantidade de ações ordinárias está vazia, em 1.095 a de preferenciais e em 302 o tipo de operação.
- **O arquivo muda todo dia.** `Situacao` passa de `Em Andamento` a `Encerrado` e entram programas novos; guarde as versões do bruto (carimbo `@AAAAMMDD`) para ver a evolução.
- **Ligação entre as tabelas.** `codigo_programa` liga as três tabelas; `cnpj_intermediario` é o CNPJ da corretora, não o da companhia.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Programas de compra em andamento, por companhia.

```python
import duckdb

duckdb.sql("""
    SELECT cnpj, nome_companhia, data_deliberacao, data_final_prazo, quantidade_acoes_ordinarias, quantidade_acoes_preferenciais
    FROM read_parquet('lake/cvm/cia-recompra-acoes/cia-recompra-acoes__cia_aberta_recompra_acoes.parquet')
    WHERE situacao = 'Em Andamento'
    ORDER BY data_deliberacao DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-eventos-recompra_acoes
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/EVENTOS/RECOMPRA_ACOES/DADOS/
