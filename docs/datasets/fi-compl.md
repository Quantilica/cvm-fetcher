---
dataset:
  id: fi-compl
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Formulário de Informações Complementares (CVM)"
  resumo: "Formulário de Informações Complementares dos fundos de investimento, entregue de 2018-01 a 2019-04, quando a obrigação foi descontinuada: apresentação do administrador e do gestor, política de voto, riscos da carteira, agência de classificação de risco, tributação, política de distribuição, meios de divulgação de informações e prestadores de serviço, em quatro tabelas por mês."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-compl
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-compl"
  periodicidade: "mensal, série encerrada (2018-01 a 2019-04, quando a obrigação de entrega foi descontinuada); o portal declara atualização semanal para eventuais reapresentações"
  cobertura: {inicio: 2018-01, fim: 2019-04}
  unidade: "o formulário de informações complementares de um fundo em uma competência"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (um ZIP por mês de 2018-01 a 2019-04; `data_competencia` é a data de competência do formulário)"}
  formato_bruto: "ZIP mensal com quatro CSV, um por tabela (ponto e vírgula, ISO-8859-1) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [], colunas: 29}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Fundos de Investimento: Documentos: Formulário de Informações Complementares

## Resumo

Formulário de Informações Complementares dos fundos de investimento, entregue de 2018-01 a 2019-04, quando a obrigação foi descontinuada: apresentação do administrador e do gestor, política de voto, riscos da carteira, agência de classificação de risco, tributação, política de distribuição, meios de divulgação de informações e prestadores de serviço, em quatro tabelas por mês.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-compl` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-compl |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-compl |
| Periodicidade | mensal, série encerrada (2018-01 a 2019-04, quando a obrigação de entrega foi descontinuada); o portal declara atualização semanal para eventuais reapresentações |
| Cobertura | 2018-01 a 2019-04 |
| Unidade (uma linha) | o formulário de informações complementares de um fundo em uma competência |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (um ZIP por mês de 2018-01 a 2019-04; `data_competencia` é a data de competência do formulário) |
| Formato bruto | ZIP mensal com quatro CSV, um por tabela (ponto e vírgula, ISO-8859-1) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 29 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-compl). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/COMPL/DADOS/`.
- O catálogo do fetcher lista 16 arquivo(s): de `compl_fi_201801.zip` a `compl_fi_201904.zip`.
- O conjunto é uma série fechada: o último ZIP é o de 2019-04. O catálogo não gera arquivos para os meses seguintes.
- Os 16 ZIPs têm `Last-Modified` de 2026-12-19: a CVM os regravou nessa data.
- No bruto, o arquivo fica em `fi-compl/fi-compl_AAAA-MM@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os 16 ZIPs (0,3 a 2,0 MB) foram baixados e convertidos inteiros em 2026-12-25: 64 Parquet e 97.723 linhas, iguais às do bruto; a segunda execução pulou os 64.

## Conteúdo

- Unidade de análise: o formulário de informações complementares de um fundo em uma competência.
- De 2018-01 a 2019-04, de 194 (2019-03) a 2.479 (2018-12) formulários por mês, de 8.125 CNPJ distintos no total (11.604 linhas de formulário).
- Das 11.604 linhas da tabela principal, 5.771 têm `gestor_vota_assembleias` verdadeiro, 5 têm agência de classificação de risco e 7.116 têm distribuidor que oferta cotas de fundos ligados.

- Este dataset reúne 4 tabela(s) (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `compl_fi` | 11 | 2.479 | 11.604 | o formulário: política de voto, riscos, tributação, agência de risco, apresentações e políticas |
| `compl_fi_inf` | 0 | 3.200 | 25.292 | meios, locais e formas de divulgação de informações do fundo |
| `compl_fi_inf_cotst` | 0 | 2.975 | 21.235 | meios, locais e formas de solicitação de informações pelo cotista |
| `compl_fi_prest` | 0 | 4.976 | 39.592 | prestadores de serviço do fundo e o serviço prestado |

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
| `tipo_fundo_classe` | `TP_FUNDO` | texto | Tipo de fundo. | — | 2018-01 a 2019-04 |
| `cnpj` | `CNPJ_FUNDO` | texto | CNPJ do fundo. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2018-01 a 2019-04 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2018-01 a 2019-04 |
| `periodicidade_minima_divulgacao_carteira` | `PERIODO_MIN_DIVULG_CART` | texto | Periodicidade mínima para divulgação da composição da carteira do fundo. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `riscos_carteira` | `RISCO_CART` | texto | Exposição, em ordem de relevância, dos fatores de riscos inerentes à composição da carteira do fundo. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `gestor_vota_assembleias` | `VOTO_GESTOR` | lógico | Indica se o gestor vota ou não em assembleias dos ativos que compõem a carteira. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `politica_voto` | `POLIT_VOTO` | texto | Política relativa ao exercício de direito do voto. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `tributacao_fundo_cotistas` | `TRIBUT_FUNDO_COTST` | texto | Descrição da tributação aplicável ao fundo e a seus cotistas, contemplando a política a ser adotada pelo administrador quanto ao tratamento tributário perseguido. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `politica_administracao_risco` | `POLIT_ADM_RISCO` | texto | Política de administração de risco, em especial dos métodos utilizados pelo administrador para gerenciar os riscos a que o fundo se encontra sujeito, inclusive risco de liquidez. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `possui_agencia_classificacao_risco` | `ST_AG_RISCO` | lógico | Indica se existe ou não agência de classificação de rating. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `cnpj_agencia_classificacao_risco` | `CNPJ_AG_RISCO` | texto | CNPJ da agência de classificação de risco. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `nome_agencia_classificacao_risco` | `AG_RISCO` | texto | Nome da agência de classificação de risco. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `grau_risco` | `GRAU_RISCO` | texto | Grau de risco atribuído. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `disclaimer_agencia_classificacao_risco` | `DISCLAIMER_AG_RISCO` | texto | Padronização do disclaimer relativo à advertência sobre a manutenção do serviço de classificação de risco. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `apresentacao_administrador` | `APRES_ADMIN` | texto | Apresentação do administrador. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `apresentacao_gestor` | `APRES_GESTOR` | texto | Apresentação do gestor de recursos. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `distribuidor_oferta_fundos_ligados` | `DISTRIB_LIGADO` | lógico | Indica se o distribuidor oferta para o público alvo do fundo, preponderantemente, fundos geridos por um único gestor ou por gestoras ligadas a um mesmo grupo econômico. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `politica_distribuicao_cotas` | `POLIT_DISTRIB` | texto | Política de distribuição de cotas. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `informacao_autorregulacao_anbima` | `INF_AUTORREGULACAO_ANBIMA` | texto | Informações sobre autorregulação ANBIMA. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `outras_informacoes_relevantes` | `OUTRO_INF` | texto | Demais informações relevantes. Só na tabela compl_fi. | — | 2018-01 a 2019-04 |
| `meio_divulgacao` | `MEIO_INF` | texto | Meio de divulgação das informações. Só na tabela compl_fi_inf. | — | 2018-01 a 2019-04 |
| `local_divulgacao` | `LOCAL_INF` | texto | Local de divulgação das informações. Só na tabela compl_fi_inf. | — | 2018-01 a 2019-04 |
| `forma_divulgacao` | `FORMA_INF` | texto | Forma de divulgação das informações. Só na tabela compl_fi_inf. | — | 2018-01 a 2019-04 |
| `meio_solicitacao_informacao_cotista` | `MEIO_INF_COTST` | texto | Meio de solicitação de informações pelo cotista. Só na tabela compl_fi_inf_cotst. | — | 2018-01 a 2019-04 |
| `descricao_responsavel_solicitacao_informacao_cotista` | `DS_RESP_INF_COTST` | texto | Descrição do responsável referente ao local, meio e forma de solicitação de informações pelo cotista. Só na tabela compl_fi_inf_cotst. | — | 2018-01 a 2019-04 |
| `local_solicitacao_informacao_cotista` | `LOCAL_INF_COTST` | texto | Local de solicitação de informações pelo cotista. Só na tabela compl_fi_inf_cotst. | — | 2018-01 a 2019-04 |
| `forma_solicitacao_informacao_cotista` | `FORMA_INF_COTST` | texto | Forma de solicitação de informações pelo cotista. Só na tabela compl_fi_inf_cotst. | — | 2018-01 a 2019-04 |
| `descricao_servico_prestado` | `DS_SERV_PREST` | texto | Descrição do serviço prestado. Só na tabela compl_fi_prest. | — | 2018-01 a 2019-04 |
| `nome_prestador_servico` | `NM_PREST_SERV` | texto | Nome do prestador do serviço. Só na tabela compl_fi_prest. | — | 2018-01 a 2019-04 |

## No lake
- Dataset `cvm/fi-compl`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-compl.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 29 colunas: é a união das colunas das 4 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-compl.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Série encerrada.** Não há dados depois de 2019-04: o portal informa que a obrigação de entrega do formulário foi descontinuada.
- **Textos longos.** Os campos de política e apresentação têm centenas de palavras e se repetem de um fundo para outro; a coluna `riscos_carteira` é o texto livre da seção de riscos.
- **Quatro tabelas por mês.** As tabelas ligam-se por `cnpj` e `data_competencia`; `compl_fi_prest` tem uma linha por prestador.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Formulários por mês de competência e fundos que declaram ter agência de classificação de risco.

```python
import duckdb

duckdb.sql("""
    SELECT ano, mes, count(*) AS formularios, count(*) FILTER (WHERE possui_agencia_classificacao_risco) AS com_agencia
    FROM read_parquet('lake/cvm/fi-compl/ano=*/mes=*/*__compl_fi_2*.parquet', hive_partitioning = true)
    GROUP BY 1, 2
    ORDER BY 1, 2
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-compl
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/COMPL/DADOS/
