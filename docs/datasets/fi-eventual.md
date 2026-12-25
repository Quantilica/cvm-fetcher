---
dataset:
  id: fi-eventual
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Eventuais, DFs e Demonstrativos Trimestrais (CVM)"
  resumo: "Relação dos documentos eventuais, demonstrações financeiras e demonstrativos trimestrais que os fundos de investimento entregam à CVM (regulamentos, prospectos, atas de assembleia, fatos relevantes, demonstrações contábeis, relatórios gerenciais e outros): o fundo ou classe, o tipo do documento, as datas de competência e de recebimento e o link para o arquivo. Um CSV por ano."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-eventual
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-eventual"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização semanal dos anos corrente e anteriores até A-4, e mantém o histórico desde 2005 sem atualização"
  cobertura: {inicio: 2005-01, fim: em-curso}
  unidade: "um documento entregue por um fundo, classe ou subclasse"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (o ano do arquivo é o da data de competência do documento, `data_competencia`; a data de recebimento pode cair em outro ano)"}
  formato_bruto: "CSV anual (ponto e vírgula, ISO-8859-1) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 11}
  dados_pessoais: nenhum
  eras:
    - {desde: 2023-12, mudanca: "a CVM passou a publicar `TP_FUNDO_CLASSE`, `CNPJ_FUNDO_CLASSE` e `ID_SUBCLASSE` (RCVM 175) no lugar de `TP_FUNDO` e `CNPJ_FUNDO`; as duas formas são a mesma coluna do lake"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Fundos de Investimento: Documentos: Eventuais, DFs e Demonstrativos Trimestrais

## Resumo

Relação dos documentos eventuais, demonstrações financeiras e demonstrativos trimestrais que os fundos de investimento entregam à CVM (regulamentos, prospectos, atas de assembleia, fatos relevantes, demonstrações contábeis, relatórios gerenciais e outros): o fundo ou classe, o tipo do documento, as datas de competência e de recebimento e o link para o arquivo. Um CSV por ano.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-eventual` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-eventual |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-eventual |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização semanal dos anos corrente e anteriores até A-4, e mantém o histórico desde 2005 sem atualização |
| Cobertura | 2005-01 a em-curso |
| Unidade (uma linha) | um documento entregue por um fundo, classe ou subclasse |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (o ano do arquivo é o da data de competência do documento, `data_competencia`; a data de recebimento pode cair em outro ano) |
| Formato bruto | CSV anual (ponto e vírgula, ISO-8859-1) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 11 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | 2023-12: a CVM passou a publicar `TP_FUNDO_CLASSE`, `CNPJ_FUNDO_CLASSE` e `ID_SUBCLASSE` (RCVM 175) no lugar de `TP_FUNDO` e `CNPJ_FUNDO`; as duas formas são a mesma coluna do lake |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-eventual). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/EVENTUAL/DADOS/`.
- O catálogo do fetcher lista 22 arquivo(s): de `eventual_fi_2005.csv` a `eventual_fi_2026.csv`.
- O portal chama o conjunto de "Eventuais, DFs e Demonstrativos Trimestrais" e lista, entre os eventuais, anexos de classes e apêndices de subclasses, anúncios de distribuição, avisos ao mercado, atas de AGO, editais, fatos relevantes, propostas do administrador, prospectos, regulamentos e relatórios de rating.
- No bruto, o arquivo fica em `fi-eventual/fi-eventual_AAAA@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: três arquivos (2005, 2015 e 2026; 7,4, 13,7 e 40,1 MB) foram baixados e convertidos inteiros em 2026-12-25: 3 Parquet e 222.582 linhas, iguais às do bruto; os outros 19 anos não foram baixados (limite do recorte).

## Conteúdo

- Unidade de análise: um documento entregue por um fundo, classe ou subclasse.
- No recorte: 26.753 documentos com competência em 2005, 48.730 em 2015 e 147.099 em 2026, de 49.538 CNPJ distintos. Os tipos mais frequentes (`tipo_documento`) são `REGUL FDO` (69.246), `DEMONST CONTAB` (37.522), `SGF ANEXO` (25.805), `Demonst Trimest` (15.882), `AGO` (12.219) e `PROSP FDO` (9.155). O tipo do fundo é `FI` (88.821), `FIDC` (46.300), `CLASSES - FIF` (41.185), `FIP` (13.775), `FII` (13.563) e outros.
- Uma linha por documento; `codigo_documento` (`ID_DOC`) está vazio em 179.831 das 222.582 linhas e `resultado_auditoria`, preenchido em 39.287.
- Uma tabela, com 11 colunas; 222.582 linhas no recorte convertido (3 arquivo(s)).

## Variáveis

<!-- gerado:legenda-variaveis -->

Cada linha é uma coluna do Parquet do lake, na ordem do arquivo.

- **Coluna no lake**: o nome gravado no arquivo, já padronizado. **Na fonte**: o cabeçalho com que a fonte publica a coluna; quando há mais de um, a fonte mudou o nome ao longo do tempo e todos levam à mesma coluna do lake.
- **Tipo**: o tipo declarado no contrato de colunas. O valor é convertido na carga e gravado já com esse tipo (`texto`, `inteiro`, `decimal`, `número`, `data`, `data e hora`, `hora` ou `lógico`); `decimal` guarda o valor exato, sem arredondamento de ponto flutuante. As datas e horas são lidas no formato da fonte e gravadas no padrão do lake.
- **Nulos**: o campo vazio e os marcadores de ausência que o contrato declara (as sentinelas) viram nulo. O valor que não converte ao tipo também vira nulo e é contado no rodapé do Parquet; se passa do limite do contrato, a carga falha em vez de gravar dado ruim.
- **Período**: o primeiro e o último período, nas partições do lake, em que a coluna aparece; `—` quando o dataset não tem partição de período.

<!-- /gerado:legenda-variaveis -->

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_fundo_classe` | `TP_FUNDO` / `TP_FUNDO_CLASSE` | texto | Tipo de fundo/classe. | — | 2005 a 2026 |
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ do fundo/classe. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2005 a 2026 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2005 a 2026 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2005 a 2026 |
| `data_recebimento` | `DT_RECEB` | data | Data da recebimento do documento. | — | 2005 a 2026 |
| `tipo_documento` | `TP_DOC` | texto | Tipo do documento. | — | 2005 a 2026 |
| `nome_arquivo` | `NM_ARQ` | texto | Nome do arquivo. | — | 2005 a 2026 |
| `codigo_documento` | `ID_DOC` | texto | Identificador do documento. | — | 2005 a 2026 |
| `link_arquivo` | `LINK_ARQ` | texto | Link para download do arquivo. | — | 2005 a 2026 |
| `resultado_auditoria` | `RESULTADO_AUDITORIA` | texto | Resultado da auditoria. | — | 2005 a 2026 |
| `codigo_subclasse` | `ID_SUBCLASSE` | texto | Identificador da subclasse. | — | 2026 |

## No lake
- Dataset `cvm/fi-eventual`, particionado por `ano`; um arquivo Parquet por CSV, com o nome `<arquivo>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-eventual.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 11 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-eventual.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **O ano do arquivo é o da competência.** O arquivo de 2015 tem documentos recebidos de 2014-01-20 a 2024-06-03, e o de 2026, de 2025-12-02 a 2026-12-19: para a data em que a CVM recebeu o documento use `data_recebimento`.
- **Só o índice dos documentos.** O arquivo traz o nome (`nome_arquivo`) e o link (`link_arquivo`) do PDF ou DOC, não o conteúdo; os links apontam para os sistemas da CVM e podem deixar de funcionar.
- **Tipo de documento é texto livre curto.** Há dezenas de rótulos (`REGUL FDO`, `Demonst Trimest`, `SGF ANEXO`...), sem tabela de domínios no dicionário da CVM.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Documentos entregues por tipo e ano de competência.

```python
import duckdb

duckdb.sql("""
    SELECT ano, tipo_documento, count(*) AS documentos
    FROM read_parquet('lake/cvm/fi-eventual/ano=*/*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY 1, 2
    ORDER BY 1, 3 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-eventual
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/EVENTUAL/DADOS/
