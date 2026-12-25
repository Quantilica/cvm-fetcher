---
dataset:
  id: ato-declr-intermed
  fonte: cvm
  titulo: "Atos Declaratórios de Intermediação (CVM)"
  resumo: "Atos declaratórios que a CVM emite, por meio da Superintendência de Relações com o Mercado e Intermediários (SMI), para suspender as atividades de intermediação irregular de valores mobiliários: o número e a data do ato, a pessoa (física ou jurídica) a que se refere, a data de publicação no Diário Oficial da União e o link do documento."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/ato_declr-intermed
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/ato_declr-intermed"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 2002-10, fim: em-curso}
  unidade: "um ato declaratório (um por pessoa a que se refere; um mesmo ato pode ter várias linhas)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 7}
  dados_pessoais:
    - {coluna: documento, categoria: "CPF de pessoa física (misturado a CNPJ no mesmo campo)"}
    - {coluna: denominacao, categoria: "nome de pessoa física ou denominação social de pessoa jurídica"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Atos Declaratórios de Intermediação

## Resumo

Atos declaratórios que a CVM emite, por meio da Superintendência de Relações com o Mercado e Intermediários (SMI), para suspender as atividades de intermediação irregular de valores mobiliários: o número e a data do ato, a pessoa (física ou jurídica) a que se refere, a data de publicação no Diário Oficial da União e o link do documento.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/ato-declr-intermed` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/ato_declr-intermed |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/ato_declr-intermed |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 2002-10 a em-curso |
| Unidade (uma linha) | um ato declaratório (um por pessoa a que se refere; um mesmo ato pode ter várias linhas) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 7 |
| Unidades de medida | — |
| Dados pessoais | `documento` (CPF de pessoa física (misturado a CNPJ no mesmo campo)); `denominacao` (nome de pessoa física ou denominação social de pessoa jurídica) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/ato_declr-intermed). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/ATO_DECLR/INTERMED/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `ato_declr.csv`.
- No bruto, o arquivo fica em `ato-declr-intermed/ato-declr-intermed@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (138 KB, 915 linhas) foi baixado e convertido inteiro em 2026-12-25; as 915 linhas do CSV estão no Parquet.

## Conteúdo

- Unidade de análise: um ato declaratório (um por pessoa a que se refere; um mesmo ato pode ter várias linhas).
- 915 linhas, 346 atos e 611 documentos distintos, de 2002-10-29 a 2026-12-17; 74 têm observação. Dos 915 documentos, 531 são CPF (11 dígitos), 130 são CNPJ (14 dígitos) e 253 estão vazios; 1 tem 13 dígitos.
- Uma tabela, com 7 colunas; 915 linhas no recorte convertido (1 arquivo(s)).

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
| `numero_ato_declaratorio` | `Numero_Ato_Declaratorio` | texto | Número do Ato Declaratório. | — | — |
| `data_ato_declaratorio` | `Data_Ato_Declaratorio` | data | Data do Ato Declaratório. | — | — |
| `denominacao` | `Denominacao` | texto | Denominação Social. | — | — |
| `data_publicacao_dou` | `Data_Publicacao_DOU` | data | Data de Publicação no Diário Oficial da União. | — | — |
| `documento` | `CNPJ_CPF` | texto | Número do CNPJ ou CPF. | — | — |
| `link_download` | `Link_Download` | texto | Endereço para download do documento. | — | — |
| `observacao` | `Observacao` | texto | Observação. | — | — |

## No lake
- Dataset `cvm/ato-declr-intermed`, sem partição; um arquivo Parquet por CSV, com o nome `ato-declr-intermed.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/ato-declr-intermed.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 7 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`ato-declr-intermed.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dados pessoais.** `documento` traz CPF de pessoa física em 531 das 915 linhas, e `denominacao`, o nome dela; o fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **`documento` mistura CPF, CNPJ e vazio.** Fica como a fonte publica (com máscara `NNN.NNN.NNN-NN` ou `NN.NNN.NNN/NNNN-NN`), sem limpeza nem conversão; valide o tamanho antes de juntar com outro dataset.
- **Um ato, várias linhas.** O mesmo `numero_ato_declaratorio` aparece em várias linhas (uma por pessoa e link): 915 linhas para 346 atos. O número do ato é texto (identificador).
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Atos por ano da data do ato.

```python
import duckdb

duckdb.sql("""
    SELECT year(data_ato_declaratorio) AS ano, count(DISTINCT numero_ato_declaratorio) AS atos
    FROM read_parquet('lake/cvm/ato-declr-intermed/ato-declr-intermed.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/ato_declr-intermed
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/ATO_DECLR/INTERMED/DADOS/
