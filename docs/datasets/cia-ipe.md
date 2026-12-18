---
dataset:
  id: cia-ipe
  fonte: cvm
  titulo: "Cias Abertas: Documentos: Periódicos e Eventuais (IPE) - Conjunto de d (CVM)"
  resumo: "Informações Periódicas e Eventuais (IPE): a lista dos documentos que as companhias abertas entregam (fatos relevantes, comunicados, atas, avisos), com assunto, categoria e link."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-doc-ipe
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-ipe"
  periodicidade: "anual (um arquivo por ano; a CVM atualiza todos os dias)"
  cobertura: {inicio: 2003, fim: em-curso}
  unidade: "um documento IPE entregue por uma companhia"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (ano de entrega)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 14}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Cias Abertas: Documentos: Periódicos e Eventuais (IPE) - Conjunto de d

## Resumo

Informações Periódicas e Eventuais (IPE): a lista dos documentos que as companhias abertas entregam (fatos relevantes, comunicados, atas, avisos), com assunto, categoria e link.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-ipe` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-doc-ipe |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-ipe |
| Periodicidade | anual (um arquivo por ano; a CVM atualiza todos os dias) |
| Cobertura | 2003 a em-curso |
| Unidade (uma linha) | um documento IPE entregue por uma companhia |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (ano de entrega) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 14 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-doc-ipe). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE/DADOS/`.
- O catálogo do fetcher lista 24 arquivo(s): de `ipe_cia_aberta_2003.zip` a `ipe_cia_aberta_2026.zip`. Em 2026-11-15 conferimos 6 arquivos Parquet convertidos de 6 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `cia-ipe/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um documento IPE entregue por uma companhia.
- Particionado por `ano`; anos convertidos: 2003 a 2026.
- Uma tabela (`ipe_cia_aberta`): 52.140 linhas no maior arquivo convertido; sem chave única determinada.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_Companhia` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2003 a 2026 |
| `nome_companhia` | `Nome_Companhia` | texto | Nome da Companhia. | — | 2003 a 2026 |
| `codigo_cvm` | `Codigo_CVM` | texto | Código CVM. | — | 2003 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2003 a 2026 |
| `categoria` | `Categoria` | texto | Categoria. | — | 2003 a 2026 |
| `tipo` | `Tipo` | texto | Tipo. | — | 2003 a 2026 |
| `especie` | `Especie` | texto | Espécie. | — | 2003 a 2026 |
| `assunto` | `Assunto` | texto | Assunto. | — | 2003 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. | — | 2003 a 2026 |
| `tipo_apresentacao` | `Tipo_Apresentacao` | texto | Tipo de Apresentação. | — | 2003 a 2026 |
| `protocolo_entrega` | `Protocolo_Entrega` | texto | Protocolo de Entrega. | — | 2003 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2003 a 2026 |
| `link_download` | `Link_Download` | texto | Endereço para download do documento. | — | 2003 a 2026 |

## No lake
- Dataset `cvm/cia-ipe`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-ipe.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Companhia` vira `cnpj`, `Nome_Companhia` vira `nome_companhia`, `Codigo_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 13 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`cia-ipe.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- O arquivo traz o índice e o link do documento (`link_download`), não o texto dos documentos.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Linhas por ano nos arquivos convertidos.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/cvm/cia-ipe/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-ipe
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE/
