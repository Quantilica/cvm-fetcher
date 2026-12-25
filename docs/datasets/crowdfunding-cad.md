---
dataset:
  id: crowdfunding-cad
  fonte: cvm
  titulo: "Plataformas de Crowdfunding: Informação Cadastral (CVM)"
  resumo: "Cadastro das plataformas de crowdfunding de investimento registradas na CVM, em três tabelas: a plataforma (situação, site, endereço e contato), os administradores responsáveis e os sócios."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/crowdfunding-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/crowdfunding-cad"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 2018-01, fim: em-curso}
  unidade: "uma plataforma de crowdfunding (tabela de cadastro), um administrador responsável ou um sócio de uma plataforma"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 19}
  dados_pessoais:
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: bairro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: site_web, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: nome_administrador_responsavel, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: nome_socio, categoria: "nome de pessoa física (sócio)"}
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Plataformas de Crowdfunding: Informação Cadastral

## Resumo

Cadastro das plataformas de crowdfunding de investimento registradas na CVM, em três tabelas: a plataforma (situação, site, endereço e contato), os administradores responsáveis e os sócios.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/crowdfunding-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/crowdfunding-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/crowdfunding-cad |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 2018-01 a em-curso |
| Unidade (uma linha) | uma plataforma de crowdfunding (tabela de cadastro), um administrador responsável ou um sócio de uma plataforma |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 19 |
| Unidades de medida | — |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `site_web` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `nome_administrador_responsavel` (nome de pessoa física (diretor, responsável ou representante)); `nome_socio` (nome de pessoa física (sócio)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/crowdfunding-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CROWDFUNDING/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `cad_crowdfunding.zip`.
- No bruto, o arquivo fica em `crowdfunding-cad/crowdfunding-cad@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (23 KB, 3 CSV) foi baixado e convertido inteiro em 2026-12-25: 3 Parquet e 630 linhas, iguais às do bruto (1 `cep` com menos de 7 dígitos virou nulo, `cast_nulls`).

## Conteúdo

- Unidade de análise: uma plataforma de crowdfunding (tabela de cadastro), um administrador responsável ou um sócio de uma plataforma.
- Plataformas: 156 linhas de 151 CNPJ distintos, registradas de 2018-01-09 a 2026-12-09; 92 `Em Funcionamento Normal`, 48 `Cancelado`, 7 `Registro Não Concedido` e 6 `Em Análise`.
- Administradores responsáveis: 200 linhas; sócios: 274 linhas, 17 sem nome.

- Este dataset reúne 3 tabela(s) (um arquivo por tabela), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `cad_crowdfunding` | 15 | 156 | 156 | o cadastro de cada plataforma, com situação, site, endereço e contato |
| `cad_crowdfunding_adm_resp` | 0 | 200 | 200 | os administradores responsáveis de cada plataforma, um por linha |
| `cad_crowdfunding_socios` | 0 | 274 | 274 | os sócios de cada plataforma, um por linha |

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
| `cnpj` | `CNPJ` | texto | Cadastro Nacional de Pessoas Jurídicas. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. Só na tabela cad_crowdfunding. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. Só na tabela cad_crowdfunding. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. Só na tabela cad_crowdfunding. | — | — |
| `situacao` | `SIT` | texto | Situação. Só na tabela cad_crowdfunding. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. Só na tabela cad_crowdfunding. | — | — |
| `site_web` | `WEBSITE` | texto | Website. Só na tabela cad_crowdfunding. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. Só na tabela cad_crowdfunding. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. Só na tabela cad_crowdfunding. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. Só na tabela cad_crowdfunding. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. Só na tabela cad_crowdfunding. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. Só na tabela cad_crowdfunding. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. Só na tabela cad_crowdfunding. | — | — |
| `sigla_uf` | `UF` | texto | Unidade da Federação. Só na tabela cad_crowdfunding. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. Só na tabela cad_crowdfunding. | — | — |
| `ddd_telefone` | `DDD` | texto | Código DDD. Só na tabela cad_crowdfunding. | — | — |
| `telefone` | `TEL` | texto | Telefone. Só na tabela cad_crowdfunding. | — | — |
| `nome_administrador_responsavel` | `ADM_RESP` | texto | Nome do Administrador Responsável. Só na tabela cad_crowdfunding_adm_resp. | — | — |
| `nome_socio` | `SOCIO` | texto | Nome do Associado. Só na tabela cad_crowdfunding_socios. | — | — |

## No lake
- Dataset `cvm/crowdfunding-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/crowdfunding-cad.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 19 colunas: é a união das colunas das 3 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`crowdfunding-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **O arquivo é o retrato do dia.** O histórico de situação só existe nas cópias do bruto que você guardar (cada versão tem o carimbo `@AAAAMMDD`); o lake guarda só a mais recente.
- **Dados de contato e de pessoas.** O cadastro traz endereço, telefone, e-mail e nome de responsáveis; parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **Nomes de pessoas.** `nome_administrador_responsavel` e `nome_socio` são nomes de pessoa física; as tabelas ligam-se à da plataforma pelo `cnpj`.
- **CNPJ repetido.** 156 linhas para 151 CNPJ: uma plataforma pode ter mais de um registro.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Plataformas por situação.

```python
import duckdb

duckdb.sql("""
    SELECT situacao, count(*) AS plataformas
    FROM read_parquet('lake/cvm/crowdfunding-cad/crowdfunding-cad__cad_crowdfunding.parquet')
    GROUP BY 1
    ORDER BY 2 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/crowdfunding-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CROWDFUNDING/CAD/DADOS/
