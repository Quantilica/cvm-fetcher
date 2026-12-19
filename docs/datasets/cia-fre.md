---
dataset:
  id: cia-fre
  fonte: cvm
  titulo: "Cias Abertas: Documentos: Formulário de Referência (FRE) - Conjunto de (CVM)"
  resumo: "Formulário de Referência (FRE) das companhias abertas: capital social, administração, remuneração, empregados, partes relacionadas e outros itens do formulário, em cerca de 50 tabelas."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre"
  periodicidade: "anual (um arquivo por ano; a CVM atualiza todos os dias)"
  cobertura: {inicio: 2010, fim: em-curso}
  unidade: "um documento FRE entregue, ou um item do formulário dentro dele (conforme a tabela)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "anual (ano de entrega)"}
  formato_bruto: "CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 383}
  unidades_de_medida:
    versao: "versão do documento"
    quantidade_sem_resposta: "unidades"
    quantidade_outros: "unidades"
    quantidade_acoes: "ações"
    quantidade_acoes_ordinarias: "ações"
    quantidade_acoes_preferenciais: "ações"
    quantidade_total_acoes: "ações"
    quantidade_total_membros: "membros"
    quantidade_membros_remunerados: "membros"
    quantidade_feminino: "unidades"
    quantidade_masculino: "unidades"
    quantidade_nao_binario: "unidades"
    quantidade_amarelo: "unidades"
    quantidade_branco: "unidades"
    quantidade_preto: "unidades"
    quantidade_pardo: "unidades"
    quantidade_indigena: "unidades"
    numero_mandatos_consecutivos: "mandatos"
    percentual_participacao_reunioes: "%"
    quantidade_acoes_preferenciais_circulacao: "ações"
    percentual_acoes_preferenciais_circulacao: "%"
    quantidade_total_acoes_circulacao: "ações"
    percentual_total_acoes_circulacao: "%"
    valor: "R$"
    quantidade: "unidades"
    quantidade_pessoa_fisica: "unidades"
    quantidade_pessoa_juridica: "unidades"
    saldo_devedor: "R$"
    quantidade_adquirida: "unidades"
    valor_preco_medio: "R$"
    numero_membros: "membros"
    numero_membros_remunerados: "membros"
    quantidade_pcd: "unidades"
    quantidade_nao_pcd: "unidades"
    quantidade_ate30anos: "unidades"
    quantidade_30a50anos: "unidades"
    quantidade_acima50anos: "unidades"
    valor_capital: "R$"
    valor_total_emissao: "R$"
    valor_subscricao_capital_anterior: "R$"
    preco_emissao: "R$"
    quantidade_acoes_ordinarias_antes_aprovacao: "ações"
    quantidade_acoes_preferenciais_antes_aprovacao: "ações"
    quantidade_total_acoes_antes_aprovacao: "ações"
    quantidade_acoes_ordinarias_depois_aprovacao: "ações"
    quantidade_acoes_preferenciais_depois_aprovacao: "ações"
    quantidade_total_acoes_depois_aprovacao: "ações"
    quantidade_acoes_antes_aprovacao: "ações"
    quantidade_acoes_depois_aprovacao: "ações"
    valor_total_reducao: "R$"
    valor_reducao_capital_anterior: "R$"
    valor_restituido_por_acao: "R$"
    percentual_tag_along: "%"
    quantidade_acionistas_pessoa_fisica: "unidades"
    quantidade_acionistas_pessoa_juridica: "unidades"
    quantidade_acionistas_investidores_institucionais: "investidores"
    quantidade_acoes_ordinarias_circulacao: "ações"
    percentual_acoes_ordinarias_circulacao: "%"
    lucro_liquido_ajustado: "R$"
    taxa_retorno_patrimonio_liquido_emissor: "%"
    lucro_liquido_retido: "R$"
    valor_dividendo_distribuido_lucro_liquido_ajustado: "R$"
    valor_dividendo_distribuido_total: "R$"
    valor_montante: "R$"
    valor_passivo: "R$"
    indice_endividamento: "sem unidade definida pela fonte"
    valor_divida_inferior_1_ano: "R$"
    valor_divida_1a3anos: "R$"
    valor_divida_3a5anos: "R$"
    valor_divida_superior_5anos: "R$"
    valor_divida_total: "R$"
    quantidade_investidor_institucional: "unidades"
    valor_participacao_emissor: "R$"
    valor_mercado: "R$"
    valor_contabil: "R$"
    variacao_percentual_valor_contabil: "sem unidade definida pela fonte"
    variacao_percentual_valor_mercado: "sem unidade definida pela fonte"
    valor_montante_dividendos_recebidos: "R$"
    valor_reserva_disponivel_recompra: "R$"
    quantidade_prevista: "unidades"
    percentual_previsto: "%"
    percentual_adquirido: "%"
    quantidade_acao_ordinaria_circulacao: "ações"
    percentual_acao_ordinaria_circulacao: "%"
    quantidade_acao_preferencial_circulacao: "ações"
    percentual_acao_preferencial_circulacao: "%"
    percentual_acoes: "%"
    valor_maior_remuneracao: "R$"
    valor_menor_remuneracao: "R$"
    valor_medio_remuneracao: "R$"
    total_remuneracao: "R$"
    total_remuneracao_orgao: "R$"
    valor_salario: "R$"
    valor_beneficios_diretos_indiretos: "R$"
    valor_participacoes_comites: "R$"
    valor_outros_valores_fixos: "R$"
    valor_bonus: "R$"
    valor_participacao_resultados: "R$"
    valor_participacao_reunioes: "R$"
    valor_outros_valores_variaveis: "R$"
    valor_comissoes: "R$"
    valor_posicao_emprego: "R$"
    valor_cessacao_cargo: "R$"
    quantidade_baseada_acoes: "ações"
    montante_envolvido: "R$"
    quantidade_inicial: "unidades"
    valor_total_inicial: "R$"
    valor_preco_medio_inicial: "R$"
    valor_total_adquirido: "R$"
    valor_preco_medio_adquirido: "R$"
    quantidade_alienada: "unidades"
    valor_total_alienado: "R$"
    valor_preco_medio_alienado: "R$"
    quantidade_cancelada: "unidades"
    valor_total_cancelado: "R$"
    valor_preco_medio_cancelado: "R$"
    quantidade_final: "unidades"
    valor_total_final: "R$"
    valor_preco_medio_final: "R$"
    percentual_relacao_valores_mobiliarios_circulacao: "%"
    quantidade_valor_mobiliario: "unidades"
    percentual_circulacao: "%"
    valor_volume_negociado: "R$"
    valor_maior_cotacao: "R$"
    valor_menor_cotacao: "R$"
    valor_cotacao_media: "R$"
    valor_nominal: "R$"
    quantidade_investidor: "unidades"
    percentual: "%"
    preco_medio_ponderado_aquisicao: "R$"
    preco_medio_ponderado_mercado: "R$"
    valor_diferenca_aquisicao_mercado: "R$"
    quantidade_norte: "unidades"
    quantidade_nordeste: "unidades"
    quantidade_centro_oeste: "unidades"
    quantidade_sudeste: "unidades"
    quantidade_sul: "unidades"
    quantidade_exterior: "unidades"
    valor_diluicao_potencial: "R$"
    preco_medio_ponderado_opcoes_em_aberto: "R$"
    preco_medio_ponderado_opcoes_perdidas: "R$"
    preco_medio_ponderado_opcoes_exercidas: "R$"
    valor_bonus_valor_minimo: "R$"
    valor_bonus_valor_maximo: "R$"
    valor_bonus_valor_metas_atingidas: "R$"
    valor_bonus_valor_efetivo: "R$"
    valor_participacao_valor_minimo: "R$"
    valor_participacao_valor_maximo: "R$"
    valor_participacao_valor_metas_atingidas: "R$"
    valor_participacao_valor_efetivo: "R$"
  dados_pessoais:
    - {coluna: cpf, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento_cargo_eletivo_ocupado, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_auditor, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_responsavel_tecnico, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: logradouro, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: complemento, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cep, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddi_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: ddd_telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: telefone, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: email, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_acionista, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_acionista_relacionado, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_representante_legal, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_administrador, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_pessoa_relacionada, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-15
  versao_fetcher: 0.4.0
---

# Cias Abertas: Documentos: Formulário de Referência (FRE) - Conjunto de

## Resumo

Formulário de Referência (FRE) das companhias abertas: capital social, administração, remuneração, empregados, partes relacionadas e outros itens do formulário, em cerca de 50 tabelas.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/cia-fre` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre |
| Periodicidade | anual (um arquivo por ano; a CVM atualiza todos os dias) |
| Cobertura | 2010 a em-curso |
| Unidade (uma linha) | um documento FRE entregue, ou um item do formulário dentro dele (conforme a tabela) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: anual (ano de entrega) |
| Formato bruto | CSV com ponto e vírgula, em arquivo CSV ou ZIP (um CSV por tabela dentro do ZIP) no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 383 |
| Unidades de medida | `versao`: versão do documento; `quantidade_sem_resposta`: unidades; `quantidade_outros`: unidades; `quantidade_acoes`: ações; `quantidade_acoes_ordinarias`: ações; `quantidade_acoes_preferenciais`: ações; `quantidade_total_acoes`: ações; `quantidade_total_membros`: membros; `quantidade_membros_remunerados`: membros; `quantidade_feminino`: unidades; `quantidade_masculino`: unidades; `quantidade_nao_binario`: unidades; `quantidade_amarelo`: unidades; `quantidade_branco`: unidades; `quantidade_preto`: unidades; `quantidade_pardo`: unidades; `quantidade_indigena`: unidades; `numero_mandatos_consecutivos`: mandatos; `percentual_participacao_reunioes`: %; `quantidade_acoes_preferenciais_circulacao`: ações; `percentual_acoes_preferenciais_circulacao`: %; `quantidade_total_acoes_circulacao`: ações; `percentual_total_acoes_circulacao`: %; `valor`: R$; `quantidade`: unidades; `quantidade_pessoa_fisica`: unidades; `quantidade_pessoa_juridica`: unidades; `saldo_devedor`: R$; `quantidade_adquirida`: unidades; `valor_preco_medio`: R$; `numero_membros`: membros; `numero_membros_remunerados`: membros; `quantidade_pcd`: unidades; `quantidade_nao_pcd`: unidades; `quantidade_ate30anos`: unidades; `quantidade_30a50anos`: unidades; `quantidade_acima50anos`: unidades; `valor_capital`: R$; `valor_total_emissao`: R$; `valor_subscricao_capital_anterior`: R$; `preco_emissao`: R$; `quantidade_acoes_ordinarias_antes_aprovacao`: ações; `quantidade_acoes_preferenciais_antes_aprovacao`: ações; `quantidade_total_acoes_antes_aprovacao`: ações; `quantidade_acoes_ordinarias_depois_aprovacao`: ações; `quantidade_acoes_preferenciais_depois_aprovacao`: ações; `quantidade_total_acoes_depois_aprovacao`: ações; `quantidade_acoes_antes_aprovacao`: ações; `quantidade_acoes_depois_aprovacao`: ações; `valor_total_reducao`: R$; `valor_reducao_capital_anterior`: R$; `valor_restituido_por_acao`: R$; `percentual_tag_along`: %; `quantidade_acionistas_pessoa_fisica`: unidades; `quantidade_acionistas_pessoa_juridica`: unidades; `quantidade_acionistas_investidores_institucionais`: investidores; `quantidade_acoes_ordinarias_circulacao`: ações; `percentual_acoes_ordinarias_circulacao`: %; `lucro_liquido_ajustado`: R$; `taxa_retorno_patrimonio_liquido_emissor`: %; `lucro_liquido_retido`: R$; `valor_dividendo_distribuido_lucro_liquido_ajustado`: R$; `valor_dividendo_distribuido_total`: R$; `valor_montante`: R$; `valor_passivo`: R$; `indice_endividamento`: sem unidade definida pela fonte; `valor_divida_inferior_1_ano`: R$; `valor_divida_1a3anos`: R$; `valor_divida_3a5anos`: R$; `valor_divida_superior_5anos`: R$; `valor_divida_total`: R$; `quantidade_investidor_institucional`: unidades; `valor_participacao_emissor`: R$; `valor_mercado`: R$; `valor_contabil`: R$; `variacao_percentual_valor_contabil`: sem unidade definida pela fonte; `variacao_percentual_valor_mercado`: sem unidade definida pela fonte; `valor_montante_dividendos_recebidos`: R$; `valor_reserva_disponivel_recompra`: R$; `quantidade_prevista`: unidades; `percentual_previsto`: %; `percentual_adquirido`: %; `quantidade_acao_ordinaria_circulacao`: ações; `percentual_acao_ordinaria_circulacao`: %; `quantidade_acao_preferencial_circulacao`: ações; `percentual_acao_preferencial_circulacao`: %; `percentual_acoes`: %; `valor_maior_remuneracao`: R$; `valor_menor_remuneracao`: R$; `valor_medio_remuneracao`: R$; `total_remuneracao`: R$; `total_remuneracao_orgao`: R$; `valor_salario`: R$; `valor_beneficios_diretos_indiretos`: R$; `valor_participacoes_comites`: R$; `valor_outros_valores_fixos`: R$; `valor_bonus`: R$; `valor_participacao_resultados`: R$; `valor_participacao_reunioes`: R$; `valor_outros_valores_variaveis`: R$; `valor_comissoes`: R$; `valor_posicao_emprego`: R$; `valor_cessacao_cargo`: R$; `quantidade_baseada_acoes`: ações; `montante_envolvido`: R$; `quantidade_inicial`: unidades; `valor_total_inicial`: R$; `valor_preco_medio_inicial`: R$; `valor_total_adquirido`: R$; `valor_preco_medio_adquirido`: R$; `quantidade_alienada`: unidades; `valor_total_alienado`: R$; `valor_preco_medio_alienado`: R$; `quantidade_cancelada`: unidades; `valor_total_cancelado`: R$; `valor_preco_medio_cancelado`: R$; `quantidade_final`: unidades; `valor_total_final`: R$; `valor_preco_medio_final`: R$; `percentual_relacao_valores_mobiliarios_circulacao`: %; `quantidade_valor_mobiliario`: unidades; `percentual_circulacao`: %; `valor_volume_negociado`: R$; `valor_maior_cotacao`: R$; `valor_menor_cotacao`: R$; `valor_cotacao_media`: R$; `valor_nominal`: R$; `quantidade_investidor`: unidades; `percentual`: %; `preco_medio_ponderado_aquisicao`: R$; `preco_medio_ponderado_mercado`: R$; `valor_diferenca_aquisicao_mercado`: R$; `quantidade_norte`: unidades; `quantidade_nordeste`: unidades; `quantidade_centro_oeste`: unidades; `quantidade_sudeste`: unidades; `quantidade_sul`: unidades; `quantidade_exterior`: unidades; `valor_diluicao_potencial`: R$; `preco_medio_ponderado_opcoes_em_aberto`: R$; `preco_medio_ponderado_opcoes_perdidas`: R$; `preco_medio_ponderado_opcoes_exercidas`: R$; `valor_bonus_valor_minimo`: R$; `valor_bonus_valor_maximo`: R$; `valor_bonus_valor_metas_atingidas`: R$; `valor_bonus_valor_efetivo`: R$; `valor_participacao_valor_minimo`: R$; `valor_participacao_valor_maximo`: R$; `valor_participacao_valor_metas_atingidas`: R$; `valor_participacao_valor_efetivo`: R$ |
| Dados pessoais | `cpf` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento_cargo_eletivo_ocupado` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_auditor` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_responsavel_tecnico` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `logradouro` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `complemento` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cep` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddi_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `ddd_telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `telefone` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `email` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_acionista` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_acionista_relacionado` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_representante_legal` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_administrador` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_pessoa_relacionada` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/FRE/DADOS/`.
- O catálogo do fetcher lista 17 arquivo(s): de `fre_cia_aberta_2010.zip` a `fre_cia_aberta_2026.zip`. Em 2026-11-15 conferimos 249 arquivos Parquet convertidos de 6 arquivo(s) de origem (amostra: primeiro, intermediários e os dois últimos).
- No bruto, o arquivo fica em `cia-fre/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: um documento FRE entregue, ou um item do formulário dentro dele (conforme a tabela).
- Particionado por `ano`; anos convertidos: 2010 a 2026.
- Este dataset reúne 61 tabelas (um CSV por tabela em cada ZIP), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<zip>__<csv>.parquet`:

| Tabela (nome do CSV sem o ano) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no maior arquivo) |
|---|---|---|---|
| `fre_cia_aberta` | 9 | 5.077 | `codigo_documento` |
| `fre_cia_aberta_acao_entregue` | 14 | 1.304 | não determinada |
| `fre_cia_aberta_administrador_declaracao_genero` | 12 | 3.470 | não determinada |
| `fre_cia_aberta_administrador_declaracao_raca` | 14 | 3.470 | não determinada |
| `fre_cia_aberta_administrador_membro_conselho_fiscal` | 21 | 9.336 | não determinada |
| `fre_cia_aberta_administrador_pcd` | 10 | 3.495 | não determinada |
| `fre_cia_aberta_ativo_imobilizado` | 10 | 12.760 | não determinada |
| `fre_cia_aberta_ativo_intangivel` | 10 | 24.542 | não determinada |
| `fre_cia_aberta_auditor` | 18 | 1.447 | `codigo_auditor` |
| `fre_cia_aberta_auditor_responsavel` | 23 | 1.699 | não determinada |
| `fre_cia_aberta_capital_social` | 13 | 3.775 | `codigo_capital_social` |
| `fre_cia_aberta_capital_social_aumento` | 19 | 2.831 | `codigo_capital_social_aumento` |
| `fre_cia_aberta_capital_social_aumento_classe_acao` | 8 | 181 | não determinada |
| `fre_cia_aberta_capital_social_classe_acao` | 8 | 469 | não determinada |
| `fre_cia_aberta_capital_social_desdobramento` | 14 | 282 | `codigo_capital_social_desdobramento` |
| `fre_cia_aberta_capital_social_desdobramento_classe_acao` | 9 | 43 | não determinada |
| `fre_cia_aberta_capital_social_reducao` | 16 | 163 | `codigo_capital_social_reducao` |
| `fre_cia_aberta_capital_social_reducao_classe_acao` | 8 | 14 | não determinada |
| `fre_cia_aberta_capital_social_titulo_conversivel` | 8 | 44 | `codigo_capital_social`, `condicoes_conversao` |
| `fre_cia_aberta_direito_acao` | 21 | 848 | não determinada |
| `fre_cia_aberta_distribuicao_capital` | 15 | 761 | `codigo_documento` |
| `fre_cia_aberta_distribuicao_capital_classe_acao` | 9 | 312 | não determinada |
| `fre_cia_aberta_distribuicao_dividendos` | 13 | 1.448 | `codigo_documento`, `data_inicio_exercicio_social` |
| `fre_cia_aberta_distribuicao_dividendos_classe_acao` | 12 | 3.562 | não determinada |
| `fre_cia_aberta_empregado_local_declaracao_genero` | 11 | 3.118 | não determinada |
| `fre_cia_aberta_empregado_local_declaracao_raca` | 13 | 3.117 | não determinada |
| `fre_cia_aberta_empregado_local_faixa_etaria` | 9 | 3.117 | não determinada |
| `fre_cia_aberta_empregado_pcd` | 10 | 1.106 | `cnpj`, `codigo_posicao` |
| `fre_cia_aberta_empregado_posicao_declaracao_genero` | 11 | 1.038 | não determinada |
| `fre_cia_aberta_empregado_posicao_declaracao_raca` | 13 | 1.038 | não determinada |
| `fre_cia_aberta_empregado_posicao_faixa_etaria` | 9 | 1.040 | não determinada |
| `fre_cia_aberta_empregado_posicao_local` | 12 | 1.036 | não determinada |
| `fre_cia_aberta_endividamento` | 10 | 888 | não determinada |
| `fre_cia_aberta_grupo_economico_reestruturacao` | 8 | 1.960 | não determinada |
| `fre_cia_aberta_historico_emissor` | 12 | 762 | `codigo_documento` |
| `fre_cia_aberta_informacao_financeira` | 13 | 15.288 | `codigo_documento`, `data_inicio_exercicio_social`, `codigo_conta` |
| `fre_cia_aberta_membro_comite` | 21 | 4.684 | não determinada |
| `fre_cia_aberta_mercado_estrangeiro` | 17 | 152 | não determinada |
| `fre_cia_aberta_obrigacao` | 16 | 1.557 | não determinada |
| `fre_cia_aberta_outro_valor_mobiliario` | 24 | 3.931 | não determinada |
| `fre_cia_aberta_participacao_sociedade` | 21 | 6.511 | `codigo_sociedade` |
| `fre_cia_aberta_participacao_sociedade_valorizacao_acao` | 10 | 19.102 | `codigo_sociedade`, `data_encerramento` |
| `fre_cia_aberta_plano_recompra` | 11 | 374 | `codigo_plano_recompra` |
| `fre_cia_aberta_plano_recompra_classe_acao` | 14 | 418 | não determinada |
| `fre_cia_aberta_politica_negociacao` | 10 | 451 | `codigo_politica` |
| `fre_cia_aberta_politica_negociacao_cargo` | 7 | 744 | não determinada |
| `fre_cia_aberta_posicao_acionaria` | 29 | 31.583 | `codigo_acionista` |
| `fre_cia_aberta_posicao_acionaria_classe_acao` | 9 | 4.211 | não determinada |
| `fre_cia_aberta_relacao_familiar` | 17 | 1.698 | não determinada |
| `fre_cia_aberta_relacao_subordinacao` | 17 | 9.972 | não determinada |
| `fre_cia_aberta_remuneracao_acao` | 14 | 1.565 | não determinada |
| `fre_cia_aberta_remuneracao_maxima_minima_media` | 14 | 3.893 | não determinada |
| `fre_cia_aberta_remuneracao_total_orgao` | 27 | 6.320 | não determinada |
| `fre_cia_aberta_remuneracao_variavel` | 18 | 3.851 | não determinada |
| `fre_cia_aberta_responsavel` | 7 | 1.413 | não determinada |
| `fre_cia_aberta_titular_valor_mobiliario` | 9 | 538 | não determinada |
| `fre_cia_aberta_titulo_exterior` | 21 | 393 | não determinada |
| `fre_cia_aberta_transacao_parte_relacionada` | 22 | 13.798 | não determinada |
| `fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao` | 28 | 562 | não determinada |
| `fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio` | 14 | 1.211 | não determinada |
| `fre_cia_aberta_volume_valor_mobiliario` | 19 | 5.318 | não determinada |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima). Os arquivos de uma mesma competência ligam-se por identificador do documento ou do fundo (veja as colunas de cada tabela).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `cnpj` | `CNPJ_CIA` / `CNPJ_Companhia` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `data_referencia_documento` | `DT_REFER` / `Data_Referencia` | data | Data de referência do documento. | — | 2010 a 2026 |
| `versao` | `VERSAO` / `Versao` | inteiro | Versão do documento: a CVM reenvia o mesmo documento (mesma entidade e data de referência) com versão maior quando há reapresentação. | versão do documento | 2010 a 2026 |
| `codigo_documento` | `ID_DOC` / `ID_Documento` | texto | Código numérico do documento na CVM, que liga as tabelas de um mesmo documento. | — | 2010 a 2026 |
| `nome_companhia` | `DENOM_CIA` / `Nome_Companhia` | texto | Nome empresarial da companhia. Presente em 60 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `data_inicio_exercicio_social` | `Data_Inicio_Exercicio_Social` | data | Data de início do Exercício Social. Presente em 13 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `data_fim_exercicio_social` | `Data_Fim_Exercicio_Social` | data | Data fim do Exercício Social. Presente em 13 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `orgao_administracao` | `Orgao_Administracao` | texto | Órgão da administração. Presente em 9 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `tipo_classe_acao_preferencial` | `Tipo_Classe_Acao_Preferencial` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo classe acao preferencial. Presente em 8 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `quantidade_sem_resposta` | `Quantidade_Sem_Resposta` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade sem resposta. Presente em 8 das 61 tabelas do dataset. | unidades | 2010 a 2026 |
| `valor_mobiliario` | `Valor_Mobiliario` | texto | Valor mobiliário. Presente em 7 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `especie_acao` | `Especie_Acao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: especie acao. Presente em 6 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `quantidade_outros` | `Quantidade_Outros` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade outros. Presente em 6 das 61 tabelas do dataset. | unidades | 2010 a 2026 |
| `quantidade_acoes` | `Quantidade_Acoes` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes. Presente em 5 das 61 tabelas do dataset. | ações | 2010 a 2026 |
| `observacao` | `Observacao` | texto | Observação. Presente em 5 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `posicao` | `Posicao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: posicao. Presente em 5 das 61 tabelas do dataset. | — | 2010 a 2026 |
| `data_emissao` | `Data_Emissao` | data | Data de Emissão. Só nas tabelas fre_cia_aberta_capital_social_aumento, fre_cia_aberta_mercado_estrangeiro, fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `escala_cotacao` | `Escala_Cotacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: escala cotacao. Só nas tabelas fre_cia_aberta_plano_recompra_classe_acao, fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao, fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio, fre_cia_aberta_volume_valor_mobiliario. | — | 2010 a 2026 |
| `codigo_capital_social` | `ID_Capital_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id capital social. Só nas tabelas fre_cia_aberta_capital_social, fre_cia_aberta_capital_social_classe_acao, fre_cia_aberta_capital_social_titulo_conversivel. | — | 2010 a 2026 |
| `quantidade_acoes_ordinarias` | `Quantidade_Acoes_Ordinarias` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes ordinarias. Só nas tabelas fre_cia_aberta_capital_social, fre_cia_aberta_capital_social_aumento, fre_cia_aberta_capital_social_reducao. | ações | 2010 a 2026 |
| `quantidade_acoes_preferenciais` | `Quantidade_Acoes_Preferenciais` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes preferenciais. Só nas tabelas fre_cia_aberta_capital_social, fre_cia_aberta_capital_social_aumento, fre_cia_aberta_capital_social_reducao. | ações | 2010 a 2026 |
| `quantidade_total_acoes` | `Quantidade_Total_Acoes` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade total acoes. Só nas tabelas fre_cia_aberta_capital_social, fre_cia_aberta_capital_social_aumento, fre_cia_aberta_capital_social_reducao. | ações | 2010 a 2026 |
| `data_deliberacao` | `Data_Deliberacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data deliberacao. Só nas tabelas fre_cia_aberta_capital_social_aumento, fre_cia_aberta_capital_social_reducao, fre_cia_aberta_plano_recompra. | — | 2010 a 2026 |
| `conversibilidade` | `Conversibilidade` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: conversibilidade. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. A fonte grava `Sim`/`Não` ou `S`/`N`, juntos na mesma coluna: `Sim` e `S` são verdadeiro; `Não` e `N`, falso. | — | 2010 a 2026 |
| `restricao_circulacao` | `Restricao_Circulacao` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: restricao circulacao. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. A fonte grava `Sim`/`Não` ou `S`/`N`, juntos na mesma coluna: `Sim` e `S` são verdadeiro; `Não` e `N`, falso. | — | 2010 a 2026 |
| `descricao_restricao_circulacao` | `Descricao_Restricao_Circulacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao restricao circulacao. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `condicao_alteracao_direitos` | `Condicao_Alteracao_Direitos` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: condicao alteracao direitos. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `identificacao_valor_mobiliario` | `Identificacao_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: identificacao valor mobiliario. Só nas tabelas fre_cia_aberta_mercado_estrangeiro, fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `quantidade_total_membros` | `Quantidade_Total_Membros` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade total membros. Só nas tabelas fre_cia_aberta_acao_entregue, fre_cia_aberta_remuneracao_acao, fre_cia_aberta_remuneracao_variavel. | membros | 2010 a 2026 |
| `quantidade_membros_remunerados` | `Quantidade_Membros_Remunerados` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade membros remunerados. Só nas tabelas fre_cia_aberta_acao_entregue, fre_cia_aberta_remuneracao_acao, fre_cia_aberta_remuneracao_variavel. | membros | 2010 a 2026 |
| `quantidade_feminino` | `Quantidade_Feminino` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade feminino. Só nas tabelas fre_cia_aberta_administrador_declaracao_genero, fre_cia_aberta_empregado_local_declaracao_genero, fre_cia_aberta_empregado_posicao_declaracao_genero. | unidades | 2010 a 2026 |
| `quantidade_masculino` | `Quantidade_Masculino` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade masculino. Só nas tabelas fre_cia_aberta_administrador_declaracao_genero, fre_cia_aberta_empregado_local_declaracao_genero, fre_cia_aberta_empregado_posicao_declaracao_genero. | unidades | 2010 a 2026 |
| `quantidade_nao_binario` | `Quantidade_Nao_Binario` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade nao binario. Só nas tabelas fre_cia_aberta_administrador_declaracao_genero, fre_cia_aberta_empregado_local_declaracao_genero, fre_cia_aberta_empregado_posicao_declaracao_genero. | unidades | 2010 a 2026 |
| `nao_aplicavel` | `Nao_Aplicavel` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: nao aplicavel. Só nas tabelas fre_cia_aberta_administrador_PCD, fre_cia_aberta_administrador_declaracao_genero, fre_cia_aberta_administrador_declaracao_raca. | — | 2010 a 2026 |
| `quantidade_amarelo` | `Quantidade_Amarelo` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade amarelo. Só nas tabelas fre_cia_aberta_administrador_declaracao_raca, fre_cia_aberta_empregado_local_declaracao_raca, fre_cia_aberta_empregado_posicao_declaracao_raca. | unidades | 2010 a 2026 |
| `quantidade_branco` | `Quantidade_Branco` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade branco. Só nas tabelas fre_cia_aberta_administrador_declaracao_raca, fre_cia_aberta_empregado_local_declaracao_raca, fre_cia_aberta_empregado_posicao_declaracao_raca. | unidades | 2010 a 2026 |
| `quantidade_preto` | `Quantidade_Preto` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade preto. Só nas tabelas fre_cia_aberta_administrador_declaracao_raca, fre_cia_aberta_empregado_local_declaracao_raca, fre_cia_aberta_empregado_posicao_declaracao_raca. | unidades | 2010 a 2026 |
| `quantidade_pardo` | `Quantidade_Pardo` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade pardo. Só nas tabelas fre_cia_aberta_administrador_declaracao_raca, fre_cia_aberta_empregado_local_declaracao_raca, fre_cia_aberta_empregado_posicao_declaracao_raca. | unidades | 2010 a 2026 |
| `quantidade_indigena` | `Quantidade_Indigena` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade indigena. Só nas tabelas fre_cia_aberta_administrador_declaracao_raca, fre_cia_aberta_empregado_local_declaracao_raca, fre_cia_aberta_empregado_posicao_declaracao_raca. | unidades | 2010 a 2026 |
| `local` | `Local` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: local. Só nas tabelas fre_cia_aberta_empregado_local_declaracao_genero, fre_cia_aberta_empregado_local_declaracao_raca, fre_cia_aberta_empregado_local_faixa_etaria. | — | 2010 a 2026 |
| `codigo_cvm` | `CD_CVM` / `Codigo_CVM` | texto | Código CVM. Só nas tabelas fre_cia_aberta, fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `nome_membro` | `Nome` | texto | Nome da Pessoa Física. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `cpf` | `CPF` | texto | Cadastro de Pessoas Físicas. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `profissao` | `Profissao` | texto | Profissão. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `data_eleicao` | `Data_Eleicao` | data | Data da eleição. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `data_posse` | `Data_Posse` | data | Data da posse. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `data_inicio_primeiro_mandato` | `Data_Inicio_Primeiro_Mandato` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio primeiro mandato. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `prazo_mandato` | `Prazo_Mandato` | texto | Prazo do mandato. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `outro_cargo_funcao` | `Outro_Cargo_Funcao` | texto | Outros cargos e funções exercidas. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `experiencia_profissional` | `Experiencia_Profissional` | texto | Experiência profissional. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `data_nascimento` | `Data_Nascimento` | data | Data de nascimento. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `numero_mandatos_consecutivos` | `Numero_Mandatos_Consecutivos` | inteiro | Número de mandatos consecutivos. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | mandatos | 2010 a 2026 |
| `percentual_participacao_reunioes` | `Percentual_Participacao_Reunioes` | número | Percentual de participação nas reuniões. Só nas tabelas fre_cia_aberta_administrador_membro_conselho_fiscal, fre_cia_aberta_membro_comite. | % | 2010 a 2026 |
| `nome_pais` | `Pais` | texto | País. Só nas tabelas fre_cia_aberta_ativo_imobilizado, fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `uf_sigla_ou_nome` | `UF` | texto | Unidade da Federação, como a fonte publica, em dois formatos conforme a tabela: a sigla de duas letras (`SP`, `RS`) em fre_cia_aberta_ativo_imobilizado e o nome por extenso (`São Paulo`; também `Brasil`) em fre_cia_aberta_auditor_responsavel. Os valores não são normalizados: separe pela tabela de origem ou converta os dois formatos antes de comparar. Só nas tabelas fre_cia_aberta_ativo_imobilizado, fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `nome_municipio` | `Cidade` / `Municipio` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cidade. Só nas tabelas fre_cia_aberta_ativo_imobilizado, fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `codigo_auditor` | `ID_Auditor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id auditor. Só nas tabelas fre_cia_aberta_auditor, fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `sigla_uf` | `Sigla_UF` | texto | Sigla da unidade da federação (duas letras), como a fonte publica. Só nas tabelas fre_cia_aberta_auditor_responsavel, fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `codigo_capital_social_aumento` | `ID_Capital_Social_Aumento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id capital social aumento. Só nas tabelas fre_cia_aberta_capital_social_aumento, fre_cia_aberta_capital_social_aumento_classe_acao. | — | 2010 a 2026 |
| `codigo_capital_social_desdobramento` | `ID_Capital_Social_Desdobramento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id capital social desdobramento. Só nas tabelas fre_cia_aberta_capital_social_desdobramento, fre_cia_aberta_capital_social_desdobramento_classe_acao. | — | 2010 a 2026 |
| `data_hora_aprovacao` | `Data_Aprovacao` | data e hora | Sem descrição no dicionário da CVM; pelo nome da coluna: data aprovacao. Só nas tabelas fre_cia_aberta_capital_social_desdobramento, fre_cia_aberta_politica_negociacao. | — | 2010 a 2026 |
| `codigo_capital_social_reducao` | `ID_Capital_Social_Reducao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id capital social reducao. Só nas tabelas fre_cia_aberta_capital_social_reducao, fre_cia_aberta_capital_social_reducao_classe_acao. | — | 2010 a 2026 |
| `classe_acao_preferencial` | `Classe_Acao_Preferencial` | texto | Classe de ação preferencial. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_volume_valor_mobiliario. | — | 2010 a 2026 |
| `condicao_conversibilidade_efeito_capital_social` | `Condicao_Conversibilidade_Efeito_Capital_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: condicao conversibilidade efeito capital social. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario. | — | 2010 a 2026 |
| `resgatavel` | `Resgatavel` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: resgatavel. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario. A fonte grava `Sim`/`Não` ou `S`/`N`, juntos na mesma coluna: `Sim` e `S` são verdadeiro; `Não` e `N`, falso. | — | 2010 a 2026 |
| `hipotese_resgate_formula_calculo` | `Hipotese_Resgate_Formula_Calculo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: hipotese resgate formula calculo. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario. | — | 2010 a 2026 |
| `outras_caracteristicas_relevantes` | `Outras_Caracteristicas_Relevantes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras caracteristicas relevantes. Só nas tabelas fre_cia_aberta_direito_acao, fre_cia_aberta_outro_valor_mobiliario. | — | 2010 a 2026 |
| `quantidade_acoes_preferenciais_circulacao` | `Quantidade_Acoes_Preferenciais_Circulacao` | inteiro | Quantidade de ações preferenciais em circulação. Só nas tabelas fre_cia_aberta_distribuicao_capital, fre_cia_aberta_distribuicao_capital_classe_acao. | ações | 2010 a 2026 |
| `percentual_acoes_preferenciais_circulacao` | `Percentual_Acoes_Preferenciais_Circulacao` | número | Percentual de ações preferenciais em circulação. Só nas tabelas fre_cia_aberta_distribuicao_capital, fre_cia_aberta_distribuicao_capital_classe_acao. | % | 2010 a 2026 |
| `quantidade_total_acoes_circulacao` | `Quantidade_Total_Acoes_Circulacao` | inteiro | Quantidade total de ações em circulação. Só nas tabelas fre_cia_aberta_distribuicao_capital, fre_cia_aberta_posicao_acionaria. | ações | 2010 a 2026 |
| `percentual_total_acoes_circulacao` | `Percentual_Total_Acoes_Circulacao` | número | Percentual total de ações em circulação. Só nas tabelas fre_cia_aberta_distribuicao_capital, fre_cia_aberta_posicao_acionaria. | % | 2010 a 2026 |
| `valor` | `Valor` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor. Só nas tabelas fre_cia_aberta_informacao_financeira, fre_cia_aberta_outro_valor_mobiliario. | R$ | 2010 a 2026 |
| `data_vencimento` | `Data_Vencimento` | data | Data de Vencimento. Só nas tabelas fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `quantidade` | `Quantidade` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade. Só nas tabelas fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | unidades | 2010 a 2026 |
| `quantidade_pessoa_fisica` | `Quantidade_Pessoa_Fisica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade pessoa fisica. Só nas tabelas fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titular_valor_mobiliario. | unidades | 2010 a 2026 |
| `quantidade_pessoa_juridica` | `Quantidade_Pessoa_Juridica` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade pessoa juridica. Só nas tabelas fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titular_valor_mobiliario. | unidades | 2010 a 2026 |
| `saldo_devedor` | `Saldo_Devedor` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: saldo devedor. Só nas tabelas fre_cia_aberta_outro_valor_mobiliario, fre_cia_aberta_titulo_exterior. | R$ | 2010 a 2026 |
| `codigo_sociedade` | `ID_Sociedade` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id sociedade. Só nas tabelas fre_cia_aberta_participacao_sociedade, fre_cia_aberta_participacao_sociedade_valorizacao_acao. | — | 2010 a 2026 |
| `codigo_plano_recompra` | `ID_Plano_Recompra` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id plano recompra. Só nas tabelas fre_cia_aberta_plano_recompra, fre_cia_aberta_plano_recompra_classe_acao. | — | 2010 a 2026 |
| `quantidade_adquirida` | `Quantidade_Adquirida` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade adquirida. Só nas tabelas fre_cia_aberta_plano_recompra_classe_acao, fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | unidades | 2010 a 2026 |
| `valor_preco_medio` | `Valor_Preco_Medio` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco medio. Só nas tabelas fre_cia_aberta_plano_recompra_classe_acao, fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio. | R$ | 2010 a 2026 |
| `codigo_politica` | `ID_Politica` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id politica. Só nas tabelas fre_cia_aberta_politica_negociacao, fre_cia_aberta_politica_negociacao_cargo. | — | 2010 a 2026 |
| `codigo_acionista` | `ID_Acionista` | texto | Identificador único do registro de acionista. Só nas tabelas fre_cia_aberta_posicao_acionaria, fre_cia_aberta_posicao_acionaria_classe_acao. | — | 2010 a 2026 |
| `nome_administrador` | `Nome_Administrador` | texto | Nome do administrador. Só nas tabelas fre_cia_aberta_relacao_familiar, fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `cpf_administrador` | `CPF_Administrador` | texto | CPF do administrador. Só nas tabelas fre_cia_aberta_relacao_familiar, fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `cargo_administrador` | `Cargo_Administrador` | texto | Cargo do administrador. Só nas tabelas fre_cia_aberta_relacao_familiar, fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `nome_pessoa_relacionada` | `Nome_Pessoa_Relacionada` | texto | Nome da pessoa relacionada. Só nas tabelas fre_cia_aberta_relacao_familiar, fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `cargo_pessoa_relacionada` | `Cargo_Pessoa_Relacionada` | texto | Cargo da pessoa relacionada. Só nas tabelas fre_cia_aberta_relacao_familiar, fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `numero_membros` | `Numero_Membros` | decimal | Número de membros. Só nas tabelas fre_cia_aberta_remuneracao_maxima_minima_media, fre_cia_aberta_remuneracao_total_orgao. | membros | 2010 a 2026 |
| `numero_membros_remunerados` | `Numero_Membros_Remunerados` | decimal | Número de membros remunerados. Só nas tabelas fre_cia_aberta_remuneracao_maxima_minima_media, fre_cia_aberta_remuneracao_total_orgao. | membros | 2010 a 2026 |
| `descricao_valor_mobiliario` | `Descricao_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao valor mobiliario. Só nas tabelas fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao, fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio. | — | 2010 a 2026 |
| `quantidade_pcd` | `Quantidade_PCD` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade pcd. Só nas tabelas fre_cia_aberta_administrador_PCD, fre_cia_aberta_empregado_PCD. | unidades | 2010 a 2026 |
| `quantidade_nao_pcd` | `Quantidade_Nao_PCD` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade nao pcd. Só nas tabelas fre_cia_aberta_administrador_PCD, fre_cia_aberta_empregado_PCD. | unidades | 2010 a 2026 |
| `quantidade_ate30anos` | `Quantidade_Ate30Anos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade ate30anos. Só nas tabelas fre_cia_aberta_empregado_local_faixa_etaria, fre_cia_aberta_empregado_posicao_faixa_etaria. | unidades | 2010 a 2026 |
| `quantidade_30a50anos` | `Quantidade_30a50Anos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade 30a50anos. Só nas tabelas fre_cia_aberta_empregado_local_faixa_etaria, fre_cia_aberta_empregado_posicao_faixa_etaria. | unidades | 2010 a 2026 |
| `quantidade_acima50anos` | `Quantidade_Acima50Anos` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acima50anos. Só nas tabelas fre_cia_aberta_empregado_local_faixa_etaria, fre_cia_aberta_empregado_posicao_faixa_etaria. | unidades | 2010 a 2026 |
| `categoria_documento` | `CATEG_DOC` | texto | Categoria do documento. Só na tabela fre_cia_aberta. | — | 2010 a 2026 |
| `data_recebimento` | `DT_RECEB` | data | Data da recebimento do documento. Só na tabela fre_cia_aberta. | — | 2010 a 2026 |
| `link_documento` | `LINK_DOC` | texto | Endereço para download do documento. Só na tabela fre_cia_aberta. | — | 2010 a 2026 |
| `cargo_eletivo_ocupado` | `Cargo_Eletivo_Ocupado` | texto | Cargo eletivo ocupado. Só na tabela fre_cia_aberta_administrador_membro_conselho_fiscal. | — | 2010 a 2026 |
| `complemento_cargo_eletivo_ocupado` | `Complemento_Cargo_Eletivo_Ocupado` | texto | Cargo eletivo ocupado (Complemento). Só na tabela fre_cia_aberta_administrador_membro_conselho_fiscal. | — | 2010 a 2026 |
| `eleito_controlador` | `Eleito_Controlador` | lógico | Indica se foi eleito pelo controlador. Só na tabela fre_cia_aberta_administrador_membro_conselho_fiscal. | — | 2010 a 2026 |
| `descricao_bem_ativo` | `Descricao_Bem_Ativo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao bem ativo. Só na tabela fre_cia_aberta_ativo_imobilizado. | — | 2010 a 2026 |
| `tipo_propriedade` | `Tipo_Propriedade` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo propriedade. Só na tabela fre_cia_aberta_ativo_imobilizado. | — | 2010 a 2026 |
| `tipo_ativo` | `Tipo_Ativo` | texto | Tipo de Ativo (Valor Mobiliário). Só na tabela fre_cia_aberta_ativo_intangivel. | — | 2010 a 2026 |
| `descricao_ativo` | `Descricao_Ativo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao ativo. Só na tabela fre_cia_aberta_ativo_intangivel. | — | 2010 a 2026 |
| `duracao` | `Duracao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: duracao. Só na tabela fre_cia_aberta_ativo_intangivel. | — | 2010 a 2026 |
| `evento_perda_direito` | `Evento_Perda_Direito` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: evento perda direito. Só na tabela fre_cia_aberta_ativo_intangivel. | — | 2010 a 2026 |
| `consequencia_perda_direito` | `Consequencia_Perda_Direito` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: consequencia perda direito. Só na tabela fre_cia_aberta_ativo_intangivel. | — | 2010 a 2026 |
| `nome_auditor` | `Auditor` | texto | Nome do Auditor. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `cpf_auditor` | `CPF_Auditor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cpf auditor. Só dígitos, com 11 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `cnpj_auditor` | `CNPJ_Auditor` | texto | CNPJ do Auditor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fre_cia_aberta_auditor. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `codigo_cvm_auditor` | `Codigo_CVM_Auditor` | texto | Código CVM do auditor. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `tipo_origem_auditor` | `Tipo_Origem_Auditor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo origem auditor. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_inicio_contratacao` | `Data_Inicio_Contratacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio contratacao. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_fim_contratacao` | `Data_Fim_Contratacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data fim contratacao. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_inicio_prestacao_servico` | `Data_Inicio_Prestacao_Servico` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio prestacao servico. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `servico_contratado` | `Servico_Contratado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: servico contratado. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `remuneracao_auditor` | `Remuneracao_Auditor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: remuneracao auditor. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `justificativa_substituicao` | `Justificativa_Substituicao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: justificativa substituicao. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `razao_apresentada` | `Razao_Apresentada` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: razao apresentada. Só na tabela fre_cia_aberta_auditor. | — | 2010 a 2026 |
| `data_inicio_responsavel_tecnico` | `Data_Inicio_Responsavel_Tecnico` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio responsavel tecnico. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `data_fim_responsavel_tecnico` | `Data_Fim_Responsavel_Tecnico` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data fim responsavel tecnico. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `responsavel_tecnico` | `Responsavel_Tecnico` | texto | Responsável técnico. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `cpf_responsavel_tecnico` | `CPF_Responsavel_Tecnico` | texto | CPF do responsável técnico. Só dígitos, com 11 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `logradouro` | `Logradouro` | texto | Logradouro. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `complemento` | `Complemento` | texto | Complemento. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `bairro` | `Bairro` | texto | Bairro. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `cep` | `CEP` | texto | CEP do endereço, só dígitos, com 8 posições: a CVM não completa os zeros à esquerda (um CEP que começa por 0 vem com 7 dígitos), e o conversor os repõe. Só na tabela fre_cia_aberta_auditor_responsavel. Com menos de 7 dígitos (erro de digitação na fonte) vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `ddi_telefone` | `DDI_Telefone` | texto | Código de DDI (Telefone). Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `ddd_telefone` | `DDD_Telefone` | texto | Código de DDD (Telefone). Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `telefone` | `Telefone` | texto | Telefone. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `fax` | `Fax` | texto | FAX. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `email` | `Email` | texto | Endereço de e-mail. Só na tabela fre_cia_aberta_auditor_responsavel. | — | 2010 a 2026 |
| `tipo_capital` | `Tipo_Capital` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo capital. Só na tabela fre_cia_aberta_capital_social. | — | 2010 a 2026 |
| `data_autorizacao_aprovacao` | `Data_Autorizacao_Aprovacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data autorizacao aprovacao. Só na tabela fre_cia_aberta_capital_social. | — | 2010 a 2026 |
| `valor_capital` | `Valor_Capital` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor capital. Só na tabela fre_cia_aberta_capital_social. | R$ | 2010 a 2026 |
| `prazo_integralizacao` | `Prazo_Integralizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: prazo integralizacao. Só na tabela fre_cia_aberta_capital_social. | — | 2010 a 2026 |
| `orgao_deliberacao_aumento` | `Orgao_Deliberacao_Aumento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: orgao deliberacao aumento. Só na tabela fre_cia_aberta_capital_social_aumento. | — | 2010 a 2026 |
| `valor_total_emissao` | `Valor_Total_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total emissao. Só na tabela fre_cia_aberta_capital_social_aumento. | R$ | 2010 a 2026 |
| `tipo_subscricao` | `Tipo_Subscricao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo subscricao. Só na tabela fre_cia_aberta_capital_social_aumento. | — | 2010 a 2026 |
| `valor_subscricao_capital_anterior` | `Subscricao_Capital_Anterior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: subscricao capital anterior. Só na tabela fre_cia_aberta_capital_social_aumento. | R$ | 2010 a 2026 |
| `fator_cotacao` | `Fator_Cotacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: fator cotacao. Só na tabela fre_cia_aberta_capital_social_aumento. | — | 2010 a 2026 |
| `preco_emissao` | `Preco_Emissao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: preco emissao. Só na tabela fre_cia_aberta_capital_social_aumento. | R$ | 2010 a 2026 |
| `criterio_determinacao_preco_emissao` | `Criterio_Determinacao_Preco_Emissao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: criterio determinacao preco emissao. Só na tabela fre_cia_aberta_capital_social_aumento. | — | 2010 a 2026 |
| `forma_integralizacao` | `Forma_Integralizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: forma integralizacao. Só na tabela fre_cia_aberta_capital_social_aumento. | — | 2010 a 2026 |
| `tipo_evento` | `Tipo_Evento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo evento. Só na tabela fre_cia_aberta_capital_social_desdobramento. | — | 2010 a 2026 |
| `quantidade_acoes_ordinarias_antes_aprovacao` | `Quantidade_Acoes_Ordinarias_Antes_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes ordinarias antes aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento. | ações | 2010 a 2026 |
| `quantidade_acoes_preferenciais_antes_aprovacao` | `Quantidade_Acoes_Preferenciais_Antes_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes preferenciais antes aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento. | ações | 2010 a 2026 |
| `quantidade_total_acoes_antes_aprovacao` | `Quantidade_Total_Acoes_Antes_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade total acoes antes aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento. | ações | 2010 a 2026 |
| `quantidade_acoes_ordinarias_depois_aprovacao` | `Quantidade_Acoes_Ordinarias_Depois_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes ordinarias depois aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento. | ações | 2010 a 2026 |
| `quantidade_acoes_preferenciais_depois_aprovacao` | `Quantidade_Acoes_Preferenciais_Depois_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes preferenciais depois aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento. | ações | 2010 a 2026 |
| `quantidade_total_acoes_depois_aprovacao` | `Quantidade_Total_Acoes_Depois_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade total acoes depois aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento. | ações | 2010 a 2026 |
| `quantidade_acoes_antes_aprovacao` | `Quantidade_Acoes_Antes_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes antes aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento_classe_acao. | ações | 2010 a 2026 |
| `quantidade_acoes_depois_aprovacao` | `Quantidade_Acoes_Depois_Aprovacao` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade acoes depois aprovacao. Só na tabela fre_cia_aberta_capital_social_desdobramento_classe_acao. | ações | 2010 a 2026 |
| `data_reducao` | `Data_Reducao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data reducao. Só na tabela fre_cia_aberta_capital_social_reducao. | — | 2010 a 2026 |
| `valor_total_reducao` | `Valor_Total_Reducao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total reducao. Só na tabela fre_cia_aberta_capital_social_reducao. | R$ | 2010 a 2026 |
| `valor_reducao_capital_anterior` | `Reducao_Capital_Anterior` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: reducao capital anterior. Só na tabela fre_cia_aberta_capital_social_reducao. | R$ | 2010 a 2026 |
| `valor_restituido_por_acao` | `Valor_Restituido_Por_Acao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor restituido por acao. Só na tabela fre_cia_aberta_capital_social_reducao. | R$ | 2010 a 2026 |
| `forma_restituicao` | `Forma_Restituicao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: forma restituicao. Só na tabela fre_cia_aberta_capital_social_reducao. | — | 2010 a 2026 |
| `razao_reducao` | `Razao_Reducao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: razao reducao. Só na tabela fre_cia_aberta_capital_social_reducao. | — | 2010 a 2026 |
| `titulo_conversivel_acao` | `Titulo_Conversivel_Acao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: titulo conversivel acao. Só na tabela fre_cia_aberta_capital_social_titulo_conversivel. | — | 2010 a 2026 |
| `condicoes_conversao` | `Condicoes_Conversao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: condicoes conversao. Só na tabela fre_cia_aberta_capital_social_titulo_conversivel. | — | 2010 a 2026 |
| `percentual_tag_along` | `Percentual_Tag_Along` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual tag along. Só na tabela fre_cia_aberta_direito_acao. | % | 2010 a 2026 |
| `direito_dividendo` | `Direito_Dividendo` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: direito dividendo. Só na tabela fre_cia_aberta_direito_acao. | — | 2010 a 2026 |
| `direito_voto` | `Direito_Voto` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: direito voto. Só na tabela fre_cia_aberta_direito_acao. | — | 2010 a 2026 |
| `descricao_voto_restrito` | `Descricao_Voto_Restrito` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao voto restrito. Só na tabela fre_cia_aberta_direito_acao. | — | 2010 a 2026 |
| `direito_reembolso_capital` | `Direito_Reembolso_Capital` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: direito reembolso capital. Só na tabela fre_cia_aberta_direito_acao. | — | 2010 a 2026 |
| `caracteristicas_reembolso_capital` | `Caracteristicas_Reembolso_Capital` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: caracteristicas reembolso capital. Só na tabela fre_cia_aberta_direito_acao. | — | 2010 a 2026 |
| `quantidade_acionistas_pessoa_fisica` | `Quantidade_Acionistas_PF` | inteiro | Quantidade de acionistas pessoas físicas. Só na tabela fre_cia_aberta_distribuicao_capital. | unidades | 2010 a 2026 |
| `quantidade_acionistas_pessoa_juridica` | `Quantidade_Acionistas_PJ` | inteiro | Quantidade de acionistas pessoas jurídicas. Só na tabela fre_cia_aberta_distribuicao_capital. | unidades | 2010 a 2026 |
| `quantidade_acionistas_investidores_institucionais` | `Quantidade_Acionistas_Investidores_Institucionais` | inteiro | Quantidade de investidores institucionais. Só na tabela fre_cia_aberta_distribuicao_capital. | investidores | 2010 a 2026 |
| `quantidade_acoes_ordinarias_circulacao` | `Quantidade_Acoes_Ordinarias_Circulacao` | inteiro | Quantidade de ações ordinárias em circulação. Só na tabela fre_cia_aberta_distribuicao_capital. | ações | 2010 a 2026 |
| `percentual_acoes_ordinarias_circulacao` | `Percentual_Acoes_Ordinarias_Circulacao` | número | Percentual de ações ordinárias em circulação. Só na tabela fre_cia_aberta_distribuicao_capital. | % | 2010 a 2026 |
| `data_ultima_assembleia` | `Data_Ultima_Assembleia` | data | Data da última assembléia geral de acionistas. Só na tabela fre_cia_aberta_distribuicao_capital. | — | 2010 a 2026 |
| `sigla_classe_acoes_preferenciais` | `Sigla_Classe_Acoes_Preferenciais` | texto | Classe de ações preferenciais (Sigla). Só na tabela fre_cia_aberta_distribuicao_capital_classe_acao. | — | 2010 a 2026 |
| `classe_acoes_preferenciais` | `Classe_Acoes_Preferenciais` | texto | Classe de ações preferenciais. Só na tabela fre_cia_aberta_distribuicao_capital_classe_acao. | — | 2010 a 2026 |
| `lucro_liquido_ajustado` | `Lucro_Liquido_Ajustado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: lucro liquido ajustado. Só na tabela fre_cia_aberta_distribuicao_dividendos. | R$ | 2010 a 2026 |
| `taxa_retorno_patrimonio_liquido_emissor` | `Taxa_Retorno_Patrimonio_Liquido_Emissor` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: taxa retorno patrimonio liquido emissor. Só na tabela fre_cia_aberta_distribuicao_dividendos. | % | 2010 a 2026 |
| `lucro_liquido_retido` | `Lucro_Liquido_Retido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: lucro liquido retido. Só na tabela fre_cia_aberta_distribuicao_dividendos. | R$ | 2010 a 2026 |
| `valor_dividendo_distribuido_lucro_liquido_ajustado` | `Dividendo_Distribuido_Lucro_Liquido_Ajustado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: dividendo distribuido lucro liquido ajustado. Só na tabela fre_cia_aberta_distribuicao_dividendos. | R$ | 2010 a 2026 |
| `valor_dividendo_distribuido_total` | `Dividendo_Distribuido_Total` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: dividendo distribuido total. Só na tabela fre_cia_aberta_distribuicao_dividendos. | R$ | 2010 a 2026 |
| `data_aprovacao_retencao` | `Data_Aprovacao_Retencao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data aprovacao retencao. Só na tabela fre_cia_aberta_distribuicao_dividendos. | — | 2010 a 2026 |
| `classe_acao` | `Classe_Acao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: classe acao. Só na tabela fre_cia_aberta_distribuicao_dividendos_classe_acao. | — | 2010 a 2026 |
| `dividendo_distribuido` | `Dividendo_Distribuido` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: dividendo distribuido. Só na tabela fre_cia_aberta_distribuicao_dividendos_classe_acao. | — | 2010 a 2026 |
| `valor_montante` | `Montante` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: montante. Só na tabela fre_cia_aberta_distribuicao_dividendos_classe_acao. | R$ | 2010 a 2026 |
| `data_pagamento_dividendo` | `Data_Pagamento_Dividendo` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data pagamento dividendo. Só na tabela fre_cia_aberta_distribuicao_dividendos_classe_acao. | — | 2010 a 2026 |
| `valor_passivo` | `Passivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: passivo. Só na tabela fre_cia_aberta_endividamento. | R$ | 2010 a 2026 |
| `indice_endividamento` | `Indice_Endividamento` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: indice endividamento. Só na tabela fre_cia_aberta_endividamento. | sem unidade definida pela fonte | 2010 a 2026 |
| `tipo_indice` | `Tipo_Indice` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo indice. Só na tabela fre_cia_aberta_endividamento. | — | 2010 a 2026 |
| `descricao_outro_indice` | `Descricao_Outro_Indice` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao outro indice. Só na tabela fre_cia_aberta_endividamento. | — | 2010 a 2026 |
| `data_operacao` | `Data_Operacao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data operacao. Só na tabela fre_cia_aberta_grupo_economico_reestruturacao. | — | 2010 a 2026 |
| `descricao_operacao` | `Descricao_Operacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao operacao. Só na tabela fre_cia_aberta_grupo_economico_reestruturacao. | — | 2010 a 2026 |
| `evento_societario` | `Evento_Societario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: evento societario. Só na tabela fre_cia_aberta_grupo_economico_reestruturacao. | — | 2010 a 2026 |
| `data_constituicao_emissor` | `Data_Constituicao_Emissor` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data constituicao emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `forma_constituicao_emissor` | `Forma_Constituicao_Emissor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: forma constituicao emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `sigla_pais_constituicao_emissor` | `Sigla_Pais_Constituicao_Emissor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: sigla pais constituicao emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `pais_constituicao_emissor` | `Pais_Constituicao_Emissor` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pais constituicao emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `prazo_duracao_emissor` | `Prazo_Duracao_Emissor` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: prazo duracao emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `data_registro_emissor` | `Data_Registro_Emissor` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data registro emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `requisicao_registro_emissor` | `Requisicao_Registro_Emissor` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: requisicao registro emissor. Só na tabela fre_cia_aberta_historico_emissor. | — | 2010 a 2026 |
| `codigo_conta` | `Codigo_Conta` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo conta. Só na tabela fre_cia_aberta_informacao_financeira. | — | 2010 a 2026 |
| `descricao_conta` | `Descricao_Conta` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao conta. Só na tabela fre_cia_aberta_informacao_financeira. | — | 2010 a 2026 |
| `informacao_financeira` | `Informacao_Financeira` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: informacao financeira. Só na tabela fre_cia_aberta_informacao_financeira. | — | 2010 a 2026 |
| `tipo_moeda` | `Tipo_Moeda` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo moeda. Só na tabela fre_cia_aberta_informacao_financeira. | — | 2010 a 2026 |
| `escala_moeda` | `Escala_Moeda` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: escala moeda. Só na tabela fre_cia_aberta_informacao_financeira. | — | 2010 a 2026 |
| `tipo_comite` | `Tipo_Comite` | texto | Tipo de comitê. Só na tabela fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `descricao_outros_comites` | `Descricao_Outros_Comites` | texto | Descrição de outros comitês. Só na tabela fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `cargo_ocupado` | `Cargo_Ocupado` | texto | Cargo ocupado. Só na tabela fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `descricao_outro_cargo_ocupado` | `Descricao_Outro_Cargo_Ocupado` | texto | Descrição de outros cargos ocupados. Só na tabela fre_cia_aberta_membro_comite. | — | 2010 a 2026 |
| `tipo_obrigacao` | `Tipo_Obrigacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo obrigacao. Só na tabela fre_cia_aberta_obrigacao. | — | 2010 a 2026 |
| `tipo_garantia` | `Tipo_Garantia` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo garantia. Só na tabela fre_cia_aberta_obrigacao. | — | 2010 a 2026 |
| `descricao_outras_garantias` | `Descricao_Outras_Garantias` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao outras garantias. Só na tabela fre_cia_aberta_obrigacao. | — | 2010 a 2026 |
| `valor_divida_inferior_1_ano` | `Divida_Inferior_1_Ano` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: divida inferior 1 ano. Só na tabela fre_cia_aberta_obrigacao. | R$ | 2010 a 2026 |
| `valor_divida_1a3anos` | `Divida_1a3Anos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: divida 1a3anos. Só na tabela fre_cia_aberta_obrigacao. | R$ | 2010 a 2026 |
| `valor_divida_3a5anos` | `Divida_3a5Anos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: divida 3a5anos. Só na tabela fre_cia_aberta_obrigacao. | R$ | 2010 a 2026 |
| `valor_divida_superior_5anos` | `Divida_Superior_5Anos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: divida superior 5anos. Só na tabela fre_cia_aberta_obrigacao. | R$ | 2010 a 2026 |
| `valor_divida_total` | `Divida_Total` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: divida total. Só na tabela fre_cia_aberta_obrigacao. | R$ | 2010 a 2026 |
| `quantidade_investidor_institucional` | `Quantidade_Investidor_Institucional` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade investidor institucional. Só na tabela fre_cia_aberta_outro_valor_mobiliario. | unidades | 2010 a 2026 |
| `caracteristicas_valores_mobiliarios_divida` | `Caracteristicas_Valores_Mobiliarios_Divida` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: caracteristicas valores mobiliarios divida. Só na tabela fre_cia_aberta_outro_valor_mobiliario. | — | 2010 a 2026 |
| `razao_social` | `Razao_Social` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: razao social. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `cnpj_sociedade` | `CNPJ_Sociedade` / `CNPJ` | texto | Cadastro Nacional de Pessoas Jurídicas. Só na tabela fre_cia_aberta_participacao_sociedade. Fica como a fonte publica (com máscara e, em poucas linhas, `NA`). | — | 2010 a 2026 |
| `tipo_sociedade` | `Tipo_Sociedade` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: tipo sociedade. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `descricao_atividades` | `Descricao_Atividades` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao atividades. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `pais_sede` | `Pais_Sede` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pais sede. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `sigla_uf_sede` | `UF_Sede` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: uf sede. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `nome_municipio_sede` | `Municipio_Sede` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: municipio sede. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `valor_participacao_emissor` | `Participacao_Emissor` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: participacao emissor. Só na tabela fre_cia_aberta_participacao_sociedade. | R$ | 2010 a 2026 |
| `possui_registro_cvm` | `Possui_Registro_CVM` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: possui registro cvm. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `razao_aquisicao_manutencao` | `Razao_Aquisicao_Manutencao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: razao aquisicao manutencao. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `data_valor_mercado` | `Data_Valor_Mercado` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data valor mercado. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `data_valor_contabil` | `Data_Valor_Contabil` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data valor contabil. Só na tabela fre_cia_aberta_participacao_sociedade. | — | 2010 a 2026 |
| `valor_mercado` | `Valor_Mercado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor mercado. Só na tabela fre_cia_aberta_participacao_sociedade. | R$ | 2010 a 2026 |
| `valor_contabil` | `Valor_Contabil` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor contabil. Só na tabela fre_cia_aberta_participacao_sociedade. | R$ | 2010 a 2026 |
| `data_encerramento` | `Data_Encerramento` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data encerramento. Só na tabela fre_cia_aberta_participacao_sociedade_valorizacao_acao. | — | 2010 a 2026 |
| `variacao_percentual_valor_contabil` | `Variacao_Percentual_Valor_Contabil` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: variacao percentual valor contabil. Só na tabela fre_cia_aberta_participacao_sociedade_valorizacao_acao. | sem unidade definida pela fonte | 2010 a 2026 |
| `variacao_percentual_valor_mercado` | `Variacao_Percentual_Valor_Mercado` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: variacao percentual valor mercado. Só na tabela fre_cia_aberta_participacao_sociedade_valorizacao_acao. | sem unidade definida pela fonte | 2010 a 2026 |
| `valor_montante_dividendos_recebidos` | `Valor_Montante_Dividendos_Recebidos` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor montante dividendos recebidos. Só na tabela fre_cia_aberta_participacao_sociedade_valorizacao_acao. | R$ | 2010 a 2026 |
| `data_inicio_recompra` | `Data_Inicio_Recompra` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data inicio recompra. Só na tabela fre_cia_aberta_plano_recompra. | — | 2010 a 2026 |
| `data_fim_recompra` | `Data_Fim_Recompra` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data fim recompra. Só na tabela fre_cia_aberta_plano_recompra. | — | 2010 a 2026 |
| `valor_reserva_disponivel_recompra` | `Valor_Reserva_Disponivel_Recompra` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor reserva disponivel recompra. Só na tabela fre_cia_aberta_plano_recompra. | R$ | 2010 a 2026 |
| `outras_caracteristicas_importantes` | `Outras_Caracteristicas_Importantes` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras caracteristicas importantes. Só na tabela fre_cia_aberta_plano_recompra. | — | 2010 a 2026 |
| `quantidade_prevista` | `Quantidade_Prevista` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade prevista. Só na tabela fre_cia_aberta_plano_recompra_classe_acao. | unidades | 2010 a 2026 |
| `percentual_previsto` | `Percentual_Previsto` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual previsto. Só na tabela fre_cia_aberta_plano_recompra_classe_acao. | % | 2010 a 2026 |
| `percentual_adquirido` | `Percentual_Adquirido` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual adquirido. Só na tabela fre_cia_aberta_plano_recompra_classe_acao. | % | 2010 a 2026 |
| `orgao_aprovacao` | `Orgao_Aprovacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: orgao aprovacao. Só na tabela fre_cia_aberta_politica_negociacao. | — | 2010 a 2026 |
| `principais_caracteristicas` | `Principais_Caracteristicas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: principais caracteristicas. Só na tabela fre_cia_aberta_politica_negociacao. | — | 2010 a 2026 |
| `vedacao_procedimentos_fiscalizacao` | `Vedacao_Procedimentos_Fiscalizacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: vedacao procedimentos fiscalizacao. Só na tabela fre_cia_aberta_politica_negociacao. | — | 2010 a 2026 |
| `cargo_pessoa_vinculada` | `Cargo_Pessoa_Vinculada` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cargo pessoa vinculada. Só na tabela fre_cia_aberta_politica_negociacao_cargo. | — | 2010 a 2026 |
| `nome_acionista` | `Acionista` | texto | Nome do acionista. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `tipo_pessoa_acionista` | `Tipo_Pessoa_Acionista` | texto | Tipo de pessoa do acionista. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `cpf_cnpj_acionista` | `CPF_CNPJ_Acionista` | texto | CPF/CNPJ do acionista. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `codigo_acionista_relacionado` | `ID_Acionista_Relacionado` | texto | Identificador único do acionista relacionado na hierarquia de controle. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `nome_acionista_relacionado` | `Acionista_Relacionado` | texto | Nome do acionista relacionado na hierarquia de controle. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `tipo_pessoa_acionista_relacionado` | `Tipo_Pessoa_Acionista_Relacionado` | texto | Tipo de pessoa do acionista relacionado na hierarquia de controle. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `cpf_cnpj_acionista_relacionado` | `CPF_CNPJ_Acionista_Relacionado` | texto | CPF/CNPJ do acionista relacionado na hierarquia de controle. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `quantidade_acao_ordinaria_circulacao` | `Quantidade_Acao_Ordinaria_Circulacao` | inteiro | Quantidade de ações ordinárias em circulação. Só na tabela fre_cia_aberta_posicao_acionaria. | ações | 2010 a 2026 |
| `percentual_acao_ordinaria_circulacao` | `Percentual_Acao_Ordinaria_Circulacao` | número | Percentual de ações ordinárias em circulação. Só na tabela fre_cia_aberta_posicao_acionaria. | % | 2010 a 2026 |
| `quantidade_acao_preferencial_circulacao` | `Quantidade_Acao_Preferencial_Circulacao` | inteiro | Quantidade de ações preferenciais em circulação. Só na tabela fre_cia_aberta_posicao_acionaria. | ações | 2010 a 2026 |
| `percentual_acao_preferencial_circulacao` | `Percentual_Acao_Preferencial_Circulacao` | número | Percentual de ações preferenciais em circulação. Só na tabela fre_cia_aberta_posicao_acionaria. | % | 2010 a 2026 |
| `nacionalidade` | `Nacionalidade` | texto | Nacionalidade. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `residente_exterior` | `Residente_Exterior` | lógico | Indica se o acionista é residente no exterior. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `nome_representante_legal` | `Representante_Legal` | texto | Nome do representante legal. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `tipo_pessoa_representante_legal` | `Tipo_Pessoa_Representante_Legal` | texto | Tipo de pessoa do representante legal. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `cpf_cnpj_representante_legal` | `CPF_CNPJ_Representante_legal` | texto | CPF/CNPJ do representante legal. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `data_composicao_capital_social` | `Data_Composicao_Capital_Social` | data | Data de composição do capital social. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `data_ultima_alteracao` | `Data_Ultima_Alteracao` | data | Data da última alteração. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `acionista_controlador` | `Acionista_Controlador` | lógico | Indica se acionista é controlador. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `participante_acordo_acionistas` | `Participante_Acordo_Acionistas` | lógico | Indica se acionista participa do acordo de acionistas. Só na tabela fre_cia_aberta_posicao_acionaria. | — | 2010 a 2026 |
| `percentual_acoes` | `Percentual_Acoes` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual acoes. Só na tabela fre_cia_aberta_posicao_acionaria_classe_acao. | % | 2010 a 2026 |
| `nome_emissor` | `Nome_Emissor` | texto | Nome do Emissor. Só na tabela fre_cia_aberta_relacao_familiar. | — | 2010 a 2026 |
| `cnpj_emissor` | `CNPJ_Emissor` | texto | CNPJ do emissor. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fre_cia_aberta_relacao_familiar. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `cpf_pessoa_relacionada` | `CPF_Pessoa_Relacionada` | texto | CPF da pessoa relacionada. Só dígitos, com 11 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fre_cia_aberta_relacao_familiar. | — | 2010 a 2026 |
| `nome_emissor_pessoa_relacionada` | `Nome_Emissor_Pessoa_Relacionada` | texto | Nome do emissor (Pessoa Relacionada). Só na tabela fre_cia_aberta_relacao_familiar. | — | 2010 a 2026 |
| `cnpj_emissor_pessoa_relacionada` | `CNPJ_Emissor_Pessoa_Relacionada` | texto | Nome do emissor (Pessoa Relacionada). Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela fre_cia_aberta_relacao_familiar. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2010 a 2026 |
| `tipo_parentesco` | `Tipo_Parentesco` | texto | Tipo de parentesco. Só na tabela fre_cia_aberta_relacao_familiar. | — | 2010 a 2026 |
| `tipo_pessoa_relacionada` | `Tipo_Pessoa_Relacionada` | texto | Tipo de Pessoa Relacionada. Só na tabela fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `documento_pessoa_relacionada` | `Documento_Pessoa_Relacionada` | texto | CPF/CNPJ da Pessoa Relacionada. Só na tabela fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `categoria_pessoa_relacionada` | `Categoria_Pessoa_Relacionada` | texto | Tipo ou categoria da Pessoa Relacionada. Só na tabela fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `tipo_relacao` | `Tipo_Relacao` | texto | Tipo de Relação. Só na tabela fre_cia_aberta_relacao_subordinacao. | — | 2010 a 2026 |
| `valor_maior_remuneracao` | `Valor_Maior_Remuneracao` | decimal | Valor da maior remuneração individual. Só na tabela fre_cia_aberta_remuneracao_maxima_minima_media. | R$ | 2010 a 2026 |
| `valor_menor_remuneracao` | `Valor_Menor_Remuneracao` | decimal | Valor da menor remuneração individual. Só na tabela fre_cia_aberta_remuneracao_maxima_minima_media. | R$ | 2010 a 2026 |
| `valor_medio_remuneracao` | `Valor_Medio_Remuneracao` | decimal | Valor médio de remuneração individual. Só na tabela fre_cia_aberta_remuneracao_maxima_minima_media. | R$ | 2010 a 2026 |
| `total_remuneracao` | `Total_Remuneracao` | decimal | Total da remuneração. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `total_remuneracao_orgao` | `Total_Remuneracao_Orgao` | decimal | Total da remuneração do órgão. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_salario` | `Salario` | decimal | Salário. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_beneficios_diretos_indiretos` | `Beneficios_Diretos_Indiretos` | decimal | Benefícios diretos e indiretos. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_participacoes_comites` | `Participacoes_Comites` | decimal | Participações em comitês. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_outros_valores_fixos` | `Outros_Valores_Fixos` | decimal | Outros valores fixos. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `descricao_outros_remuneracoes_fixas` | `Descricao_Outros_Remuneracoes_Fixas` | texto | Descrição de outras remunerações fixas. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | — | 2010 a 2026 |
| `valor_bonus` | `Bonus` | decimal | Bônus. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_participacao_resultados` | `Participacao_Resultados` | decimal | Participação de resultados. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_participacao_reunioes` | `Participacao_Reunioes` | decimal | Participação em reuniões. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_outros_valores_variaveis` | `Outros_Valores_Variaveis` | decimal | Outros valores variáveis. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_comissoes` | `Comissoes` | decimal | Comissões. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `descricao_outros_remuneracoes_variaveis` | `Descricao_Outros_Remuneracoes_Variaveis` | texto | Descrição de outras remunerações variáveis. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | — | 2010 a 2026 |
| `valor_posicao_emprego` | `Pos_emprego` | decimal | Pós-Emprego. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `valor_cessacao_cargo` | `Cessacao_Cargo` | decimal | Cessação do cargo. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | R$ | 2010 a 2026 |
| `quantidade_baseada_acoes` | `Baseada_Acoes` | decimal | Baseada em ações. Só na tabela fre_cia_aberta_remuneracao_total_orgao. | ações | 2010 a 2026 |
| `nome_responsavel` | `Nome_Responsavel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: nome responsavel. Só na tabela fre_cia_aberta_responsavel. | — | 2010 a 2026 |
| `cargo_responsavel` | `Cargo_Responsavel` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cargo responsavel. Só na tabela fre_cia_aberta_responsavel. | — | 2010 a 2026 |
| `parte_relacionada` | `Parte_Relacionada` | texto | Parte Relacionada. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `tipo_pessoa` | `Tipo_Pessoa` | texto | Tipo de pessoa. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `documento_parte_relacionada` | `Documento_Parte_Relacionada` | texto | Documento da Parte Relacionada. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `relacao_emissor` | `Relacao_Emissor` | texto | Relação com o emissor. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `data_transacao` | `Data_Transacao` | data | Data da transação. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `objeto_contrato` | `Objeto_Contrato` | texto | Objeto do contrato. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `montante_envolvido` | `Montante_Envolvido` | decimal | Montante envolvido. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | R$ | 2010 a 2026 |
| `saldo_existente` | `Saldo_Existente` | texto | Saldo existente. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `montante_interesse_parte_relacionada` | `Montante_Interesse_Parte_Relacionada` | texto | Montante correspondente ao interesse da parte relacionada no negócio. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `garantia_seguro` | `Garantia_Seguro` | texto | Garantias e seguros. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `duracao_transacao` | `Duracao_Transacao` | texto | Duração da transação. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `emprestimo_divida` | `Emprestimo_Divida` | lógico | Indica se a transação é empréstimo ou outro tipo de dívida. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `rescisao` | `Rescisao` | texto | Rescisão. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `natureza_razao_operacao` | `Natureza_Razao_Operacao` | texto | Natureza e razão para operação. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `taxa_juros` | `Taxa_Juros` | texto | Taxa de juros. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `posicao_contratual_emissor` | `Posicao_Contratual_Emissor` | texto | Indica se o emissor é credor ou devedor. Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `especificacao_posicao_contratual_emissor` | `Especificacao_Posicao_Contratual_Emissor` | texto | Especificação quando a posição contratual do emissor for "Outra". Só na tabela fre_cia_aberta_transacao_parte_relacionada. | — | 2010 a 2026 |
| `quantidade_inicial` | `Quantidade_Inicial` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade inicial. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | unidades | 2010 a 2026 |
| `valor_total_inicial` | `Valor_Total_Inicial` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total inicial. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `valor_preco_medio_inicial` | `Valor_Preco_Medio_Inicial` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco medio inicial. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `valor_total_adquirido` | `Valor_Total_Adquirido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total adquirido. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `valor_preco_medio_adquirido` | `Valor_Preco_Medio_Adquirido` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco medio adquirido. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `quantidade_alienada` | `Quantidade_Alienada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade alienada. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | unidades | 2010 a 2026 |
| `valor_total_alienado` | `Valor_Total_Alienado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total alienado. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `valor_preco_medio_alienado` | `Valor_Preco_Medio_Alienado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco medio alienado. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `quantidade_cancelada` | `Quantidade_Cancelada` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade cancelada. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | unidades | 2010 a 2026 |
| `valor_total_cancelado` | `Valor_Total_Cancelado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total cancelado. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `valor_preco_medio_cancelado` | `Valor_Preco_Medio_Cancelado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco medio cancelado. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `quantidade_final` | `Quantidade_Final` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade final. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | unidades | 2010 a 2026 |
| `valor_total_final` | `Valor_Total_Final` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor total final. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `valor_preco_medio_final` | `Valor_Preco_Medio_Final` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor preco medio final. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | R$ | 2010 a 2026 |
| `percentual_relacao_valores_mobiliarios_circulacao` | `Percentual_Relacao_Valores_Mobiliarios_Circulacao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual relacao valores mobiliarios circulacao. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_movimentacao. | % | 2010 a 2026 |
| `quantidade_valor_mobiliario` | `Quantidade_Valor_Mobiliario` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade valor mobiliario. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio. | unidades | 2010 a 2026 |
| `data_aquisicao` | `Data_Aquisicao` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data aquisicao. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio. | — | 2010 a 2026 |
| `percentual_circulacao` | `Percentual_Circulacao` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual circulacao. Só na tabela fre_cia_aberta_valor_mobiliario_tesouraria_ultimo_exercicio. | % | 2010 a 2026 |
| `data_fim_trimestre` | `Data_Fim_Trimestre` | data | Sem descrição no dicionário da CVM; pelo nome da coluna: data fim trimestre. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | — | 2010 a 2026 |
| `mercado_valor_mobiliario` | `Mercado_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: mercado valor mobiliario. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | — | 2010 a 2026 |
| `entidade_administradora_mercado` | `Entidade_Administradora_Mercado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: entidade administradora mercado. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | — | 2010 a 2026 |
| `descricao_outro_valor_mobiliario` | `Descricao_Outro_Valor_Mobiliario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao outro valor mobiliario. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | — | 2010 a 2026 |
| `valor_volume_negociado` | `Valor_Volume_Negociado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor volume negociado. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | R$ | 2010 a 2026 |
| `valor_maior_cotacao` | `Valor_Maior_Cotacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor maior cotacao. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | R$ | 2010 a 2026 |
| `valor_menor_cotacao` | `Valor_Menor_Cotacao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor menor cotacao. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | R$ | 2010 a 2026 |
| `valor_cotacao_media` | `Valor_Cotacao_Media` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor cotacao media. Só na tabela fre_cia_aberta_volume_valor_mobiliario. | R$ | 2010 a 2026 |
| `valor_nominal` | `Valor_Nominal` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor nominal. Só na tabela fre_cia_aberta_titulo_exterior. | R$ | 2010 a 2026 |
| `condicao_conversibilidade` | `Condicao_Conversibilidade` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: condicao conversibilidade. Só na tabela fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `possibilidade_resgate` | `Possibilidade_Resgate` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: possibilidade resgate. Só na tabela fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `hipotese_calculo_resgate` | `Hipotese_Calculo_Resgate` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: hipotese calculo resgate. Só na tabela fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `caracteristicas_divida` | `Caracteristicas_Divida` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: caracteristicas divida. Só na tabela fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `outras_caracteristicas` | `Outras_Caracteristicas` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: outras caracteristicas. Só na tabela fre_cia_aberta_titulo_exterior. | — | 2010 a 2026 |
| `quantidade_investidor` | `Quantidade_Investidor` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade investidor. Só na tabela fre_cia_aberta_titular_valor_mobiliario. | unidades | 2010 a 2026 |
| `pais_negociacao` | `Pais_Negociacao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: pais negociacao. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `nome_mercado` | `Mercado` | texto | Nome do Mercado. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `administradora` | `Administradora` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: administradora. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `data_inicio_listagem` | `Data_Inicio_Listagem` | data | Data de início de listagem. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `percentual` | `Percentual` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: percentual. Só na tabela fre_cia_aberta_mercado_estrangeiro. | % | 2010 a 2026 |
| `descricao_segmento` | `Descricao_Segmento` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao segmento. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `descricao_proporcao_certificado` | `Descricao_Proporcao_Certificado` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao proporcao certificado. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `descricao_banco_depositario` | `Descricao_Banco_Depositario` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao banco depositario. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `descricao_instituicao_custodiante` | `Descricao_Instituicao_Custodiante` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: descricao instituicao custodiante. Só na tabela fre_cia_aberta_mercado_estrangeiro. | — | 2010 a 2026 |
| `preco_medio_ponderado_aquisicao` | `Preco_Medio_Ponderado_Aquisicao` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: preco medio ponderado aquisicao. Só na tabela fre_cia_aberta_acao_entregue. | R$ | 2010 a 2026 |
| `preco_medio_ponderado_mercado` | `Preco_Medio_Ponderado_Mercado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: preco medio ponderado mercado. Só na tabela fre_cia_aberta_acao_entregue. | R$ | 2010 a 2026 |
| `valor_diferenca_aquisicao_mercado` | `Valor_Diferenca_Aquisicao_Mercado` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor diferenca aquisicao mercado. Só na tabela fre_cia_aberta_acao_entregue. | R$ | 2010 a 2026 |
| `codigo_posicao` | `Codigo_Posicao` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: codigo posicao. Só na tabela fre_cia_aberta_empregado_PCD. | — | 2010 a 2026 |
| `quantidade_norte` | `Quantidade_Norte` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade norte. Só na tabela fre_cia_aberta_empregado_posicao_local. | unidades | 2010 a 2026 |
| `quantidade_nordeste` | `Quantidade_Nordeste` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade nordeste. Só na tabela fre_cia_aberta_empregado_posicao_local. | unidades | 2010 a 2026 |
| `quantidade_centro_oeste` | `Quantidade_Centro_Oeste` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade centro oeste. Só na tabela fre_cia_aberta_empregado_posicao_local. | unidades | 2010 a 2026 |
| `quantidade_sudeste` | `Quantidade_Sudeste` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade sudeste. Só na tabela fre_cia_aberta_empregado_posicao_local. | unidades | 2010 a 2026 |
| `quantidade_sul` | `Quantidade_Sul` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade sul. Só na tabela fre_cia_aberta_empregado_posicao_local. | unidades | 2010 a 2026 |
| `quantidade_exterior` | `Quantidade_Exterior` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: quantidade exterior. Só na tabela fre_cia_aberta_empregado_posicao_local. | unidades | 2010 a 2026 |
| `valor_diluicao_potencial` | `Diluicao_Potencial` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: diluicao potencial. Só na tabela fre_cia_aberta_remuneracao_acao. | R$ | 2010 a 2026 |
| `preco_medio_ponderado_opcoes_em_aberto` | `Preco_Medio_Ponderado_Opcoes_Em_Aberto` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: preco medio ponderado opcoes em aberto. Só na tabela fre_cia_aberta_remuneracao_acao. | R$ | 2010 a 2026 |
| `preco_medio_ponderado_opcoes_perdidas` | `Preco_Medio_Ponderado_Opcoes_Perdidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: preco medio ponderado opcoes perdidas. Só na tabela fre_cia_aberta_remuneracao_acao. | R$ | 2010 a 2026 |
| `preco_medio_ponderado_opcoes_exercidas` | `Preco_Medio_Ponderado_Opcoes_Exercidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: preco medio ponderado opcoes exercidas. Só na tabela fre_cia_aberta_remuneracao_acao. | R$ | 2010 a 2026 |
| `valor_bonus_valor_minimo` | `Bonus_Valor_Minimo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: bonus valor minimo. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_bonus_valor_maximo` | `Bonus_Valor_Maximo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: bonus valor maximo. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_bonus_valor_metas_atingidas` | `Bonus_Valor_Metas_Atingidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: bonus valor metas atingidas. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_bonus_valor_efetivo` | `Bonus_Valor_Efetivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: bonus valor efetivo. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_participacao_valor_minimo` | `Participacao_Valor_Minimo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: participacao valor minimo. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_participacao_valor_maximo` | `Participacao_Valor_Maximo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: participacao valor maximo. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_participacao_valor_metas_atingidas` | `Participacao_Valor_Metas_Atingidas` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: participacao valor metas atingidas. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |
| `valor_participacao_valor_efetivo` | `Participacao_Valor_Efetivo` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: participacao valor efetivo. Só na tabela fre_cia_aberta_remuneracao_variavel. | R$ | 2010 a 2026 |

## No lake
- Dataset `cvm/cia-fre`, particionado por `ano`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/cia-fre.columns.toml`, empacotado com o fetcher): nomes por extenso (`CNPJ_CIA` vira `cnpj`, `DT_REFER` vira `data_referencia_documento`, `CD_CVM` vira `codigo_cvm`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 382 colunas: é a união das colunas das 61 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`cia-fre.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- O FRE é reentregue com frequência: o mesmo `cnpj` pode ter várias versões no mesmo ano (`versao`); use a maior para o retrato mais recente.
- O formulário tem muitas tabelas que mudam de composição entre anos; a lista de tabelas da seção Conteúdo é a dos arquivos convertidos nesta página.
- **Dados de contato e identificação.** Há colunas de endereço, telefone, e-mail ou cpf (`cpf`, ...); parte pode ser de pessoa física. O fetcher e o lake preservam o que a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 382 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cpf_auditor`, `cnpj_auditor`, `cpf_responsavel_tecnico`, `cep`, `cnpj_emissor`, `cpf_pessoa_relacionada`, `cnpj_emissor_pessoa_relacionada` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cnpj_sociedade` (tem `NA` em poucas linhas), `cpf`, `cpf_administrador`, `cpf_cnpj_acionista`, `cpf_cnpj_acionista_relacionado`, `cpf_cnpj_representante_legal` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Linhas por ano nos arquivos convertidos.

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/cvm/cia-fre/**/*.parquet', hive_partitioning = true, union_by_name = true, filename = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/FRE/
