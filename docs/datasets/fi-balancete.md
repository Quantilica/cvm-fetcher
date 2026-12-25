---
dataset:
  id: fi-balancete
  fonte: cvm
  titulo: "Fundos de Investimento: Documentos: Balancete (CVM)"
  resumo: "Balancetes mensais dos fundos de investimento: o saldo de cada conta do plano contábil do fundo (plano COFI), no fim de cada mês."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-doc-balancete
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-balancete"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal (os arquivos de 2026-09 e 2026-10 foram regravados em 2026-11-14)"
  cobertura: {inicio: 2005-01, fim: em-curso}
  unidade: "o saldo de uma conta contábil de um fundo (ou classe) em um mês"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (último dia do mês, `DT_COMPTC`)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [CNPJ_FUNDO_CLASSE, CD_CONTA_BALCTE], colunas: 8}
  unidades_de_medida:
    valor_saldo_balancete: "R$"
  dados_pessoais: nenhum
  eras:
    - {desde: 2023-11, mudanca: "`CNPJ_FUNDO` vira `CNPJ_FUNDO_CLASSE` e entra `TP_FUNDO_CLASSE` (adaptação à Resolução CVM 175)"}
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Documentos: Balancete

## Resumo

Balancetes mensais dos fundos de investimento: o saldo de cada conta do plano contábil do fundo (plano COFI), no fim de cada mês.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-balancete` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-doc-balancete |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-balancete |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal (os arquivos de 2026-09 e 2026-10 foram regravados em 2026-11-14) |
| Cobertura | 2005-01 a em-curso |
| Unidade (uma linha) | o saldo de uma conta contábil de um fundo (ou classe) em um mês |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (último dia do mês, `DT_COMPTC`) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `CNPJ_FUNDO_CLASSE`, `CD_CONTA_BALCTE` |
| Colunas | 8 |
| Unidades de medida | `valor_saldo_balancete`: R$ |
| Dados pessoais | nenhum |
| Eras | 2023-11: `CNPJ_FUNDO` vira `CNPJ_FUNDO_CLASSE` e entra `TP_FUNDO_CLASSE` (adaptação à Resolução CVM 175) |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-doc-balancete). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/DOC/BALANCETE/DADOS/`.
- O catálogo do fetcher lista 264 arquivo(s) em 2026-12-25: 120 na subpasta `HIST/` (de `balancete_fi_200501.zip` a `balancete_fi_201412.zip`, anos fechados) e 144 na pasta principal (de `balancete_fi_201501.zip` a `balancete_fi_202612.zip`).
- Em 2026-11-16 conferimos 3 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2015-01, 2020-12, 2026-10).
- No bruto, o arquivo fica em `fi-balancete/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o saldo de uma conta contábil de um fundo (ou classe) em um mês.
- Particionado por `ano` e `mes`; o catálogo cobre 2005-01 a 2026-12, e conferimos as amostras 2005-01, 2009-06, 2014-12 (subpasta `HIST/`), 2015-01, 2020-12 e 2026-10.
- O arquivo de 2026-10 tem 1.954.887 linhas, 374 contas distintas (`codigo_conta_balancete`) e um único `data_competencia` (2026-10-31); o plano de contas (`plano_conta_balancete`) é o COFI. Os 120 arquivos de `HIST/` (2005-01 a 2014-12) têm 5 colunas: não trazem o tipo do fundo (`tipo_fundo_classe`, que o contrato tem de 2015 em diante). Em 2026-12-25 baixamos e convertemos 3 deles, sem mudar o contrato: 2005-01 (42.539 linhas), 2009-06 (678.422) e 2014-12 (1.070.906), iguais às do bruto; os cabeçalhos dos 120 foram lidos por requisição parcial e todos têm só colunas do contrato. A chave `cnpj` + `codigo_conta_balancete` (em 2015-01 e 2020-12, `cnpj` + `codigo_conta_balancete`) é única nos três arquivos amostrados.
- O portal disponibiliza os balancetes dos últimos doze meses com atualização semanal, e o histórico desde 2015-01 em arquivos que não são mais atualizados. A subpasta `HIST/` (2005-01 a 2014-12) não aparece no texto do portal.
- Uma tabela, com 7 colunas; o maior arquivo convertido tem 1.954.887 linhas. Chave candidata (única no arquivo mais recente convertido): `cnpj`, `codigo_conta_balancete`.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_FUNDO` / `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_fundo` quando a coluna da fonte é CNPJ_FUNDO (o CNPJ do fundo, modelo anterior à RCVM 175) e a `cnpj_classe` quando é CNPJ_FUNDO_CLASSE (o CNPJ da classe de cotas, depois da RCVM 175). | — | 2005-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2005-01 a 2026-11 |
| `plano_conta_balancete` | `PLANO_CONTA_BALCTE` | texto | Plano contábil utilizado no balancete. | — | 2005-01 a 2026-11 |
| `codigo_conta_balancete` | `CD_CONTA_BALCTE` | texto | Código da conta. | — | 2005-01 a 2026-11 |
| `valor_saldo_balancete` | `VL_SALDO_BALCTE` | decimal | Saldo da conta. | R$ | 2005-01 a 2026-11 |
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | 2015-01 a 2026-11 |

## No lake
- Dataset `cvm/fi-balancete`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-balancete.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `CNPJ_FUNDO` vira `cnpj`, `DT_COMPTC` vira `data_competencia`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 6 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fi-balancete.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Troca de coluna de identificação.** Até 2023-10 o CNPJ está em `cnpj` e o arquivo não tem `tipo_fundo_classe`; desde 2023-11 o CNPJ está em `cnpj`. Ao ler vários meses com `union_by_name`, coalesça as duas colunas.
- **O saldo não traz descrição da conta.** O arquivo traz só o código (`codigo_conta_balancete`) e o plano; a descrição de cada conta está no plano COFI, fora do dataset.
- **Saldos com sinal.** `valor_saldo_balancete` é negativo em cerca de 19% das linhas (377.113 de 1.954.887 em 2026-10); o sinal segue a natureza da conta no plano, então confira o código antes de somar contas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Saldo por conta de uma classe em um mês.

```python
import duckdb

duckdb.sql("""
    SELECT codigo_conta_balancete, valor_saldo_balancete
    FROM read_parquet('lake/cvm/fi-balancete/ano=2026/mes=10/*.parquet')
    WHERE cnpj = '00017024000153'
    ORDER BY codigo_conta_balancete
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-doc-balancete
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/DOC/BALANCETE/
