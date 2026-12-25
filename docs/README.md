# Comissão de Valores Mobiliários — CVM (`cvm`)

O `cvm-fetcher` coleta os dados abertos da Comissão de Valores Mobiliários (CVM), o regulador do mercado de capitais brasileiro, e os converte para o lake em Parquet particionado por ano (e mês, quando o nome do arquivo traz o hífen). Os dados cobrem os cadastros de participantes do mercado, as companhias abertas (demonstrações financeiras, formulários e documentos), os fundos de investimento (cadastro, informe diário, carteiras, balancetes), os fundos estruturados (FIAGRO, FIDC, FII, FIP), as ofertas públicas e a securitização.

O fetcher declara **56 datasets**, um por conjunto de dados do portal; muitos reúnem várias tabelas (um CSV por tabela dentro de cada ZIP).

## Cadastros de participantes do mercado

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `adm-cart-cad` | Cadastro dos administradores de carteira de valores mobiliários registrados na CVM: pessoas físicas e jurídicas, com diretores, responsáveis e sócios | 1 | [adm-cart-cad](datasets/adm-cart-cad.md) |
| `adm-fii-cad` | Cadastro dos administradores de Fundos de Investimento Imobiliário (FII) registrados na CVM: situação, datas e endereço de contato | 1 | [adm-fii-cad](datasets/adm-fii-cad.md) |
| `agente-auton-cad` | Cadastro dos agentes autônomos de investimento registrados na CVM, em duas tabelas: pessoas físicas e pessoas jurídicas | 1 | [agente-auton-cad](datasets/agente-auton-cad.md) |
| `agente-fiduc-cad` | Cadastro dos agentes fiduciários registrados na CVM (Resolução CVM 17), em duas tabelas: pessoas físicas e pessoas jurídicas | 1 | [agente-fiduc-cad](datasets/agente-fiduc-cad.md) |
| `ato-declr-intermed` | Atos declaratórios da CVM contra a intermediação irregular de valores mobiliários: o ato, a pessoa (física ou jurídica) a que se refere, a publicação no DOU e o link do documento | 1 | [ato-declr-intermed](datasets/ato-declr-intermed.md) |
| `auditor-cad` | Cadastro dos auditores independentes registrados na CVM, em duas tabelas: pessoas físicas e pessoas jurídicas | 1 | [auditor-cad](datasets/auditor-cad.md) |
| `cadastro-registro` | Cadastro geral das pessoas da CVM, reguladas ou não (219.645 registros): tipo de registro, tipo de pessoa, denominação, documento, código CVM, situação e datas | 1 | [cadastro-registro](datasets/cadastro-registro.md) |
| `cia-estrang-cad` | Cadastro das companhias estrangeiras com registro na CVM: país de origem, situação, categoria, endereço no exterior, responsável e auditor | 1 | [cia-estrang-cad](datasets/cia-estrang-cad.md) |
| `cia-incent-cad` | Cadastro das companhias incentivadas, registradas ou não: situação, setor, controle, endereço, responsável e auditor | 1 | [cia-incent-cad](datasets/cia-incent-cad.md) |
| `consultor-cad` | Cadastro dos consultores de valores mobiliários registrados na CVM: pessoas físicas e jurídicas, com diretores, responsáveis e sócios | 1 | [consultor-cad](datasets/consultor-cad.md) |
| `coord-oferta-cad` | Cadastro dos coordenadores de ofertas de valores mobiliários, em duas tabelas: o coordenador e seus responsáveis | 1 | [coord-oferta-cad](datasets/coord-oferta-cad.md) |
| `crowdfunding-cad` | Cadastro das plataformas de crowdfunding de investimento, em três tabelas: a plataforma, os administradores responsáveis e os sócios | 1 | [crowdfunding-cad](datasets/crowdfunding-cad.md) |
| `emissor-cepac-cad` | Cadastro dos emissores de certificados de potencial adicional de construção (CEPAC) | 1 | [emissor-cepac-cad](datasets/emissor-cepac-cad.md) |
| `intermed-cad` | Cadastro dos participantes intermediários (corretoras, distribuidoras e demais intermediários financeiros) com o responsável por cada um | 1 | [intermed-cad](datasets/intermed-cad.md) |
| `invnr-cad` | Cadastro dos representantes de investidores não residentes, em duas tabelas: pessoas físicas (só o nome) e pessoas jurídicas | 1 | [invnr-cad](datasets/invnr-cad.md) |

## Companhias abertas

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `cia-cad` | Cadastro vigente das companhias abertas registradas na CVM: situação do registro, setor, controle acionário, auditor e dados de contato | 1 | [cia-cad](datasets/cia-cad.md) |
| `cia-cgvn` | Informe do Código Brasileiro de Governança Corporativa (ICBGC, 'pratique ou explique'): a adoção, por cada companhia aberta, das práticas recomendadas | 9 | [cia-cgvn](datasets/cia-cgvn.md) |
| `cia-dfp` | Demonstrações Financeiras Padronizadas (DFP) das companhias abertas: balanço patrimonial, demonstrações do resultado, dos fluxos de caixa, das mutações do patrimônio líquido e do valor adicionado, em versões consolidada e individual | 17 | [cia-dfp](datasets/cia-dfp.md) |
| `cia-itr` | Informações Trimestrais (ITR) das companhias abertas: balanço patrimonial e demonstrações do trimestre, em versões consolidada e individual | 16 | [cia-itr](datasets/cia-itr.md) |
| `cia-fca` | Formulário Cadastral (FCA) das companhias abertas: dados gerais, endereços, auditor, escriturador, valores mobiliários, canais de divulgação e outros dados cadastrais, em tabelas separadas | 17 | [cia-fca](datasets/cia-fca.md) |
| `cia-fre` | Formulário de Referência (FRE) das companhias abertas: capital social, administração, remuneração, empregados, partes relacionadas e outros itens do formulário, em cerca de 50 tabelas | 17 | [cia-fre](datasets/cia-fre.md) |
| `cia-ipe` | Informações Periódicas e Eventuais (IPE): a lista dos documentos que as companhias abertas entregam (fatos relevantes, comunicados, atas, avisos), com assunto, categoria e link | 24 | [cia-ipe](datasets/cia-ipe.md) |
| `cia-recompra-acoes` | Programas de recompra de ações das companhias abertas, em andamento e encerrados: companhia, deliberação, prazo, finalidade, quantidades e corretoras contratadas, em três tabelas | 1 | [cia-recompra-acoes](datasets/cia-recompra-acoes.md) |
| `cia-vlmo` | Valores mobiliários negociados e detidos por administradores, conselheiros, controladores e pessoas ligadas (VLMO, art. 11 da Resolução CVM 44), por tipo de cargo: o documento entregue e as posições e movimentações | 9 | [cia-vlmo](datasets/cia-vlmo.md) |

## Fundos de investimento

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `fi-cad` | Cadastro dos fundos de investimento: o cadastro vigente (`cad_fi`), o histórico de alterações (`cad_fi_hist`) e o registro de fundos e classes sob a Resolução CVM 175 (`registro_fundo_classe`) | 3 | [fi-cad](datasets/fi-cad.md) |
| `fi-balancete` | Balancetes mensais dos fundos de investimento: o saldo de cada conta do plano contábil do fundo, no fim de cada mês | 264 | [fi-balancete](datasets/fi-balancete.md) |
| `fi-cda` | Composição e Diversificação das Aplicações (CDA) dos fundos: as posições de cada fundo por tipo de ativo (títulos públicos, ações, cotas de fundos, derivativos e outros), em tabelas separadas | 47 | [fi-cda](datasets/fi-cda.md) |
| `fi-cda-historico` | Composição e Diversificação das Aplicações (CDA) dos fundos nos arquivos anuais anteriores a 2023 (2005 a 2022), no mesmo leiaute do `fi-cda` até 2023-11, em 6 a 10 tabelas conforme o ano; partição só por `ano` | 18 | [fi-cda-historico](datasets/fi-cda-historico.md) |
| `fi-compl` | Formulário de Informações Complementares dos fundos, entregue de 2018-01 a 2019-04 (série encerrada): apresentações, política de voto, riscos, tributação e prestadores, em quatro tabelas por mês | 16 | [fi-compl](datasets/fi-compl.md) |
| `fi-entrega` | Registro das entregas de documentos pelos fundos de investimento: o documento, a competência, a data prevista e a data de entrega | 23 | [fi-entrega](datasets/fi-entrega.md) |
| `fi-entrega-historico` | Registro das entregas de documentos pelos fundos de investimento nos arquivos anuais de 2021 a 2024, anteriores ao `fi-entrega` mensal: o documento, a competência e a data de entrega, em duas tabelas por mês; partição só por `ano` | 4 | [fi-entrega-historico](datasets/fi-entrega-historico.md) |
| `fi-eventual` | Documentos eventuais, demonstrações financeiras e demonstrativos trimestrais entregues pelos fundos (regulamentos, prospectos, atas, fatos relevantes e outros), com o link do arquivo; um CSV por ano desde 2005 | 22 | [fi-eventual](datasets/fi-eventual.md) |
| `fi-extrato` | Extrato anual das informações dos fundos de investimento: dados cadastrais e de estrutura do fundo no ano de referência | 12 | [fi-extrato](datasets/fi-extrato.md) |
| `fi-extrato-vigente` | Último extrato de cada fundo ou classe, em um arquivo único regravado todo dia (uma linha por CNPJ), com as mesmas colunas do `fi-extrato`; sem partição | 1 | [fi-extrato-vigente](datasets/fi-extrato-vigente.md) |
| `fi-inf-diario` | Informe diário dos fundos de investimento: o valor da cota, o patrimônio líquido, a captação, os resgates e o número de cotistas de cada fundo em cada dia útil | 71 | [fi-inf-diario](datasets/fi-inf-diario.md) |
| `fi-inf-diario-historico` | Informe diário dos fundos nos arquivos anuais de 2000 a 2020, anteriores ao `fi-inf-diario`: cota, patrimônio líquido, captação, resgate e cotistas por fundo e dia; partição só por `ano` | 21 | [fi-inf-diario-historico](datasets/fi-inf-diario-historico.md) |
| `fi-lamina` | Lâmina de informações essenciais dos fundos de investimento: perfil de risco, objetivos, política de investimento, taxas, rentabilidade histórica e cenários, em tabelas separadas | 156 | [fi-lamina](datasets/fi-lamina.md) |
| `fi-perfil` | Perfil mensal dos fundos de investimento: o número de cotistas por tipo de investidor e a política de investimento declarada, por fundo e mês | 95 | [fi-perfil](datasets/fi-perfil.md) |

## Fundos estruturados (FIAGRO, FIDC, FII e FIP)

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `fiagro-inf-mensal` | Informe mensal dos Fundos de Investimento nas Cadeias Produtivas Agroindustriais (FIAGRO): ativos, passivos, cotistas e rentabilidade por fundo e subclasse | 19 | [fiagro-inf-mensal](datasets/fiagro-inf-mensal.md) |
| `fidc-inf-mensal` | Informe mensal dos Fundos de Investimento em Direitos Creditórios (FIDC): carteira, inadimplência, subordinação, cotistas e rentabilidade, em tabelas separadas por tema | 23 | [fidc-inf-mensal](datasets/fidc-inf-mensal.md) |
| `fidc-inf-mensal-historico` | Informe mensal dos FIDC nos arquivos anuais de 2013 a 2024, anteriores ao `fidc-inf-mensal`, em até 18 tabelas por mês e com três leiautes (até 2019-10, 2019-11 a 2020-10 e desde 2020-11); partição só por `ano` | 12 | [fidc-inf-mensal-historico](datasets/fidc-inf-mensal-historico.md) |
| `fii-dfin` | Demonstrações financeiras dos Fundos de Investimento Imobiliário (FII), anuais | 11 | [fii-dfin](datasets/fii-dfin.md) |
| `fii-inf-anual` | Informe anual estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, administração, ativos, cotistas e demais itens do informe, em tabelas separadas | 11 | [fii-inf-anual](datasets/fii-inf-anual.md) |
| `fii-inf-mensal` | Informe mensal estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, ativos, passivos e cotistas por fundo e mês, em três tabelas | 11 | [fii-inf-mensal](datasets/fii-inf-mensal.md) |
| `fii-inf-trim` | Informe trimestral estruturado dos Fundos de Investimento Imobiliário (FII): dados gerais, imóveis, ativos e outros itens do informe, em tabelas separadas | 11 | [fii-inf-trim](datasets/fii-inf-trim.md) |
| `fip-inf` | Informes dos Fundos de Investimento em Participações (FIP): trimestral de 2010 a 2023 e quadrimestral desde 2024 | 17 | [fip-inf](datasets/fip-inf.md) |

## Ofertas e securitização

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `ofertas` | Ofertas públicas de distribuição de valores mobiliários registradas na CVM: o ofertante, o valor, o coordenador e as características da oferta, nos regimes anterior e posterior à Resolução CVM 160, em três tabelas de leiautes diferentes (`oferta_distribuicao`, `oferta_resolucao_160` e `oferta_plataforma_crowdfunding`) | 1 | [ofertas](datasets/ofertas.md) |
| `securit-cra` | Securitização de Certificados de Recebíveis do Agronegócio (CRA): as demonstrações financeiras anuais das securitizadoras (`dfin_cra`) e o informe mensal de cada CRA (`inf_mensal_cra`), em tabelas separadas | 16 | [securit-cra](datasets/securit-cra.md) |
| `securit-cri` | Securitização de Certificados de Recebíveis Imobiliários (CRI): as demonstrações financeiras anuais das securitizadoras (`dfin_cri`) e o informe mensal de cada CRI (`inf_mensal_cri`), em tabelas separadas | 17 | [securit-cri](datasets/securit-cri.md) |
| `securit-ots` | Informe mensal das emissões de securitização de outros títulos (Suplemento G da Resolução CVM 60), em oito tabelas: dados gerais, ativo e passivo, classes, cedentes e devedores, derivativos, desembolsos, direitos creditórios e fluxo de caixa | 4 | [securit-ots](datasets/securit-ots.md) |

## Fundos estruturados: pasta `FIE` (balancetes, balanço e medidas)

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `fie-balancete` | Balancete mensal dos fundos estruturados (FAPI, FIIM, FMAI, FMP-FGTS e FMP-FGTS CL): o saldo de cada conta do plano COFI, desde 2024-01 | 36 | [fie-balancete](datasets/fie-balancete.md) |
| `fie-balancete-historico` | O mesmo balancete nos arquivos anuais de 2005 a 2023 (planos COSIF e COFI); partição só por `ano` | 19 | [fie-balancete-historico](datasets/fie-balancete-historico.md) |
| `fie-balanco` | Balanço semestral dos fundos estruturados (FI-FGTS, FIIM, FIP, FMAI, FMIEE, FMP-FGTS e FUNCINE), de 2005 a 2020 (série encerrada) | 16 | [fie-balanco](datasets/fie-balanco.md) |
| `fie-medidas` | Patrimônio líquido e número de cotistas de cada fundo estruturado (FIP, FIDC, FII e outros) por mês, desde 2017-01 | 120 | [fie-medidas](datasets/fie-medidas.md) |

## Processos da CVM

| Dataset | O que é | Arquivos no catálogo | Página |
|---|---|---|---|
| `processo-administrativo` | Processos administrativos públicos da CVM (SEI!) e seus interessados, em duas tabelas | 1 | [processo-administrativo](datasets/processo-administrativo.md) |
| `processo-sancionador` | Processos administrativos sancionadores (PAS) que já chegaram à fase de citação e seus acusados, em duas tabelas | 1 | [processo-sancionador](datasets/processo-sancionador.md) |

## Como a CVM publica

- A CVM mantém o Portal de Dados Abertos (https://dados.cvm.gov.br) e um espelho de arquivos em `https://dados.cvm.gov.br/dados/`, organizado por tema (`CIA_ABERTA`, `FI`, `FII`, `FIDC` e outros), com as pastas `DADOS` (arquivos) e `META` (dicionários de dados).
- Os arquivos são CSV com ponto e vírgula, avulsos ou dentro de ZIP (um CSV por tabela). Os conjuntos de documentos (`DOC`) têm um arquivo por ano ou por mês; os cadastros (`CAD`) têm um arquivo único reenviado todo dia.
- A CVM reenvia os arquivos do período corrente todos os dias; os de anos fechados mudam quando há reapresentações.
- Os dicionários de dados são arquivos de texto (ou ZIP de textos) no formato 'Campo, Descrição, Domínio, Tipo, Tamanho', um por tabela.
- Alguns conjuntos têm, ao lado dos arquivos mensais, uma subpasta `HIST` com ZIPs anuais dos anos mais antigos (o CDA de fundos tem `HIST/cda_fi_2005.zip` a `cda_fi_2022.zip`, e a pasta mensal só começa em 2023-01). Quando o `HIST` tem ZIPs anuais e a pasta principal tem arquivos mensais, o fetcher trata cada recorte como um dataset próprio (`fi-cda-historico` e `fi-cda`; `fi-inf-diario-historico` e `fi-inf-diario`; `fi-entrega-historico` e `fi-entrega`; `fidc-inf-mensal-historico` e `fidc-inf-mensal`), porque a partição de um é só por ano e a do outro é por ano e mês; quando o `HIST` é mensal como a pasta principal (balancete de 2005 a 2014 e lâmina de 2014 a 2018), os anos antigos entram no mesmo dataset (`fi-balancete` e `fi-lamina`). O arquivo `extrato_fi.csv` (sem ano, o último extrato de cada fundo) é o `fi-extrato-vigente`.
- A licença do portal é a Open Data Commons Open Database License (ODbL).
- O catálogo do fetcher lista os arquivos por contagem de períodos desde o primeiro ano publicado; arquivos do mês corrente ainda não publicados respondem 404 (por exemplo, `..._202611` em 2026-11-15).
- O conversor lê cada CSV como texto e grava Parquet **tipado**, com nomes por extenso conforme o contrato de colunas de cada dataset (`contratos/<dataset>.columns.toml`): `CNPJ_CIA`, `CNPJ_Companhia`, `CNPJ_FUNDO` e `CNPJ_FUNDO_CLASSE` viram `cnpj`; `CD_CVM` e `Codigo_CVM`, `codigo_cvm`; `DT_COMPTC`, `data_competencia`. A coluna "Na fonte" de cada página mostra o cabeçalho original.

## Como os conjuntos se relacionam

- Companhias abertas ligam-se por `codigo_cvm` e `cnpj` (DFP, ITR, FCA, FRE, IPE e CGVN trazem a companhia na coluna `cnpj`, o `CNPJ_CIA` ou `CNPJ_Companhia` da fonte) ao cadastro `cia-cad`.
- Fundos ligam-se por `cnpj` (a coluna `CNPJ_FUNDO` da fonte e a `CNPJ_FUNDO_CLASSE`, que a adaptação à Resolução CVM 175 introduziu nos arquivos a partir de 2023-11 ou 2023-12, conforme o conjunto, são uma coluna só no lake) ao cadastro `fi-cad`, que tem o CNPJ do fundo em `cnpj_fundo` e o da classe em `cnpj_classe`.
- CNPJ, CPF e CEP saem **só com dígitos** (CNPJ 14, CPF 11, CEP 8, com o zero à esquerda reposto) nas colunas em que a fonte os publica de forma consistente; o lake remove a máscara `NN.NNN.NNN/NNNN-NN`. Ficam como a fonte publica (texto misto, sem normalização) as colunas `cpf_cnpj_*` (CPF e CNPJ no mesmo campo), o CNPJ de cedentes e devedores de securitização, os CNPJ de prestadores do FII anual e o `cnpj_emissor` do FII trimestral: valide o tamanho antes de juntar. A página de cada dataset lista as colunas.
- Os conjuntos mensais e trimestrais de FII e de securitização trazem cada reapresentação como uma linha com `Versao` maior: escolha a maior `versao` por `cnpj` e data de referência.
