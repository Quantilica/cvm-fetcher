---
dataset:
  id: cia-itr
  fonte: cvm
  titulo: "Cias Abertas: Documentos: Formulário de Informações Trimestrais (ITR) (CVM)"
  resumo: "Informações Trimestrais (ITR) das companhias abertas: balanço patrimonial e demonstrações do trimestre, em versões consolidada e individual."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr"
  periodicidade: "anual (um arquivo por ano; a CVM atualiza todos os dias)"
  cobertura: {inicio: 2011, fim: em-curso}
  unidade: "uma conta de uma demonstração de uma companhia em um trimestre (nas tabelas de demonstrações); um documento entregue (nas tabelas de cadastro)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "trimestral"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 31}
  unidades_de_medida:
    versao: "versão do documento"
    valor_conta: "moeda da coluna moeda (REAL), na escala de escala_moeda"
    numero_item_parecer_declaracao: "unidades"
    quantidade_acao_ordinarias_capital_integralizado: "ações"
    quantidade_acao_preferenciais_capital_integralizado: "ações"
    quantidade_acao_total_capital_integralizado: "ações"
    quantidade_acao_ordinarias_tesouro: "ações"
    quantidade_acao_preferenciais_tesouro: "ações"
    quantidade_acao_total_tesouro: "ações"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Cias Abertas: Documentos: Formulário de Informações Trimestrais (ITR)

## Resumo

Informações Trimestrais (ITR) das companhias abertas: balanço patrimonial e demonstrações do trimestre, em versões consolidada e individual.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-itr` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr |
| Periodicidade | anual (um arquivo por ano; a CVM atualiza todos os dias) |
| Cobertura | 2011 a em-curso |
| Unidade (uma linha) | uma conta de uma demonstração de uma companhia em um trimestre (nas tabelas de demonstrações); um documento entregue (nas tabelas de cadastro) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: trimestral |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 31 |
| Unidades de medida | `versao`: versão do documento; `valor_conta`: moeda da coluna moeda (REAL), na escala de escala_moeda; `numero_item_parecer_declaracao`: unidades; `quantidade_acao_ordinarias_capital_integralizado`: ações; `quantidade_acao_preferenciais_capital_integralizado`: ações; `quantidade_acao_total_capital_integralizado`: ações; `quantidade_acao_ordinarias_tesouro`: ações; `quantidade_acao_preferenciais_tesouro`: ações; `quantidade_acao_total_tesouro`: ações |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/ITR/DADOS/`.
- O catálogo do fetcher lista 16 arquivo(s): de `itr_cia_aberta_2011.zip` a `itr_cia_aberta_2026.zip`. Em 2026-11-15 conferimos 111 arquivos Parquet convertidos de 6 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `cia-itr/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: uma conta de uma demonstração de uma companhia em um trimestre (nas tabelas de demonstrações); um documento entregue (nas tabelas de cadastro).
- Particionado por `ano`; anos convertidos: 2011 a 2026.
- Este dataset reúne 19 tabelas (um CSV por tabela em cada ZIP), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<zip>__<csv>.parquet`:

| Tabela (nome do CSV sem o ano) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no maior arquivo) |
|---|---|---|---|
| `itr_cia_aberta` | 9 | 2.510 | `codigo_documento` |
| `itr_cia_aberta_bpa_con` | 14 | 186.522 | não determinada |
| `itr_cia_aberta_bpa_ind` | 14 | 285.530 | não determinada |
| `itr_cia_aberta_bpp_con` | 14 | 318.798 | não determinada |
| `itr_cia_aberta_bpp_ind` | 14 | 482.472 | não determinada |
| `itr_cia_aberta_composicao_capital` | 10 | 2.158 | `cnpj`, `data_referencia_documento` |
| `itr_cia_aberta_dfc_md_con` | 15 | 2.140 | não determinada |
| `itr_cia_aberta_dfc_md_ind` | 15 | 2.640 | não determinada |
| `itr_cia_aberta_dfc_mi_con` | 15 | 139.644 | não determinada |
| `itr_cia_aberta_dfc_mi_ind` | 15 | 189.722 | não determinada |
| `itr_cia_aberta_dmpl_con` | 16 | 643.943 | não determinada |
| `itr_cia_aberta_dmpl_ind` | 16 | 727.357 | não determinada |
| `itr_cia_aberta_dra_con` | 15 | 32.562 | não determinada |
| `itr_cia_aberta_dra_ind` | 15 | 33.210 | não determinada |
| `itr_cia_aberta_dre_con` | 15 | 163.428 | não determinada |
| `itr_cia_aberta_dre_ind` | 15 | 236.786 | não determinada |
| `itr_cia_aberta_dva_con` | 15 | 120.826 | não determinada |
| `itr_cia_aberta_dva_ind` | 15 | 179.952 | não determinada |
| `itr_cia_aberta_parecer` | 8 | 7.416 | não determinada |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Os arquivos de uma mesma competência ligam-se por identificador do documento ou do fundo (veja as colunas de cada tabela).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_CIA` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2011 a 2026 |
| `data_referencia_documento` | `DT_REFER` | data | Data de referência do documento. | — | 2011 a 2026 |
| `versao` | `VERSAO` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2011 a 2026 |
| `nome_companhia` | `DENOM_CIA` | texto | Nome empresarial da companhia. | — | 2011 a 2026 |
| `codigo_cvm` | `CD_CVM` | texto | Código CVM. Presente em 17 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `grupo_demonstracao` | `GRUPO_DFP` | texto | Nome e nível de agregação da demonstração. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `moeda` | `MOEDA` | texto | Moeda. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `escala_moeda` | `ESCALA_MOEDA` | texto | Escala monetária. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `ordem_exercicio` | `ORDEM_EXERC` | texto | Ordem do exercício social. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `data_fim_exercicio` | `DT_FIM_EXERC` | data | Data fim do exercício social. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `codigo_conta` | `CD_CONTA` | texto | Código da conta. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `descricao_conta` | `DS_CONTA` | texto | Descrição da conta. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `valor_conta` | `VL_CONTA` | decimal | Valor da conta. Presente em 16 das 19 tabelas do dataset. | moeda da coluna moeda (REAL), na escala de escala_moeda | 2011 a 2026 |
| `conta_fixa` | `ST_CONTA_FIXA` | lógico | Indica se é conta fixa ou não. Presente em 16 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `data_inicio_exercicio` | `DT_INI_EXERC` | data | Data início do exercício social. Presente em 12 das 19 tabelas do dataset. | — | 2011 a 2026 |
| `coluna_demonstracao` | `COLUNA_DF` | texto | Coluna da demonstração financeira. Só nas tabelas itr_cia_aberta_DMPL_con, itr_cia_aberta_DMPL_ind. | — | 2011 a 2026 |
| `categoria_documento` | `CATEG_DOC` | texto | Categoria do documento. Só na tabela itr_cia_aberta. | — | 2011 a 2026 |
| `codigo_documento` | `ID_DOC` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. Só na tabela itr_cia_aberta. | — | 2011 a 2026 |
| `data_recebimento` | `DT_RECEB` | data | Data da recebimento do documento. Só na tabela itr_cia_aberta. | — | 2011 a 2026 |
| `link_documento` | `LINK_DOC` | texto | Endereço para download do documento. Só na tabela itr_cia_aberta. | — | 2011 a 2026 |
| `tipo_relatorio_especial` | `TP_RELAT_ESP` | texto | Tipo Relatório da Revisão Especial. Só na tabela itr_cia_aberta_parecer. | — | 2011 a 2026 |
| `tipo_parecer_declaracao` | `TP_PARECER_DECL` | texto | Tipo do Parecer/Declaração. Só na tabela itr_cia_aberta_parecer. | — | 2011 a 2026 |
| `numero_item_parecer_declaracao` | `NUM_ITEM_PARECER_DECL` | inteiro | Número da linha do texto do Parecer/Declaração. Só na tabela itr_cia_aberta_parecer. | unidades | 2011 a 2026 |
| `texto_parecer_declaracao` | `TXT_PARECER_DECL` | texto | Texto do Parecer/Declaração. Só na tabela itr_cia_aberta_parecer. | — | 2011 a 2026 |
| `quantidade_acao_ordinarias_capital_integralizado` | `QT_ACAO_ORDIN_CAP_INTEGR` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt acao ordin cap integr. Só na tabela itr_cia_aberta_composicao_capital. | ações | 2011 a 2026 |
| `quantidade_acao_preferenciais_capital_integralizado` | `QT_ACAO_PREF_CAP_INTEGR` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt acao pref cap integr. Só na tabela itr_cia_aberta_composicao_capital. | ações | 2011 a 2026 |
| `quantidade_acao_total_capital_integralizado` | `QT_ACAO_TOTAL_CAP_INTEGR` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt acao total cap integr. Só na tabela itr_cia_aberta_composicao_capital. | ações | 2011 a 2026 |
| `quantidade_acao_ordinarias_tesouro` | `QT_ACAO_ORDIN_TESOURO` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt acao ordin tesouro. Só na tabela itr_cia_aberta_composicao_capital. | ações | 2011 a 2026 |
| `quantidade_acao_preferenciais_tesouro` | `QT_ACAO_PREF_TESOURO` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt acao pref tesouro. Só na tabela itr_cia_aberta_composicao_capital. | ações | 2011 a 2026 |
| `quantidade_acao_total_tesouro` | `QT_ACAO_TOTAL_TESOURO` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt acao total tesouro. Só na tabela itr_cia_aberta_composicao_capital. | ações | 2011 a 2026 |

## No lake
- Dataset `cvm/cia-itr`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-itr.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_CIA` vira `cnpj`, `DT_REFER` vira `data_referencia_documento`, `CD_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 30 colunas: é a união das colunas das 19 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`cia-itr.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Reapresentações.** A mesma companhia e o mesmo trimestre podem ter mais de uma versão do documento (campo `versao`); escolha a maior `versao` de cada `cnpj` e `data_referencia_documento` antes de somar.
- **Valores em moeda com escala.** Os valores (`valor_conta`) vêm na moeda de `moeda` e na escala de `escala_moeda`; aplique a escala antes de somar companhias.
- **Períodos misturados.** A demonstração do resultado traz linhas de períodos diferentes (trimestre e acumulado do ano) no mesmo arquivo; confira `data_inicio_exercicio` e `data_fim_exercicio` antes de somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 30 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Linhas por ano nos arquivos convertidos.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/cvm/cia-itr/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/ITR/
