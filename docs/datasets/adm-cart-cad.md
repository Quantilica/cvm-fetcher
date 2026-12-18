---
dataset:
  id: adm-cart-cad
  fonte: cvm
  titulo: "Administradores de Carteira: Informação Cadastral (CVM)"
  resumo: "Cadastro dos administradores de carteira de valores mobiliários registrados na CVM: pessoas físicas e jurídicas, com diretores, responsáveis e sócios."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/adm_cart-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/adm_cart-cad"
  periodicidade: "diária (a CVM atualiza os arquivos todos os dias)"
  cobertura: {inicio: 2026-11, fim: em-curso}
  unidade: "um registro de administrador de carteira, diretor, responsável ou sócio (conforme a tabela)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 30}
  unidades_de_medida:
    valor_patrimonio_liquido: "R$"
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Administradores de Carteira: Informação Cadastral

## Resumo

Cadastro dos administradores de carteira de valores mobiliários registrados na CVM: pessoas físicas e jurídicas, com diretores, responsáveis e sócios.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/adm-cart-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/adm_cart-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/adm_cart-cad |
| Periodicidade | diária (a CVM atualiza os arquivos todos os dias) |
| Cobertura | 2026-11 a em-curso |
| Unidade (uma linha) | um registro de administrador de carteira, diretor, responsável ou sócio (conforme a tabela) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 30 |
| Unidades de medida | `valor_patrimonio_liquido`: R$ |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/adm_cart-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/ADM_CART/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo(s): de `cad_adm_cart.zip` a `cad_adm_cart.zip`. Em 2026-11-15 conferimos 5 arquivos Parquet convertidos de 1 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `adm-cart-cad/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um registro de administrador de carteira, diretor, responsável ou sócio (conforme a tabela).
- Este dataset reúne 5 tabelas (um CSV por tabela em cada ZIP), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<zip>__<csv>.parquet`:

| Tabela (nome do CSV sem o ano) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no maior arquivo) |
|---|---|---|---|
| `cad_adm_cart_diretor` | 3 | 1.755 | não determinada |
| `cad_adm_cart_pf` | 7 | 6.880 | não determinada |
| `cad_adm_cart_pj` | 24 | 3.073 | `cnpj`, `data_registro` |
| `cad_adm_cart_resp` | 3 | 6.776 | não determinada |
| `cad_adm_cart_socios` | 2 | 8.120 | não determinada |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Os arquivos de uma mesma competência ligam-se por identificador do documento ou do fundo (veja as colunas de cada tabela).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Só nas tabelas cad_adm_cart_diretor, cad_adm_cart_pj, cad_adm_cart_resp, cad_adm_cart_socios. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. Só nas tabelas cad_adm_cart_pf, cad_adm_cart_pj. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. Só nas tabelas cad_adm_cart_pf, cad_adm_cart_pj. | — | — |
| `motivo_cancelamento` | `MOTIVO_CANCEL` | texto | Motivo de cancelamento. Só nas tabelas cad_adm_cart_pf, cad_adm_cart_pj. | — | — |
| `situacao` | `SIT` | texto | Situação. Só nas tabelas cad_adm_cart_pf, cad_adm_cart_pj. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. Só nas tabelas cad_adm_cart_pf, cad_adm_cart_pj. | — | — |
| `categoria_registro` | `CATEG_REG` | texto | Categoria do registro. Só nas tabelas cad_adm_cart_pf, cad_adm_cart_pj. | — | — |
| `nome_diretor` | `DIRETOR` | texto | Nome do Diretor Responsável. Só na tabela cad_adm_cart_diretor. | — | — |
| `diretor_default` | `DIRETOR_DEFAULT` | lógico | Indica se o diretor é padrão. Só na tabela cad_adm_cart_diretor. | — | — |
| `nome_administrador` | `ADMIN` | texto | Nome do Administrador. Só na tabela cad_adm_cart_pf. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. Só na tabela cad_adm_cart_pj. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. Só na tabela cad_adm_cart_pj. | — | — |
| `subcategoria_registro` | `SUBCATEG_REG` | texto | Subcategoria do registro. Só na tabela cad_adm_cart_pj. | — | — |
| `controle_acionario` | `CONTROLE_ACIONARIO` | texto | Controle Acionário. Só na tabela cad_adm_cart_pj. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. Só na tabela cad_adm_cart_pj. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. Só na tabela cad_adm_cart_pj. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. Só na tabela cad_adm_cart_pj. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. Só na tabela cad_adm_cart_pj. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. Só na tabela cad_adm_cart_pj. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só na tabela cad_adm_cart_pj. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Só na tabela cad_adm_cart_pj. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone` | `DDD` | texto | Código DDD. Só na tabela cad_adm_cart_pj. | — | — |
| `telefone` | `TEL` | texto | Telefone. Só na tabela cad_adm_cart_pj. | — | — |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só na tabela cad_adm_cart_pj. | R$ | — |
| `data_patrimonio_liquido` | `DT_PATRIM_LIQ` | data | Data do patrimônio líquido. Só na tabela cad_adm_cart_pj. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. Só na tabela cad_adm_cart_pj. | — | — |
| `site_administrador` | `SITE_ADMIN` | texto | Site do administrador. Só na tabela cad_adm_cart_pj. | — | — |
| `responsavel` | `RESP` | texto | Nome do Responsável. Só na tabela cad_adm_cart_resp. | — | — |
| `tipo_responsavel` | `TP_RESP` | texto | Tipo de responsável. Só na tabela cad_adm_cart_resp. | — | — |
| `socios` | `SOCIOS` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: socios. Só na tabela cad_adm_cart_socios. | — | — |

## No lake
- Dataset `cvm/adm-cart-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/adm-cart-cad.columns.toml`, empacotado com o fetcher): nomes por extenso (`VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`, `CNPJ` vira `cnpj`, `DT_REG` vira `data_registro`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 30 colunas: é a união das colunas das 5 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- O esquema de referência (`adm-cart-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Dados de contato e identificação.** Há colunas de endereço, telefone, e-mail ou CPF (`logradouro`, ...); parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 30 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cep` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Linhas por arquivo de origem (tabela) no dataset.

```python
import duckdb

duckdb.sql("""
    SELECT filename, count(*) AS linhas
    FROM read_parquet('lake/cvm/adm-cart-cad/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/adm_cart-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/ADM_CART/CAD/
