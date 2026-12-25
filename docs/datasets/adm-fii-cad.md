---
dataset:
  id: adm-fii-cad
  fonte: cvm
  titulo: "Administradores de FII: Informação Cadastral (CVM)"
  resumo: "Cadastro dos administradores de Fundos de Investimento Imobiliário (FII) registrados na CVM: denominação, datas de registro e de cancelamento, motivo, situação e endereço de contato. Uma linha por administrador."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/adm_fii-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/adm_fii-cad"
  periodicidade: "diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25)"
  cobertura: {inicio: 1996-05, fim: em-curso}
  unidade: "um administrador de FII"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas)"}
  formato_bruto: "CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 18}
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
  eras: []
  revisado_em: 2026-12-25
  versao_fetcher: 0.8.3
---

# Administradores de FII: Informação Cadastral

## Resumo

Cadastro dos administradores de Fundos de Investimento Imobiliário (FII) registrados na CVM: denominação, datas de registro e de cancelamento, motivo, situação e endereço de contato. Uma linha por administrador.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/adm-fii-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/adm_fii-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/adm_fii-cad |
| Periodicidade | diária (o portal declara que o conjunto traz as informações do último dia útil; o arquivo foi regravado em 2026-12-25) |
| Cobertura | 1996-05 a em-curso |
| Unidade (uma linha) | um administrador de FII |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente, sem histórico; as datas de registro, de cancelamento e de início da situação estão nas colunas) |
| Formato bruto | CSV (ponto e vírgula, ISO-8859-1), reenviado todo dia, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 18 |
| Unidades de medida | — |
| Dados pessoais | `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `bairro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `fax` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.8.3 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/adm_fii-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/ADM_FII/CAD/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `cad_adm_fii.csv`.
- No bruto, o arquivo fica em `adm-fii-cad/adm-fii-cad@AAAAMMDD.csv`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: o arquivo (38 KB, 135 linhas) foi baixado e convertido inteiro em 2026-12-25; as 135 linhas do CSV estão no Parquet (2 CEP com menos de 7 dígitos viraram nulo, `cast_nulls`).

## Conteúdo

- Unidade de análise: um administrador de FII.
- 135 linhas e 112 CNPJ distintos (o mesmo CNPJ aparece em mais de uma linha, com data de registro diferente); as 135 estão `CANCELADA` e os registros vão de 1996-05-22 a 2025-06-13. Nenhum administrador de FII está em funcionamento nesse arquivo.
- Uma tabela, com 18 colunas; 135 linhas no recorte convertido (1 arquivo(s)).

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
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Denominação Comercial. | — | — |
| `data_registro` | `DT_REG` | data | Data de registro. | — | — |
| `data_cancelamento` | `DT_CANCEL` | data | Data de cancelamento. | — | — |
| `motivo_cancelamento` | `MOTIVO_CANCEL` | texto | Motivo de cancelamento. | — | — |
| `situacao` | `SIT` | texto | Situação. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` | data | Data início da situação. | — | — |
| `tipo_endereco` | `TP_ENDER` | texto | Tipo de endereço. | — | — |
| `logradouro` | `LOGRADOURO` | texto | Logradouro. | — | — |
| `complemento` | `COMPL` | texto | Complemento de endereço. | — | — |
| `bairro` | `BAIRRO` | texto | Bairro. | — | — |
| `nome_municipio` | `MUN` | texto | Nome do município. | — | — |
| `sigla_uf` | `UF` | texto | Unidade da Federação. | — | — |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `ddd_telefone` | `DDD` | texto | Código DDD. | — | — |
| `telefone` | `TEL` | texto | Telefone. | — | — |
| `email` | `EMAIL` | texto | Endereço de e-mail. | — | — |

## No lake
- Dataset `cvm/adm-fii-cad`, sem partição; um arquivo Parquet por CSV, com o nome `adm-fii-cad.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/adm-fii-cad.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 18 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- O esquema de referência (`adm-fii-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **O arquivo é o retrato do dia.** O histórico de situação só existe nas cópias do bruto que você guardar (cada versão tem o carimbo `@AAAAMMDD`); o lake guarda só a mais recente.
- **Dados de contato e de pessoas.** O cadastro traz endereço, telefone, e-mail e nome de responsáveis; parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica, sem filtrar.
- **CNPJ repetido.** 135 linhas para 112 CNPJ: um administrador pode ter mais de um registro; o par `cnpj` e `data_registro` também se repete em 2 casos, então não há chave única no arquivo.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Administradores de FII por ano de cancelamento.

```python
import duckdb

duckdb.sql("""
    SELECT year(data_cancelamento) AS ano, count(*) AS administradores
    FROM read_parquet('lake/cvm/adm-fii-cad/adm-fii-cad.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/adm_fii-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/ADM_FII/CAD/DADOS/
