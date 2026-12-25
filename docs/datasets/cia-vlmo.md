---
dataset:
  id: cia-vlmo
  fonte: cvm
  titulo: "Cias Abertas: Documentos: Valores Mobiliários Negociados e Detidos (VLMO) (CVM)"
  resumo: "Valores mobiliários da companhia negociados e detidos por seus administradores, conselheiros, controladores e pessoas ligadas, informados todo mês à CVM (artigo 11 da Resolução CVM 44, ex-artigo 11 da Instrução CVM 358): em duas tabelas, o documento entregue (companhia, mês de referência, versão, protocolo e link) e as posições e movimentações do documento, por tipo de cargo, de empresa e de ativo, com quantidade, preço e volume. Os dados são agregados por tipo de cargo, não por pessoa."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-doc-vlmo
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-vlmo"
  periodicidade: "anual (um arquivo por ano); o portal declara atualização semanal para os informes dos últimos cinco anos"
  cobertura: {inicio: 2018-12, fim: em-curso}
  unidade: "um documento VLMO entregue por uma companhia para um mês (tabela de documentos) ou uma posição ou movimentação desse documento (tabela de movimentações)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (mês de referência do documento, `data_referencia_documento`, sempre o dia 1)"}
  formato_bruto: "ZIP anual com dois CSV (ponto e vírgula, ISO-8859-1 ou UTF-8) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 25}
  unidades_de_medida:
    versao: "versão do documento"
    quantidade: "valores mobiliários"
    preco_unitario: "R$"
    volume: "R$"
  dados_pessoais: nenhum
  eras:
    - {desde: 2019-01, mudanca: "o arquivo de 2018 tem só os documentos de 2018-12 (415 documentos e 3.616 movimentações); a coleta mensal vale desde 2019-01"}
  revisado_em: 2026-12-25
  versao_fetcher: 0.9.0
---

# Cias Abertas: Documentos: Valores Mobiliários Negociados e Detidos (VLMO)

## Resumo

Valores mobiliários da companhia negociados e detidos por seus administradores, conselheiros, controladores e pessoas ligadas, informados todo mês à CVM (artigo 11 da Resolução CVM 44, ex-artigo 11 da Instrução CVM 358): em duas tabelas, o documento entregue (companhia, mês de referência, versão, protocolo e link) e as posições e movimentações do documento, por tipo de cargo, de empresa e de ativo, com quantidade, preço e volume. Os dados são agregados por tipo de cargo, não por pessoa.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-vlmo` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-doc-vlmo |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-vlmo |
| Periodicidade | anual (um arquivo por ano); o portal declara atualização semanal para os informes dos últimos cinco anos |
| Cobertura | 2018-12 a em-curso |
| Unidade (uma linha) | um documento VLMO entregue por uma companhia para um mês (tabela de documentos) ou uma posição ou movimentação desse documento (tabela de movimentações) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (mês de referência do documento, `data_referencia_documento`, sempre o dia 1) |
| Formato bruto | ZIP anual com dois CSV (ponto e vírgula, ISO-8859-1 ou UTF-8) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 25 |
| Unidades de medida | `versao`: versão do documento; `quantidade`: valores mobiliários; `preco_unitario`: R$; `volume`: R$ |
| Dados pessoais | nenhum |
| Eras | 2019-01: o arquivo de 2018 tem só os documentos de 2018-12 (415 documentos e 3.616 movimentações); a coleta mensal vale desde 2019-01 |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.9.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-doc-vlmo). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/VLMO/DADOS/`.
- O catálogo do fetcher lista 9 arquivo(s): de `vlmo_cia_aberta_2018.zip` a `vlmo_cia_aberta_2026.zip`.
- O portal descreve a pasta como "histórico desde 2018" e os dados dos últimos cinco anos como atualizados semanalmente; no espelho, os arquivos de 2018 a 2021 têm `Last-Modified` de 2023 a 2025 e os de 2022 a 2026, de 2026-12-20.
- O ano do arquivo é o ano do mês de referência do documento (`data_referencia_documento`), não o ano da entrega: o documento de 2018-12 entregue em 2019-02 está no arquivo de 2018.
- No bruto, o arquivo fica em `cia-vlmo/cia-vlmo_AAAA@AAAAMMDD.zip`; o carimbo é a data do `Last-Modified` da fonte. O nome na fonte não aparece no bruto.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.
- Conferência: os 9 arquivos (79 KB a 0,8 MB) foram baixados e convertidos inteiros em 2026-12-25: 18 Parquet e 474.331 linhas, iguais às do bruto (43.985 documentos e 430.346 movimentações); a segunda execução pulou os 18.

## Conteúdo

- Unidade de análise: um documento VLMO entregue por uma companhia para um mês (tabela de documentos) ou uma posição ou movimentação desse documento (tabela de movimentações).
- Documentos: 43.985 linhas de 769 CNPJ, de 415 (2018) a 5.976 (2023) por ano; 39.671 são apresentações (`AP - Apresentação`) e 4.314 reapresentações espontâneas (`RE`). A versão chega a 8. Todos têm a categoria `Valores Mobiliários negociados e detidos (art. 11 da Instr. CVM nº 358)` e o tipo `Posição Consolidada`.
- Movimentações: 430.346 linhas, de 3.616 (2018) a 63.462 (2025) por ano. Os tipos mais frequentes são `Saldo Inicial` (245.159, sem data de movimentação, preço nem volume), `Venda à vista` (63.759) e `Compra à vista` (53.485); o ativo é `Ações` em 349.336 linhas, `Debêntures` em 17.212 e `Units` em 15.262; o tipo de empresa é `Companhia` (348.299), `Controladora` (65.791) ou `Controlada` (16.256).
- As movimentações vêm por tipo de cargo (`Conselho de Administração ou Vinculado`, `Controlador ou Vinculado`, `Diretor ou Vinculado`, `Conselho Fiscal ou Vinculado`, `Órgão Estatutário ou Vinculado`; 1.416 linhas sem cargo): não há nome de pessoa.

- Este dataset reúne 2 tabela(s) (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet`:

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Linhas convertidas (recorte) | O que é |
|---|---|---|---|---|
| `vlmo_cia_aberta` | 0 | 5.976 | 43.985 | o documento entregue: companhia, mês de referência, versão, apresentação, protocolo e link para o documento |
| `vlmo_cia_aberta_con` | 9 | 63.462 | 430.346 | as posições e movimentações do documento, por tipo de cargo, de empresa, de ativo e de movimentação, com quantidade, preço unitário e volume |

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
| `cnpj` | `CNPJ_Companhia` | texto | CNPJ da companhia. CNPJ da entidade a que o registro se refere, sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2018 a 2026 |
| `nome_companhia` | `Nome_Companhia` | texto | Nome da Companhia. | — | 2018 a 2026 |
| `data_referencia_documento` | `Data_Referencia` | data | Data de referência do documento. | — | 2018 a 2026 |
| `versao` | `Versao` | inteiro | Versão do documento. | versão do documento | 2018 a 2026 |
| `codigo_cvm` | `Codigo_CVM` | texto | Código CVM. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `categoria` | `Categoria` | texto | Categoria. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `tipo` | `Tipo` | texto | Tipo. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `data_entrega` | `Data_Entrega` | data | Data de entrega/recebimento do documento. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `tipo_apresentacao` | `Tipo_Apresentacao` | texto | Tipo de Apresentação. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `motivo_reapresentacao` | `Motivo_Reapresentacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: motivo reapresentação. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `protocolo_entrega` | `Protocolo_Entrega` | texto | Protocolo de Entrega. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `link_download` | `Link_Download` | texto | Endereço para download do documento. Só na tabela vlmo_cia_aberta. | — | 2018 a 2026 |
| `tipo_empresa` | `Tipo_Empresa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo empresa. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `empresa` | `Empresa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: empresa. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `tipo_cargo` | `Tipo_Cargo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo cargo. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `tipo_movimentacao` | `Tipo_Movimentacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo movimentação. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `descricao_movimentacao` | `Descricao_Movimentacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descrição movimentação. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `tipo_operacao` | `Tipo_Operacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo operação. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `tipo_ativo` | `Tipo_Ativo` | texto | Tipo de Ativo (Valor Mobiliário). Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `caracteristica_valor_mobiliario` | `Caracteristica_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: característica valor mobiliario. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `intermediario` | `Intermediario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: intermediário. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `data_movimentacao` | `Data_Movimentacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data movimentação. Só na tabela vlmo_cia_aberta_con. | — | 2018 a 2026 |
| `quantidade` | `Quantidade` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade. Só na tabela vlmo_cia_aberta_con. | valores mobiliários | 2018 a 2026 |
| `preco_unitario` | `Preco_Unitario` | decimal | Preço Unitário. Só na tabela vlmo_cia_aberta_con. | R$ | 2018 a 2026 |
| `volume` | `Volume` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: volume. Só na tabela vlmo_cia_aberta_con. | R$ | 2018 a 2026 |

## No lake
- Dataset `cvm/cia-vlmo`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet`.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-vlmo.columns.toml`, empacotado com o fetcher): nomes por extenso, datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores como `bool` e códigos (CNPJ, CEP, telefone, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 25 colunas: é a união das colunas das 2 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`cia-vlmo.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **Versões.** A mesma companhia e o mesmo mês podem aparecer em várias linhas, uma por versão (`versao`) entregue: 43.985 documentos têm 43.881 combinações distintas de `cnpj`, mês e versão, o que quer dizer que há mais de uma linha para parte delas. Para a posição vigente, tome a maior `versao` por `cnpj` e `data_referencia_documento`.
- **Documento e movimentações ligam-se por `cnpj`, `data_referencia_documento` e `versao`.** A tabela de movimentações não traz o protocolo.
- **Quantidade pode ser negativa e muito grande.** `quantidade` vai de -586.970.775 a 4.029.290.925.966; saldos iniciais e movimentações de empréstimo (locador e tomador) não são compras e vendas. `volume` e `preco_unitario` ficam nulos nos saldos iniciais.
- **Valores que a fonte grava como texto.** `intermediario` tem `N/A` e `-` como marcadores de ausência (0,2% cada); o lake preserva o texto da fonte.
- **CNPJ, CPF e CEP sem máscara.** As colunas `cnpj*`, `cpf*` e `cep*` saem só com dígitos (CNPJ com 14 posições, CPF com 11, CEP com 8): o conversor remove a máscara e repõe o zero à esquerda que a fonte perde; valor curto demais ou inválido vira nulo e conta em `quantilica.cast_nulls` (acima de 0,1% das linhas o arquivo não converte).

## Exemplos

Volume negociado à vista por tipo de cargo em 2025 (some só depois de escolher a versão de cada documento).

```python
import duckdb

duckdb.sql("""
    SELECT tipo_cargo, tipo_movimentacao, sum(volume) AS volume
    FROM read_parquet('lake/cvm/cia-vlmo/ano=2025/*__vlmo_cia_aberta_con_2025.parquet')
    WHERE tipo_movimentacao IN ('Compra à vista', 'Venda à vista')
    GROUP BY 1, 2
    ORDER BY 3 DESC
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-vlmo
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/VLMO/DADOS/
