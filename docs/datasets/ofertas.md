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
  lake: {estado: convertido, particoes: [], chave: [], colunas: 158}
  unidades_de_medida:
    Emissao: "código ou número de identificação (sem unidade)"
    Preco_Unitario: "moeda (R$)"
    Quantidade_No_Lote_Suplementar: "quantidade"
    Quantidade_Sem_Lote_Suplementar: "quantidade"
    Quantidade_Total: "quantidade"
    Valor_Total: "moeda (R$)"
    Nr_Fundos_Investimento: "quantidade"
    Qtd_Investidor_Estrangeiro: "quantidade"
    Nr_Pessoa_Fisica: "quantidade"
    Qtd_Cli_Investidor_Estrangeiro: "quantidade"
    QtD_Cli_Demais_Pessoa_Juridica: "quantidade"
    Qtd_Instit_Financ_Emissora_Partic_Consorcio: "quantidade"
    Nr_Outros: "quantidade"
    Qtd_Demais_Pessoa_Juridica: "quantidade"
    Qtd_Pessoa_Fisica: "quantidade"
    Qtd_Cli_Pessoa_Juridica_Ligada_Adm: "quantidade"
    Qdt_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio: "quantidade"
    Nr_Investidor_Estrangeiro: "quantidade"
    Nr_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio: "quantidade"
    Nr_Entidade_Previdencia_Privada: "quantidade"
    Qtd_Demais_Instit_Financ: "quantidade"
    Qtd_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio: "quantidade"
    Nr_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio: "quantidade"
    Qtd_Outros: "quantidade"
    Qtd_Entidade_Previdencia_Privada: "quantidade"
    Nr_Demais_Pessoa_Juridica: "quantidade"
    Nr_Instit_Financ_Emissora_Partic_Consorcio: "quantidade"
    Nr_Instit_Intermed_Partic_Consorcio_Distrib: "quantidade"
    Qtd_Clube_Investimento: "quantidade"
    Qtd_Instit_Intermed_Partic_Consorcio_Distrib: "quantidade"
    Nr_Clube_Investimento: "quantidade"
    Qtd_Cli_Pessoa_Juridica: "quantidade"
    Nr_Demais_Instit_Financ: "quantidade"
    Qtd_Fundos_Investimento: "quantidade"
    Qtd_Cli_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio: "quantidade"
    Qtd_Cli_Pessoa_Fisica: "quantidade"
    Nr_Companhia_Seguradora: "quantidade"
    Qtd_Companhia_Seguradora: "quantidade"
    Qtde_VM_Instit_Intermed_Partic_Consorcio_Distrib: "quantidade"
    Num_Invest_Entidade_Previdencia_Privada: "quantidade"
    Num_Invest_Investidor_Estrangeiro: "quantidade"
    Num_Invest_Demais_Pessoa_Juridica: "quantidade"
    Num_Invest_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio: "quantidade"
    Qtde_VM_Entidade_Previdencia_Privada: "quantidade"
    Qtde_VM_Pessoa_Natural: "quantidade"
    Num_Invest_Clube_Investimento: "quantidade"
    Num_Invest_Instit_Financ_Emissora_Partic_Consorcio: "quantidade"
    Qtde_VM_Fundos_Investimento: "quantidade"
    Qtde_VM_Demais_Instit_Financ: "quantidade"
    Qtde_VM_Clube_Investimento: "quantidade"
    Qtde_VM_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio: "quantidade"
    Num_Invest_Instit_Intermed_Partic_Consorcio_Distrib: "quantidade"
    Num_Invest_Fundos_Investimento: "quantidade"
    Num_Invest_Pessoa_Natural: "quantidade"
    Valor_Total_Registrado: "moeda (R$)"
    Qtde_VM_Instit_Financ_Emissora_Partic_Consorcio: "quantidade"
    Num_Invest_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio: "quantidade"
    Qtde_Total_Registrada: "quantidade"
    Numero_Requerimento: "código ou número de identificação (sem unidade)"
    Valor_Preco_Unitario: "moeda (R$)"
    Valor_Captado: "moeda (R$)"
    Numero_Investidores: "quantidade"
    Quantidade_Valor_Mobiliario: "quantidade"
    ID_Origem: "código ou número de identificação (sem unidade)"
    Qtde_VM_Demais_Pessoa_Juridica: "quantidade"
    Qdte_VM_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio: "quantidade"
    Qtde_VM_Investidor_Estrangeiro: "quantidade"
    Num_Invest_Demais_Instit_Financ: "quantidade"
    Qtde_VM_Companhia_Seguradora: "quantidade"
    Num_Invest_Companhia_Seguradora: "quantidade"
  dados_pessoais:
    - {coluna: Nome_Ofertante, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
    - {coluna: Nome_Vendedor, categoria: "nome de pessoa física (diretor, responsável ou representante)"}
  eras:
    - {desde: 2022-05, mudanca: "entram `Modalidade_Oferta`, `Data_Inicio_Oferta`, `Tipo_Societario_Emissor`, `Tipo_Fundo_Investimento`, `Ultimo_Comunicado` e `Data_Comunicado`; `Modalidade_Registro_Oferta` e `Modalidade_Dispensa_Oferta` viram `Modalidade_Registro` e `Modalidade_Dispensa_Registro` (segundo o portal)"}
    - {desde: 2023-10, mudanca: "as ofertas em rito automático (Resolução CVM 160, requeridas desde 2023-01) passam a ser publicadas no segundo CSV, `oferta_resolucao_160` (segundo o portal, desde 2023-10-27)"}
    - {desde: 2026-12, mudanca: "o ZIP passa a trazer um terceiro CSV, `oferta_plataforma_crowdfunding` (ofertas de plataformas de investimento participativo, ICVM 588); a cópia de 2026-12-08 ainda tinha dois CSV e a de 2026-12-10 já tinha os três"}
  revisado_em: 2026-12-14
  versao_fetcher: 0.6.2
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
| Colunas | 158 |
| Unidades de medida | `Emissao`: código ou número de identificação (sem unidade); `Preco_Unitario`: moeda (R$); `Quantidade_No_Lote_Suplementar`: quantidade; `Quantidade_Sem_Lote_Suplementar`: quantidade; `Quantidade_Total`: quantidade; `Valor_Total`: moeda (R$); `Nr_Fundos_Investimento`: quantidade; `Qtd_Investidor_Estrangeiro`: quantidade; `Nr_Pessoa_Fisica`: quantidade; `Qtd_Cli_Investidor_Estrangeiro`: quantidade; `QtD_Cli_Demais_Pessoa_Juridica`: quantidade; `Qtd_Instit_Financ_Emissora_Partic_Consorcio`: quantidade; `Nr_Outros`: quantidade; `Qtd_Demais_Pessoa_Juridica`: quantidade; `Qtd_Pessoa_Fisica`: quantidade; `Qtd_Cli_Pessoa_Juridica_Ligada_Adm`: quantidade; `Qdt_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio`: quantidade; `Nr_Investidor_Estrangeiro`: quantidade; `Nr_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio`: quantidade; `Nr_Entidade_Previdencia_Privada`: quantidade; `Qtd_Demais_Instit_Financ`: quantidade; `Qtd_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio`: quantidade; `Nr_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio`: quantidade; `Qtd_Outros`: quantidade; `Qtd_Entidade_Previdencia_Privada`: quantidade; `Nr_Demais_Pessoa_Juridica`: quantidade; `Nr_Instit_Financ_Emissora_Partic_Consorcio`: quantidade; `Nr_Instit_Intermed_Partic_Consorcio_Distrib`: quantidade; `Qtd_Clube_Investimento`: quantidade; `Qtd_Instit_Intermed_Partic_Consorcio_Distrib`: quantidade; `Nr_Clube_Investimento`: quantidade; `Qtd_Cli_Pessoa_Juridica`: quantidade; `Nr_Demais_Instit_Financ`: quantidade; `Qtd_Fundos_Investimento`: quantidade; `Qtd_Cli_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio`: quantidade; `Qtd_Cli_Pessoa_Fisica`: quantidade; `Nr_Companhia_Seguradora`: quantidade; `Qtd_Companhia_Seguradora`: quantidade; `Qtde_VM_Instit_Intermed_Partic_Consorcio_Distrib`: quantidade; `Num_Invest_Entidade_Previdencia_Privada`: quantidade; `Num_Invest_Investidor_Estrangeiro`: quantidade; `Num_Invest_Demais_Pessoa_Juridica`: quantidade; `Num_Invest_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio`: quantidade; `Qtde_VM_Entidade_Previdencia_Privada`: quantidade; `Qtde_VM_Pessoa_Natural`: quantidade; `Num_Invest_Clube_Investimento`: quantidade; `Num_Invest_Instit_Financ_Emissora_Partic_Consorcio`: quantidade; `Qtde_VM_Fundos_Investimento`: quantidade; `Qtde_VM_Demais_Instit_Financ`: quantidade; `Qtde_VM_Clube_Investimento`: quantidade; `Qtde_VM_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio`: quantidade; `Num_Invest_Instit_Intermed_Partic_Consorcio_Distrib`: quantidade; `Num_Invest_Fundos_Investimento`: quantidade; `Num_Invest_Pessoa_Natural`: quantidade; `Valor_Total_Registrado`: moeda (R$); `Qtde_VM_Instit_Financ_Emissora_Partic_Consorcio`: quantidade; `Num_Invest_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio`: quantidade; `Qtde_Total_Registrada`: quantidade; `Numero_Requerimento`: código ou número de identificação (sem unidade); `Valor_Preco_Unitario`: moeda (R$); `Valor_Captado`: moeda (R$); `Numero_Investidores`: quantidade; `Quantidade_Valor_Mobiliario`: quantidade; `ID_Origem`: código ou número de identificação (sem unidade); `Qtde_VM_Demais_Pessoa_Juridica`: quantidade; `Qdte_VM_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio`: quantidade; `Qtde_VM_Investidor_Estrangeiro`: quantidade; `Num_Invest_Demais_Instit_Financ`: quantidade; `Qtde_VM_Companhia_Seguradora`: quantidade; `Num_Invest_Companhia_Seguradora`: quantidade |
| Dados pessoais | `Nome_Ofertante` (nome de pessoa física (diretor, responsável ou representante)); `Nome_Vendedor` (nome de pessoa física (diretor, responsável ou representante)) |
| Eras | 2022-05: entram `Modalidade_Oferta`, `Data_Inicio_Oferta`, `Tipo_Societario_Emissor`, `Tipo_Fundo_Investimento`, `Ultimo_Comunicado` e `Data_Comunicado`; `Modalidade_Registro_Oferta` e `Modalidade_Dispensa_Oferta` viram `Modalidade_Registro` e `Modalidade_Dispensa_Registro` (segundo o portal); 2023-10: as ofertas em rito automático (Resolução CVM 160, requeridas desde 2023-01) passam a ser publicadas no segundo CSV, `oferta_resolucao_160` (segundo o portal, desde 2023-10-27); 2026-12: o ZIP passa a trazer um terceiro CSV, `oferta_plataforma_crowdfunding` (ofertas de plataformas de investimento participativo, ICVM 588); a cópia de 2026-12-08 ainda tinha dois CSV e a de 2026-12-10 já tinha os três |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 0.6.2 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/oferta-distrib). O arquivo fica no espelho público `https://dados.cvm.gov.br/dados/OFERTA/DISTRIB/DADOS/`.
- O catálogo do fetcher lista 1 arquivo: `oferta_distribuicao.zip`, que traz três CSV (`oferta_distribuicao.csv`, `oferta_resolucao_160.csv` e `oferta_plataforma_crowdfunding.csv`). Em 2026-12-14 conferimos os 3 arquivos Parquet de uma conversão local da cópia do ZIP de 2026-12-14 (cerca de 5,9 MB).
- **O arquivo veio vazio uma vez.** Na coleta de 2026-11-14 o ZIP tinha 22 bytes e nenhum arquivo dentro (só o registro de fim de arquivo; `Last-Modified` de 2026-11-14). As cópias de 2026-11-13 e 2026-11-16 e as seguintes, até a de 2026-12-08, têm 5,7 a 5,8 MB e dois CSV; a partir da cópia de 2026-12-10 o ZIP traz o terceiro CSV (`oferta_plataforma_crowdfunding.csv`, cerca de 1 MB descompactado) e tem 5,9 MB. A versão anterior desta página (revisada em 2026-11-16, versão 0.4.0 do fetcher) foi escrita a partir da cópia vazia e por isso dizia que o dataset não tinha conteúdo nem conversão.
- No bruto, o arquivo fica em `ofertas/oferta_distribuicao@AAAAMMDD.zip`; o carimbo é a data da coleta.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`, um por tabela) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos Parquet: as 158 colunas do lake constam no dicionário, mas só 2 das 18 exclusivas de `oferta_plataforma_crowdfunding` (`Classe` e `Especie`) têm descrição; as outras 16 vêm com o campo de descrição vazio. O dicionário corta em 50 caracteres os nomes de 10 colunas longas; a página usa o nome completo do cabeçalho do CSV.

## Conteúdo

- Unidade de análise: uma oferta pública de distribuição de valores mobiliários. O dataset junta três tabelas de **leiautes diferentes**, gravadas como Parquet separados (nome no lake: `oferta_distribuicao__<csv>.parquet`):

| Tabela | Linhas | Colunas | Chave candidata | O que é |
|---|---|---|---|---|
| `oferta_distribuicao` | 48.947 | 76 | não determinada | ofertas registradas ou dispensadas de registro (ICVM 400, ICVM 555, ICVM 476 encerradas e as de rito ordinário da RCVM 160) |
| `oferta_resolucao_160` | 15.510 | 71 | `Numero_Requerimento` ou `Numero_Processo` (cada uma única) | ofertas requeridas em rito automático (Resolução CVM 160) desde 2023 |
| `oferta_plataforma_crowdfunding` | 2.626 | 30 | `ID_Origem` (única) | ofertas de plataformas de investimento participativo (ICVM 588), dispensadas de registro |

- `oferta_distribuicao` e `oferta_resolucao_160` têm só 7 colunas em comum (`CNPJ_Emissor`, `CNPJ_Lider`, `Emissao`, `Nome_Emissor`, `Nome_Lider`, `Numero_Processo`, `Tipo_Oferta`). `oferta_plataforma_crowdfunding` repete 11 colunas de `oferta_distribuicao` (`CNPJ_Emissor`, `CNPJ_Lider`, `CNPJ_Ofertante`, `Modalidade_Oferta`, `Nome_Emissor`, `Nome_Lider`, `Nome_Ofertante`, `Quantidade_Total`, `Rito_Oferta`, `Serie`, `Valor_Total`) e 5 de `oferta_resolucao_160` (`CNPJ_Emissor`, `CNPJ_Lider`, `Data_Encerramento`, `Nome_Emissor`, `Nome_Lider`); quatro colunas estão nas três tabelas (`CNPJ_Emissor`, `CNPJ_Lider`, `Nome_Emissor`, `Nome_Lider`). Há 62 colunas só de `oferta_distribuicao`, 63 só de `oferta_resolucao_160` e 18 só de `oferta_plataforma_crowdfunding`. Somam-se 158 colunas no dataset (`Oferta_Inicial` e `Oferta_inicial` são colunas distintas, uma em cada tabela).
- Sem partição: o ZIP é um retrato completo reenviado todo dia, com todas as ofertas.
- `oferta_distribuicao` por rito (`Rito_Oferta`): `ICVM 476` 27.865 linhas (esforços restritos, encerradas; `Data_Inicio_Oferta` de 2008-06 a 2022-12), `ICVM 555 (com registro automático)` 11.109 (registro de 2005-04 a 2022-12), `ICVM 400 (com registro)` 9.183 (registro de 1989-01 a 2023-05), `ICVM 400 (dispensada de registro)` 672 e `RCVM 160 (rito ordinário)` 118 (registro de 2023-04 a 2026-06). Segundo o portal, as de esforços restritos entram só quando encerradas desde 2022-01-01.
- `oferta_resolucao_160`: todas as linhas têm `Rito_Requerimento` igual a `Automático`; as datas de requerimento e de registro vão de 2023-01-04 a 2026-12-13; 13.374 ofertas estão encerradas (`Oferta Encerrada`) e 15.438 têm data de registro.
- `oferta_plataforma_crowdfunding`: todas as linhas são de oferta dispensada de registro pela ICVM 588 (`Rito_Oferta` e `ICVM` iguais a `ICVM 588`, `Modalidade_Oferta` `Dispensada de Registro`, `Modalidade_Dispensa` `Automática`, `Dispensada_Registro` `Sim`), com `Sistema_Origem` `SER` e `Situacao_Oferta` `Iniciada`. O início das ofertas (`Data_Inicio`) vai de 2016-10-28 a 2026-12-09 (721 em 2026, 901 em 2025, 461 em 2024 e 88 a 133 por ano de 2019 a 2023); são 709 emissores e 88 plataformas eletrônicas (`Plataforma_Eletronica`). `Valor_Captado` soma R$ 6,0 bilhões nas 1.787 linhas com valor maior que zero.
- Cobertura: a data mais antiga é a abertura de processo de 1988-12-14 (`Data_Abertura_Processo`) e o primeiro registro é de 1989-01-10. O catálogo do fetcher cita 2000 como início; a conferência contra os dados mostra que a fonte começa antes.

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, conferidas contra os cabeçalhos dos dois Parquet do lake. O tipo é o gravado no lake (texto, inteiro ou decimal); os nomes de coluna são os do cabeçalho do CSV, sem normalização. A coluna Período mostra `todo` porque o dataset não tem partição. Colunas que não existem nas duas tabelas dizem em qual aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `Atualizacao_Monetaria` | `Atualizacao_Monetaria` | texto | Atualização Monetária (só em: `oferta_distribuicao`) | — | todo |
| `Classe_Ativo` | `Classe_Ativo` | texto | Classe do ativo (valor mobiliário) objeto da oferta (só em: `oferta_distribuicao`) | `Não Aplicável`, `Sênior`, `Subordinada`, `Subordinada Mezanino`, `Outros`, `A`, `B` | todo |
| `CNPJ_Emissor` | `CNPJ_Emissor` | texto | CNPJ do emissor | — | todo |
| `CNPJ_Lider` | `CNPJ_Lider` | texto | CNPJ do Líder | — | todo |
| `CNPJ_Ofertante` | `CNPJ_Ofertante` | texto | CNPJ do Ofertante (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | — | todo |
| `Data_Abertura_Processo` | `Data_Abertura_Processo` | texto (data AAAA-MM-DD) | Data de Abertura do Processo Administrativo (só em: `oferta_distribuicao`) | — | todo |
| `Data_Dispensa_Oferta` | `Data_Dispensa_Oferta` | texto (data AAAA-MM-DD) | Data em que foi concedido o pedido de dispensa de registro da oferta (só em: `oferta_distribuicao`) | — | todo |
| `Data_Emissao` | `Data_Emissao` | texto (data AAAA-MM-DD) | Data de Emissão (só em: `oferta_distribuicao`) | — | todo |
| `Data_Encerramento_Oferta` | `Data_Encerramento_Oferta` | texto (data AAAA-MM-DD) | Data em que a oferta foi encerrada (só em: `oferta_distribuicao`) | — | todo |
| `Data_Protocolo` | `Data_Protocolo` | texto (data AAAA-MM-DD) | Data de Protocolo (só em: `oferta_distribuicao`) | — | todo |
| `Data_Registro_Oferta` | `Data_Registro_Oferta` | texto (data AAAA-MM-DD) | Data em que foi concedido o pedido de registro da oferta (só em: `oferta_distribuicao`) | — | todo |
| `Data_Vencimento` | `Data_Vencimento` | texto (data AAAA-MM-DD) | Data de Vencimento (só em: `oferta_distribuicao`) | — | todo |
| `Emissao` | `Emissao` | inteiro em `oferta_distribuicao`; texto em `oferta_resolucao_160` | Número da Emissão | código ou número de identificação (sem unidade) | todo |
| `Especie_Ativo` | `Especie_Ativo` | texto | Espécie do ativo (valor mobiliário) objeto da oferta (só em: `oferta_distribuicao`) | — | todo |
| `Forma_Ativo` | `Forma_Ativo` | texto | Forma do ativo (valor mobiliário) objeto da oferta (só em: `oferta_distribuicao`) | — | todo |
| `Juros` | `Juros` | texto | Juros (só em: `oferta_distribuicao`) | — | todo |
| `Nome_Emissor` | `Nome_Emissor` | texto | Nome do Emissor | — | todo |
| `Nome_Lider` | `Nome_Lider` | texto | Nome do Líder | — | todo |
| `Nome_Ofertante` | `Nome_Ofertante` | texto | Nome do Ofertante (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | — | todo |
| `Nome_Vendedor` | `Nome_Vendedor` | texto | Nome do Vendedor (só em: `oferta_distribuicao`) | — | todo |
| `Numero_Processo` | `Numero_Processo` | texto | Número do Processo Administrativo | — | todo |
| `Numero_Registro_Oferta` | `Numero_Registro_Oferta` | texto | Número de Registro da Oferta (só em: `oferta_distribuicao`) | — | todo |
| `Oferta_Incentivo_Fiscal` | `Oferta_Incentivo_Fiscal` | texto | Indica se a oferta é elegível ao incentivo previsto na Lei nº 12.431/11 (só em: `oferta_distribuicao`) | `S`, `N` | todo |
| `Oferta_Inicial` | `Oferta_Inicial` | texto | Indica se é uma oferta inicial (IPO) (só em: `oferta_distribuicao`) | `S`, `N` | todo |
| `Oferta_Regime_Fiduciario` | `Oferta_Regime_Fiduciario` | texto | Indica se os créditos que lastream a emissão dos ativos (valores mobiliários) objeto da oferta contam com regime fiduciário (só em: `oferta_distribuicao`) | `S`, `N` | todo |
| `Preco_Unitario` | `Preco_Unitario` | decimal | Preço Unitário (só em: `oferta_distribuicao`) | moeda (R$) | todo |
| `Projeto_Audiovisual` | `Projeto_Audiovisual` | texto | Projeto Audiovisual (só em: `oferta_distribuicao`) | — | todo |
| `Quantidade_No_Lote_Suplementar` | `Quantidade_No_Lote_Suplementar` | inteiro | Quantidade no Lote Suplementar (só em: `oferta_distribuicao`) | quantidade | todo |
| `Quantidade_Sem_Lote_Suplementar` | `Quantidade_Sem_Lote_Suplementar` | inteiro | Quantidade sem Lote Suplementar (só em: `oferta_distribuicao`) | quantidade | todo |
| `Quantidade_Total` | `Quantidade_Total` | decimal em `oferta_distribuicao`; inteiro em `oferta_plataforma_crowdfunding` | Quantidade Total (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | quantidade | todo |
| `Rito_Oferta` | `Rito_Oferta` | texto | Rito seguido para a realização da oferta (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | `ICVM 476`, `ICVM 555 (com registro automático)`, `ICVM 400 (com registro)`, `ICVM 400 (dispensada de registro)`, `RCVM 160 (rito ordinário)` em `oferta_distribuicao`; `ICVM 588` em `oferta_plataforma_crowdfunding` | todo |
| `Serie` | `Serie` | texto | Número da Série (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | — | todo |
| `Tipo_Ativo` | `Tipo_Ativo` | texto | Tipo de Ativo (Valor Mobiliário) (só em: `oferta_distribuicao`) | — | todo |
| `Tipo_Componente_Oferta_Mista` | `Tipo_Componente_Oferta_Mista` | texto | Tipo do componente de uma oferta mista (só em: `oferta_distribuicao`) | `Primária`, `Secundária` | todo |
| `Tipo_Oferta` | `Tipo_Oferta` | texto | Tipo da Oferta: se primária, secundária ou mista | `Primária`, `Secundária`, `Mista` em `oferta_distribuicao`; `PRIMARIA`, `SECUNDARIA`, `MISTA` em `oferta_resolucao_160` | todo |
| `Valor_Total` | `Valor_Total` | decimal | Valor Total (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | moeda (R$) | todo |
| `Nr_Fundos_Investimento` | `Nr_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr fundos investimento (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Investidor_Estrangeiro` | `Qtd_Investidor_Estrangeiro` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd investidor estrangeiro (só em: `oferta_distribuicao`) | quantidade | todo |
| `Data_Inicio_Oferta` | `Data_Inicio_Oferta` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio oferta (só em: `oferta_distribuicao`) | — | todo |
| `Nr_Pessoa_Fisica` | `Nr_Pessoa_Fisica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr pessoa fisica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Cli_Investidor_Estrangeiro` | `Qtd_Cli_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli investidor estrangeiro (só em: `oferta_distribuicao`) | quantidade | todo |
| `QtD_Cli_Demais_Pessoa_Juridica` | `QtD_Cli_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli demais pessoa juridica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Instit_Financ_Emissora_Partic_Consorcio` | `Qtd_Instit_Financ_Emissora_Partic_Consorcio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd instit financ emissora partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Modalidade_Oferta` | `Modalidade_Oferta` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade oferta (só em: `oferta_distribuicao` e `oferta_plataforma_crowdfunding`) | `Registrada`, `Dispensada de Registro` em `oferta_distribuicao`; só `Dispensada de Registro` em `oferta_plataforma_crowdfunding` | todo |
| `Nr_Outros` | `Nr_Outros` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr outros (só em: `oferta_distribuicao`) | quantidade | todo |
| `Tipo_Fundo_Investimento` | `Tipo_Fundo_Investimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo fundo investimento (só em: `oferta_distribuicao`) | — | todo |
| `Qtd_Demais_Pessoa_Juridica` | `Qtd_Demais_Pessoa_Juridica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd demais pessoa juridica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Pessoa_Fisica` | `Qtd_Pessoa_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd pessoa fisica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Ultimo_Comunicado` | `Ultimo_Comunicado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: ultimo comunicado (só em: `oferta_distribuicao`) | só `Comunicado de Encerramento` | todo |
| `Qtd_Cli_Pessoa_Juridica_Ligada_Adm` | `Qtd_Cli_Pessoa_Juridica_Ligada_Adm` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli pessoa juridica ligada adm (só em: `oferta_distribuicao`) | quantidade | todo |
| `Modalidade_Registro` | `Modalidade_Registro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade registro (só em: `oferta_distribuicao`) | `Automático`, `Concedido` | todo |
| `Qdt_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | `Qdt_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qdt soc adm emp prop demais pess jurid emiss partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Investidor_Estrangeiro` | `Nr_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr investidor estrangeiro (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | `Nr_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr soc adm emp prop demais pess jurid emiss partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Entidade_Previdencia_Privada` | `Nr_Entidade_Previdencia_Privada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr entidade previdencia privada (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Demais_Instit_Financ` | `Qtd_Demais_Instit_Financ` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd demais instit financ (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | `Qtd_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd demais pessoa juridica emissora partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | `Nr_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr demais pessoa juridica emissora partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Outros` | `Qtd_Outros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd outros (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Entidade_Previdencia_Privada` | `Qtd_Entidade_Previdencia_Privada` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd entidade previdencia privada (só em: `oferta_distribuicao`) | quantidade | todo |
| `Tipo_Societario_Emissor` | `Tipo_Societario_Emissor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo societario emissor (só em: `oferta_distribuicao`) | `Fundo de Investimento`, `Sociedade Anônima de Capital Aberto`, `Sociedade Anônima de Capital Fechado`, `Sociedade de Responsabilidade Limitada` | todo |
| `Modalidade_Dispensa_Registro` | `Modalidade_Dispensa_Registro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade dispensa registro (só em: `oferta_distribuicao`) | `Automática`, `Concedida` | todo |
| `Data_Comunicado` | `Data_Comunicado` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data comunicado (só em: `oferta_distribuicao`) | — | todo |
| `Nr_Demais_Pessoa_Juridica` | `Nr_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr demais pessoa juridica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Instit_Financ_Emissora_Partic_Consorcio` | `Nr_Instit_Financ_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr instit financ emissora partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Instit_Intermed_Partic_Consorcio_Distrib` | `Nr_Instit_Intermed_Partic_Consorcio_Distrib` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr instit intermed partic consorcio distrib (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Clube_Investimento` | `Qtd_Clube_Investimento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd clube investimento (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Instit_Intermed_Partic_Consorcio_Distrib` | `Qtd_Instit_Intermed_Partic_Consorcio_Distrib` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd instit intermed partic consorcio distrib (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Clube_Investimento` | `Nr_Clube_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr clube investimento (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Cli_Pessoa_Juridica` | `Qtd_Cli_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli pessoa juridica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Demais_Instit_Financ` | `Nr_Demais_Instit_Financ` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr demais instit financ (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Fundos_Investimento` | `Qtd_Fundos_Investimento` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd fundos investimento (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Cli_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | `Qtd_Cli_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli soc adm emp prop demais pess jurid emiss partic consorcio (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Cli_Pessoa_Fisica` | `Qtd_Cli_Pessoa_Fisica` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd cli pessoa fisica (só em: `oferta_distribuicao`) | quantidade | todo |
| `Nr_Companhia_Seguradora` | `Nr_Companhia_Seguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: nr companhia seguradora (só em: `oferta_distribuicao`) | quantidade | todo |
| `Qtd_Companhia_Seguradora` | `Qtd_Companhia_Seguradora` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: qtd companhia seguradora (só em: `oferta_distribuicao`) | quantidade | todo |
| `Custodiante` | `Custodiante` | texto | Nome do Custodiante (só em: `oferta_resolucao_160`) | — | todo |
| `Escriturador` | `Escriturador` | texto | Escriturador (só em: `oferta_resolucao_160`) | — | todo |
| `Gestor` | `Gestor` | texto | Nome do Gestor (só em: `oferta_resolucao_160`) | — | todo |
| `Oferta_inicial` | `Oferta_inicial` | texto | Indica se é uma oferta inicial (IPO) (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Publico_alvo` | `Publico_alvo` | texto | Público-alvo (só em: `oferta_resolucao_160`) | `Profissional`, `Qualificado`, `Público Geral` | todo |
| `Valor_Mobiliario` | `Valor_Mobiliario` | texto | Valor mobiliário (só em: `oferta_resolucao_160`) | — | todo |
| `Qtde_VM_Instit_Intermed_Partic_Consorcio_Distrib` | `Qtde_VM_Instit_Intermed_Partic_Consorcio_Distrib` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm instit intermed partic consorcio distrib (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Num_Invest_Entidade_Previdencia_Privada` | `Num_Invest_Entidade_Previdencia_Privada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest entidade previdencia privada (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Data_deliberacao_aprovou_oferta` | `Data_deliberacao_aprovou_oferta` | texto (data DD/MM/AAAA) | Sem descrição no dicionário da CVM; pelo nome da coluna: data deliberacao aprovou oferta (só em: `oferta_resolucao_160`) | — | todo |
| `Rito_Requerimento` | `Rito_Requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: rito requerimento (só em: `oferta_resolucao_160`) | só `Automático` | todo |
| `Num_Invest_Investidor_Estrangeiro` | `Num_Invest_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest investidor estrangeiro (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Identificacao_devedores_coobrigados` | `Identificacao_devedores_coobrigados` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: identificacao devedores coobrigados (só em: `oferta_resolucao_160`) | — | todo |
| `Num_Invest_Demais_Pessoa_Juridica` | `Num_Invest_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest demais pessoa juridica (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Tipo_lastro` | `Tipo_lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo lastro (só em: `oferta_resolucao_160`) | `Pulverizado`, `Concentrado` | todo |
| `Num_Invest_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | `Num_Invest_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest demais pessoa juridica emissora partic consorcio (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Entidade_Previdencia_Privada` | `Qtde_VM_Entidade_Previdencia_Privada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm entidade previdencia privada (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Pessoa_Natural` | `Qtde_VM_Pessoa_Natural` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm pessoa natural (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Endereco_emissor_rede_mundial_computadores` | `Endereco_emissor_rede_mundial_computadores` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: endereco emissor rede mundial computadores (só em: `oferta_resolucao_160`) | — | todo |
| `Destinacao_recursos` | `Destinacao_recursos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: destinacao recursos (só em: `oferta_resolucao_160`) | — | todo |
| `Num_Invest_Clube_Investimento` | `Num_Invest_Clube_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest clube investimento (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Num_Invest_Instit_Financ_Emissora_Partic_Consorcio` | `Num_Invest_Instit_Financ_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest instit financ emissora partic consorcio (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Fundos_Investimento` | `Qtde_VM_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm fundos investimento (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Demais_Instit_Financ` | `Qtde_VM_Demais_Instit_Financ` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm demais instit financ (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Bookbuilding` | `Bookbuilding` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: bookbuilding (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Qtde_VM_Clube_Investimento` | `Qtde_VM_Clube_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm clube investimento (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | `Qtde_VM_Demais_Pessoa_Juridica_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm demais pessoa juridica emissora partic consorcio (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Data_Encerramento` | `Data_Encerramento` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data encerramento (só em: `oferta_resolucao_160` e `oferta_plataforma_crowdfunding`) | — | todo |
| `Regime_fiduciario` | `Regime_fiduciario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: regime fiduciario (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Num_Invest_Instit_Intermed_Partic_Consorcio_Distrib` | `Num_Invest_Instit_Intermed_Partic_Consorcio_Distrib` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest instit intermed partic consorcio distrib (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Titulo_incentivado` | `Titulo_incentivado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo incentivado (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Tipo_requerimento` | `Tipo_requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo requerimento (só em: `oferta_resolucao_160`) | — | todo |
| `Possibilidade_revolvencia` | `Possibilidade_revolvencia` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: possibilidade revolvencia (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Num_Invest_Fundos_Investimento` | `Num_Invest_Fundos_Investimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest fundos investimento (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Status_Requerimento` | `Status_Requerimento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: status requerimento (só em: `oferta_resolucao_160`) | `Oferta Encerrada`, `Registro Concedido`, `Registro Caducado`, `Oferta Revogada`, `Aguardando Bookbuilding`, `Requerimento Expirado`, `Oferta Suspensa` | todo |
| `Agente_fiduciario` | `Agente_fiduciario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: agente fiduciario (só em: `oferta_resolucao_160`) | — | todo |
| `Descricao_garantias` | `Descricao_garantias` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao garantias (só em: `oferta_resolucao_160`) | — | todo |
| `Data_Registro` | `Data_Registro` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data registro (só em: `oferta_resolucao_160`) | — | todo |
| `Descricao_lastro` | `Descricao_lastro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao lastro (só em: `oferta_resolucao_160`) | — | todo |
| `Num_Invest_Pessoa_Natural` | `Num_Invest_Pessoa_Natural` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest pessoa natural (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Valor_Total_Registrado` | `Valor_Total_Registrado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total registrado (só em: `oferta_resolucao_160`) | moeda (R$) | todo |
| `Avaliador_Risco` | `Avaliador_Risco` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: avaliador risco (só em: `oferta_resolucao_160`) | — | todo |
| `Qtde_VM_Instit_Financ_Emissora_Partic_Consorcio` | `Qtde_VM_Instit_Financ_Emissora_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm instit financ emissora partic consorcio (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Num_Invest_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | `Num_Invest_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest soc adm emp prop demais pess jurid emiss partic consorcio (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Administrador` | `Administrador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: administrador (só em: `oferta_resolucao_160`) | — | todo |
| `Reabertura_serie` | `Reabertura_serie` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: reabertura serie (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Ativos_alvo` | `Ativos_alvo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: ativos alvo (só em: `oferta_resolucao_160`) | — | todo |
| `Qtde_Total_Registrada` | `Qtde_Total_Registrada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde total registrada (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Numero_Requerimento` | `Numero_Requerimento` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero requerimento (só em: `oferta_resolucao_160`) | código ou número de identificação (sem unidade) | todo |
| `Processo_SEI` | `Processo_SEI` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: processo sei (só em: `oferta_resolucao_160`); vazia em todas as linhas | — | todo |
| `Qtde_VM_Demais_Pessoa_Juridica` | `Qtde_VM_Demais_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm demais pessoa juridica (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qdte_VM_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | `Qdte_VM_Soc_Adm_Emp_Prop_Demais_Pess_Jurid_Emiss_Partic_Consorcio` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qdte vm soc adm emp prop demais pess jurid emiss partic consorcio (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Investidor_Estrangeiro` | `Qtde_VM_Investidor_Estrangeiro` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm investidor estrangeiro (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Oferta_vasos_comunicantes` | `Oferta_vasos_comunicantes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: oferta vasos comunicantes (só em: `oferta_resolucao_160`) | só `S` | todo |
| `Num_Invest_Demais_Instit_Financ` | `Num_Invest_Demais_Instit_Financ` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest demais instit financ (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Qtde_VM_Companhia_Seguradora` | `Qtde_VM_Companhia_Seguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: qtde vm companhia seguradora (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Data_requerimento` | `Data_requerimento` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data requerimento (só em: `oferta_resolucao_160`) | — | todo |
| `Mercado_negociacao` | `Mercado_negociacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado negociacao (só em: `oferta_resolucao_160`) | — | todo |
| `FIDC_nao_padronizado` | `FIDC_nao_padronizado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: fidc nao padronizado (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Titulo_padronizado` | `Titulo_padronizado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo padronizado (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Regime_distribuicao` | `Regime_distribuicao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: regime distribuicao (só em: `oferta_resolucao_160`) | `Melhores Esforços`, `Garantia Firme de Colocação`, `Misto`, `Garantia Firme de Liquidação` | todo |
| `Grupo_Coordenador` | `Grupo_Coordenador` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: grupo coordenador (só em: `oferta_resolucao_160`) | `COORDENADOR PLENO`, `ADMINISTRADOR DE CARTEIRA`, `SECURITIZADORA` | todo |
| `Tipo_societario` | `Tipo_societario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo societario (só em: `oferta_resolucao_160`) | `SA capital fechado`, `Limitada` | todo |
| `Num_Invest_Companhia_Seguradora` | `Num_Invest_Companhia_Seguradora` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: num invest companhia seguradora (só em: `oferta_resolucao_160`) | quantidade | todo |
| `Titulo_classificado_como_sustentavel` | `Titulo_classificado_como_sustentavel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo classificado como sustentavel (só em: `oferta_resolucao_160`) | `S`, `N` | todo |
| `Classe` | `Classe` | texto | Classe (só em: `oferta_plataforma_crowdfunding`) | `N/A`, `Não Aplicável`, `Outros` | todo |
| `Especie` | `Especie` | texto | Espécie (só em: `oferta_plataforma_crowdfunding`) | `N/A`, `SEM PREFERÊNCIA`, `GARANTIA REAL` | todo |
| `Data_Inicio` | `Data_Inicio` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio (só em: `oferta_plataforma_crowdfunding`) | — | todo |
| `Data_Referencia_Oferta` | `Data_Referencia_Oferta` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data referencia oferta (só em: `oferta_plataforma_crowdfunding`) | — | todo |
| `Data_Ultima_Atualizacao` | `Data_Ultima_Atualizacao` | texto (data AAAA-MM-DD) | Sem descrição no dicionário da CVM; pelo nome da coluna: data ultima atualizacao (só em: `oferta_plataforma_crowdfunding`) | — | todo |
| `Dispensada_Registro` | `Dispensada_Registro` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: dispensada registro (só em: `oferta_plataforma_crowdfunding`) | só `Sim` | todo |
| `ICVM` | `ICVM` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: icvm (só em: `oferta_plataforma_crowdfunding`) | só `ICVM 588` | todo |
| `ID_Origem` | `ID_Origem` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: id origem (só em: `oferta_plataforma_crowdfunding`) | código ou número de identificação (sem unidade) | todo |
| `Modalidade_Dispensa` | `Modalidade_Dispensa` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: modalidade dispensa (só em: `oferta_plataforma_crowdfunding`) | só `Automática` | todo |
| `Nome_Valor_Mobiliario` | `Nome_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome valor mobiliario (só em: `oferta_plataforma_crowdfunding`) | — | todo |
| `Numero_Investidores` | `Numero_Investidores` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: numero investidores (só em: `oferta_plataforma_crowdfunding`) | quantidade | todo |
| `Plataforma_Eletronica` | `Plataforma_Eletronica` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: plataforma eletronica (só em: `oferta_plataforma_crowdfunding`) | — | todo |
| `Quantidade_Valor_Mobiliario` | `Quantidade_Valor_Mobiliario` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade valor mobiliario (só em: `oferta_plataforma_crowdfunding`) | quantidade | todo |
| `Sistema_Origem` | `Sistema_Origem` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sistema origem (só em: `oferta_plataforma_crowdfunding`) | só `SER` | todo |
| `Situacao_Oferta` | `Situacao_Oferta` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: situacao oferta (só em: `oferta_plataforma_crowdfunding`) | só `Iniciada` | todo |
| `Tokenizavel` | `Tokenizavel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tokenizavel (só em: `oferta_plataforma_crowdfunding`) | `S`, `N` | todo |
| `Valor_Captado` | `Valor_Captado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor captado (só em: `oferta_plataforma_crowdfunding`) | moeda (R$) | todo |
| `Valor_Preco_Unitario` | `Valor_Preco_Unitario` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco unitario (só em: `oferta_plataforma_crowdfunding`) | moeda (R$) | todo |

## No lake

- Dataset `cvm/ofertas`, sem partição; um arquivo Parquet por CSV: `oferta_distribuicao__oferta_distribuicao.parquet` (48.947 linhas, 76 colunas), `oferta_distribuicao__oferta_resolucao_160.parquet` (15.510 linhas, 71 colunas) e `oferta_distribuicao__oferta_plataforma_crowdfunding.parquet` (2.626 linhas, 30 colunas). As tabelas têm colunas diferentes (veja Conteúdo), de modo que o esquema do dataset é a união delas: 158 colunas.
- O conversor lê o CSV (separador `;`, UTF-8 e, se falhar, ISO-8859-1), mantém os nomes de coluna do arquivo e **infere** os tipos: inteiros viram `int64`, números com decimais `double` e o resto texto. As datas ficam como texto `AAAA-MM-DD`, exceto `Data_deliberacao_aprovou_oferta` (`DD/MM/AAAA`).
- Os tipos inferidos variam por tabela: `Emissao` é inteiro em `oferta_distribuicao` e texto em `oferta_resolucao_160`; `Quantidade_Total` é decimal em `oferta_distribuicao` e inteira em `oferta_plataforma_crowdfunding`; as colunas de contagem de investidores e de quantidade são inteiras ou decimais conforme os valores do arquivo (`Qtd_*` de `oferta_distribuicao` são em geral decimais, `Qtde_VM_*` de `oferta_resolucao_160` são inteiras). Colunas de CNPJ, CPF, CEP, DDD e telefone saem sempre como texto.
- Não há chave única para o dataset: `oferta_resolucao_160` tem `Numero_Requerimento` e `Numero_Processo` únicos; `oferta_distribuicao` não tem coluna única (veja Cuidados de uso).
- `Processo_SEI` (em `oferta_resolucao_160`) é lida como texto e está nula nas 15.510 linhas.

## Cuidados de uso

Conferido em 2026-12-14, com os três Parquet de uma conversão local do ZIP de 2026-12-14 e o código do fetcher posterior à versão 0.6.2 (uma conversão feita antes de o ZIP trazer o terceiro CSV não tem a tabela `oferta_plataforma_crowdfunding`; reconverta).

- **Três tabelas de leiautes distintos no mesmo dataset.** `oferta_distribuicao` (76 colunas), `oferta_resolucao_160` (71) e `oferta_plataforma_crowdfunding` (30) compartilham poucas colunas (7 entre as duas primeiras; quatro estão nas três). Leia cada Parquet separadamente: empilhá-los deixa nulas as colunas exclusivas de cada uma nas linhas das outras. O mesmo conceito tem nomes diferentes nas duas tabelas: `Data_Registro_Oferta` e `Data_Registro`, `Data_Encerramento_Oferta` e `Data_Encerramento`, `Valor_Total` e `Valor_Total_Registrado`, `Quantidade_Total` e `Qtde_Total_Registrada`, `Oferta_Inicial` e `Oferta_inicial`.
- **Três regimes, sem chave comum.** Ofertas ICVM e as de rito ordinário da RCVM 160 estão em `oferta_distribuicao`; as de rito automático da RCVM 160, em `oferta_resolucao_160`; as das plataformas de investimento participativo (ICVM 588), em `oferta_plataforma_crowdfunding`, que não traz `Numero_Processo`. Os números de processo têm formatos diferentes (`RJ-1988-4140` contra `SRE/0001/2023`) e nenhum coincide entre as tabelas, então não dá para cruzá-las por `Numero_Processo`; confira o `Rito_Oferta` antes de somar as duas.
- **Sem chave em `oferta_distribuicao`.** `Numero_Processo` está nulo em 27.865 linhas (todas as `ICVM 476`) e `Numero_Registro_Oferta` em 28.586; há 70 grupos de linhas inteiramente iguais (154 linhas, 84 a mais), todos em `ICVM 476`. Remova as duplicatas antes de contar ofertas.
- **Código do tipo de oferta e outras grafias mudam entre as tabelas.** `Tipo_Oferta` é `Primária`/`Secundária`/`Mista` em `oferta_distribuicao` e `PRIMARIA`/`SECUNDARIA`/`MISTA` em `oferta_resolucao_160`. `Especie_Ativo` e `Forma_Ativo` misturam maiúsculas e minúsculas (`Garantia Real` e `GARANTIA REAL`, `Nominativa` e `NOMINATIVA`, `QUIROGRAFÁRIA` e `QUIROGRAFARIA`).
- **`Emissao` é texto em `oferta_resolucao_160`**, com valores como `*` (2 linhas) e `49.111` ou `25.022.026` (números com ponto de milhar que não são número de emissão); em `oferta_distribuicao` é inteiro e nulo em 20.072 linhas.
- **Emissor sem identificação.** `Nome_Emissor` é nulo em 11.097 das 11.109 linhas `ICVM 555` e `CNPJ_Emissor` em 11.105, além de 5.899 das `ICVM 400 (com registro)`; nas ofertas `ICVM 555` o emissor é o fundo e não consta. `CNPJ_Lider` é nulo em 13.749 linhas de `oferta_distribuicao` e em 9 de `oferta_resolucao_160`.
- **Valores e quantidades zerados ou absurdos.** Em `oferta_distribuicao`, `Valor_Total` é 0 em 3.545 linhas (3.495 `ICVM 476`) e `Quantidade_Total` é 0 em 14.719, entre elas 11.108 das 11.109 `ICVM 555`, que só trazem `Valor_Total`. Onze linhas têm `Valor_Total` acima de R$ 1 trilhão, com o valor `99999999999999` repetido, que parece preenchimento. Filtre antes de somar.
- **Datas fora do possível.** `Data_Encerramento_Oferta` é `1899-12-30` em 37 linhas (data nula do Excel), `Data_Vencimento` anterior a 1950 em 32 e `Data_Emissao` é `2104-05-19` em 1. `Data_deliberacao_aprovou_oferta` está em `DD/MM/AAAA`, as demais datas em `AAAA-MM-DD`.
- **Crowdfunding: situação, datas e valores pouco confiáveis.** `Situacao_Oferta` é `Iniciada` nas 2.626 linhas, inclusive nas 2.023 com `Data_Encerramento`; use a data, não a situação. `Data_Encerramento` é nula em 603 linhas, anterior a `Data_Inicio` em 1 e `Data_Referencia_Oferta` e `Data_Encerramento` chegam a 2027-08-04. `Valor_Captado` é nulo em 833 linhas e maior que `Valor_Total` em 139 (por exemplo, R$ 300 milhões captados contra R$ 300 mil de valor total); `Valor_Total` é 0 em 3 linhas. `Nome_Lider` é nulo em 2.460 linhas (2.362 delas com `CNPJ_Lider` preenchido), `Nome_Valor_Mobiliario` em 494 e `Tokenizavel` em 775. `CNPJ_Ofertante` é igual a `CNPJ_Emissor` em todas as linhas.
- **Retrato completo, reenviado todo dia.** As ofertas em andamento mudam de situação (`Status_Requerimento`) entre cópias; reconverta antes de fechar um período. A coleta de 2026-11-14 veio com o ZIP vazio (22 bytes, sem arquivo dentro) e a seguinte voltou ao normal; o conversor pula o ZIP sem arquivos, com aviso, e não grava nem apaga Parquet, de modo que nesse caso o lake mantém a conversão anterior.
- **Dados pessoais.** `Nome_Ofertante` e `Nome_Vendedor` podem ser de pessoa física (há nomes de pessoas em `Nome_Vendedor`). O fetcher e o lake preservam o que a fonte publica.

## Exemplos

Valor total registrado e número de ofertas de rito automático por tipo de valor mobiliário, só das ofertas encerradas e com valor informado (tabela `oferta_resolucao_160`; não some com `oferta_distribuicao`).

```python
import duckdb

duckdb.sql("""
    SELECT Valor_Mobiliario,
           count(*) AS ofertas,
           round(sum(Valor_Total_Registrado) / 1e9, 1) AS bilhoes_reais
    FROM read_parquet('lake/cvm/ofertas/oferta_distribuicao__oferta_resolucao_160.parquet')
    WHERE Status_Requerimento = 'Oferta Encerrada' AND Valor_Total_Registrado > 0
    GROUP BY ALL
    ORDER BY bilhoes_reais DESC
    LIMIT 10
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/oferta-distrib
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/OFERTA/DISTRIB/
