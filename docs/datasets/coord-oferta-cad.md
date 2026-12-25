---
dataset:
  id: coord-oferta-cad
  fonte: cvm
  titulo: "Coordenadores de Ofertas de Valores Mobiliários: Informação Cadastral (CVM)"
  resumo: "Cadastro dos coordenadores de ofertas públicas de valores mobiliários registrados na CVM, em duas tabelas: o cadastro do coordenador (situação, patrimônio líquido, endereço e contato) e os responsáveis indicados por cada um (diretores de compliance e de intermediação de ofertas)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/coord_oferta-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/coord_oferta-cad"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 2021-05, fim: em-curso}
  unidade: "um coordenador de ofertas (tabela de cadastro) ou um responsável indicado por um coordenador (tabela de responsáveis)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 28}
  unidades_de_medida:
    valor_patrimonio_liquido: "R$"
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: bairro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_fax, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: fax, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: site_web, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: responsavel, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Coordenadores de Ofertas de Valores Mobiliários: Informação Cadastral

## Resumo

Cadastro dos coordenadores de ofertas públicas de valores mobiliários registrados na CVM, em duas tabelas: o cadastro do coordenador (situação, patrimônio líquido, endereço e contato) e os responsáveis indicados por cada um (diretores de compliance e de intermediação de ofertas).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/coord-oferta-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/coord_oferta-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/coord_oferta-cad |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 2021-05 a em-curso |
| Unidade (uma linha) | um coordenador de ofertas (tabela de cadastro) ou um responsável indicado por um coordenador (tabela de responsáveis) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 28 |
| Unidades de medida | `valor_patrimonio_liquido`: R$ |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `site_web` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `responsavel` (nome de pessoa física (diretor, responsável ou representante)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/coord_oferta-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/COORD_OFERTA/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `cad_coord_oferta.zip`.
- No bruto, o arquivo fica em `coord-oferta-cad/coord-oferta-cad@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (21 KB, 2 CSV) foi baixado e convertido inteiro em 2026-12-25: 2 Parquet e 395 linhas, iguais às do bruto.

## Conteúdo

- Unidade de análise: um coordenador de ofertas (tabela de cadastro) ou um responsável indicado por um coordenador (tabela de responsáveis).
- Coordenadores: 127 linhas e 127 CNPJ distintos (118 `EM FUNCIONAMENTO NORMAL` e 9 `CANCELADA`), registrados de 2021-05-28 a 2026-11-23; patrimônio líquido de cada um na data `data_patrimonio_liquido`.
- Responsáveis: 268 linhas de 127 CNPJ, com o tipo de responsabilidade (`DIRETOR DE CONTROLES INTERNOS (COMPLIANCE)`, `DIRETOR RESPONSÁVEL PELA INTERMEDIAÇÃO DE OFERTAS PÚBLICAS DE DISTRIBUIÇÃO` e outros).

- Este dataset reúne 2 tabela(s) (um arquivo por tabela), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `cad_coord_oferta` | 22 | 127 | 127 | o cadastro de cada coordenador de ofertas, com situação, patrimônio líquido, endereço e contato |
| `cad_coord_oferta_resp` | 0 | 268 | 268 | os responsáveis (diretores) indicados por coordenador |

- Não há uma chave única comum às tabelas.

## Variáveis

<!-- gerado:legenda-variaveis -->

Cada linha é uma coluna do Parquet do lake, na ordem do arquivo.

- **Coluna no lake**: o nome gravado no arquivo, já padronizado. **Na fonte**: o cabeçalho com que a fonte publica a coluna.
- **Tipo**: o tipo declarado no contrato de colunas. O valor é convertido na carga e gravado já com esse tipo (`texto`, `inteiro`, `decimal`, `número`, `data`, `data e hora`, `hora` ou `lógico`); `decimal` guarda o valor exato, sem arredondamento de ponto flutuante. As datas e horas são lidas no formato da fonte e gravadas no padrão do lake.
- **Nulos**: o campo vazio e os marcadores de ausência que o contrato declara (as sentinelas) viram nulo. O valor que não converte ao tipo também vira nulo e é contado no rodapé do Parquet; se passa do limite do contrato, a carga falha em vez de gravar dado ruim.
- **Unidade / códigos**: a unidade de medida da coluna ou o significado dos códigos; `—` quando o contrato não informa.
- **Período**: o primeiro e o último período, nas partições do lake, em que a coluna aparece; `—` quando o dataset não tem partição de período.

<!-- /gerado:legenda-variaveis -->

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ` | texto | Cadastro Nacional de Pessoas Jurídicas. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. Só na tabela cad_coord_oferta. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. Só na tabela cad_coord_oferta. | — | — |
| `motivo_cancelamento` | `MOTIVO_CANCEL` | texto | Motivo de cancelamento. Só na tabela cad_coord_oferta. | — | — |
| `situacao` | `SIT` | texto | Situação. Só na tabela cad_coord_oferta. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. Só na tabela cad_coord_oferta. | — | — |
| `codigo_cvm` | `CD_CVM` | texto | Código CVM. Só na tabela cad_coord_oferta. | — | — |
| `setor_atividade` | `SETOR_ATIV` | texto | Setor de atividade. Só na tabela cad_coord_oferta. | — | — |
| `valor_patrimonio_liquido` | `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só na tabela cad_coord_oferta. | R$ | — |
| `data_patrimonio_liquido` | `DT_PATRIM_LIQ` | data | Data do patrimônio líquido. Só na tabela cad_coord_oferta. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. Só na tabela cad_coord_oferta. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. Só na tabela cad_coord_oferta. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. Só na tabela cad_coord_oferta. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. Só na tabela cad_coord_oferta. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. Só na tabela cad_coord_oferta. | — | — |
| `sigla_uf` | `UF` | texto | Unidade da Federação. Só na tabela cad_coord_oferta. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. Só na tabela cad_coord_oferta. | — | — |
| `ddd_telefone` | `DDD_TEL` | texto | Código de DDD (Telefone). Só na tabela cad_coord_oferta. | — | — |
| `telefone` | `TEL` | texto | Telefone. Só na tabela cad_coord_oferta. | — | — |
| `ddd_fax` | `DDD_FAX` | texto | Código de DDD (FAX). Só na tabela cad_coord_oferta. | — | — |
| `fax` | `FAX` | texto | FAX. Só na tabela cad_coord_oferta. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. Só na tabela cad_coord_oferta. | — | — |
| `site_web` | `SITE_WEB` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: site web. Só na tabela cad_coord_oferta. | — | — |
| `tipo_responsavel` | `TP_RESP` | texto | Tipo de responsável. Só na tabela cad_coord_oferta_resp. | — | — |
| `responsavel` | `RESP` | texto | Nome do Responsável. Só na tabela cad_coord_oferta_resp. | — | — |
| `data_inicio_responsavel` | `DT_INI_RESP` | data | Data início de atuação do responsável. Só na tabela cad_coord_oferta_resp. | — | — |

## No lake
- Dataset `cvm/coord-oferta-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/coord-oferta-cad.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 28 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`coord-oferta-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **O arquivo é o retrato do dia.** O histórico de situação só existe nas cópias do bruto que você guardar (cada versão tem o carimbo `@AAAAMMDD`); o lake guarda só a mais recente.
- **Dados de contato e de pessoas.** O cadastro traz endereço, telefone, e-mail e nome de responsáveis; parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **Responsáveis em outra tabela.** `cad_coord_oferta_resp` tem uma linha por responsável; `responsavel` é o nome de pessoa física.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Coordenadores em funcionamento por UF.

```python
import duckdb

duckdb.sql("""
    SELECT sigla_uf, count(*) AS coordenadores
    FROM read_parquet('lake/cvm/coord-oferta-cad/coord-oferta-cad__cad_coord_oferta.parquet')
    WHERE situacao = 'EM FUNCIONAMENTO NORMAL'
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/coord_oferta-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/COORD_OFERTA/CAD/DADOS/
