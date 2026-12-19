---
dataset:
  id: fii-dfin
  fonte: cvm
  titulo: "FII: Documentos: Demonstrações Financeiras (CVM)"
  resumo: "Demonstrações financeiras anuais dos Fundos de Investimento Imobiliário (FII): o índice dos documentos entregues, com a data de referência, a versão, a data de entrega, o parecer do auditor e o link do documento."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fii-doc-dfin
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-dfin"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização semanal para os últimos cinco anos"
  cobertura: {inicio: 2016, fim: em-curso}
  unidade: "uma demonstração financeira entregue por um FII (um documento, identificado pelo link)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (arquivo por ano de entrega; `Data_Referencia` é a data-base da demonstração)"}
  formato_bruto: "CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [Link_Download], colunas: 9}
  unidades_de_medida:
    versao: "versão do documento"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# FII: Documentos: Demonstrações Financeiras

## Resumo

Demonstrações financeiras anuais dos Fundos de Investimento Imobiliário (FII): o índice dos documentos entregues, com a data de referência, a versão, a data de entrega, o parecer do auditor e o link do documento.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fii-dfin` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fii-doc-dfin |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-dfin |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização semanal para os últimos cinco anos |
| Cobertura | 2016 a em-curso |
| Unidade (uma linha) | uma demonstração financeira entregue por um FII (um documento, identificado pelo link) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (arquivo por ano de entrega; `Data_Referencia` é a data-base da demonstração) |
| Formato bruto | CSV com ponto e vírgula, um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `Link_Download` |
| Colunas | 9 |
| Unidades de medida | `versao`: versão do documento |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fii-doc-dfin). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FII/DOC/DFIN/DADOS/`.
- O catálogo do fetcher lista 11 arquivo(s): de `dfin_fii_2016.csv` a `dfin_fii_2026.csv`.
- Em 2026-11-16 conferimos 3 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2016, 2021, 2026).
- No bruto, o arquivo fica em `fii-dfin/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: uma demonstração financeira entregue por um FII (um documento, identificado pelo link).
- Particionado por `ano`; o catálogo cobre 2016 a 2026, e conferimos as amostras 2016, 2021, 2026.
- O arquivo traz o índice (`link_download` leva ao documento no FNET), não o conteúdo das demonstrações. O arquivo de 2026 tem 430 documentos (`link_download` único) e `data_referencia_documento` de 2026-01-14 em diante; o de 2021 tem 662 e o de 2016 tem 298.
- `parecer_auditor` descreve o tipo de parecer (por exemplo, `Com ressalva` no primeiro registro de 2026).
- Uma tabela, com 10 colunas; o maior arquivo convertido tem 662 linhas. Chave candidata (única no arquivo mais recente convertido): `link_download`.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_Fundo` / `CNPJ_Fundo_Classe` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_Fundo (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_Fundo_Classe (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2016 a 2026 |
| `nome_fundo_classe` | `Nome_Fundo` / `Nome_Fundo_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome fundo. | — | 2016 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2016 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2016 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. | — | 2016 a 2026 |
| `link_download` | `Link_Download` | texto | Endereço para download do documento. | — | 2016 a 2026 |
| `parecer_auditor` | `Parecer_Auditor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: parecer auditor. | — | 2016 a 2026 |
| `tipo_fundo_classe` | `Tipo_Fundo_Classe` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é Tipo_Fundo_Classe: o tipo da classe). | — | 2016 a 2026 |

## No lake
- Dataset `cvm/fii-dfin`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fii-dfin.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Fundo` vira `cnpj`, `Nome_Fundo` vira `nome_fundo_classe`, `Data_Referencia` vira `data_referencia_documento`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 8 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fii-dfin.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Troca de colunas entre arquivos.** Os arquivos de 2016 usam `cnpj` e `nome_fundo_classe`; o de 2026, `cnpj`, `nome_fundo_classe` e `tipo_fundo_classe` (os de 2021 e 2026 foram regravados em 2025-12 e 2026-11). Coalesça as colunas ao ler vários anos.
- **Índice, não valores.** Para os valores das demonstrações é preciso baixar o documento de `link_download`; o dataset não traz contas nem saldos.
- **Texto do parecer com caixa diferente.** No arquivo de 2016, `parecer_auditor` tem `ABSTENÇÃO DE OPNIÃO` (3 linhas) e `Abstenção de opinião` (1 linha); em 2026 há 6 valores (`Sem ressalva e sem ênfase` 276, `Sem ressalva e com ênfase` 71, `Abstenção de opinião` 39, `Com ressalva` 29, `Dispensado - art.23, §6º ICVM 516/11` 14 e `Adverso` 1). Padronize a caixa antes de agrupar.
- **Janela de cinco anos.** O portal publica os últimos cinco anos e o histórico desde 2016; o catálogo do fetcher lista 11 arquivos (2016 a 2026).
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Demonstrações entregues por ano e tipo de parecer.

```python
import duckdb

duckdb.sql("""
    SELECT ano, parecer_auditor, count(*) AS documentos
    FROM read_parquet('lake/cvm/fii-dfin/**/*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fii-doc-dfin
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FII/DOC/DFIN/
