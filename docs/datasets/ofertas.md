---
dataset:
  id: ofertas
  fonte: cvm
  titulo: "Ofertas Públicas de Distribuição (CVM)"
  resumo: "Ofertas públicas de distribuição de valores mobiliários registradas ou dispensadas de registro na CVM (ICVM 400, RCVM 160, ICVM 476 encerradas), em três tabelas: `oferta_distribuicao`, `oferta_resolucao_160` (ofertas em rito automático desde 2023) e `oferta_plataforma_crowdfunding` (ofertas de plataformas de investimento participativo, ICVM 588)."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/oferta-distrib
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/oferta-distrib"
  periodicidade: "diária (o portal declara atualização diária; a CVM regrava o arquivo todo dia)"
  cobertura: {inicio: 1988-12, fim: em-curso}
  unidade: "uma oferta pública de distribuição de valores mobiliários"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "por oferta (sem periodicidade fixa); o arquivo é um retrato completo reenviado todo dia"}
  formato_bruto: "ZIP com três CSV (`oferta_distribuicao.csv`, `oferta_resolucao_160.csv` e `oferta_plataforma_crowdfunding.csv`, ponto e vírgula) no espelho público da CVM"
  lake: {estado: convertido, particoes: [], chave: [], colunas: 157}
  unidades_de_medida:
    quantidade_total: "unidades"
    valor_total: "R$"
    quantidade_sem_lote_suplementar: "unidades"
    quantidade_no_lote_suplementar: "unidades"
    preco_unitario: "R$"
    numero_pessoa_fisica: "unidades"
    quantidade_pessoa_fisica: "unidades"
    numero_clube_investimento: "unidades"
    quantidade_clube_investimento: "unidades"
    numero_fundos_investimento: "unidades"
    quantidade_fundos_investimento: "unidades"
    numero_entidade_previdencia_privada: "unidades"
    quantidade_entidade_previdencia_privada: "unidades"
    numero_companhia_seguradora: "unidades"
    quantidade_companhia_seguradora: "unidades"
    numero_investidor_estrangeiro: "unidades"
    quantidade_investidor_estrangeiro: "unidades"
    numero_intermediarias_consorcio: "unidades"
    quantidade_intermediarias_consorcio: "unidades"
    numero_instituicoes_financeiras_ligadas: "unidades"
    quantidade_instituicoes_financeiras_ligadas: "unidades"
    numero_demais_instituicao_financeira: "unidades"
    quantidade_demais_instituicao_financeira: "unidades"
    numero_demais_pessoa_juridica: "unidades"
    quantidade_demais_pessoa_juridica: "unidades"
    numero_outros: "unidades"
    quantidade_outros: "unidades"
    quantidade_clientes_pessoa_fisica: "clientes"
    quantidade_clientes_pessoa_juridica: "clientes"
    quantidade_clientes_pessoa_juridica_ligada_administracao: "clientes"
    quantidade_d_clientes_demais_pessoa_juridica: "clientes"
    quantidade_clientes_investidor_estrangeiro: "clientes"
    numero_investidores: "investidores"
    valor_preco_unitario: "R$"
    quantidade_valor_mobiliario: "unidades"
    valor_captado: "R$"
    quantidade_total_registrada: "unidades"
    valor_total_registrado: "R$"
    numero_investidores_pessoa_natural: "investidores"
    quantidade_valores_mobiliarios_pessoa_natural: "unidades"
    numero_investidores_clube_investimento: "investidores"
    quantidade_valores_mobiliarios_clube_investimento: "unidades"
    numero_investidores_fundos_investimento: "investidores"
    quantidade_valores_mobiliarios_fundos_investimento: "unidades"
    numero_investidores_entidade_previdencia_privada: "investidores"
    quantidade_valores_mobiliarios_entidade_previdencia_privada: "unidades"
    numero_investidores_companhia_seguradora: "investidores"
    quantidade_valores_mobiliarios_companhia_seguradora: "unidades"
    numero_investidores_investidor_estrangeiro: "investidores"
    quantidade_valores_mobiliarios_investidor_estrangeiro: "unidades"
    numero_investidores_intermediarias_consorcio: "investidores"
    quantidade_valores_mobiliarios_intermediarias_consorcio: "unidades"
    numero_investidores_instituicoes_financeiras_ligadas: "investidores"
    quantidade_valores_mobiliarios_instituicoes_financeiras_ligadas: "unidades"
    numero_investidores_demais_instituicao_financeira: "investidores"
    quantidade_valores_mobiliarios_demais_instituicao_financeira: "unidades"
    numero_investidores_demais_pessoa_juridica_ligadas: "investidores"
    quantidade_valores_mobiliarios_demais_pessoa_juridica_ligadas: "unidades"
    numero_investidores_demais_pessoa_juridica: "investidores"
    quantidade_valores_mobiliarios_demais_pessoa_juridica: "unidades"
    numero_investidores_socios_administradores_ligados: "investidores"
    quantidade_vm_socios_administradores_ligados: "unidades"
    numero_demais_pessoa_juridica_ligadas: "unidades"
    quantidade_demais_pessoa_juridica_ligadas: "unidades"
    numero_socios_administradores_ligados: "unidades"
    quantidade_socios_administradores_ligados: "unidades"
    quantidade_clientes_socios_administradores_ligados: "clientes"
  dados_pessoais:
    - {coluna: nome_ofertante, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: nome_vendedor, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
  eras:
    - {desde: 2022-05, mudanca: "entram `Modalidade_Oferta`, `Data_Inicio_Oferta`, `Tipo_Societario_Emissor`, `Tipo_Fundo_Investimento`, `Ultimo_Comunicado` e `Data_Comunicado`; `Modalidade_Registro_Oferta` e `Modalidade_Dispensa_Oferta` viram `Modalidade_Registro` e `Modalidade_Dispensa_Registro` (segundo o portal)"}
    - {desde: 2023-10, mudanca: "as ofertas em rito automático (Resolução CVM 160, requeridas desde 2023-01) passam a ser publicadas no segundo CSV, `oferta_resolucao_160` (segundo o portal, desde 2023-10-27)"}
    - {desde: 2026-12, mudanca: "o ZIP passa a trazer um terceiro CSV, `oferta_plataforma_crowdfunding` (ofertas de plataformas de investimento participativo, ICVM 588); a cópia de 2026-12-08 ainda tinha dois CSV e a de 2026-12-10 já tinha os três"}
  revisado_em: 2026-12-14
  versao_fetcher: 0.7.0
---

# Ofertas Públicas de Distribuição

## Resumo

Ofertas públicas de distribuição de valores mobiliários registradas ou dispensadas de registro na CVM (ICVM 400, RCVM 160, ICVM 476 encerradas), em três tabelas: `oferta_distribuicao`, `oferta_resolucao_160` (ofertas em rito automático desde 2023) e `oferta_plataforma_crowdfunding` (ofertas de plataformas de investimento participativo, ICVM 588).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/ofertas` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/oferta-distrib |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/oferta-distrib |
| Periodicidade | diária (o portal declara atualização diária; a CVM regrava o arquivo todo dia) |
| Cobertura | 1988-12 a em-curso |
| Unidade (uma linha) | uma oferta pública de distribuição de valores mobiliários |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: por oferta (sem periodicidade fixa); o arquivo é um retrato completo reenviado todo dia |
| Formato bruto | ZIP com três CSV (`oferta_distribuicao.csv`, `oferta_resolucao_160.csv` e `oferta_plataforma_crowdfunding.csv`, ponto e vírgula) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 157 |
| Unidades de medida | `quantidade_total`: unidades; `valor_total`: R$; `quantidade_sem_lote_suplementar`: unidades; `quantidade_no_lote_suplementar`: unidades; `preco_unitario`: R$; `numero_pessoa_fisica`: unidades; `quantidade_pessoa_fisica`: unidades; `numero_clube_investimento`: unidades; `quantidade_clube_investimento`: unidades; `numero_fundos_investimento`: unidades; `quantidade_fundos_investimento`: unidades; `numero_entidade_previdencia_privada`: unidades; `quantidade_entidade_previdencia_privada`: unidades; `numero_companhia_seguradora`: unidades; `quantidade_companhia_seguradora`: unidades; `numero_investidor_estrangeiro`: unidades; `quantidade_investidor_estrangeiro`: unidades; `numero_intermediarias_consorcio`: unidades; `quantidade_intermediarias_consorcio`: unidades; `numero_instituicoes_financeiras_ligadas`: unidades; `quantidade_instituicoes_financeiras_ligadas`: unidades; `numero_demais_instituicao_financeira`: unidades; `quantidade_demais_instituicao_financeira`: unidades; `numero_demais_pessoa_juridica`: unidades; `quantidade_demais_pessoa_juridica`: unidades; `numero_outros`: unidades; `quantidade_outros`: unidades; `quantidade_clientes_pessoa_fisica`: clientes; `quantidade_clientes_pessoa_juridica`: clientes; `quantidade_clientes_pessoa_juridica_ligada_administracao`: clientes; `quantidade_d_clientes_demais_pessoa_juridica`: clientes; `quantidade_clientes_investidor_estrangeiro`: clientes; `numero_investidores`: investidores; `valor_preco_unitario`: R$; `quantidade_valor_mobiliario`: unidades; `valor_captado`: R$; `quantidade_total_registrada`: unidades; `valor_total_registrado`: R$; `numero_investidores_pessoa_natural`: investidores; `quantidade_valores_mobiliarios_pessoa_natural`: unidades; `numero_investidores_clube_investimento`: investidores; `quantidade_valores_mobiliarios_clube_investimento`: unidades; `numero_investidores_fundos_investimento`: investidores; `quantidade_valores_mobiliarios_fundos_investimento`: unidades; `numero_investidores_entidade_previdencia_privada`: investidores; `quantidade_valores_mobiliarios_entidade_previdencia_privada`: unidades; `numero_investidores_companhia_seguradora`: investidores; `quantidade_valores_mobiliarios_companhia_seguradora`: unidades; `numero_investidores_investidor_estrangeiro`: investidores; `quantidade_valores_mobiliarios_investidor_estrangeiro`: unidades; `numero_investidores_intermediarias_consorcio`: investidores; `quantidade_valores_mobiliarios_intermediarias_consorcio`: unidades; `numero_investidores_instituicoes_financeiras_ligadas`: investidores; `quantidade_valores_mobiliarios_instituicoes_financeiras_ligadas`: unidades; `numero_investidores_demais_instituicao_financeira`: investidores; `quantidade_valores_mobiliarios_demais_instituicao_financeira`: unidades; `numero_investidores_demais_pessoa_juridica_ligadas`: investidores; `quantidade_valores_mobiliarios_demais_pessoa_juridica_ligadas`: unidades; `numero_investidores_demais_pessoa_juridica`: investidores; `quantidade_valores_mobiliarios_demais_pessoa_juridica`: unidades; `numero_investidores_socios_administradores_ligados`: investidores; `quantidade_vm_socios_administradores_ligados`: unidades; `numero_demais_pessoa_juridica_ligadas`: unidades; `quantidade_demais_pessoa_juridica_ligadas`: unidades; `numero_socios_administradores_ligados`: unidades; `quantidade_socios_administradores_ligados`: unidades; `quantidade_clientes_socios_administradores_ligados`: clientes |
| Dados pessoais | `nome_ofertante` (nome de pessoa física (diretor, responsável ou representante)); `nome_vendedor` (nome de pessoa física (diretor, responsável ou representante)) |
| Eras | 2022-05: entram `Modalidade_Oferta`, `Data_Inicio_Oferta`, `Tipo_Societario_Emissor`, `Tipo_Fundo_Investimento`, `Ultimo_Comunicado` e `Data_Comunicado`; `Modalidade_Registro_Oferta` e `Modalidade_Dispensa_Oferta` viram `Modalidade_Registro` e `Modalidade_Dispensa_Registro` (segundo o portal); 2023-10: as ofertas em rito automático (Resolução CVM 160, requeridas desde 2023-01) passam a ser publicadas no segundo CSV, `oferta_resolucao_160` (segundo o portal, desde 2023-10-27); 2026-12: o ZIP passa a trazer um terceiro CSV, `oferta_plataforma_crowdfunding` (ofertas de plataformas de investimento participativo, ICVM 588); a cópia de 2026-12-08 ainda tinha dois CSV e a de 2026-12-10 já tinha os três |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 0.7.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/oferta-distrib). O arquivo fica no espelho público `https://dados.cvm.gov.br/dados/OFERTA/DISTRIB/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `oferta_distribuicao.zip`, que traz três CSV (`oferta_distribuicao.csv`, `oferta_resolucao_160.csv` e `oferta_plataforma_crowdfunding.csv`). Em 2026-12-14 conferimos os 3 arquivos Parquet de uma conversão local da cópia do ZIP de 2026-12-14 (cerca de 5,9 MB).
- **O arquivo veio vazio uma vez.** Na coleta de 2026-11-14 o ZIP tinha 22 bytes e nenhum arquivo dentro (só o registro de fim de arquivo; `Last-Modified` de 2026-11-14). As cópias de 2026-11-13 e 2026-11-16 e as seguintes, até a de 2026-12-08, têm 5,7 a 5,8 MB e dois CSV; a partir da cópia de 2026-12-10 o ZIP traz o terceiro CSV (`oferta_plataforma_crowdfunding.csv`, cerca de 1 MB descompactado) e tem 5,9 MB. A versão anterior desta página (revisada em 2026-11-16, versão 0.4.0 do fetcher) foi escrita a partir da cópia vazia e por isso dizia que o dataset não tinha conteúdo nem conversão.
- No bruto, o arquivo fica em `ofertas/oferta_distribuicao@AAAAMMDD.zip`; o carimbo é a data da coleta.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`, um por tabela) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos Parquet: as 158 colunas do lake constam no dicionário, mas só 2 das 18 exclusivas de `oferta_plataforma_crowdfunding` (`classe` e `especie`) têm descrição; as outras 16 vêm com o campo de descrição vazio. O dicionário corta em 50 caracteres os nomes de 10 colunas longas; a página usa o nome completo do cabeçalho do CSV.

## Conteúdo

- Unidade de análise: uma oferta pública de distribuição de valores mobiliários. O dataset junta três tabelas de **leiautes diferentes**, gravadas como Parquet separados (nome no lake: `oferta_distribuicao__<csv>.parquet`):

| Tabela | Linhas | Colunas | Chave candidata | O que é |
|---|---|---|---|---|
| `oferta_distribuicao` | 48.947 | 76 | não determinada | ofertas registradas ou dispensadas de registro (ICVM 400, ICVM 555, ICVM 476 encerradas e as de rito ordinário da RCVM 160) |
| `oferta_resolucao_160` | 15.510 | 71 | `numero_requerimento` ou `numero_processo` (cada uma única) | ofertas requeridas em rito automático (Resolução CVM 160) desde 2023 |
| `oferta_plataforma_crowdfunding` | 2.626 | 30 | `codigo_origem` (única) | ofertas de plataformas de investimento participativo (ICVM 588), dispensadas de registro |

- `oferta_distribuicao` e `oferta_resolucao_160` têm só 7 colunas em comum (`cnpj_emissor`, `cnpj_lider`, `numero_emissao`, `nome_emissor`, `nome_lider`, `numero_processo`, `tipo_oferta`). `oferta_plataforma_crowdfunding` repete 11 colunas de `oferta_distribuicao` (`cnpj_emissor`, `cnpj_lider`, `cnpj_ofertante`, `modalidade_oferta`, `nome_emissor`, `nome_lider`, `nome_ofertante`, `quantidade_total`, `rito_oferta`, `serie`, `valor_total`) e 5 de `oferta_resolucao_160` (`cnpj_emissor`, `cnpj_lider`, `data_encerramento`, `nome_emissor`, `nome_lider`); quatro colunas estão nas três tabelas (`cnpj_emissor`, `cnpj_lider`, `nome_emissor`, `nome_lider`). Há 62 colunas só de `oferta_distribuicao`, 63 só de `oferta_resolucao_160` e 18 só de `oferta_plataforma_crowdfunding`. Somam-se 158 colunas no dataset (`oferta_inicial` e `oferta_inicial` são colunas distintas, uma em cada tabela).
- Sem partição: o ZIP é um retrato completo reenviado todo dia, com todas as ofertas.
- `oferta_distribuicao` por rito (`rito_oferta`): `ICVM 476` 27.865 linhas (esforços restritos, encerradas; `data_inicio_oferta` de 2008-06 a 2022-12), `ICVM 555 (com registro automático)` 11.109 (registro de 2005-04 a 2022-12), `ICVM 400 (com registro)` 9.183 (registro de 1989-01 a 2023-05), `ICVM 400 (dispensada de registro)` 672 e `RCVM 160 (rito ordinário)` 118 (registro de 2023-04 a 2026-06). Segundo o portal, as de esforços restritos entram só quando encerradas desde 2022-01-01.
- `oferta_resolucao_160`: todas as linhas têm `rito_requerimento` igual a `Automático`; as datas de requerimento e de registro vão de 2023-01-04 a 2026-12-13; 13.374 ofertas estão encerradas (`Oferta Encerrada`) e 15.438 têm data de registro.
- `oferta_plataforma_crowdfunding`: todas as linhas são de oferta dispensada de registro pela ICVM 588 (`rito_oferta` e `icvm` iguais a `ICVM 588`, `modalidade_oferta` `Dispensada de Registro`, `modalidade_dispensa` `Automática`, `dispensada_registro` `Sim`), com `sistema_origem` `SER` e `situacao_oferta` `Iniciada`. O início das ofertas (`data_inicio`) vai de 2016-10-28 a 2026-12-09 (721 em 2026, 901 em 2025, 461 em 2024 e 88 a 133 por ano de 2019 a 2023); são 709 emissores e 88 plataformas eletrônicas (`plataforma_eletronica`). `valor_captado` soma R$ 6,0 bilhões nas 1.787 linhas com valor maior que zero.
- Cobertura: a data mais antiga é a abertura de processo de 1988-12-14 (`data_abertura_processo`) e o primeiro registro é de 1989-01-10. O catálogo do fetcher cita 2000 como início; a conferência contra os dados mostra que a fonte começa antes.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj_emissor` | `CNPJ_Emissor` | texto | CNPJ do emissor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_emissor` | `Nome_Emissor` | texto | Nome do Emissor. | — | — |
| `cnpj_lider` | `CNPJ_Lider` | texto | CNPJ do Líder. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_lider` | `Nome_Lider` | texto | Nome do Líder. | — | — |
| `numero_processo` | `Numero_Processo` | texto | Número do Processo Administrativo. Só nas tabelas oferta_distribuicao, oferta_resolucao_160. | — | — |
| `tipo_oferta` | `Tipo_Oferta` | texto | Tipo da Oferta: se primária, secundária ou mista. Só nas tabelas oferta_distribuicao, oferta_resolucao_160. | — | — |
| `cnpj_ofertante` | `CNPJ_Ofertante` | texto | CNPJ do Ofertante. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | — |
| `nome_ofertante` | `Nome_Ofertante` | texto | Nome do Ofertante. Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. | — | — |
| `rito_oferta` | `Rito_Oferta` | texto | Rito seguido para a realização da oferta. Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. | — | — |
| `modalidade_oferta` | `Modalidade_Oferta` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade oferta. Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. | — | — |
| `numero_emissao` | `Emissao` | texto | Número da Emissão. Só nas tabelas oferta_distribuicao, oferta_resolucao_160. | — | — |
| `serie` | `Serie` | texto | Número da Série. Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. | — | — |
| `quantidade_total` | `Quantidade_Total` | decimal | Quantidade Total. Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. | unidades | — |
| `valor_total` | `Valor_Total` | decimal | Valor Total. Só nas tabelas oferta_distribuicao, oferta_plataforma_crowdfunding. | R$ | — |
| `oferta_inicial` | `Oferta_Inicial` / `Oferta_inicial` | lógico | Indica se é uma oferta inicial (IPO). Só nas tabelas oferta_distribuicao, oferta_resolucao_160. | — | — |
| `data_encerramento` | `Data_Encerramento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data encerramento. Só nas tabelas oferta_plataforma_crowdfunding, oferta_resolucao_160. | — | — |
| `numero_registro_oferta` | `Numero_Registro_Oferta` | texto | Número de Registro da Oferta. Só na tabela oferta_distribuicao. | — | — |
| `tipo_componente_oferta_mista` | `Tipo_Componente_Oferta_Mista` | texto | Tipo do componente de uma oferta mista. Só na tabela oferta_distribuicao. | — | — |
| `tipo_ativo` | `Tipo_Ativo` | texto | Tipo de Ativo (Valor Mobiliário). Só na tabela oferta_distribuicao. | — | — |
| `nome_vendedor` | `Nome_Vendedor` | texto | Nome do Vendedor. Só na tabela oferta_distribuicao. | — | — |
| `modalidade_registro` | `Modalidade_Registro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade registro. Só na tabela oferta_distribuicao. | — | — |
| `modalidade_dispensa_registro` | `Modalidade_Dispensa_Registro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade dispensa registro. Só na tabela oferta_distribuicao. | — | — |
| `data_abertura_processo` | `Data_Abertura_Processo` | data | Data de Abertura do Processo Administrativo. Só na tabela oferta_distribuicao. | — | — |
| `data_protocolo` | `Data_Protocolo` | data | Data de Protocolo. Só na tabela oferta_distribuicao. | — | — |
| `data_dispensa_oferta` | `Data_Dispensa_Oferta` | data | Data em que foi concedido o pedido de dispensa de registro da oferta. Só na tabela oferta_distribuicao. | — | — |
| `data_registro_oferta` | `Data_Registro_Oferta` | data | Data em que foi concedido o pedido de registro da oferta. Só na tabela oferta_distribuicao. | — | — |
| `data_inicio_oferta` | `Data_Inicio_Oferta` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio oferta. Só na tabela oferta_distribuicao. | — | — |
| `data_encerramento_oferta` | `Data_Encerramento_Oferta` | data | Data em que a oferta foi encerrada. Só na tabela oferta_distribuicao. | — | — |
| `classe_ativo` | `Classe_Ativo` | texto | Classe do ativo (valor mobiliário) objeto da oferta. Só na tabela oferta_distribuicao. | — | — |
| `especie_ativo` | `Especie_Ativo` | texto | Espécie do ativo (valor mobiliário) objeto da oferta. Só na tabela oferta_distribuicao. | — | — |
| `forma_ativo` | `Forma_Ativo` | texto | Forma do ativo (valor mobiliário) objeto da oferta. Só na tabela oferta_distribuicao. | — | — |
| `data_emissao` | `Data_Emissao` | data | Data de Emissão. Só na tabela oferta_distribuicao. | — | — |
| `data_vencimento` | `Data_Vencimento` | data | Data de Vencimento. Só na tabela oferta_distribuicao. | — | — |
| `quantidade_sem_lote_suplementar` | `Quantidade_Sem_Lote_Suplementar` | inteiro | Quantidade sem Lote Suplementar. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_no_lote_suplementar` | `Quantidade_No_Lote_Suplementar` | inteiro | Quantidade no Lote Suplementar. Só na tabela oferta_distribuicao. | unidades | — |
| `preco_unitario` | `Preco_Unitario` | decimal | Preço Unitário. Só na tabela oferta_distribuicao. | R$ | — |
| `oferta_incentivo_fiscal` | `Oferta_Incentivo_Fiscal` | lógico | Indica se a oferta é elegível ao incentivo previsto na Lei nº 12.431/11. Só na tabela oferta_distribuicao. | — | — |
| `oferta_regime_fiduciario` | `Oferta_Regime_Fiduciario` | lógico | Indica se os créditos que lastream a emissão dos ativos (valores mobiliários) objeto da oferta contam com regime fiduciário. Só na tabela oferta_distribuicao. | — | — |
| `atualizacao_monetaria` | `Atualizacao_Monetaria` | texto | Atualização Monetária. Só na tabela oferta_distribuicao. | — | — |
| `juros` | `Juros` | texto | Juros. Só na tabela oferta_distribuicao. | — | — |
| `projeto_audiovisual` | `Projeto_Audiovisual` | texto | Projeto Audiovisual. Só na tabela oferta_distribuicao. | — | — |
| `tipo_societario_emissor` | `Tipo_Societario_Emissor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo societario emissor. Só na tabela oferta_distribuicao. | — | — |
| `tipo_fundo_investimento` | `Tipo_Fundo_Investimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo fundo investimento. Só na tabela oferta_distribuicao. | — | — |
| `ultimo_comunicado` | `Ultimo_Comunicado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: ultimo comunicado. Só na tabela oferta_distribuicao. | — | — |
| `data_comunicado` | `Data_Comunicado` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data comunicado. Só na tabela oferta_distribuicao. | — | — |
| `numero_pessoa_fisica` | `Nr_Pessoa_Fisica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr pessoa fisica. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_pessoa_fisica` | `Qtd_Pessoa_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd pessoa fisica. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_clube_investimento` | `Nr_Clube_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr clube investimento. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_clube_investimento` | `Qtd_Clube_Investimento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd clube investimento. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_fundos_investimento` | `Nr_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr fundos investimento. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_fundos_investimento` | `Qtd_Fundos_Investimento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd fundos investimento. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_entidade_previdencia_privada` | `Nr_Entidade_Previdencia_Privada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr entidade previdencia privada. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_entidade_previdencia_privada` | `Qtd_Entidade_Previdencia_Privada` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd entidade previdencia privada. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_companhia_seguradora` | `Nr_Companhia_Seguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr companhia seguradora. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_companhia_seguradora` | `Qtd_Companhia_Seguradora` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd companhia seguradora. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_investidor_estrangeiro` | `Nr_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr investidor estrangeiro. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_investidor_estrangeiro` | `Qtd_Investidor_Estrangeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd investidor estrangeiro. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_intermediarias_consorcio` | `Nr_Instit_Intermed_Partic_Consorcio_Distrib` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr instit intermed partic consorcio distrib. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_intermediarias_consorcio` | `Qtd_Instit_Intermed_Partic_Consorcio_Distrib` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd instit intermed partic consorcio distrib. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_instituicoes_financeiras_ligadas` | `Nr_Instit_Financ_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr instit financ emissora partic consorcio. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_instituicoes_financeiras_ligadas` | `Qtd_Instit_Financ_Emissora_Partic_Consorcio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd instit financ emissora partic consorcio. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_demais_instituicao_financeira` | `Nr_Demais_Instit_Financ` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr demais instit financ. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_demais_instituicao_financeira` | `Qtd_Demais_Instit_Financ` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd demais instit financ. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_demais_pessoa_juridica_ligadas` | `Nr_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr demais pessoa juridica emissora partic consorcio. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_demais_pessoa_juridica_ligadas` | `Qtd_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd demais pessoa juridica emissora partic consorcio. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_demais_pessoa_juridica` | `Nr_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr demais pessoa juridica. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_demais_pessoa_juridica` | `Qtd_Demais_Pessoa_Juridica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd demais pessoa juridica. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_socios_administradores_ligados` | `Nr_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr soc adm emp prop demais pess jurid emiss partic consorcio. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_socios_administradores_ligados` | `Qdt_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qdt soc adm emp prop demais pess jurid emiss partic consorcio. Só na tabela oferta_distribuicao. | unidades | — |
| `numero_outros` | `Nr_Outros` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr outros. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_outros` | `Qtd_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd outros. Só na tabela oferta_distribuicao. | unidades | — |
| `quantidade_clientes_pessoa_fisica` | `Qtd_Cli_Pessoa_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli pessoa fisica. Só na tabela oferta_distribuicao. | clientes | — |
| `quantidade_clientes_pessoa_juridica` | `Qtd_Cli_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli pessoa juridica. Só na tabela oferta_distribuicao. | clientes | — |
| `quantidade_clientes_pessoa_juridica_ligada_administracao` | `Qtd_Cli_Pessoa_Juridica_Ligada_Adm` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli pessoa juridica ligada adm. Só na tabela oferta_distribuicao. | clientes | — |
| `quantidade_d_clientes_demais_pessoa_juridica` | `QtD_Cli_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qt d cli demais pessoa juridica. Só na tabela oferta_distribuicao. | clientes | — |
| `quantidade_clientes_investidor_estrangeiro` | `Qtd_Cli_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli investidor estrangeiro. Só na tabela oferta_distribuicao. | clientes | — |
| `quantidade_clientes_socios_administradores_ligados` | `Qtd_Cli_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli soc adm emp prop demais pess jurid emiss partic consorcio. Só na tabela oferta_distribuicao. | clientes | — |
| `nome_valor_mobiliario` | `Nome_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome valor mobiliario. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `data_referencia_oferta` | `Data_Referencia_Oferta` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data referencia oferta. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `icvm` | `ICVM` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: icvm. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `modalidade_dispensa` | `Modalidade_Dispensa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade dispensa. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `dispensada_registro` | `Dispensada_Registro` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: dispensada registro. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `classe` | `Classe` | texto | Classe. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `especie` | `Especie` | texto | Espécie. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `data_inicio` | `Data_Inicio` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `data_ultima_atualizacao` | `Data_Ultima_Atualizacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data ultima atualizacao. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `situacao_oferta` | `Situacao_Oferta` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situacao oferta. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `numero_investidores` | `Numero_Investidores` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero investidores. Só na tabela oferta_plataforma_crowdfunding. | investidores | — |
| `sistema_origem` | `Sistema_Origem` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sistema origem. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `codigo_origem` | `ID_Origem` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id origem. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `valor_preco_unitario` | `Valor_Preco_Unitario` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco unitario. Só na tabela oferta_plataforma_crowdfunding. | R$ | — |
| `quantidade_valor_mobiliario` | `Quantidade_Valor_Mobiliario` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade valor mobiliario. Só na tabela oferta_plataforma_crowdfunding. | unidades | — |
| `valor_captado` | `Valor_Captado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor captado. Só na tabela oferta_plataforma_crowdfunding. | R$ | — |
| `tokenizavel` | `Tokenizavel` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: tokenizavel. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `plataforma_eletronica` | `Plataforma_Eletronica` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: plataforma eletronica. Só na tabela oferta_plataforma_crowdfunding. | — | — |
| `numero_requerimento` | `Numero_Requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: numero requerimento. Só na tabela oferta_resolucao_160. | — | — |
| `rito_requerimento` | `Rito_Requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: rito requerimento. Só na tabela oferta_resolucao_160. | — | — |
| `data_requerimento` | `Data_requerimento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data requerimento. Só na tabela oferta_resolucao_160. | — | — |
| `data_registro` | `Data_Registro` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data registro. Só na tabela oferta_resolucao_160. | — | — |
| `status_requerimento` | `Status_Requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: status requerimento. Só na tabela oferta_resolucao_160. | — | — |
| `valor_mobiliario` | `Valor_Mobiliario` | texto | Valor mobiliário. Só na tabela oferta_resolucao_160. | — | — |
| `tipo_requerimento` | `Tipo_requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo requerimento. Só na tabela oferta_resolucao_160. | — | — |
| `bookbuilding` | `Bookbuilding` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: bookbuilding. Só na tabela oferta_resolucao_160. | — | — |
| `grupo_coordenador` | `Grupo_Coordenador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: grupo coordenador. Só na tabela oferta_resolucao_160. | — | — |
| `quantidade_total_registrada` | `Qtde_Total_Registrada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde total registrada. Só na tabela oferta_resolucao_160. | unidades | — |
| `valor_total_registrado` | `Valor_Total_Registrado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total registrado. Só na tabela oferta_resolucao_160. | R$ | — |
| `oferta_vasos_comunicantes` | `Oferta_vasos_comunicantes` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: oferta vasos comunicantes. Só na tabela oferta_resolucao_160. | — | — |
| `publico_alvo` | `Publico_alvo` | texto | Público-alvo. Só na tabela oferta_resolucao_160. | — | — |
| `reabertura_serie` | `Reabertura_serie` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: reabertura serie. Só na tabela oferta_resolucao_160. | — | — |
| `titulo_classificado_como_sustentavel` | `Titulo_classificado_como_sustentavel` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo classificado como sustentavel. Só na tabela oferta_resolucao_160. | — | — |
| `titulo_padronizado` | `Titulo_padronizado` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo padronizado. Só na tabela oferta_resolucao_160. | — | — |
| `destinacao_recursos` | `Destinacao_recursos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: destinacao recursos. Só na tabela oferta_resolucao_160. | — | — |
| `data_deliberacao_aprovou_oferta` | `Data_deliberacao_aprovou_oferta` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data deliberacao aprovou oferta. Só na tabela oferta_resolucao_160. | — | — |
| `mercado_negociacao` | `Mercado_negociacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado negociacao. Só na tabela oferta_resolucao_160. | — | — |
| `tipo_lastro` | `Tipo_lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo lastro. Só na tabela oferta_resolucao_160. | — | — |
| `regime_fiduciario` | `Regime_fiduciario` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: regime fiduciario. Só na tabela oferta_resolucao_160. | — | — |
| `ativos_alvo` | `Ativos_alvo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: ativos alvo. Só na tabela oferta_resolucao_160. | — | — |
| `descricao_garantias` | `Descricao_garantias` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao garantias. Só na tabela oferta_resolucao_160. | — | — |
| `descricao_lastro` | `Descricao_lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao lastro. Só na tabela oferta_resolucao_160. | — | — |
| `identificacao_devedores_coobrigados` | `Identificacao_devedores_coobrigados` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: identificacao devedores coobrigados. Só na tabela oferta_resolucao_160. | — | — |
| `possibilidade_revolvencia` | `Possibilidade_revolvencia` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: possibilidade revolvencia. Só na tabela oferta_resolucao_160. | — | — |
| `fidc_nao_padronizado` | `FIDC_nao_padronizado` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: fidc nao padronizado. Só na tabela oferta_resolucao_160. | — | — |
| `titulo_incentivado` | `Titulo_incentivado` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo incentivado. Só na tabela oferta_resolucao_160. | — | — |
| `regime_distribuicao` | `Regime_distribuicao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: regime distribuicao. Só na tabela oferta_resolucao_160. | — | — |
| `tipo_societario` | `Tipo_societario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo societario. Só na tabela oferta_resolucao_160. | — | — |
| `administrador` | `Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: administrador. Só na tabela oferta_resolucao_160. | — | — |
| `nome_gestor` | `Gestor` | texto | Nome do Gestor. Só na tabela oferta_resolucao_160. | — | — |
| `agente_fiduciario` | `Agente_fiduciario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: agente fiduciario. Só na tabela oferta_resolucao_160. | — | — |
| `escriturador` | `Escriturador` | texto | Escriturador. Só na tabela oferta_resolucao_160. | — | — |
| `nome_custodiante` | `Custodiante` | texto | Nome do Custodiante. Só na tabela oferta_resolucao_160. | — | — |
| `avaliador_risco` | `Avaliador_Risco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: avaliador risco. Só na tabela oferta_resolucao_160. | — | — |
| `processo_sei` | `Processo_SEI` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: processo sei. Só na tabela oferta_resolucao_160. | — | — |
| `endereco_emissor_rede_mundial_computadores` | `Endereco_emissor_rede_mundial_computadores` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco emissor rede mundial computadores. Só na tabela oferta_resolucao_160. | — | — |
| `numero_investidores_pessoa_natural` | `Num_Invest_Pessoa_Natural` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest pessoa natural. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_pessoa_natural` | `Qtde_VM_Pessoa_Natural` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm pessoa natural. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_clube_investimento` | `Num_Invest_Clube_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest clube investimento. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_clube_investimento` | `Qtde_VM_Clube_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm clube investimento. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_fundos_investimento` | `Num_Invest_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest fundos investimento. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_fundos_investimento` | `Qtde_VM_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm fundos investimento. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_entidade_previdencia_privada` | `Num_Invest_Entidade_Previdencia_Privada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest entidade previdencia privada. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_entidade_previdencia_privada` | `Qtde_VM_Entidade_Previdencia_Privada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm entidade previdencia privada. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_companhia_seguradora` | `Num_Invest_Companhia_Seguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest companhia seguradora. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_companhia_seguradora` | `Qtde_VM_Companhia_Seguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm companhia seguradora. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_investidor_estrangeiro` | `Num_Invest_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest investidor estrangeiro. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_investidor_estrangeiro` | `Qtde_VM_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm investidor estrangeiro. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_intermediarias_consorcio` | `Num_Invest_Instit_Intermed_Partic_Consorcio_Distrib` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest instit intermed partic consorcio distrib. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_intermediarias_consorcio` | `Qtde_VM_Instit_Intermed_Partic_Consorcio_Distrib` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm instit intermed partic consorcio distrib. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_instituicoes_financeiras_ligadas` | `Num_Invest_Instit_Financ_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest instit financ emissora partic consorcio. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_instituicoes_financeiras_ligadas` | `Qtde_VM_Instit_Financ_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm instit financ emissora partic consorcio. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_demais_instituicao_financeira` | `Num_Invest_Demais_Instit_Financ` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest demais instit financ. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_demais_instituicao_financeira` | `Qtde_VM_Demais_Instit_Financ` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm demais instit financ. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_demais_pessoa_juridica_ligadas` | `Num_Invest_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest demais pessoa juridica emissora partic consorcio. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_demais_pessoa_juridica_ligadas` | `Qtde_VM_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm demais pessoa juridica emissora partic consorcio. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_demais_pessoa_juridica` | `Num_Invest_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest demais pessoa juridica. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_valores_mobiliarios_demais_pessoa_juridica` | `Qtde_VM_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm demais pessoa juridica. Só na tabela oferta_resolucao_160. | unidades | — |
| `numero_investidores_socios_administradores_ligados` | `Num_Invest_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest soc adm emp prop demais pess jurid emiss partic consorcio. Só na tabela oferta_resolucao_160. | investidores | — |
| `quantidade_vm_socios_administradores_ligados` | `Qdte_VM_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qdte vm soc adm emp prop demais pess jurid emiss partic consorcio. Só na tabela oferta_resolucao_160. | unidades | — |

## No lake
- Dataset `cvm/ofertas`, sem partição; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/ofertas.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_Emissor` vira `cnpj_emissor`, `Nome_Emissor` vira `nome_emissor`, `CNPJ_Lider` vira `cnpj_lider`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 157 colunas.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- O esquema de referência (`ofertas.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

Conferido em 2026-12-14, com os três Parquet de uma conversão local do ZIP de 2026-12-14 e a versão 0.7.0 do fetcher (uma conversão feita antes de o ZIP trazer o terceiro CSV não tem a tabela `oferta_plataforma_crowdfunding`; reconverta).

- **Três tabelas de leiautes distintos no mesmo dataset.** `oferta_distribuicao` (76 colunas), `oferta_resolucao_160` (71) e `oferta_plataforma_crowdfunding` (30) compartilham poucas colunas (7 entre as duas primeiras; quatro estão nas três). Leia cada Parquet separadamente: empilhá-los deixa nulas as colunas exclusivas de cada uma nas linhas das outras. O mesmo conceito tem nomes diferentes nas duas tabelas: `data_registro_oferta` e `data_registro`, `data_encerramento_oferta` e `data_encerramento`, `valor_total` e `valor_total_registrado`, `quantidade_total` e `quantidade_total_registrada`.
- **Três regimes, sem chave comum.** Ofertas icvm e as de rito ordinário da RCVM 160 estão em `oferta_distribuicao`; as de rito automático da RCVM 160, em `oferta_resolucao_160`; as das plataformas de investimento participativo (icvm 588), em `oferta_plataforma_crowdfunding`, que não traz `numero_processo`. Os números de processo têm formatos diferentes (`RJ-1988-4140` contra `SRE/0001/2023`) e nenhum coincide entre as tabelas, então não dá para cruzá-las por `numero_processo`; confira o `rito_oferta` antes de somar as duas.
- **Sem chave em `oferta_distribuicao`.** `numero_processo` está nulo em 27.865 linhas (todas as `icvm 476`) e `numero_registro_oferta` em 28.586; há 70 grupos de linhas inteiramente iguais (154 linhas, 84 a mais), todos em `icvm 476`. Remova as duplicatas antes de contar ofertas.
- **Código do tipo de oferta e outras grafias mudam entre as tabelas.** `tipo_oferta` é `Primária`/`Secundária`/`Mista` em `oferta_distribuicao` e `PRIMARIA`/`SECUNDARIA`/`MISTA` em `oferta_resolucao_160`. `especie_ativo` e `forma_ativo` misturam maiúsculas e minúsculas (`Garantia Real` e `GARANTIA REAL`, `Nominativa` e `NOMINATIVA`, `QUIROGRAFÁRIA` e `QUIROGRAFARIA`).
- **`numero_emissao` é texto em `oferta_resolucao_160`**, com valores como `*` (2 linhas) e `49.111` ou `25.022.026` (números com ponto de milhar que não são número de emissão); em `oferta_distribuicao` é inteiro e nulo em 20.072 linhas.
- **Emissor sem identificação.** `nome_emissor` é nulo em 11.097 das 11.109 linhas `icvm 555` e `cnpj_emissor` em 11.105, além de 5.899 das `icvm 400 (com registro)`; nas ofertas `icvm 555` o emissor é o fundo e não consta. `cnpj_lider` é nulo em 13.749 linhas de `oferta_distribuicao` e em 9 de `oferta_resolucao_160`.
- **Valores e quantidades zerados ou absurdos.** Em `oferta_distribuicao`, `valor_total` é 0 em 3.545 linhas (3.495 `icvm 476`) e `quantidade_total` é 0 em 14.719, entre elas 11.108 das 11.109 `icvm 555`, que só trazem `valor_total`. Onze linhas têm `valor_total` acima de R$ 1 trilhão, com o valor `99999999999999` repetido, que parece preenchimento. Filtre antes de somar.
- **Datas fora do possível.** `data_encerramento_oferta` é `1899-12-30` em 37 linhas (data nula do Excel), `data_vencimento` anterior a 1950 em 32 e `data_emissao` é `2104-05-19` em 1. `data_deliberacao_aprovou_oferta` está em `DD/MM/AAAA`, as demais datas em `AAAA-MM-DD`.
- **Crowdfunding: situação, datas e valores pouco confiáveis.** `situacao_oferta` é `Iniciada` nas 2.626 linhas, inclusive nas 2.023 com `data_encerramento`; use a data, não a situação. `data_encerramento` é nula em 603 linhas, anterior a `data_inicio` em 1 e `data_referencia_oferta` e `data_encerramento` chegam a 2027-08-04. `valor_captado` é nulo em 833 linhas e maior que `valor_total` em 139 (por exemplo, R$ 300 milhões captados contra R$ 300 mil de valor total); `valor_total` é 0 em 3 linhas. `nome_lider` é nulo em 2.460 linhas (2.362 delas com `cnpj_lider` preenchido), `nome_valor_mobiliario` em 494 e `tokenizavel` em 775. `cnpj_ofertante` é igual a `cnpj_emissor` em todas as linhas.
- **Retrato completo, reenviado todo dia.** As ofertas em andamento mudam de situação (`status_requerimento`) entre cópias; reconverta antes de fechar um período. A coleta de 2026-11-14 veio com o ZIP vazio (22 bytes, sem arquivo dentro) e a seguinte voltou ao normal; o conversor pula o ZIP sem arquivos, com aviso, e não grava nem apaga Parquet, de modo que nesse caso o lake mantém a conversão anterior.
- **Dados pessoais.** `nome_ofertante` e `nome_vendedor` podem ser de pessoa física (há nomes de pessoas em `nome_vendedor`). O fetcher e o lake preservam o que a fonte publica.
- **CNPJ, CPF e CEP sem máscara.** `cnpj_emissor`, `cnpj_lider`, `cnpj_ofertante` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte).

## Exemplos

Valor total registrado e número de ofertas de rito automático por tipo de valor mobiliário, só das ofertas encerradas e com valor informado (tabela `oferta_resolucao_160`; não some com `oferta_distribuicao`).

```python
import duckdb

duckdb.sql("""
    SELECT valor_mobiliario,
           count(*) AS ofertas,
           round(sum(valor_total_registrado) / 1e9, 1) AS bilhoes_reais
    FROM read_parquet('lake/cvm/ofertas/oferta_distribuicao__oferta_resolucao_160.parquet')
    WHERE status_requerimento = 'Oferta Encerrada' AND valor_total_registrado > 0
    GROUP BY ALL
    ORDER BY bilhoes_reais DESC
    LIMIT 10
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/oferta-distrib
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/OFERTA/DISTRIB/
