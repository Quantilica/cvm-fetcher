---
dataset:
  id: cadastro-registro
  fonte: cvm
  titulo: "Cadastro Geral da CVM (CVM)"
  resumo: "Cadastro geral das pessoas que integram o cadastro da CVM, reguladas ou não: o tipo de registro (companhias abertas, fundos, classes de cotas, administradores, auditores, agentes autônomos e dezenas de outros), o tipo de pessoa, a denominação, o documento (CNPJ), o código CVM, a situação e as datas de registro, suspensão e cancelamento. Uma linha por registro."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cadastro
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cadastro"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 1900-01, fim: em-curso}
  unidade: "um registro de uma pessoa na CVM (a mesma pessoa pode ter vários registros, um por tipo)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 15}
  dados_pessoais:
    - {coluna: denominacao_social, categoria: "nome de pessoa física (nas linhas de `Pessoa Física`) ou denominação de pessoa jurídica"}
    - {coluna: documento, categoria: "CNPJ (pessoa jurídica); em branco para pessoa física"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Cadastro Geral da CVM

## Resumo

Cadastro geral das pessoas que integram o cadastro da CVM, reguladas ou não: o tipo de registro (companhias abertas, fundos, classes de cotas, administradores, auditores, agentes autônomos e dezenas de outros), o tipo de pessoa, a denominação, o documento (CNPJ), o código CVM, a situação e as datas de registro, suspensão e cancelamento. Uma linha por registro.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cadastro-registro` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cadastro |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cadastro |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 1900-01 a em-curso |
| Unidade (uma linha) | um registro de uma pessoa na CVM (a mesma pessoa pode ter vários registros, um por tipo) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 15 |
| Unidades de medida | — |
| Dados pessoais | `denominacao_social` (nome de pessoa física (nas linhas de `Pessoa Física`) ou denominação de pessoa jurídica); `documento` (CNPJ (pessoa jurídica); em branco para pessoa física) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cadastro). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CADASTRO/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `registro_cadastro.csv`.
- No bruto, o arquivo fica em `cadastro-registro/cadastro-registro@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (42,8 MB, 219.645 linhas) foi baixado e convertido inteiro em 2026-12-25; as 219.645 linhas do CSV estão no Parquet.

## Conteúdo

- Unidade de análise: um registro de uma pessoa na CVM (a mesma pessoa pode ter vários registros, um por tipo).
- 219.645 linhas: 155.779 de `Pessoa Jurídica` (99.546 CNPJ distintos) e 63.866 de `Pessoa Física`, sem documento (a fonte não publica o CPF). Os tipos de registro mais frequentes são fundos de investimento (62.083), agentes autônomos (55.809), classes de cotas de FIF (32.467) e prestadores de administração de carteiras (9.977). 104.192 estão `EM FUNCIONAMENTO NORMAL`, 106.865 `CANCELADA` e 4.617 em `FASE PRÉ-OPERACIONAL`; 874 estão suspensos.
- As datas de registro vão de 1900-01-01 (data convencional da fonte para registro sem data) a 2026-12-24; 77.612 códigos CVM distintos.
- Uma tabela, com 15 colunas; 219.645 linhas no recorte convertido (1 arquivo(s)).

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
| `tipo_registro` | `Tipo_Registro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo registro. | — | — |
| `tipo_pessoa` | `Tipo_Pessoa` | texto | Tipo de pessoa. | — | — |
| `denominacao_social` | `Denominacao_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: denominação social. | — | — |
| `tipo_documento` | `Tipo_Documento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo documento. | — | — |
| `documento` | `Documento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: documento. | — | — |
| `codigo_cvm` | `Codigo_CVM` | texto | Código CVM. | — | — |
| `data_registro` | `Data_Registro` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data registro. | — | — |
| `situacao_sistema` | `Situacao_Sistema` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situação sistema. | — | — |
| `data_inicio_situacao_sistema` | `Data_Inicio_Situacao_Sistema` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data início situação sistema. | — | — |
| `suspenso` | `Suspenso` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: suspenso. | — | — |
| `motivo_suspensao` | `Motivo_Suspensao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: motivo suspensão. | — | — |
| `data_suspensao` | `Data_Suspensao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data suspensão. | — | — |
| `cancelado` | `Cancelado` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: cancelado. | — | — |
| `motivo_cancelamento` | `Motivo_Cancelamento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: motivo cancelamento. | — | — |
| `data_cancelamento` | `Data_Cancelamento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data cancelamento. | — | — |

## No lake
- Dataset `cvm/cadastro-registro`, sem partição; um arquivo Parquet por CSV, com o nome `cadastro-registro.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cadastro-registro.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 15 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`cadastro-registro.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dados pessoais.** 63.866 linhas são de pessoa física, com o nome em `denominacao_social`; a fonte não publica CPF nelas. O fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **Data 1900-01-01.** 3 registros têm `data_registro` igual a `1900-01-01`, que o lake mantém como a fonte publica; trate como data não informada.
- **Não é chave por pessoa.** Uma pessoa aparece em uma linha por tipo de registro e, no caso de fundos, a mesma `denominacao_social` pode repetir-se. `documento` está em branco para pessoa física e traz só dígitos (como a fonte publica) para pessoa jurídica; `tipo_documento` diz o tipo.
- **Reenviado todo dia.** O arquivo tem 42 MB; filtre por `situacao_sistema` para o conjunto ativo.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Registros em funcionamento por tipo de registro.

```python
import duckdb

duckdb.sql("""
    SELECT tipo_registro, count(*) AS registros
    FROM read_parquet('lake/cvm/cadastro-registro/cadastro-registro.parquet')
    WHERE situacao_sistema = 'EM FUNCIONAMENTO NORMAL'
    GROUP BY 1
    ORDER BY 2 DESC
    LIMIT 10
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cadastro
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CADASTRO/DADOS/
