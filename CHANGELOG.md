# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [0.14.0] - 2027-01-01

### Removido

- Código interno sem chamador sai: `plugin._convert_impl`, que só os testes usavam (o comando `convert` usa o lake). Nada muda nos comandos, no catálogo nem no que chega ao lake.

### Descontinuado

- **`wrangling.convert_all` e `wrangling.write_parquet` emitem `DeprecationWarning` quando usados** (importar não avisa) e serão removidos na próxima versão MAJOR. Use `cvm_fetcher.lake.converter.convert` (comando `cvm-fetcher convert`), que grava o lake particionado, com outro layout, e `quantilica.analytics.writer.to_parquet`.

## [0.13.2] - 2027-01-01

### Corrigido

- **O ZIP vazio do mês corrente conta como ainda não publicado, e não como erro.** Na virada do mês a CVM cria o arquivo do mês novo antes de ele ter conteúdo (01/01/2027: `fi_entrega_documento_202701.zip`, 22 bytes), e o `sync` saía como parcial (código 3) por causa dele. A versão vazia continua sendo descartada, mas a entrada agora é pulada com o motivo `pending-publication`, sem efeito no código de saída, e a próxima rodada tenta de novo. Só vale para a entrada mensal do mês de hoje que ainda não tem nenhuma versão no disco: o ZIP vazio de mês anterior, de arquivo anual ou sem período, ou no lugar de um que já veio com conteúdo, continua sendo erro.

## [0.13.1] - 2027-01-01

### Alterado

- **O que era cópia local passa a vir do `quantilica-core` e do `quantilica-analytics` (kit do fetcher).** `cli.py` usa `load_host_app`/`standalone_main`; o `convert` do plugin vem de `lazy_lake_convert`; `contrato()` e a mensagem de erro em uma linha usam `load_packaged_contract` e `one_line` do `quantilica-analytics`; o `ConvertResult` local dá lugar ao de `quantilica.analytics.lake`. Os testes de molde (identidade, CLI autônoma, `convert` sem o extra e documentação) viram uma classe de `quantilica.core.testing`; o que é próprio da fonte continua nos testes daqui. Nada muda na saída dos comandos; a CLI autônoma deixa de alterar `sys.argv`. O piso sobe para `quantilica-core>=0.45.0`.

## [0.13.0] - 2026-12-30

### Alterado

- **BREAKING (para quem lê o lake): `fi-lamina`: o horário de aplicação e resgate vira `time`, com o texto original ao lado (contrato em versão 7; exige `quantilica-analytics>=0.28.0`).** `horario_aplicacao_resgate` (texto) deixa de existir:

  | Coluna do lake anterior | Agora |
  |---|---|
  | `horario_aplicacao_resgate` (texto) | `hora_aplicacao_resgate` (`time`, o nome do glossário para hora do dia) **e** `texto_hora_aplicacao_resgate` (texto, o valor que `horario_aplicacao_resgate` tinha) |

  O conversor copia a coluna `HORA_APLIC_RESGATE` antes de lê-la (o contrato não aceita duas colunas com o mesmo cabeçalho; a cópia leva o rótulo `HORA_APLIC_RESGATE (texto original)`), então o valor que não é hora nunca se perde. Mapa de renomeação para o catálogo do portal: `horario_aplicacao_resgate` para `texto_hora_aplicacao_resgate`. O lake só muda na reconstrução do `fi-lamina`.
  - **Formatos** `["hms_ou_hm", "hhmm", "hh", "hora_h"]`, medidos nos 155 meses da lâmina (2014-01 a 2026-11; 546.597 linhas, 543.052 preenchidas): `15:00` e `15:00:00` 530.850 (97,8%), `15h00` e `13h` 10.210 (1,9%), `1500` 185 e `16` 311.
  - **Os dígitos soltos foram conferidos, não adivinhados.** `16` (295 valores), `15` (16), `1500` (120), `1300` (35) e `1700` (30) são hora do dia: conferido por CNPJ entre meses, os fundos que têm `16` aparecem noutros meses com `16:00`, `15:50`, `14:30` e `14:00`; os de `15`, com `15h00`; os de `1500`, com `15:00`, `16:00`, `14:00` e `20:00`; os de `1700`, com `17:00`. São horas-limite do dia, nenhuma é duração ou quantidade. `1600` não existe na fonte; `0` (4) e `3` (1) têm um dígito e não são lidos (`hh` pede dois), ficam nulos.
  - **Falhas contadas** (`quantilica.cast_nulls`): 1.496 valores (0,28% dos preenchidos) que não são hora do dia: dois horários colados (`16:3016:30`, `09:0016:00`) 382, `2:30 PM` e semelhantes 279, `18:00h` 264, dois-pontos sobrando (`15:00:`, `19:00 :`) 203, `9h às 16 h` e `09 às 14` 135, `Até 14:00` 124, `Não há` 45, `*` 22, `h:00` 14, `{}` 6 e o resto (`19:00 hrs`, `0,75`, `0`...) 22. Nada é lido pela metade. Oito meses passam de 1% de falha (2014-03 a 2014-09 e 2016-07; o pior, 2014-03, 5,2%) e por isso `max_invalid_frac = 0,08` na coluna; nos outros 147 meses a fração é menor que 1%.
  - Prova com o dado real: os 155 meses (620 Parquet, 546.597 linhas de `lamina_fi`) convertidos de novo do bruto (120 s, 0,6 GB de memória máxima) dão as mesmas linhas, as colunas não tocadas idênticas e o texto original idêntico ao do lake anterior; cada hora bate com uma leitura independente dos desenhos e as falhas contadas no rodapé batem com a contagem.
- O piso do `quantilica-analytics` do extra `analysis` sobe para 0.28.0 (formato de hora `hora_h`).
- Esquema de referência e página de `fi-lamina` regerados do lake inteiro (620 arquivos).

## [0.12.0] - 2026-12-30

### Alterado

- **O carimbo do nome do bruto passa a ser a data do arquivo baixado, e um bruto existente nunca é sobrescrito com conteúdo diferente.** O `cvm-fetcher` liga `stamp_from_response` (do `quantilica-cli`): o `@AAAAMMDD` sai do `Last-Modified` da resposta do GET, não do HEAD feito antes (o do `check`, o do plano ou o do `sync`). Caso real de 22/12/2026: a CVM regravou `inf_diario_fi_2026-11.zip` entre o HEAD e o GET, e o conteúdo da edição de 22/12 (`Last-Modified` 03:54:48 GMT) foi gravado como `inf_diario_fi_2026-11@20261221.zip`, sobrescrevendo a edição anterior. Agora a edição nova vai para `@20261222`, e a de 21/12 fica intacta. Quando o nome do dia já guarda outro conteúdo (a CVM regrava o mesmo ZIP várias vezes no dia), a edição nova é gravada ao lado, com carimbo de hora (`@20261222T151000`); com o mesmo conteúdo nada é regravado, e uma edição já baixada sob o nome certo não é baixada de novo no `check` seguinte. O conversor do lake já lê o nome com hora e escolhe a edição mais recente. **Pede o `quantilica-core` e o `quantilica-cli` que trazem o carimbo pelo download** (o piso do `quantilica-core` em `dependencies` sobe quando ele for lançado; o `quantilica-cli` é o host do plugin e fica no grupo de desenvolvimento). Com versões anteriores de qualquer um dos dois a opção é ignorada: o cliente grava no nome pedido, como antes, e só a guarda do ZIP sem arquivos (abaixo) protege o bruto íntegro de um ZIP vazio publicado no mesmo dia. Edição que chega de uma réplica defasada (com `Last-Modified` mais velho que o da edição já gravada, inclusive de uma versão cujo dado foi apagado e o manifesto ficou) não é gravada e o log avisa, com os nomes, as datas e os tamanhos: é o único caso em que uma republicação real da CVM, com data para trás no mesmo dia, não é guardada. A segunda edição do dia só é recriada se o conteúdo for realmente outro.
- **A guarda do ZIP sem arquivos continua fazendo a cópia lateral, agora de todas as versões da pasta.** Antes do download cada versão do mesmo arquivo (e o manifesto dela) ganha um hard link oculto `.<nome>.antes`; se o ZIP recém-gravado é vazio, o que o cliente trocou volta ao lugar (com o manifesto, inclusive o da edição boa de uma cópia truncada que o cliente novo substituiu), o que o ZIP vazio criou é removido e o download falha, como na 0.11. Com o carimbo pelo download o cliente já não troca o conteúdo de um bruto íntegro, mas a guarda não sabe qual `quantilica-core`/`quantilica-cli` está instalado, nem qual nome o cliente vai escolher, então a cópia é sempre feita. Os links somem no fim do download. O nome do lateral é único por processo e chamada (`.<nome>.<pid>-<token>.antes`) e a cópia, quando o sistema de arquivos não faz hard link, é criada com exclusividade, então dois processos sobre a mesma chave não se atropelam nem truncam o bruto; o lateral que sobrou de um processo que morreu é removido na chamada seguinte da mesma chave. Qualquer erro do `os.link` que não seja nome já existente tenta a cópia exclusiva, e se nem ela dá certo o log avisa. O destino final que o cliente escolhe pela data da resposta também ganha lateral (sem duplicar), e a guarda só devolve o que a própria chamada trocou, sem desfazer o conserto de outro processo. Só o nome pedido, as versões do dia dele e as do dia mais recente da chave ganham lateral (criar o link muda o `ctime` do arquivo, e dezenas de manifestos antigos mudando a cada download fariam outro processo reprocessá-los).
- **Piso `quantilica-core>=0.44.0`.** Para o carimbo pelo arquivo baixado, o host precisa ser `quantilica-cli` 0.39.0 ou mais novo; com um host anterior a coleta funciona como antes.

## [0.11.0] - 2026-12-28

### Removido

- Módulo `cvm_fetcher.client` (classe `CvmClient`), um cliente HTTP próprio que o fetcher não usava. A coleta usa o cliente HTTP de `quantilica-core` (`quantilica.core.http.HttpClient` e o cliente padrão do pacote).

## [0.10.0] - 2026-12-27

### Alterado

- **Muda o tipo de três colunas de `fi-lamina` no lake (incompatível para quem lê o Parquet).** `valor_taxa_saida_exemplo` passa de `decimal(18,4)` a `decimal(18,6)`, e `valor_despesa_3ano` e `valor_despesa_5ano` de `decimal(18,6)` a `decimal(22,6)` (a precisão que o dicionário da CVM declara para elas), em todas as lâminas, não só nas de 2014 e 2015. `contract_version` de `fi-lamina` sobe de 5 para 6, então o lake reconverte as lâminas sem `--force`; quem lê o Parquet com esquema fixo ou une arquivos de versões diferentes precisa aceitar a precisão nova. Os valores já convertidos não mudam (conferido em 601 Parquet: mesmos dados, só a precisão das três colunas).

### Corrigido

- **`fi-lamina`: os arquivos de 2014-02 a 2015-12 (19 dos 60 de `HIST/`) convertem.** Os cabeçalhos eram os do contrato, mas os valores não: `RISCO_PERDA` e `RISCO_PERDA_NEGATIVO` (domínio S/N) trazem `-` em centenas de lâminas, mais `0`, `1` e `F` em poucas (sobretudo em 2014 e 2015; casos isolados em 2016 e 2023, inclusive um `5` em 2016-06 e outro em 2016-07), e três colunas de valor trazem mais dígitos ou casas do que o contrato comportava (`VL_DESPESA_3ANO` e `VL_DESPESA_5ANO` com até 15 dígitos inteiros em 2014-11 e 2014-12; `VL_TAXA_SAIDA_EXEMPLO` com 6 casas de 2014-06 a 2014-10). Nos dois sinalizadores, o `-` (não informado) é marcador de nulo e os demais valores fora do domínio continuam sendo falha de conversão, agora com tolerância de 1% das linhas do arquivo só nessas duas colunas (a das demais segue 0,1%; o pior arquivo tem 0,86%; `s` e `n` minúsculos já eram lidos como S e N): ficam nulos e contam em `quantilica.cast_nulls`, sem serem lidos como verdadeiro ou falso (os fundos com `0` trazem `S` na maioria dos outros meses). Os valores das três colunas de valor ficam como a fonte publica (ver o tipo novo em Alterado). A fonte tem valores implausíveis de despesa em todo o período (`VL_DESPESA_3ANO` acima de R$ 10.000 em 489 linhas de 2014-03 a 2023-12, e 5 linhas acima de R$ 1 trilhão em 2014-11 e 2014-12): soma e média dessas colunas ficam dominadas por poucas linhas, e a página do dataset sugere filtrar por faixa plausível. Conferido nos 155 arquivos mensais de 2014-01 a 2026-11: 620 Parquet e 10.261.281 linhas, as mesmas dos CSV.

## [0.9.1] - 2026-12-26

### Corrigido

- **`discover` não aponta mais como arquivo novo o CSV solto de um período cujo ZIP está na pasta.** Ao regerar o ZIP de um período, a CVM deixa por alguns minutos, na pasta `DADOS`, os CSV com o nome dos membros do ZIP (por exemplo `inf_mensal_fidc_tab_I_202611.csv` ao lado de `inf_mensal_fidc_202611.zip`); uma leitura nessa janela relatava os CSV como `new_files`. Agora o CSV (extensão `.csv`, em qualquer caixa) cujo nome começa pelo prefixo inteiro de um ZIP do catálogo e termina em `_<período>.csv` vai para o novo campo `staged_files` (e para a linha `CSV SOLTO` da saída em texto), que não conta em `has_changes` nem no `--fail-on-change`, desde que esse ZIP do mesmo período esteja na listagem atual da pasta e não seja uma entrada `pending_publication`. Sem o ZIP na listagem (período pendente ou ZIP ausente), o CSV continua sendo `new_files`, porque pode ser mudança de layout. A regra olha só os nomes: uma tabela nova com o mesmo prefixo e período (por exemplo `tab_XI`) também cai em `staged_files`, e um arquivo de nome que não começa pelo prefixo do ZIP, de outra extensão ou de outro período continua em `new_files`.

## [0.9.0] - 2026-12-25

### Adicionado

- **Catálogo ampliado com o que o `discover` encontrou na fonte: 24 datasets novos (de 32 para 56) e três datasets existentes com período maior, em quatro blocos.** Primeiro bloco: períodos mais antigos de datasets que já existem e datasets históricos novos; nenhum contrato existente muda, então nada do que já está no lake é reconvertido.
  - `fi-cda-historico` passa a cobrir **2005 a 2022** (18 ZIPs anuais da subpasta `HIST/`; antes 2021 e 2022). O contrato não muda: os cabeçalhos dos 18 anos têm só colunas dele (3 anos baixados e convertidos inteiros, 25 Parquet e 10.441.739 linhas iguais às do bruto, pico de 1,5 GB; os outros 13 conferidos por requisição parcial à central do ZIP). Muda só o número de tabelas por ano: 6 em 2005 e 2006, 9 de 2007 a 2017, 10 de 2018 em diante.
  - `fi-balancete` passa a cobrir **2005-01 a 2014-12** (120 ZIPs mensais da subpasta `HIST/`, no mesmo dataset e na mesma partição `ano=`/`mes=`) e `fi-lamina`, **2014-01 a 2018-12** (60 ZIPs mensais de `HIST/`). Contratos inalterados (versão 5): os cabeçalhos de todos os 180 arquivos foram lidos por requisição parcial e só têm colunas do contrato; 6 arquivos baixados e convertidos (1.914.926 linhas, iguais às do bruto).
  - Datasets novos para o que não cabe na partição de um dataset existente (misturar `ano=` com `ano=`/`mes=`, ou um arquivo sem partição ao lado de `ano=`, quebraria a leitura do lake): **`fi-inf-diario-historico`** (informe diário de 2000 a 2020, 21 ZIPs anuais de `HIST/`), **`fi-entrega-historico`** (entregas de 2021 a 2024, 4 ZIPs anuais com 24 CSV cada; convertido em fluxo, `GRUPOS_ZIP_EM_FLUXO`), **`fidc-inf-mensal-historico`** (informe mensal de FIDC de 2013 a 2024, 12 ZIPs anuais; contrato com 406 colunas, as 388 do `fidc-inf-mensal` e as 18 colunas `TAB_I2B1_*` dos cedentes do leiaute até 2019-10, e `CNPJ_FUNDO` como sinônimo de `cnpj`) e **`fi-extrato-vigente`** (`extrato_fi.csv`: o último extrato de cada fundo ou classe, uma linha por CNPJ, regravado todo dia; mesmas 117 colunas do `fi-extrato`). Todos entram no macro-alias `fundos` (o de FIDC, em `estruturados`), com contrato, página e esquema de referência em `docs/datasets/`; o prefixo do arquivo bruto é o id do dataset.
  - Provados com dado real numa conversão de teste: `fi-inf-diario-historico` (3 anos, 6.782.178 linhas), `fi-entrega-historico` (3 anos, 50.638.360 linhas, 72 Parquet), `fidc-inf-mensal-historico` (12 anos, 6.968.027 linhas, 2.299 Parquet) e `fi-extrato-vigente` (39.266 linhas); em todos as linhas do Parquet são as do bruto e a segunda execução não reconverte.
  - Segundo bloco, **diretórios novos em domínios cobertos**: `cia-vlmo` (`CIA_ABERTA/DOC/VLMO`: valores mobiliários negociados e detidos por administradores e pessoas ligadas, de 2018 em diante, duas tabelas por ano, anual como `cia-dfp`), `cia-recompra-acoes` (`CIA_ABERTA/EVENTOS/RECOMPRA_ACOES`: três tabelas, arquivo único), `fi-eventual` (`FI/DOC/EVENTUAL`: documentos eventuais dos fundos, CSV anual de 2005 em diante; as duas eras de cabeçalho `TP_FUNDO`/`TP_FUNDO_CLASSE` e `CNPJ_FUNDO`/`CNPJ_FUNDO_CLASSE` são uma coluna só), `fi-compl` (`FI/DOC/COMPL`: formulário de informações complementares, 16 ZIPs mensais de 2018-01 a 2019-04, série encerrada) e `securit-ots` (`SECURIT/DOC/INF_MENSAL_OTS`: informe mensal de outros títulos de securitização, de 2023 em diante, oito tabelas; o documento de cedentes e devedores fica como a fonte publica, como no CRI). Cada um com catálogo de período dinâmico (sem ano final fixo, exceto a série encerrada do `fi-compl`), contrato tipado (v1), conversor, página e esquema em `docs/datasets/` e testes com recortes reais. Provados com dado real numa conversão de teste (linhas do Parquet = linhas do bruto; segunda execução não reconverte): `cia-vlmo` 474.331, `cia-recompra-acoes` 8.747, `fi-eventual` (3 anos de 22) 222.582, `fi-compl` 97.723 e `securit-ots` 59.428.
  - Terceiro bloco, **cadastros pequenos** (`ADM_FII`, `ATO_DECLR`, `CADASTRO`, `CIA_ESTRANG`, `CIA_INCENT`, `COORD_OFERTA`, `CROWDFUNDING`, `EMISSOR_CEPAC`, `INVNR`), no macro-alias `cadastros`, um arquivo estático cada, sem partição: **`adm-fii-cad`**, **`ato-declr-intermed`**, **`cadastro-registro`** (219.645 registros de pessoas da CVM), **`cia-estrang-cad`**, **`cia-incent-cad`**, **`coord-oferta-cad`** (2 tabelas), **`crowdfunding-cad`** (3 tabelas), **`emissor-cepac-cad`** e **`invnr-cad`** (2 tabelas). Nomes pela gramática do `dataset_id` (`<pasta>-cad`, id do dataset igual à pasta do bruto e ao prefixo do arquivo), sem depender da decisão pendente dos nomes das coleções de ofertas. Contratos v1; os documentos que misturam CNPJ, CPF e texto (`documento` do `ato-declr-intermed` e do `cadastro-registro`) e os códigos postais do exterior da `cia-estrang-cad` ficam como a fonte publica. **Têm dado pessoal** (nome, e-mail, telefone e, em `ato-declr-intermed`, CPF): `cadastro-registro` (63.866 pessoas físicas, só o nome), `ato-declr-intermed` (531 CPF em 915 linhas), `invnr-cad` (1.370 pessoas físicas, só o nome), `crowdfunding-cad` (administradores e sócios), `coord-oferta-cad`, `cia-estrang-cad`, `cia-incent-cad` e `emissor-cepac-cad` (responsáveis e diretores), `adm-fii-cad` (só contato institucional). O fetcher e o lake espelham a fonte sem filtrar; as páginas listam as colunas (`dados_pessoais`), e as fixtures dos testes têm nomes, e-mails, telefones e CPF sintéticos. Provados com dado real numa conversão de teste (linhas do Parquet = linhas do bruto): 135, 915, 219.645, 29, 3.570, 395, 630, 3 e 2.258 linhas.
  - Quarto bloco, **domínios novos maiores**: `FIE` (macro-alias novo `fie`, módulo `catalog_fie`: `fie-balancete` mensal desde 2024-01, `fie-balancete-historico` anual de 2005 a 2023, `fie-balanco` semestral de 2005 a 2020, série encerrada, e `fie-medidas`, CSV mensal desde 2017-01) e `PROCESSO` (macro-alias novo `processo`, módulo `catalog_processo`: `processo-sancionador` e `processo-administrativo`, dois ZIPs únicos com duas tabelas cada, reenviados pela CVM). A pasta `FIE/CAD/DADOS/` existe e está vazia (nada a coletar). Os dados do `FIE` são patrimônio líquido e número de cotistas (medidas) e saldos de contas contábeis (balancete e balanço), de fundos estruturados como FAPI, FIIM, FMAI, FMP-FGTS, FIP, FIDC e FII. Contratos v1; os nomes de coluna anteriores à RCVM 175 (`TP_FUNDO`, `CNPJ_FUNDO`) e os posteriores (`TP_FUNDO_CLASSE`, `CNPJ_FUNDO_CLASSE`) são a mesma coluna. **Dado pessoal:** `processo-sancionador` (`nome_acusado`, 1.672 nomes) e `processo-administrativo` (`nome_interessado`, 63.764 nomes), além do texto livre de `objeto` e `ementa`; os FIE não têm. O fetcher e o lake espelham a fonte sem filtrar; as páginas listam as colunas e as fixtures dos testes usam nomes e textos sintéticos. Provados com dado real numa conversão de teste (linhas do Parquet = linhas do bruto; segunda execução não reconverte): `fie-balancete` 45.579, `fie-balancete-historico` 319.593, `fie-balanco` 21.371, `fie-medidas` 10.092, `processo-sancionador` 2.768 e `processo-administrativo` 308.458 linhas.
- **`quantilica cvm discover [--json] [--fail-on-change]`** (`cvm_fetcher.discover.discover()`): descoberta só de leitura, que pode rodar de tempos em tempos para avisar de novidade na fonte. Não baixa dado, não altera o catálogo e não grava nada. Desce pelo índice Nginx do portal (`dados.cvm.gov.br/dados/`) seguindo a árvore que o catálogo conhece, um GET por pasta (raiz, cada nível e as pastas `DADOS`; cerca de 90 requisições), e relata `new_dirs` (diretório que o catálogo não conhece: domínio novo na raiz, produto novo em `DOC/` ou `CAD/`, subpasta `HIST`), `new_files` (arquivo de uma pasta `DADOS` do catálogo que nenhuma entrada cobre), `missing_files` (entrada do catálogo que a pasta já não lista; as `pending_publication` ficam de fora) e `missing_dirs` (pasta do catálogo que sumiu). As pastas `META` e `Temp` são ignoradas por desenho. `known` é o número de arquivos da fonte que o catálogo já tem (zero indica que a leitura não achou nada do catálogo e deve ser tratado como falha). Falha de leitura nunca vira "sem novidades": fonte fora do ar, bloqueio (401, 403, 429), raiz inexistente e resposta que não é um índice de diretório levantam `DiscoverError` com `kind` (`indisponivel`, `bloqueado`, `nao_encontrada`, `layout`), e o comando sai 2 com a causa.

### Alterado

- **Macro-aliases.** Os cinco macro-aliases existentes passam a incluir os datasets novos (`cadastros`: 9; `cias`: 2; `fundos`: 5, entre eles `fi-entrega-historico`; `estruturados`: `fidc-inf-mensal-historico`; `ofertas`: `securit-ots`) e surgem `fie` e `processo`. Quem coleta por macro-alias passa a baixar também os datasets novos e os anos antigos, que trazem ZIPs grandes (CSV de até 650 MB no CDA histórico). São 56 grupos de conjuntos de dados em 7 macro-domínios.
- **O que a primeira execução converte.** Nenhum contrato dos 32 datasets existentes mudou (`contract_version` e esquema intactos): o lake já convertido não é reescrito. A primeira conversão grava só os arquivos que ainda não existem: os 24 datasets novos e os anos que o `fi-cda-historico` (2005 a 2020), o `fi-balancete` (2005-01 a 2014-12) e o `fi-lamina` (2014-01 a 2018-12) ganharam.
- `fi-entrega-historico` entra em `GRUPOS_ZIP_EM_FLUXO` (conversão em fluxo, um membro por vez).
- **Dado pessoal.** Vários datasets trazem dado pessoal (nome de pessoa física, e-mail, telefone e, em `ato-declr-intermed`, CPF; lista nas páginas de `docs/datasets/`, campo `dados_pessoais`). O fetcher e o lake os espelham como a fonte publica, sem máscara; o `README.md` passa a dizer isso.

## [0.8.3] - 2026-12-22

### Corrigido

- `fi-cda-historico`: detecta linhas com `;` a mais diretamente com `csv.reader` no caminho de erro (compatível com Polars 2.x).

## [0.8.2] - 2026-12-22

### Corrigido

- `fi-cda-historico`: verifica toda a cadeia `__cause__` do erro ao decidir o fallback em memória para CSV irregular.

## [0.8.1] - 2026-12-22

### Corrigido

- `fi-cda-historico`: fallback em memória para CSV irregular agora também dispara quando o erro de contrato vem diretamente como `LakeError`.

## [0.8.0] - 2026-12-22

### Adicionado

- **Contrato de colunas por dataset** (`src/cvm_fetcher/contratos/<dataset_id>.columns.toml`, empacotado com o fetcher e lido por `cvm_fetcher.lake.contrato()`): nome por extenso de cada coluna no lake, cabeçalho(s) na fonte (com os sinônimos de cada era), tipo, formato, marcadores que viram nulo, descrição (do dicionário `META` da CVM) e unidade, para os 32 datasets (2.985 colunas somadas; cada contrato é a união das colunas das tabelas do dataset: `cia-fre` 382 colunas em 61 tabelas, `fidc-inf-mensal` 388 em 18, `securit-cri` 263 em 12). A tabela Variáveis das páginas em `docs/datasets/` passa a derivar dele.

### Corrigido

- **CNPJ alfanumérico e valores curtos não viram identificador falso.** O CNPJ alfanumérico da Receita Federal (com letras) é mantido, em maiúsculas, porque descartar as letras daria um número sem relação com o CNPJ, e um valor curto vira nulo em vez de ganhar zeros à esquerda (`minimo`). Conferido nos Parquets antigos de todos os datasets: sem letra em CNPJ, e as falhas novas são 3 CNPJ de `cia-fre` com menos de 11 dígitos e CEP com 4 a 6 dígitos (de 1 a 20 por arquivo); por isso `max_invalid_frac` sobe para 1% ou 2% nos `cep` de `adm-cart-cad`, `consultor-cad`, `cia-fca` (1%) e `intermed-cad` e no `cep_responsavel` de `cia-cad` (2%).

### Alterado

- **BREAKING (para quem lê o lake): o Parquet dos 32 datasets passa a ser tipado e os nomes das colunas mudam** (`contract_version` 2, `quantilica.schema_version` 2). Os prefixos da fonte são escritos por extenso (`CD_` vira `codigo_`, `DT_` `data_`, `VL_` `valor_`, `QT_` `quantidade_`, `NR_` `numero_`, `PR_` `percentual_`, `NM_` `nome_`, `DS_` `descricao_`, `TP_` `tipo_`, `ID_` `codigo_`) e a caixa mista da CVM (`CNPJ_Companhia`, `Data_Referencia`) vira minúscula. Exemplos: `CNPJ_CIA`, `CNPJ_Companhia`, `CNPJ_FUNDO` e `CNPJ_FUNDO_CLASSE` → `cnpj` (no `fi-cad`, que tem fundo e classe, `cnpj_fundo` e `cnpj_classe`); `CD_CVM` → `codigo_cvm`; `DT_COMPTC` → `data_competencia`; `DT_REFER` → `data_referencia_documento`; `DENOM_CIA` → `nome_companhia`; `VL_CONTA` → `valor_conta`; `VL_QUOTA` → `valor_quota`; `VL_PATRIM_LIQ` → `valor_patrimonio_liquido`; `NR_COTST` → `numero_cotistas`; `ID_DOC` → `codigo_documento`; `UF` → `sigla_uf`; `MUN` → `nome_municipio`. Um cabeçalho que a CVM renomeou entre eras é uma coluna só (`TP_FUNDO` e `TP_FUNDO_CLASSE` → `tipo_fundo_classe`; `Nome_Fundo` e `Nome_Fundo_Classe` → `nome_fundo_classe`). Um lake gerado por versões anteriores é reescrito no primeiro `convert` (o contrato novo reconverte os arquivos sem `--force`); quem tem consultas ou marts sobre as colunas antigas precisa migrá-las (a coluna "Na fonte" da tabela Variáveis de cada página dá o nome antigo de cada coluna).
- **Tipos.** Datas `AAAA-MM-DD` viram `date`; a hora do `fi-entrega` (`data_hora_entrega`) vira `timestamp`; sinalizadores `S`/`N` viram `bool`; valores monetários, cotas e quantidades com casas decimais viram `decimal(p,s)` com a escala medida no bruto inteiro; taxas, percentuais e valores que a fonte grava como double impresso com ruído (mais de 12 casas decimais) viram `float64`; contagens viram `int32` (ou `int64`). Códigos e identificadores (CNPJ, CPF, CEP, DDD, telefone, ISIN, código CVM, código de documento) ficam texto: CNPJ, CPF e CEP das colunas consistentes saem sem máscara e com o comprimento do identificador (item abaixo) e os demais, **como a fonte publica**. Os valores não passam por escala nenhuma: `cia-dfp` e `cia-itr` trazem `escala_moeda` (`MIL` ou `UNIDADE`).
- Cada tabela do dataset sai com **todas** as colunas do contrato: as que a tabela não tem ficam nulas, e `quantilica.missing_columns` lista quais (antes, cada Parquet só tinha as colunas do seu CSV).
- Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, com o nome da coluna na mensagem; antes ela era gravada com o nome da fonte. Um valor que não converte vira nulo até 0,1% das linhas do arquivo (`quantilica.cast_nulls` no rodapé) e, acima disso, derruba o arquivo. Na varredura de todo o bruto vigente (455.421.356 linhas, 3.844 CSV) só caíram dentro da tolerância: 8 valores `0` em `risco_perda` (lógico `S`/`N`), 1 data com ano `0022` em `data_assembleia`, 1 data `0001-11-30` em `data_informacao_numero_cotistas` e 87 datas com ano de três dígitos (`31/12/019`) em `data_ltv` (coluna com tolerância de 1%); `0001-01-01` é marcador de data ausente e vira nulo nas duas colunas citadas.
- O CSV é lido como texto (`read_csv_smart(..., texto=True)`): o contrato dá os tipos. A conversão do ZIP passa a isolar o erro de cada membro (um CSV ruim não impede os demais); a mensagem de erro de conversão de um arquivo passa a ter todas as linhas do erro do motor (antes, só a primeira), para que a coluna que falhou apareça. A tag de conversão dos ZIPs (`quantilica.converter`) leva o sha256 do contrato, e a checagem de "ZIP em dia" confere a versão do contrato: editar um contrato reconverte os ZIPs sem abrir os que já estão em dia.
- Na leitura em fluxo do `fi-cda-historico`, uma linha com `;` a mais não é confundida com valor que não converte: o Polars só confere o número de campos das colunas que a consulta lê, então o conversor verifica a leitura com todas as colunas antes de dar o erro de conversão e, havendo linha irregular, repete a leitura (aspas como texto; depois leitura em memória, que repara a linha).
- **BREAKING (para quem lê o lake): CNPJ, CPF e CEP saem sem máscara e com o comprimento do identificador** nas colunas consistentes (71 colunas dos 32 datasets). As 57 colunas de CNPJ (`cnpj`, `cnpj_*`) usam `limpeza = "alfanumerico"` com `tamanho = 14` e `minimo = 11`: o conversor remove a máscara (`00.000.000/0001-91` vira `00000000000191`), mantém em maiúsculas as letras do CNPJ alfanumérico da Receita Federal e repõe o zero à esquerda que a fonte perde, só em valor de 11 a 13 dígitos; valor com menos de 11 caracteres, sem caractere válido, com mais de 14 ou com letra e sem exatamente 14 caracteres vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). Os 4 `cpf_*` usam `limpeza = "digitos"` com `tamanho = 11` (letra no valor é falha) e os 10 `cep`/`cep_*` usam `digitos` com `tamanho = 8` e `minimo = 7`: um CEP de 7 dígitos ganha o zero à esquerda, mas um de 5 dígitos como `28020` é falha, não `00028020`. Quem juntava por `regexp_replace(cnpj, '\D', '', 'g')` continua funcionando, e a junção direta passa a casar. Ficam como a fonte publica, por misturarem CPF, CNPJ e texto: os `cpf_cnpj_*`, `documento_cedente_devedor`, `cnpj_custodiante` e `cnpj_agencia_classificadora` de `securit-cra` e `securit-cri`, os CNPJ de prestadores e o `cpf` de `fii-inf-anual`, `cnpj_emissor` e `cep` de `fii-inf-trim`, `cep` e `cnpj_administrador` de `fii-inf-mensal`, `cep` de `fii-inf-anual`, `cnpj_sociedade` e `cpf`/`cpf_administrador` de `cia-fre` e `cpf_responsavel` de `cia-fca`. Exige o `quantilica-analytics` com `limpeza = "alfanumerico"` e `minimo` (ainda não lançado; o piso de dependência sobe no release). Os contratos mudam de `contract_version`, o que reconverte o lake sem `--force`.
- **Nomes que dizem o que a coluna guarda.** O documento do cedente e do devedor de `securit-cri` e `securit-cra` (`inf_mensal_*_cedente_devedor`, coluna `CNPJ` da fonte) é `documento_cedente_devedor`, não `cnpj`: guarda CNPJ, CPF ou texto livre (`0`, `Não há`), segue texto sem limpeza e deixa de ser chave de cruzamento. A `UF` de `cia-fre` é `uf_sigla_ou_nome`, não `nome_uf` (`uf` sozinho é sinônimo de `sigla_uf` no glossário e a coluna não é só sigla): a tabela `fre_cia_aberta_ativo_imobilizado` traz a sigla (`SP`) e a `fre_cia_aberta_auditor_responsavel` o nome por extenso (`São Paulo`; também `Brasil`), e a descrição diz isso; os valores não são normalizados. A `UF` de `cia-fca` segue `nome_uf` (só nomes por extenso). O `Estado` de `fii-inf-anual` e `fii-inf-trim`, que traz só siglas, é `sigla_uf`, como já era em `fii-inf-mensal`. Conferido no bruto vigente (`securit-cri` 155.204 linhas e `securit-cra` 57.404; `cia-fre` 125.029 e 18.542 valores de `UF`; `cia-fca` 14.335; `fii-inf-anual` 6.883 e `fii-inf-trim` 28.331 de `Estado`). Os contratos sobem de `contract_version`.
- **Correspondência com o `fi-cad` nas descrições.** `cnpj_fundo`/`cnpj_classe`, `tipo_fundo`/`tipo_classe` e `classificacao_anbima` do `fi-cad` dizem a que coluna dos informes correspondem (`cnpj`, `tipo_fundo_classe`, `classe_anbima` do `fi-extrato`), e as descrições de `cnpj` e `tipo_fundo_classe` dos 14 datasets de informes de fundos dizem qual coluna do `fi-cad` casa em cada era: a coluna da fonte `CNPJ_FUNDO`/`TP_FUNDO` (até 2023-11, o fundo) é `cnpj_fundo`/`tipo_fundo`, e `CNPJ_FUNDO_CLASSE`/`TP_FUNDO_CLASSE` (de 2023-12 em diante, depois da RCVM 175, a classe de cotas) é `cnpj_classe`/`tipo_classe`. Nenhuma coluna é renomeada por isso: o nome do informe cobre as duas eras.
- O cabeçalho `CNPJ` da participação societária do FRE (`fre_cia_aberta_participacao_sociedade`) passa a ser casado pelo contrato (`nome_na_fonte = ["CNPJ_Sociedade", "CNPJ"]` em `cnpj_sociedade`, que vence o nome da coluna `cnpj`), no lugar do apelido de cabeçalho que o conversor aplicava antes da leitura (`_APELIDOS_DE_CABECALHO`, removido; `_ler_csv_texto` deixa de receber o grupo). O resultado é o mesmo.
- O extra `analysis` passa a depender de um `quantilica-analytics` (e de um `quantilica-core`) com contrato de colunas tipado (`DataContract.from_toml`, `write_polars(contract=)`, `SCHEMA_VERSION`); os pisos de versão são fixados na release.
- **Colunas que ficavam texto sem necessidade passam a ter tipo** (em `cia-fre`, `fi-cda`, `fi-cda-historico`, `fi-extrato`, `fii-inf-anual`, `fii-inf-mensal` e `ofertas`; só a descrição muda em `fii-inf-trim`). Revisão feita sobre os valores reais do bruto vigente, só nas colunas afetadas:
  - **Sinalizadores viram `bool`**: `investimento_coletivo` e `investimento_coletivo_gestor` (`fi-cda` e `fi-cda-historico`: `S`/`N`, com `s` em 5 linhas do `fi-cda`), `taxa_saida_pagto_resgate` (`fi-extrato`), `valor_justo` (`fii-inf-anual`) e `conversibilidade`, `restricao_circulacao` e `resgatavel` (`cia-fre`, que grava `Sim`/`Não` e `S`/`N` na mesma coluna: `Sim` e `S` são verdadeiro; `Não` e `N`, falso). Nenhum outro valor aparece nessas colunas. Colunas com terceiro valor com sentido (`N/A` em `tributacao_longo_prazo`, `Parcialmente` em `pratica_adotada`) seguem como texto.
  - **Contagens e quantidades da oferta viram número** (`ofertas`): `numero_demais_pessoa_juridica_ligadas`, `numero_socios_administradores_ligados` e `quantidade_clientes_socios_administradores_ligados` (`int32`), `quantidade_demais_pessoa_juridica_ligadas` e `quantidade_socios_administradores_ligados` (`decimal(18,4)`, como as colunas irmãs). Os 27.865 valores não nulos são todos numéricos.
  - **`cepac` do informe mensal do FII** vira `decimal(18,2)` (reais): os 63.908 valores são todos número com até duas casas.
  - **`idade` do FII anual** vira `int32` e aceita o sufixo `anos` (`41 anos`, `40 Anos`, `43 ANOS`: 2.030 das 6.974 linhas) por `remover_sufixo`; `N/A` e `-` (44 linhas, idade não informada) são sentinelas e viram nulo.
  - **Seguem texto** (motivo na descrição da coluna `area` e aqui, nas demais): `area` do `fii-inf-trim` (quase tudo é número com ponto decimal, mas cerca de 20 linhas trazem vírgula decimal, unidade ou rótulo, como `58,87 m²`, e uma coluna numérica só aceita um separador decimal: converter anularia 2,7% do arquivo de aquisição de imóveis de 2019); `taxa_juros`, `saldo_existente` e `montante_interesse_parte_relacionada` do `cia-fre`, `indice_ltv` do `securit-cri`, `montante_investido` e `valores` do `fii-inf-anual` (texto livre misturado a números com ponto e com vírgula); `horario_aplicacao_resgate` do `fi-lamina` (93% `HH:MM` e 5% `HH:MM:SS`, mas 1,5% em formas que o conversor não lê, como `15h00`, `14h30`, `2:30 PM`, `Até 14:00` e `Não há`); `ano_sem_rentabilidade`, `prazo_duracao` e `prazo` (listas de anos e prazos com unidade variável); `cpf` do `fii-inf-anual` (mistura CPF, CNPJ e texto); `numero_emissao` da oferta (traz `*` e `25.022.026`).

### Removido

- `cvm_fetcher.tipos` (`TIPOS_POR_DATASET`, `TIPOS_COMO`, `codigo_overrides`, `eh_coluna_de_codigo`, `tipo_overrides`) e `REVISAO_DO_CONVERSOR`: o contrato de colunas (versão e sha256) faz o papel dos tipos fixos e da revisão do conversor.

## [0.7.0] - 2026-12-15

### Adicionado

- Dataset `fi-cda-historico`: o CDA dos fundos nos ZIPs **anuais** que a CVM publica na subpasta `HIST/` (`.../FI/DOC/CDA/DADOS/HIST/cda_fi_AAAA.zip`), para 2021 e 2022 (os anos anteriores, até 2005, entram estendendo o catálogo). O `fi-cda` mensal segue começando em 2023-01; pôr mês e ano na mesma pasta do lake quebraria a leitura (níveis de partição diferentes), então o histórico é um grupo próprio, partido só por `ano` (`ano=2021/`, `ano=2022/`). O arquivo bruto é `fi-cda-historico/fi-cda-historico_AAAA@AAAAMMDD.zip` (prefixo igual à pasta, como manda a norma de identificadores), e as entradas do catálogo (2021 e 2022, 128 MB e 147 MB) não são marcadas como publicação pendente: os anos fechados não são atualizados. Entra no macro-alias `fundos`.
- `lake`: os 10 CSV de cada ZIP anual (`cda_fi_BLC_1_AAAA` a `BLC_8`, `PL` e `cda_fiim`) saem como Parquet separados, com a chave de membro do `fi-cda` (`fi-cda-historico_AAAA__cda_fi_blc_1_AAAA`), e com as mesmas regras de tipo do `fi-cda` (colunas de código como texto, demais tipos inferidos; `cvm_fetcher.tipos.TIPOS_COMO` faz o histórico herdar as regras do `fi-cda`): o mesmo CSV sai com as mesmas colunas, tipos e valores nos dois datasets.
- `lake`: os ZIPs do grupo são convertidos em fluxo (`GRUPOS_ZIP_EM_FLUXO`): um membro por vez, extraído em blocos para um temporário em UTF-8 e gravado com `scan_csv` e `sink_parquet`, sem carregar o CSV nem extrair o ZIP inteiro; membro já em dia no lake não é extraído, e o erro de um membro não impede os outros. O maior CSV tem 643 MB (bloco 2 de 2022); a conversão de um ano inteiro levou de 40 a 43 s e teve pico de memória de 2,1 a 2,2 GB com `polars` 1.41 e `quantilica-analytics` 0.18 (1,5 GB com `polars` 2.2), fora o temporário de até 643 MB, que vai para `QUANTILICA_LAKE_SCRATCH` quando definida. Se a leitura em fluxo falhar (aspas soltas, linhas com `;` a mais), cai na leitura de sempre, com o reparo de linhas, mas só para CSV de até 200 MB (`LIMITE_LEITURA_EM_MEMORIA`): acima disso o membro fica com erro registrado, em vez de estourar a memória. Os demais ZIPs não mudam de caminho. O histórico também acompanha a `REVISAO_DO_CONVERSOR` do `fi-cda`, além das regras de tipo. `resolve_group` passa a preferir o grupo de nome mais longo, porque `fi-cda-historico_...` também começa com `fi-cda`.
- `docs`: página e esquema de referência de `fi-cda-historico` (58 colunas, conferidas contra a conversão dos arquivos de 2021 e de 2022, ambos em ISO-8859-1), e `docs/README.md` com o dataset novo (32 datasets).

### Alterado

- **Mudança de contrato:** o tipo de colunas de 12 datasets muda no lake (o próximo release é minor, 0.7.0). Passam de inteiro (ou de tipo variável entre arquivos) para texto, sem perder o zero à esquerda: `adm-cart-cad` (`CEP`, `DDD`, `TEL`); `agente-auton-cad` (`CEP`, `DDD`, `TEL`); `agente-fiduc-cad` (`CEP`, `DDD_TEL`, `TEL`); `auditor-cad` (`CEP`); `cia-cad` (`CEP`, `DDD_TEL`, `TEL`, `DDD_FAX`, `FAX`, `CEP_RESP`, `DDD_TEL_RESP`, `TEL_RESP`, `DDD_FAX_RESP`, `FAX_RESP`); `cia-fca` (`CEP`, `DDD_Telefone`, `Telefone`, `DDD_Fax`, `Fax`); `cia-fre` (`CPF_Auditor`, `CPF_Responsavel_Tecnico`, `CEP`, `DDD_Telefone`, `Telefone`, `Fax`); `consultor-cad` (`CEP`, `DDD`, `TEL`); `fi-lamina` (`TEL_SAC`); `fii-inf-anual` (`CPF`); `intermed-cad` (`CEP`, `DDD_TEL`, `TEL`, `DDD_FAX`, `FAX`). Em `fip-inf`, as 46 colunas `QT_*`, `VL_*`, `NR_*` e `PR_*` passam a `Float64` em todos os arquivos (45 delas tinham tipo diferente de um arquivo para outro). Consumidores que liam essas colunas como número (`CEP`, `DDD`, telefone, `CPF`) precisam tratá-las como texto. O build reconverte esses 12 datasets sozinho, sem `--force`, pela revisão do conversor por dataset (`REVISAO_DO_CONVERSOR`, gravada no rodapé de cada Parquet).
- Pisos do extra `analysis`: `quantilica-analytics>=0.18.0` (a revisão do conversor usa `converter_revision` e `if_converter_older` do `LakeWriter`) e `polars>=1.30.0` (o analytics 0.18 não grava Parquet com o polars 1.0).

### Corrigido

- `lake`: colunas de CEP, DDD, DDI, telefone, fax e CPF saem sempre como texto (`String`), em qualquer dataset, pelo nome da coluna. O valor é o que a fonte publica, sem preenchimento: um CEP que a CVM grava sem o zero continua sem ele. `fip-inf` fixa as colunas numéricas em `Float64`; se um arquivo trouxer texto numa coluna fixada, só essa coluna sai como texto, com aviso, sem falhar a conversão. Os tipos fixos por dataset ficam em `cvm_fetcher.tipos.TIPOS_POR_DATASET`.
- Download: um ZIP sem nenhum arquivo (22 bytes, só o registro de fim; a CVM publicou assim o de `ofertas` em 2026-11-14) é recusado como falha do download: a versão e o manifesto recém-gravados são removidos e a versão anterior segue vigente.
- `lake`: um ZIP sem arquivos que já esteja no bruto é pulado com aviso na conversão (antes era erro), sem gravar nem podar nada. Um ZIP corrompido, ou com nome de membro inválido, continua sendo erro só daquele arquivo.
- `ofertas`: o ZIP passou a trazer três CSV (`oferta_distribuicao`, `oferta_resolucao_160` e `oferta_plataforma_crowdfunding`, este novo). O conversor já gravava todos os membros do ZIP; a mudança é coberta por teste.
- `docs`: as páginas e os esquemas de `adm-cart-cad`, `agente-auton-cad`, `agente-fiduc-cad`, `auditor-cad`, `consultor-cad`, `intermed-cad`, `cia-cad`, `cia-fca`, `cia-fre`, `fi-lamina`, `fii-inf-anual`, `fip-inf` descrevem os tipos acima, conferidos contra uma conversão do bruto vigente.
- `docs`: a página e o esquema de `ofertas` descrevem as três tabelas do ZIP (158 colunas), conferidos contra uma conversão da cópia de 2026-12-14; `oferta_plataforma_crowdfunding` (2.626 linhas, 30 colunas) entra com dicionário, unidades e cuidados de uso.

## [0.6.2] - 2026-12-09

### Corrigido

- `docs`: a página do dataset `ofertas` passa de `so-bruto` a `convertido`. A página anterior foi escrita a partir de uma cópia vazia do ZIP da fonte (publicada só em 2026-11-14); agora traz o esquema de referência (`ofertas.schema.json`, 140 colunas em dois Parquet de leiautes diferentes, com 7 colunas em comum), o dicionário conferido contra os cabeçalhos, as unidades de medida e os cuidados de uso (sem chave única em `oferta_distribuicao`, linhas repetidas, datas e valores fora do possível, grafias diferentes entre as tabelas).

## [0.6.1] - 2026-12-01

### Corrigido

- `lake`: quando a CVM retifica um ZIP e a nova versão deixa de conter um membro, os Parquets desse membro (que ficavam órfãos na partição) são removidos, tanto na conversão quanto no caminho em que o ZIP já está em dia.

## [0.6.0] - 2026-11-28

### Corrigido

- `catalog`: a virada de ano (e de mês) não gera mais 404 e saída 3 diários até a CVM publicar. O catálogo gera o arquivo do período corrente antes da primeira entrega (`dfp_cia_aberta_2027.zip`, `inf_mensal_fii_2027.zip`, `inf_diario_fi_202701.zip` em 1º de janeiro), e o espelho responde 404 até lá. Essas entradas passam a levar `pending_publication` (`DatasetEntry.pending_publication`, enviada ao host só quando verdadeira), e o `sync` do host trata o 404 delas como "ainda não publicado": pula, sem erro e sem afetar o código de saída (no `--dry-run`/`check`, motivo `pending-publication`).
- A marca vale só durante uma folga documentada em `_catalog_base.py`; passada a folga, o 404 volta a ser erro (nome presumido errado não vira silêncio eterno). Folgas por família, a partir da primeira entrega medida de cada uma: anual, 150 dias desde 1º de janeiro (~31/05; FCA, FRE, CGVN, ITR e os demais); DFP, 180 dias (a primeira entrega cai em maio só por poucas companhias com exercício em fevereiro); FII anual, 260 dias (o arquivo só aparece em meados de agosto); FIP quadrimestral, 230 dias; mensal (informes publicados depois do mês), o mês inteiro e mais 15 dias depois do último dia dele; informe diário (`fi-inf-diario`), 7 dias desde o 1º dia do mês. As folgas são estimativas (prazos regulatórios e entregas observadas): ajuste as constantes se a CVM publicar mais cedo ou mais tarde. Em DFP, ITR, CGVN, FII e securitização o ano do arquivo é o de referência/competência; em FCA, FRE e IPE, o de entrega.
- `catalog`: as entradas dos domínios `cias`, `fundos`, `estruturados` e `mercado` passam a ser montadas na listagem (e guardadas por dia), não na importação do módulo: um processo que atravessa a meia-noite não fica com o período corrente e as marcas do dia anterior.
- `annual_datasets` e `monthly_datasets` ganham `pending_grace_days` (e `pending_anchor` no mensal) e `today` (só para testes).

### Alterado

- Requer `quantilica-cli>=0.30.0` como host (primeira versão que reconhece `pending_publication`); antes dela, a marca é ignorada e o 404 continua sendo erro.

## [0.5.1] - 2026-11-19

### Alterado

- CI e infraestrutura alinhados ao template (fetcher-template v0.2.1).

### Corrigido

- `lake`: o build sem mudança não lê mais o bruto. Antes de ler o CSV (e de detectar seu cabeçalho) ou de extrair o ZIP, confere no rodapé do Parquet se o arquivo já está em dia e, estando, só conta `skipped`. No ZIP, os membros em dia são localizados pelos Parquets da partição gravados a partir dele, sem abrir o ZIP. Mesma contagem de `converted`/`skipped`/`errors`; `force` e bruto novo seguem convertendo.
- `lake`: um ZIP só é dado por completo (pulo sem abri-lo) quando todas as suas saídas, declaradas ao lake antes da primeira gravação (`origin_outputs`), existem com o sha256 atual (`LakeWriter.origin_complete`) e a partição do nome é a das saídas. Uma conversão interrompida ou um membro que falhou deixa de virar pulo permanente: o ZIP é reaberto e só o que falta é gravado, sem reler o CSV dos membros em dia; erros de membro seguem aparecendo a cada build. Lake gravado sem a declaração reconverte uma vez. `skipped` de um ZIP em dia conta as saídas (chaves distintas). Exige `quantilica-analytics>=0.15.0`.
- `lake`: mudança no código que deriva chaves, partições ou o filtro de membros dos ZIPs passa a ser detectada pelo pulo. A constante `LAKE_LAYOUT_REVISION` (começa em 1; incremente SÓ quando mudar como chaves, partições ou o filtro de membros são derivados) é gravada no rodapé dos Parquets de ZIP (`quantilica.converter`, agora `cvm-fetcher layout-<revisão>` em vez da versão do pacote) e conferida antes do pulo: com outra revisão no lake o ZIP é reaberto e regravado; a versão do pacote não reconverte. A reconversão não apaga as saídas de chaves antigas. Lake gravado com a tag anterior reconverte os ZIPs uma vez.

## [0.5.0] - 2026-11-16
### Adicionado
- Testes: identidade do registro conferida.
- Documentação dos dados em `docs/`, conforme a norma de documentação dos dados: página da fonte, página e esquema de referência para cada um dos 31 datasets, com o dicionário de todas as variáveis a partir dos arquivos `META` da CVM. Um teste a verifica.

### Corrigido
- CI: o pyproject declara o PyPI antes do índice Quantilica (`[[tool.uv.index]]`), e o workflow perde `--index` e `--index-strategy`. Com a estratégia padrão `first-index`, o `uv sync` só consulta o índice para o que não está no PyPI (`quantilica-analytics`) e deixa de receber o 503 intermitente que o GitHub Pages devolve a caminhos inexistentes.
- `lake`: a detecção de cabeçalho para leitura de CNPJ/ISIN/códigos CVM como texto registra em log (`warning`) quando falha, em vez de engolir o erro em silêncio. Sem mudança de comportamento.

## [0.4.0] - 2026-11-14

### Adicionado
- O fetcher declara os fatos da fonte (`FetcherInfo`: id canônico, apelidos, órgão, licença, página e cadência) para o registro de fetchers da Quantilica.

### Alterado
- Requer `quantilica-core>=0.19.0` (e `quantilica-cli>=0.17.0` como host).
- `FetcherInfo.licenca` passa a declarar a licença da fonte: ODbL (evidência: https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp).

## [0.3.1] - 2026-11-04

### Corrigido
- Sem o extra `analysis`, o comando `convert` termina com código 1 e a instrução de instalação (`quantilica install cvm --extra analysis`), sem traceback.

### Alterado
- O diretório de saída padrão (`/data/cvm`) passa a ser declarado explicitamente no plugin; o valor não muda.
- A leitura dos CSVs com colunas de código (CNPJ, ISIN, código CVM) fica em uma única função, sem mudança no resultado do lake.

## [0.3.0] - 2026-11-04

### Corrigido
- Política de frescor volta a F1 (`HEAD_OR_MANIFEST`): `REMOTE_ONLY` (F3, para fontes sem validadores) causava re-download diário de fontes com Last-Modified/ETag, porque descartava o Last-Modified e o nome do arquivo caía em `@hoje`.
- A conversão para o lake pula o arquivo bruto que já está lá: com vários arquivos do mesmo dado guardados em datas diferentes (`cad_adm_cart@20261027.zip`, `@20261028.zip`...), só o mais recente é convertido e os anteriores contam como pulados. Antes, cada um sobrescrevia o anterior no lake e a execução seguinte reconvertia todos os cadastros e parte das séries mensais.
- ZIPs com vários CSVs (os cadastros, a CDA e outros) agora levam todos os CSVs ao lake; antes só o primeiro era convertido e os demais eram ignorados em silêncio.
- `read_csv_smart` lê CSVs com linhas de campos a mais, em que um `;` digitado dentro de um texto livre, sem aspas, criava uma coluna extra e a conversão falhava com "found more fields than defined in 'Schema'" (caso do `securit-cra`: o campo `CNPJ` do cedente/devedor de CRA traz texto como `Ata da Assembleia (27052026, 04052026); Sumário da`). O `;` volta para o campo a que pertence, nenhuma linha é descartada e um aviso informa a quantidade e os números das linhas reparadas.
- Dependência `quantilica-core` atualizada para `>=0.15.0`, que traz a escolha da versão vigente do arquivo bruto.

### Alterado
- Exige `quantilica-core>=0.16.0`.

## [0.2.1] - 2026-10-29

### Corrigido
- `read_csv_smart` relê sem tratar aspas os CSVs em que elas fazem parte do texto
  ("Spin-off" da Contax, no Assunto do IPE); antes, cerca de 250 arquivos falhavam com
  "could not parse" ou "CSV malformed".
- `read_csv_smart` infere o esquema a partir do arquivo inteiro: na CDA de fundos,
  `CD_SELIC` é numérico nas primeiras linhas e traz texto ("PDD") mais adiante.

## [0.2.0] - 2026-10-27

### Adicionado
- Módulo `cvm_fetcher.lake` e entry point `quantilica.lake`: conversão direta dos arquivos abertos da CVM (CSV e ZIP) para o lake Parquet particionado no formato Hive (`ano=/mes=` para séries mensais/diárias de fundos, `ano=` para anuais e sem partição para cadastros estáticos).
- Comandos CLI `convert` e `pipeline` integrados via SDK do `FetcherApp`, com suporte a `--lake`, `--dataset` e `--force`.
- Extra `analysis` atualizado para `quantilica-analytics>=0.5.0`.
- Dependência `quantilica-core` atualizada para `>=0.13.0`, primeira versão com o contrato do lake.

## [0.1.1] - 2026-10-20

### Corrigido
- Testes com fake HTTP isolado (`transport`, `emulate_browser` e `__exit__`).
- Compatibilidade de testes de storage em ambiente Windows.
- `.gitignore`: cabeçalho do bloco de IA de volta ao canônico `# Claude`.
- `plugin.py` (`cmd_convert`): comentário documentando que o `ImportError`
  de polars/analysis é tratado pelo SDK (`command_convert`); sem mudança de
  comportamento.

### Alterado

- `cli.py` protege o import do plugin; sem o host a CLI standalone sai com
  código 1 e orienta `quantilica install cvm`.
- `analysis`: extração de `reader` e `wrangling` do plugin, com metadados canônicos de proveniência Parquet.
- Dependências atualizadas: `quantilica-core>=0.12.0` e `quantilica-analytics>=0.4.0`.

## [0.1.0] - 2026-10-04

Primeira release do `cvm-fetcher`. Catálogo determinístico sobre o espelho
`https://dados.cvm.gov.br/dados/`, CLI dupla (standalone + plugin do
`quantilica-cli`) e conversão para Parquet.

### Adicionado
- Catálogo modular de 5 macro-domínios da CVM: `cadastros`, `cias`, `fundos`,
  `estruturados` e `mercado`, com resolução por grupo, alias e macro-alias.
- `catalog.list_canonical_datasets(grupo)`: entradas de um id canônico sem
  expansão de alias — para hooks que já receberam o grupo resolvido.
- CLI dupla canônica: `plugin.py` (Typer via `FetcherApp` do `quantilica.cli.sdk`)
  e `cli.py` standalone fina, com comandos `sync` (concorrente, `--dry-run`,
  filtros de grupo/ano/mês), `list` e `convert` (Parquet via extra `analysis`).
- Armazenamento com carimbos temporais (`{slug}@{YYYYMMDD}.{ext}`,
  `{slug}_{particao}@{YYYYMMDD}.{ext}`) e layout `{raiz}/{grupo}/{arquivo}`.
- Cliente HTTP `CvmClient` sobre o espelho determinístico
  `https://dados.cvm.gov.br/dados/` com gravação atômica e manifesto sidecar
  SHA-256 (`DownloadManifest` de `quantilica-core`).

### Corrigido
- Testes com fake HTTP isolado (`transport`, `emulate_browser` e `__exit__`).
- Compatibilidade de testes de storage em ambiente Windows.
- `sync` total não planeja mais 33 arquivos duplicados: o hook do SDK consultava
  o catálogo reexpandindo o macro-alias `ofertas` (que também é grupo canônico),
  duplicando `securit-cra` (2×) e `securit-cri` (2×).
- Informe trimestral de FIP encerra em 2023 — a série foi descontinuada e
  substituída pela quadrimestral a partir de 2024, o que gerava 3 URLs com
  HTTP 404 permanente.
- Filtro de meses da série mensal passa a valer só no ano de estreia: o
  recorte de estreia do FIAGRO (2025-05) não omite mais janeiro–abril de 2027+
  (`_catalog_base.monthly_datasets`).
