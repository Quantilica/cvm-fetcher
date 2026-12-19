---
dataset:
  id: fi-cad
  fonte: cvm
  titulo: "Fundos de Investimento: Informação Cadastral (CVM)"
  resumo: "Cadastro dos fundos de investimento em três arquivos: o cadastro dos fundos não adaptados à Resolução CVM 175 (`cad_fi`), o histórico de alterações cadastrais da ICVM 555 (`cad_fi_hist`, 20 tabelas) e o registro de fundos, classes e subclasses sob a Resolução CVM 175 (`registro_fundo_classe`, 3 tabelas)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fi-cad
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-cad"
  periodicidade: "diária (a CVM atualiza de terça a sábado, às 8h; o portal declara atualização diária e os arquivos foram regravados em 2026-11-14)"
  cobertura: {inicio: 2026-11, fim: em-curso}
  unidade: "um fundo, uma classe ou uma subclasse de cotas (nas tabelas de cadastro); uma alteração cadastral de um fundo (nas tabelas de histórico)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "retrato do dia (cadastro vigente) e histórico de alterações da ICVM 555 (de 2004-11 a 2026-11)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 88}
  unidades_de_medida:
    valor_patrimonio_liquido: "R$"
    taxa_performance: "%"
    taxa_administracao: "%"
  dados_pessoais:
    - {coluna: nome_diretor, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: nome_diretor, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: cpf_cnpj_gestor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_gestor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras:
    - {desde: 2024-10, mudanca: "o arquivo `cad_fi` passa a listar só os fundos não adaptados à Resolução CVM 175 (renomeado no portal em 2024-10-07); os adaptados ficam em `registro_fundo_classe`"}
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# Fundos de Investimento: Informação Cadastral

## Resumo

Cadastro dos fundos de investimento em três arquivos: o cadastro dos fundos não adaptados à Resolução CVM 175 (`cad_fi`), o histórico de alterações cadastrais da ICVM 555 (`cad_fi_hist`, 20 tabelas) e o registro de fundos, classes e subclasses sob a Resolução CVM 175 (`registro_fundo_classe`, 3 tabelas).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fi-cad` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fi-cad |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-cad |
| Periodicidade | diária (a CVM atualiza de terça a sábado, às 8h; o portal declara atualização diária e os arquivos foram regravados em 2026-11-14) |
| Cobertura | 2026-11 a em-curso |
| Unidade (uma linha) | um fundo, uma classe ou uma subclasse de cotas (nas tabelas de cadastro); uma alteração cadastral de um fundo (nas tabelas de histórico) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: retrato do dia (cadastro vigente) e histórico de alterações da ICVM 555 (de 2004-11 a 2026-11) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 88 |
| Unidades de medida | `valor_patrimonio_liquido`: R$; `taxa_performance`: %; `taxa_administracao`: % |
| Dados pessoais | `nome_diretor` (nome de pessoa física (diretor, responsável ou representante)); `nome_diretor` (nome de pessoa física (diretor, responsável ou representante)); `cpf_cnpj_gestor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_gestor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | 2024-10: o arquivo `cad_fi` passa a listar só os fundos não adaptados à Resolução CVM 175 (renomeado no portal em 2024-10-07); os adaptados ficam em `registro_fundo_classe` |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fi-cad). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FI/CAD/DADOS/`.
- O catálogo do fetcher lista 3 arquivo(s): `cad_fi.csv`, `cad_fi_hist.zip`, `registro_fundo_classe.zip`.
- Em 2026-11-16 conferimos 23 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: cadastro único, sem período).
- No bruto, o arquivo fica em `fi-cad/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um fundo, uma classe ou uma subclasse de cotas (nas tabelas de cadastro); uma alteração cadastral de um fundo (nas tabelas de histórico).
- `cad_fi` tem 46.805 linhas (41.102 CNPJ distintos), das quais 46.590 com situação `CANCELADA` e só 21 `EM FUNCIONAMENTO NORMAL`: desde 2024-10-07 o portal lista nele apenas os fundos não adaptados à Resolução CVM 175, e a última data de registro (`data_registro`) é 2024-09-24. O cadastro vigente dos fundos adaptados está em `registro_fundo` (91.141 linhas), `registro_classe` (37.147) e `registro_subclasse` (11.829).
- As tabelas `registro_*` ligam-se por `codigo_registro_fundo` (fundo e classe) e `codigo_registro_classe` (classe e subclasse); as tabelas `cad_fi*` ligam-se por `cnpj_fundo`. Os dois grupos usam nomes de coluna e capitalização diferentes (`cnpj_fundo` contra `cnpj_fundo`).
- As tabelas `cad_fi_hist_*` começam em 2004-11 (menor `data_inicio_situacao` de `cad_fi_hist_sit`) e vão até 2026-11-13; antes de 2022-04 o histórico tinha as tabelas `cad_fi_hist_invest_prof` e `cad_fi_hist_invest_qualif`, substituídas por `cad_fi_hist_publico_alvo`.
- Este dataset reúne 23 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `cad_fi` | 41 | 46.805 | não determinada | fundos ICVM 555 ainda não adaptados à RCVM 175: um por fundo, com 41 colunas de cadastro |
| `cad_fi_hist_admin` | 6 | 86.178 | não determinada | histórico de administrador do fundo |
| `cad_fi_hist_auditor` | 6 | 104.236 | não determinada | histórico de auditor |
| `cad_fi_hist_classe` | 5 | 62.070 | `cnpj_fundo`, `data_inicio_classe` | histórico de classe do fundo |
| `cad_fi_hist_condom` | 5 | 63.707 | `cnpj_fundo`, `data_registro`, `data_inicio_condominio` | histórico de condomínio (aberto ou fechado) |
| `cad_fi_hist_controlador` | 6 | 72.184 | não determinada | histórico de controlador do administrador/gestor |
| `cad_fi_hist_custodiante` | 6 | 73.005 | não determinada | histórico de custodiante |
| `cad_fi_hist_denom_comerc` | 5 | 81.132 | `cnpj_fundo`, `data_registro`, `data_inicio_denominacao_comercial`, `data_fim_denominacao_comercial` | histórico de denominação comercial |
| `cad_fi_hist_denom_social` | 5 | 152.988 | não determinada | histórico de denominação social |
| `cad_fi_hist_diretor_resp` | 5 | 179.413 | não determinada | histórico de diretor responsável |
| `cad_fi_hist_exclusivo` | 5 | 65.384 | `cnpj_fundo`, `data_registro`, `data_inicio_fundo_exclusivo` | histórico do indicador de fundo exclusivo |
| `cad_fi_hist_exerc_social` | 4 | 508.749 | `cnpj_fundo`, `data_registro`, `data_inicio_exercicio_social` | histórico de data de encerramento do exercício social |
| `cad_fi_hist_fic` | 5 | 64.451 | `cnpj_fundo`, `data_registro`, `data_inicio_fundo_cotas` | histórico do indicador de fundo de cotas (FIC) |
| `cad_fi_hist_gestor` | 7 | 100.221 | não determinada | histórico de gestor |
| `cad_fi_hist_publico_alvo` | 5 | 42.985 | `cnpj_fundo`, `data_inicio_publico_alvo` | histórico de público-alvo |
| `cad_fi_hist_rentab` | 5 | 60.178 | `cnpj_fundo`, `data_registro`, `data_inicio_rentabilidade` | histórico do parâmetro de rentabilidade (benchmark) |
| `cad_fi_hist_sit` | 5 | 146.376 | `cnpj_fundo`, `situacao`, `data_inicio_situacao` | histórico de situação do fundo |
| `cad_fi_hist_taxa_adm` | 5 | 87.757 | `cnpj_fundo`, `data_inicio_taxa_administracao` | histórico de taxa de administração |
| `cad_fi_hist_taxa_perfm` | 5 | 43.639 | `cnpj_fundo`, `data_inicio_taxa_performance` | histórico de taxa de performance |
| `cad_fi_hist_trib_lprazo` | 5 | 56.545 | `cnpj_fundo`, `data_registro`, `data_inicio_tributacao_longo_prazo` | histórico de tributação de longo prazo |
| `registro_classe` | 30 | 37.147 | não determinada | classes de cotas de cada fundo |
| `registro_fundo` | 21 | 91.141 | não determinada | fundos cadastrados no sistema SGF, adaptados ou não à RCVM 175 |
| `registro_subclasse` | 14 | 11.829 | `codigo_subclasse` | subclasses de cotas de cada classe |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `data_registro` | `DT_REG` / `Data_Registro` | data | Data de registro. Presente em 22 das 23 tabelas do dataset. | — | — |
| `cnpj_fundo` | `CNPJ_FUNDO` / `CNPJ_Fundo` | texto | CNPJ do fundo. Presente em 21 das 23 tabelas do dataset. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Corresponde ao `cnpj` dos datasets de informes de fundos quando a coluna da fonte deles é CNPJ_FUNDO (até 2023-11); depois da RCVM 175 o `cnpj` dos informes é o da classe de cotas e corresponde a `cnpj_classe`. | — | — |
| `denominacao_social` | `DENOM_SOCIAL` / `Denominacao_Social` | texto | Denominação Social. Presente em 5 das 23 tabelas do dataset. | — | — |
| `situacao` | `SIT` / `Situacao` | texto | Situação. Presente em 5 das 23 tabelas do dataset. | — | — |
| `data_inicio_situacao` | `DT_INI_SIT` / `Data_Inicio_Situacao` | data | Data início da situação. Presente em 5 das 23 tabelas do dataset. | — | — |
| `data_constituicao` | `DT_CONST` / `Data_Constituicao` | data | Data de constituição. Só nas tabelas cad_fi, registro_classe, registro_fundo, registro_subclasse. | — | — |
| `codigo_cvm` | `CD_CVM` / `Codigo_CVM` | texto | Código CVM. Só nas tabelas cad_fi, registro_classe, registro_fundo, registro_subclasse. | — | — |
| `forma_condominio` | `CONDOM` / `Forma_Condominio` | texto | Forma de condomínio. Só nas tabelas cad_fi, cad_fi_hist_condom, registro_classe, registro_subclasse. | — | — |
| `fundo_exclusivo` | `Exclusivo` / `FUNDO_EXCLUSIVO` | lógico | Indica se é fundo exclusivo. Só nas tabelas cad_fi, cad_fi_hist_exclusivo, registro_classe, registro_subclasse. | — | — |
| `publico_alvo` | `PUBLICO_ALVO` / `Publico_Alvo` | texto | Público-alvo. Só nas tabelas cad_fi, cad_fi_hist_publico_alvo, registro_classe, registro_subclasse. | — | — |
| `data_inicio_exercicio_social` | `DT_INI_EXERC` / `Data_Inicio_Exercicio_Social` | data | Data início do exercício social. Só nas tabelas cad_fi, cad_fi_hist_exerc_social, registro_fundo. | — | — |
| `data_fim_exercicio_social` | `DT_FIM_EXERC` / `Data_Fim_Exercicio_Social` | data | Data fim do exercício social. Só nas tabelas cad_fi, cad_fi_hist_exerc_social, registro_fundo. | — | — |
| `tributacao_longo_prazo` | `TRIB_LPRAZO` / `Tributacao_Longo_Prazo` | texto | Indica se possui tributação de longo prazo. Só nas tabelas cad_fi, cad_fi_hist_trib_lprazo, registro_classe. | — | — |
| `valor_patrimonio_liquido` | `Patrimonio_Liquido` / `VL_PATRIM_LIQ` | decimal | Valor do patrimônio líquido. Só nas tabelas cad_fi, registro_classe, registro_fundo. | R$ | — |
| `data_patrimonio_liquido` | `DT_PATRIM_LIQ` / `Data_Patrimonio_Liquido` | data | Data do patrimônio líquido. Só nas tabelas cad_fi, registro_classe, registro_fundo. | — | — |
| `nome_diretor` | `DIRETOR` / `Diretor` | texto | Nome do Diretor Responsável. Só nas tabelas cad_fi, cad_fi_hist_diretor_resp, registro_fundo. | — | — |
| `cnpj_administrador` | `CNPJ_ADMIN` / `CNPJ_Administrador` | texto | CNPJ do Administrador. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só nas tabelas cad_fi, cad_fi_hist_admin, registro_fundo. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_administrador` | `ADMIN` / `Administrador` | texto | Nome do Administrador. Só nas tabelas cad_fi, cad_fi_hist_admin, registro_fundo. | — | — |
| `tipo_pessoa_gestor` | `PF_PJ_GESTOR` / `Tipo_Pessoa_Gestor` | texto | Indica se o gestor é pessoa física ou jurídica. Só nas tabelas cad_fi, cad_fi_hist_gestor, registro_fundo. | — | — |
| `cpf_cnpj_gestor` | `CPF_CNPJ_GESTOR` / `CPF_CNPJ_Gestor` | texto | Informa o código de identificação do gestor pessoa física ou jurídica. Só nas tabelas cad_fi, cad_fi_hist_gestor, registro_fundo. | — | — |
| `nome_gestor` | `GESTOR` / `Gestor` | texto | Nome do Gestor. Só nas tabelas cad_fi, cad_fi_hist_gestor, registro_fundo. | — | — |
| `cnpj_auditor` | `CNPJ_AUDITOR` / `CNPJ_Auditor` | texto | CNPJ do Auditor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só nas tabelas cad_fi, cad_fi_hist_auditor, registro_classe. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_auditor` | `AUDITOR` / `Auditor` | texto | Nome do Auditor. Só nas tabelas cad_fi, cad_fi_hist_auditor, registro_classe. | — | — |
| `cnpj_custodiante` | `CNPJ_CUSTODIANTE` / `CNPJ_Custodiante` | texto | CNPJ do Custodiante. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só nas tabelas cad_fi, cad_fi_hist_custodiante, registro_classe. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_custodiante` | `CUSTODIANTE` / `Custodiante` | texto | Nome do Custodiante. Só nas tabelas cad_fi, cad_fi_hist_custodiante, registro_classe. | — | — |
| `cnpj_controlador` | `CNPJ_CONTROLADOR` / `CNPJ_Controlador` | texto | CNPJ do Controlador. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só nas tabelas cad_fi, cad_fi_hist_controlador, registro_classe. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_controlador` | `CONTROLADOR` / `Controlador` | texto | Nome do Controlador. Só nas tabelas cad_fi, cad_fi_hist_controlador, registro_classe. | — | — |
| `tipo_fundo` | `TP_FUNDO` / `Tipo_Fundo` | texto | Tipo de fundo. Só nas tabelas cad_fi, registro_fundo. Corresponde ao `tipo_fundo_classe` dos datasets de informes de fundos cuja coluna da fonte é TP_FUNDO (até 2023-11); depois da RCVM 175 o tipo da classe é `tipo_classe`. | — | — |
| `data_cancelamento` | `DT_CANCEL` / `Data_Cancelamento` | data | Data de cancelamento. Só nas tabelas cad_fi, registro_fundo. | — | — |
| `classe` | `CLASSE` | texto | Classe. Só nas tabelas cad_fi, cad_fi_hist_classe. | — | — |
| `data_inicio_classe` | `DT_INI_CLASSE` | data | Data de início na classe. Só nas tabelas cad_fi, cad_fi_hist_classe. | — | — |
| `rentabilidade_fundo` | `RENTAB_FUNDO` | texto | Forma de rentabilidade do fundo (indicador de desempenho). Só nas tabelas cad_fi, cad_fi_hist_rentab. | — | — |
| `fundo_cotas` | `FUNDO_COTAS` | lógico | Indica se é fundo de cotas. Só nas tabelas cad_fi, cad_fi_hist_fic. | — | — |
| `entidade_investimento` | `ENTID_INVEST` / `Entidade_Investimento` | lógico | Indica se o fundo é entidade de investimento. Só nas tabelas cad_fi, registro_classe. | — | — |
| `taxa_performance` | `TAXA_PERFM` / `VL_TAXA_PERFM` | número | Taxa de performance. Só nas tabelas cad_fi, cad_fi_hist_taxa_perfm. | % | — |
| `informacao_taxa_performance` | `DS_TAXA_PERFM` / `INF_TAXA_PERFM` | texto | Informações Adicionais (Taxa de performance). Só nas tabelas cad_fi, cad_fi_hist_taxa_perfm. | — | — |
| `taxa_administracao` | `TAXA_ADM` | número | Taxa de administração. Só nas tabelas cad_fi, cad_fi_hist_taxa_adm. | % | — |
| `informacao_taxa_administracao` | `INF_TAXA_ADM` | texto | Informações Adicionais (Taxa de administração). Só nas tabelas cad_fi, cad_fi_hist_taxa_adm. | — | — |
| `permitido_aplicacao_cem_por_cento_exterior` | `INVEST_CEMPR_EXTER` / `Permitido_Aplicacao_CemPorCento_Exterior` | lógico | Indica se o fundo pode aplicar 100% dos recursos no exterior. Só nas tabelas cad_fi, registro_classe. | — | — |
| `classificacao_anbima` | `CLASSE_ANBIMA` / `Classificacao_Anbima` | texto | Classificação de Fundos regulados ANBIMA. Só nas tabelas cad_fi, registro_classe. É a mesma informação de `classe_anbima` do `fi-extrato` (coluna CLASSE_ANBIMA da fonte nos dois); o nome do fi-cad vem de Classificacao_Anbima, da tabela registro_classe. | — | — |
| `codigo_registro_fundo` | `ID_Registro_Fundo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id registro fundo. Só nas tabelas registro_classe, registro_fundo. | — | — |
| `codigo_registro_classe` | `ID_Registro_Classe` | texto | Identificador de Registro da Classe. Só nas tabelas registro_classe, registro_subclasse. | — | — |
| `data_inicio` | `Data_Inicio` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio. Só nas tabelas registro_classe, registro_subclasse. | — | — |
| `data_inicio_atividade` | `DT_INI_ATIV` | data | Data de início de atividade. Só na tabela cad_fi. | — | — |
| `data_inicio_administrador` | `DT_INI_ADMIN` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini admin. Só na tabela cad_fi_hist_admin. | — | — |
| `data_fim_administrador` | `DT_FIM_ADMIN` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim admin. Só na tabela cad_fi_hist_admin. | — | — |
| `data_inicio_auditor` | `DT_INI_AUDITOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini auditor. Só na tabela cad_fi_hist_auditor. | — | — |
| `data_fim_auditor` | `DT_FIM_AUDITOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim auditor. Só na tabela cad_fi_hist_auditor. | — | — |
| `data_fim_classe` | `DT_FIM_CLASSE` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim classe. Só na tabela cad_fi_hist_classe. | — | — |
| `data_inicio_condominio` | `DT_INI_CONDOM` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini condom. Só na tabela cad_fi_hist_condom. | — | — |
| `data_fim_condominio` | `DT_FIM_CONDOM` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim condom. Só na tabela cad_fi_hist_condom. | — | — |
| `data_inicio_controlador` | `DT_INI_CONTROLADOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini controlador. Só na tabela cad_fi_hist_controlador. | — | — |
| `data_fim_controlador` | `DT_FIM_CONTROLADOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim controlador. Só na tabela cad_fi_hist_controlador. | — | — |
| `data_inicio_custodiante` | `DT_INI_CUSTODIANTE` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini custodiante. Só na tabela cad_fi_hist_custodiante. | — | — |
| `data_fim_custodiante` | `DT_FIM_CUSTODIANTE` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim custodiante. Só na tabela cad_fi_hist_custodiante. | — | — |
| `denominacao_comercial` | `DENOM_COMERC` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: denom comerc. Só na tabela cad_fi_hist_denom_comerc. | — | — |
| `data_inicio_denominacao_comercial` | `DT_INI_DENOM_COMERC` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini denom comerc. Só na tabela cad_fi_hist_denom_comerc. | — | — |
| `data_fim_denominacao_comercial` | `DT_FIM_DENOM_COMERC` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim denom comerc. Só na tabela cad_fi_hist_denom_comerc. | — | — |
| `data_inicio_denominacao_social` | `DT_INI_DENOM_SOCIAL` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini denom social. Só na tabela cad_fi_hist_denom_social. | — | — |
| `data_fim_denominacao_social` | `DT_FIM_DENOM_SOCIAL` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim denom social. Só na tabela cad_fi_hist_denom_social. | — | — |
| `data_inicio_diretor` | `DT_INI_DIRETOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini diretor. Só na tabela cad_fi_hist_diretor_resp. | — | — |
| `data_fim_diretor` | `DT_FIM_DIRETOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim diretor. Só na tabela cad_fi_hist_diretor_resp. | — | — |
| `data_inicio_fundo_exclusivo` | `DT_INI_ST_EXCLUSIVO` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini st exclusivo. Só na tabela cad_fi_hist_exclusivo. | — | — |
| `data_fim_fundo_exclusivo` | `DT_FIM_ST_EXCLUSIVO` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim st exclusivo. Só na tabela cad_fi_hist_exclusivo. | — | — |
| `data_inicio_fundo_cotas` | `DT_INI_ST_COTAS` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini st cotas. Só na tabela cad_fi_hist_fic. | — | — |
| `data_fim_fundo_cotas` | `DT_FIM_ST_COTAS` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim st cotas. Só na tabela cad_fi_hist_fic. | — | — |
| `data_inicio_gestor` | `DT_INI_GESTOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini gestor. Só na tabela cad_fi_hist_gestor. | — | — |
| `data_fim_gestor` | `DT_FIM_GESTOR` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim gestor. Só na tabela cad_fi_hist_gestor. | — | — |
| `data_inicio_publico_alvo` | `DT_INI_PUBLICO_ALVO` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini publico alvo. Só na tabela cad_fi_hist_publico_alvo. | — | — |
| `data_fim_publico_alvo` | `DT_FIM_PUBLICO_ALVO` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim publico alvo. Só na tabela cad_fi_hist_publico_alvo. | — | — |
| `data_inicio_rentabilidade` | `DT_INI_RENTAB` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini rentab. Só na tabela cad_fi_hist_rentab. | — | — |
| `data_fim_rentabilidade` | `DT_FIM_RENTAB` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim rentab. Só na tabela cad_fi_hist_rentab. | — | — |
| `data_fim_situacao` | `DT_FIM_SIT` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim sit. Só na tabela cad_fi_hist_sit. | — | — |
| `data_inicio_taxa_administracao` | `DT_INI_TAXA_ADM` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini taxa adm. Só na tabela cad_fi_hist_taxa_adm. | — | — |
| `data_inicio_taxa_performance` | `DT_INI_TAXA_PERFM` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini taxa perfm. Só na tabela cad_fi_hist_taxa_perfm. | — | — |
| `data_inicio_tributacao_longo_prazo` | `DT_INI_ST_TRIB_LPRAZO` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt ini st trib lprazo. Só na tabela cad_fi_hist_trib_lprazo. | — | — |
| `data_fim_tributacao_longo_prazo` | `DT_FIM_ST_TRIB_LPRAZO` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: dt fim st trib lprazo. Só na tabela cad_fi_hist_trib_lprazo. | — | — |
| `cnpj_classe` | `CNPJ_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj classe. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela registro_classe. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. Corresponde ao `cnpj` dos datasets de informes de fundos cuja coluna da fonte é CNPJ_FUNDO_CLASSE (de 2023-12 em diante). | — | — |
| `tipo_classe` | `Tipo_Classe` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo classe. Só na tabela registro_classe. Corresponde ao `tipo_fundo_classe` dos datasets de informes de fundos cuja coluna da fonte é TP_FUNDO_CLASSE (de 2023-12 em diante). | — | — |
| `classificacao` | `Classificacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: classificacao. Só na tabela registro_classe. | — | — |
| `indicador_desempenho` | `Indicador_Desempenho` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: indicador desempenho. Só na tabela registro_classe. | — | — |
| `classe_cotas` | `Classe_Cotas` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: classe cotas. Só na tabela registro_classe. | — | — |
| `classe_esg` | `Classe_ESG` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: classe esg. Só na tabela registro_classe. | — | — |
| `data_adaptacao_rcvm175` | `Data_Adaptacao_RCVM175` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data adaptacao rcvm175. Só na tabela registro_fundo. | — | — |
| `codigo_subclasse` | `ID_Subclasse` | texto | Identificador da subclasse. Só na tabela registro_subclasse. | — | — |
| `previdenciario` | `Previdenciario` | lógico | Indica se é subclasse previdenciária. Só na tabela registro_subclasse. | — | — |
| `exclusivo_inr` | `Exclusivo_INR` | lógico | Indica se é subclasse destinada exclusivamente a investidores não residentes. Só na tabela registro_subclasse. | — | — |
| `exclusivo_previdencia_complementar` | `Exclusivo_Previdencia_Complementar` | lógico | Indica se é subclasse vinculada exclusivamente a planos de previdência complementar ou a seguros de vida com cláusula de cobertura por sobrevivência. Só na tabela registro_subclasse. | — | — |

## No lake
- Dataset `cvm/fi-cad`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fi-cad.columns.toml`, empacotado com o fetcher): nomes por extenso (`VL_PATRIM_LIQ` vira `valor_patrimonio_liquido`, `CD_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 88 colunas: é a união das colunas das 23 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- O esquema de referência (`fi-cad.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Dois arquivos de cadastro.** Para a lista completa de fundos hoje, use `registro_fundo`; `cad_fi` cobre só os fundos ainda não adaptados à RCVM 175 e deixou de receber os demais em 2024-10. Para o histórico anterior à RCVM 175, use as tabelas `cad_fi_hist_*`.
- **CNPJ sem máscara, `cpf_cnpj_gestor` como a fonte publica.** `cad_fi` e `cad_fi_hist_*` trazem o CNPJ com máscara (`00.000.000/0000-00`) e as tabelas `registro_*`, só os 14 dígitos; o conversor deixa `cnpj_fundo`, `cnpj_classe`, `cnpj_administrador`, `cnpj_auditor`, `cnpj_custodiante` e `cnpj_controlador` só com dígitos. `cpf_cnpj_gestor` mistura CPF e CNPJ e fica como a fonte publica.
- **Situações com maiúsculas diferentes.** `cad_fi` e o histórico escrevem `EM FUNCIONAMENTO NORMAL` e `CANCELADA`; `registro_fundo` escreve `Em Funcionamento Normal` e `Cancelado`. As tabelas de histórico de situação têm um valor a mais (`EM LIQUIDAÇÃO ORDINÁRIA`, 1 linha).
- **Taxas com valores absurdos.** `taxa_administracao` e `taxa_performance` de `cad_fi` chegam a 450.000 (a mediana de `taxa_administracao` é 0,46); trate valores muito acima de 100 como erro de digitação na fonte antes de agregar.
- **Dados pessoais.** `nome_diretor` traz o nome do diretor responsável, e `cpf_cnpj_gestor` o CNPJ do gestor ou, para gestor pessoa física, o CPF (226 linhas de `registro_fundo` têm 11 dígitos). O fetcher e o lake preservam o que a fonte publica.
- **Linhas repetidas.** No arquivo mais recente convertido há linhas inteiramente repetidas em: `cad_fi_hist_admin` (12), `cad_fi_hist_auditor` (35), `cad_fi_hist_controlador` (16), `cad_fi_hist_custodiante` (26), `cad_fi_hist_denom_social` (567), `cad_fi_hist_diretor_resp` (24) e mais 3. Remova as duplicatas antes de contar ou somar.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 88 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj_fundo`, `cnpj_administrador`, `cnpj_auditor`, `cnpj_custodiante`, `cnpj_controlador`, `cnpj_classe` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf_cnpj_gestor` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Fundos por situação no registro vigente (Resolução CVM 175).

```python
import duckdb

duckdb.sql("""
    SELECT situacao, tipo_fundo, count(*) AS fundos
    FROM read_parquet('lake/cvm/fi-cad/registro_fundo_classe__registro_fundo.parquet')
    GROUP BY ALL
    ORDER BY fundos DESC
    LIMIT 10
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fi-cad
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FI/CAD/
