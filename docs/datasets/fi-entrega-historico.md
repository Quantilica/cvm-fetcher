---
dataset:
  id: fi-entrega-historico
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Entrega, histórico anual (CVM)"
  resumo: "Registro das entregas de documentos pelos fundos de investimento à CVM nos arquivos anuais de 2021 a 2024, anteriores ao mensal do `fi-entrega` (que começa em 2025-01): o tipo de documento, a competência, o momento da entrega e se a entrega está ativa, em duas tabelas por mês (documentos periódicos e eventuais, e documentos diários)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-entrega
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-entrega"
  periodicidade: "anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização"
  cobertura: {inicio: 2021-01, fim: 2024-12}
  unidade: "uma entrega de documento de um fundo, classe ou subclasse"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (um CSV por mês e por tabela dentro do ZIP anual); a data e a hora da entrega estão em `data_hora_entrega`"}
  formato_bruto: "ZIP anual com 24 CSV (12 meses × 2 tabelas; ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 11}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Fundos de Investimento: Documentos: Entrega, histórico anual

## Resumo

Registro das entregas de documentos pelos fundos de investimento à CVM nos arquivos anuais de 2021 a 2024, anteriores ao mensal do `fi-entrega` (que começa em 2025-01): o tipo de documento, a competência, o momento da entrega e se a entrega está ativa, em duas tabelas por mês (documentos periódicos e eventuais, e documentos diários).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-entrega-historico` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-entrega |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-entrega |
| Periodicidade | anual (um arquivo por ano, já fechado); o portal diz que esses arquivos não estão sujeitos à política de atualização |
| Cobertura | 2021-01 a 2024-12 |
| Unidade (uma linha) | uma entrega de documento de um fundo, classe ou subclasse |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (um CSV por mês e por tabela dentro do ZIP anual); a data e a hora da entrega estão em `data_hora_entrega` |
| Formato bruto | ZIP anual com 24 CSV (12 meses × 2 tabelas; ponto e vírgula, ISO-8859-1), na subpasta `HIST` do espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 11 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-entrega). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/ENTREGA/DADOS/HIST/`.
- O catálogo do fetcher lista 4 arquivo(s): de `fi_entrega_documento_2021.zip` a `fi_entrega_documento_2024.zip`.
- A pasta mensal `.../ENTREGA/DADOS/` (a do `fi-entrega`) começa em `fi_entrega_documento_202501.zip`; os dois conjuntos não se repetem.
- O portal descreve a pasta `HIST` como "histórico desde 2021 (arquivos não sujeitos à política de atualização)".
- Grupo à parte do `fi-entrega` porque a partição é só por `ano` (ZIP anual); a conversão é feita em fluxo (`GRUPOS_ZIP_EM_FLUXO`), um membro por vez, porque o maior CSV tem 380 MB.
- No bruto, o arquivo fica em `fi-entrega-historico/fi-entrega-historico_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os arquivos de 2021, 2022 e 2024 foram baixados (155, 252 e 237 MB) e convertidos inteiros em 2026-12-25 (72 Parquet, 50.638.360 linhas, iguais às do bruto; pico de memória de 1,2 GB, 9 min 23 s); o cabeçalho dos 24 membros de 2023 foi lido por requisição parcial, sem baixar o arquivo, e tem só colunas do contrato. O arquivo de 2023 não foi baixado.

## Conteúdo

- Unidade de análise: uma entrega de documento de um fundo, classe ou subclasse.
- Particionado só por `ano`. Cada ZIP anual tem 24 CSV, que saem como 24 Parquet: `fi-entrega-historico_<ano>__<csv>.parquet`.
- Linhas convertidas: tabela de documentos periódicos e eventuais, 1.149.836 em 2021, 1.340.387 em 2022 e 1.431.758 em 2024; tabela diária, 10.786.665, 19.701.486 e 16.228.228.
- Na tabela diária de 2021, `tipo_documento` é sempre `DIÁRIO FUNDOS`, `sistema_origem` é `CVMWEB` em 99,8% das linhas e `FNET` no resto, e há 24.150 CNPJ distintos.

- Este dataset reúne 2 tabela(s) (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `fi_entrega_documento` | 11 | 130.098 | 3.921.981 | documentos periódicos e eventuais entregues, um CSV por mês |
| `fi_entrega_documento_diario` | 11 | 3.339.655 | 46.716.379 | documentos diários (informe diário) entregues, um CSV por mês |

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
| `tipo_fundo_classe` | `Tipo_Fundo_Classe` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é Tipo_Fundo_Classe: o tipo da classe). | — | 2021 a 2024 |
| `cnpj` | `CNPJ_Fundo_Classe` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_classe` (a coluna da fonte é CNPJ_Fundo_Classe: o CNPJ da classe de cotas). | — | 2021 a 2024 |
| `codigo_subclasse` | `ID_Subclasse` | texto | Identificador da subclasse. | — | 2021 a 2024 |
| `tipo_documento` | `Tipo_Documento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo documento. | — | 2021 a 2024 |
| `data_inicio_competencia` | `Data_Inicio_Competencia` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio competencia. | — | 2021 a 2024 |
| `data_fim_competencia` | `Data_Fim_Competencia` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data fim competencia. | — | 2021 a 2024 |
| `codigo_documento` | `ID_Documento` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. | — | 2021 a 2024 |
| `data_hora_entrega` | `Data_Hora_Entrega` | data e hora | Sem descrição no dicionário da CVM; pelo nome da coluna: data hora entrega. | — | 2021 a 2024 |
| `tipo_apresentacao` | `Tipo_Apresentacao` | texto | Tipo de Apresentação. | — | 2021 a 2024 |
| `ativo` | `Ativo` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: ativo. | — | 2021 a 2024 |
| `sistema_origem` | `Sistema_Origem` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sistema origem. | — | 2021 a 2024 |

## No lake
- Dataset `cvm/fi-entrega-historico`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-entrega-historico.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 11 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-entrega-historico.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Dois datasets para a série inteira.** Até 2024-12 os dados estão aqui (`ano=`); de 2025-01 em diante, no `fi-entrega` (`ano=`/`mes=`). Leia os dois e junte pelas colunas.
- **Reapresentações.** A tabela diária de 2021 tem 49,5% de linhas de apresentação e 50,5% de reapresentação, e a data de entrega de linhas do arquivo de 2021 chega a 2024-10 (reapresentações): a data de entrega não é a da competência.
- **Arquivo grande.** O ZIP de 2022 tem 252 MB e 24 membros de até 380 MB cada; leia por membro e filtre cedo.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Entregas diárias por mês de entrega em 2021.

```python
import duckdb

duckdb.sql("""
    SELECT date_trunc('month', data_hora_entrega) AS mes, count(*) AS entregas
    FROM read_parquet('lake/cvm/fi-entrega-historico/ano=2021/*__fi_entrega_documento_diario_*.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-entrega
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/ENTREGA/DADOS/HIST/
