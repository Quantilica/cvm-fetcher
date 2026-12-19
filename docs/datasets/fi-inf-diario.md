---
dataset:
  id: fi-inf-diario
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Informe Diário (CVM)"
  resumo: "Informe diário dos fundos de investimento: o valor da cota, o patrimônio líquido, a captação, os resgates e o número de cotistas de cada fundo, classe ou subclasse em cada dia útil."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario"
  periodicidade: "mensal (um arquivo por mês, com um registro por dia útil); o portal declara atualização diária para os dois meses mais recentes e semanal para os demais"
  cobertura: {inicio: 2021-01, fim: em-curso}
  unidade: "o informe de um fundo, classe ou subclasse em um dia"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "diária (dia útil, `DT_COMPTC`), em arquivos mensais"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [CNPJ_FUNDO_CLASSE, ID_SUBCLASSE, DT_COMPTC], colunas: 12}
  unidades_de_medida:
    valor_total: "R$"
    valor_quota: "R$ por cota"
    valor_patrimonio_liquido: "R$"
    valor_captacao_dia: "R$"
    valor_resgate_dia: "R$"
    numero_cotistas: "cotistas"
  dados_pessoais: nenhum
  eras:
    - {desde: 2023-12, mudanca: "`CNPJ_FUNDO` e `TP_FUNDO` viram `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE`, e entra `ID_SUBCLASSE` (adaptação à Resolução CVM 175)"}
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Informe Diário

## Resumo

Informe diário dos fundos de investimento: o valor da cota, o patrimônio líquido, a captação, os resgates e o número de cotistas de cada fundo, classe ou subclasse em cada dia útil.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-inf-diario` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-inf_diario |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario |
| Periodicidade | mensal (um arquivo por mês, com um registro por dia útil); o portal declara atualização diária para os dois meses mais recentes e semanal para os demais |
| Cobertura | 2021-01 a em-curso |
| Unidade (uma linha) | o informe de um fundo, classe ou subclasse em um dia |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: diária (dia útil, `DT_COMPTC`), em arquivos mensais |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `CNPJ_FUNDO_CLASSE`, `ID_SUBCLASSE`, `DT_COMPTC` |
| Colunas | 12 |
| Unidades de medida | `valor_total`: R$; `valor_quota`: R$ por cota; `valor_patrimonio_liquido`: R$; `valor_captacao_dia`: R$; `valor_resgate_dia`: R$; `numero_cotistas`: cotistas |
| Dados pessoais | nenhum |
| Eras | 2023-12: `CNPJ_FUNDO` e `TP_FUNDO` viram `CNPJ_FUNDO_CLASSE` e `TP_FUNDO_CLASSE`, e entra `ID_SUBCLASSE` (adaptação à Resolução CVM 175) |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-inf_diario). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/INF_DIARIO/DADOS/`.
- O catálogo do fetcher lista 71 arquivo(s): de `inf_diario_fi_202101.zip` a `inf_diario_fi_202611.zip`.
- Em 2026-11-16 conferimos 3 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2021-01, 2023-12, 2026-10).
- No bruto, o arquivo fica em `fi-inf-diario/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe de um fundo, classe ou subclasse em um dia.
- Particionado por `ano` e `mes`; o catálogo cobre 2021-01 a 2026-11, e conferimos as amostras 2021-01, 2023-12, 2026-10.
- Em 2026-10 o arquivo tem 538.270 linhas em 22 dias úteis (2026-10-01 a 2026-10-30); em 2023-12, 514.295 linhas em 21 dias; em 2021-01, 389.625 linhas em 21 dias. O valor `tipo_fundo_classe` mais comum em 2026-10 é `CLASSES - FIF` (537.835 linhas); os demais são `FI` (162) e `CLASSE FIF/FAPI` (273).
- A chave `cnpj` + `codigo_subclasse` + `data_competencia` é única em 2026-10; em 2023-12 há uma linha repetida (mesmo fundo e dia, mesmos valores). `codigo_subclasse` é nulo em 516.662 das 538.270 linhas de 2026-10 (a maioria é classe sem subclasse) e nulo em todas as linhas de 2023-12.
- Uma tabela, com 12 colunas; o maior arquivo convertido tem 538.270 linhas. Chave candidata (única no arquivo mais recente convertido): `cnpj`, `codigo_subclasse`, `data_competencia`.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_fundo_classe` | `TP_FUNDO` / `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_fundo` quando a coluna da fonte é TP_FUNDO (o tipo do fundo, modelo anterior à RCVM 175) e a `tipo_classe` quando é TP_FUNDO_CLASSE (o tipo da classe, depois da RCVM 175). | — | 2021-01 a 2026-12 |
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2021-01 a 2026-12 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2021-01 a 2026-12 |
| `valor_total` | `VL_TOTAL` | decimal | Valor total da carteira. | R$ | 2021-01 a 2026-12 |
| `valor_quota` | `VL_QUOTA` | decimal | Valor da cota. | R$ por cota | 2021-01 a 2026-12 |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. | R$ | 2021-01 a 2026-12 |
| `valor_captacao_dia` | `CAPTC_DIA` | decimal | Captação do dia. | R$ | 2021-01 a 2026-12 |
| `valor_resgate_dia` | `RESG_DIA` | decimal | Resgate no dia. | R$ | 2021-01 a 2026-12 |
| `numero_cotistas` | `NR_COTST` | inteiro | Número de cotistas. | cotistas | 2021-01 a 2026-12 |
| `codigo_subclasse` | `ID_SUBCLASSE` | texto | Identificador da subclasse. | — | 2021-01 a 2026-12 |

## No lake
- Dataset `cvm/fi-inf-diario`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-inf-diario.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 10 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-inf-diario.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Troca de coluna de identificação em 2023-12.** Os arquivos da fonte até 2023-11 trazem `CNPJ_FUNDO` e `TP_FUNDO`; os de 2023-12 em diante, `CNPJ_FUNDO_CLASSE`, `TP_FUNDO_CLASSE` e `ID_SUBCLASSE`. No lake as duas grafias são uma coluna só (`cnpj` e `tipo_fundo_classe`), e `codigo_subclasse` é nulo até 2023-11: não é preciso coalescer.
- **Valores de `tipo_fundo_classe` mudam de uma era para outra.** Em 2021 a coluna `tipo_fundo_classe` tem `FI`, `FAPI`, `FMP-FGTS`, `FMP-FGTS CL`, `FIF` e `FACFIF`; em 2026, `tipo_fundo_classe` tem `CLASSES - FIF`, `CLASSE FIF/FAPI` e `FI`.
- **Valores extremos e negativos.** `valor_quota` tem mínimo negativo em todos os meses amostrados (-16.194 em 2026-10) e `valor_total` chega a 3,4e14 em 2026-10, contra 3,0e11 no máximo de `valor_patrimonio_liquido`; trate outliers antes de calcular rentabilidade ou somar.
- **Soma de patrimônio pode contar em dobro.** Os fundos que aplicam em cotas de outros fundos (FIC) aparecem no arquivo junto com os fundos em que investem; somar `valor_patrimonio_liquido` de todas as linhas conta duas vezes o patrimônio investido entre fundos.
- **Janela de doze meses.** O portal mantém os últimos doze meses atualizados; o catálogo do fetcher parte de 2021-01 e lista 71 arquivos.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Patrimônio líquido e captação líquida por dia em um mês (esquema desde 2023-12).

```python
import duckdb

duckdb.sql("""
    SELECT data_competencia, count(*) AS classes, sum(valor_patrimonio_liquido) AS pl, sum(valor_captacao_dia - valor_resgate_dia) AS captacao_liquida
    FROM read_parquet('lake/cvm/fi-inf-diario/ano=2026/mes=10/*.parquet')
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-inf_diario
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/INF_DIARIO/
