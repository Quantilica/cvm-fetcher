---
dataset:
  id: fidc-inf-mensal
  fonte: cvm
  titulo: "FIDC: Documentos: Informe Mensal (CVM)"
  resumo: "Informe mensal dos Fundos de Investimento em Direitos Creditórios (FIDC): carteira por segmento e por prazo, inadimplência, cotistas, cotas, rentabilidade, liquidez e garantias, em 18 tabelas que seguem os itens do Anexo A da Instrução CVM 489."
  orgao: Comissão de Valores Mobiliários (CVM)
  pagina_oficial: https://dados.cvm.gov.br/dataset/fidc-doc-inf_mensal
  licenca: "Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fidc-doc-inf_mensal"
  periodicidade: "mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses"
  cobertura: {inicio: 2025-01, fim: em-curso}
  unidade: "o informe mensal de uma classe de FIDC; nas tabelas `tab_viii`, `tab_x_1` a `tab_x_4` e `tab_x_6`, uma linha por classe e série (ou sequencial)"
  granularidade: {espacial: "nacional (sem recorte geográfico)", temporal: "mensal (competência, `DT_COMPTC`)"}
  formato_bruto: "ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM"
  lake: {estado: convertido, particoes: [ano, mes], chave: [], colunas: 390}
  unidades_de_medida:
    quantidade_cota_tab_x: "cotas"
    valor_passivo_tab_iii: "R$"
    valor_pagar_tab_iii_a: "R$"
    valor_curto_prazo_tab_iii_a1: "R$"
    valor_longo_prazo_tab_iii_a2: "R$"
    valor_posicao_derivativos_tab_iii_b: "R$"
    valor_termo_tab_iii_b1: "R$"
    valor_opcao_tab_iii_b2: "R$"
    valor_futuro_tab_iii_b3: "R$"
    valor_swap_pagar_tab_iii_b4: "R$"
    valor_carteira_tab_ii: "R$"
    valor_industrial_tab_ii_a: "R$"
    valor_imobiliario_tab_ii_b: "R$"
    valor_comercial_tab_ii_c: "R$"
    valor_comercial_tab_ii_c1: "R$"
    valor_varejo_tab_ii_c2: "R$"
    valor_arrendamento_tab_ii_c3: "R$"
    valor_servico_tab_ii_d: "R$"
    valor_servico_tab_ii_d1: "R$"
    valor_servico_publico_tab_ii_d2: "R$"
    valor_servico_educacao_tab_ii_d3: "R$"
    valor_entretenimento_tab_ii_d4: "R$"
    valor_agronegocio_tab_ii_e: "R$"
    valor_financeiro_tab_ii_f: "R$"
    valor_credito_pessoa_tab_ii_f1: "R$"
    valor_credito_pessoa_consignado_tab_ii_f2: "R$"
    valor_credito_corp_tab_ii_f3: "R$"
    valor_midmarket_tab_ii_f4: "R$"
    valor_veiculo_tab_ii_f5: "R$"
    valor_imobiliario_empresa_tab_ii_f6: "R$"
    valor_imobiliario_resid_tab_ii_f7: "R$"
    valor_outro_tab_ii_f8: "R$"
    valor_credito_tab_ii_g: "R$"
    valor_factor_tab_ii_h: "R$"
    valor_pessoa_tab_ii_h1: "R$"
    valor_corp_tab_ii_h2: "R$"
    valor_setor_publico_tab_ii_i: "R$"
    valor_precatorios_tab_ii_i1: "R$"
    valor_tributarios_tab_ii_i2: "R$"
    valor_royalties_tab_ii_i3: "R$"
    valor_outro_tab_ii_i4: "R$"
    valor_judicial_tab_ii_j: "R$"
    valor_marca_tab_ii_k: "R$"
    valor_patrimonio_liquido_tab_iv_a: "R$"
    valor_patrimonio_liquido_medio_tab_iv_b: "R$"
    taxa_desconto_compra_minimo_tab_ix_a1_1_1: "%"
    taxa_desconto_compra_media_tab_ix_a1_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_a1_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_a1_2_1: "%"
    taxa_desconto_venda_media_tab_ix_a1_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_a1_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_a2_1_1: "%"
    taxa_desconto_compra_media_tab_ix_a2_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_a2_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_a2_2_1: "%"
    taxa_desconto_venda_media_tab_ix_a2_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_a2_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_b1_1_1: "%"
    taxa_desconto_compra_media_tab_ix_b1_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_b1_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_b1_2_1: "%"
    taxa_desconto_venda_media_tab_ix_b1_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_b1_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_b2_1_1: "%"
    taxa_desconto_compra_media_tab_ix_b2_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_b2_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_b2_2_1: "%"
    taxa_desconto_venda_media_tab_ix_b2_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_b2_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_c1_1_1: "%"
    taxa_desconto_compra_media_tab_ix_c1_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_c1_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_c1_2_1: "%"
    taxa_desconto_venda_media_tab_ix_c1_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_c1_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_c2_1_1: "%"
    taxa_desconto_compra_media_tab_ix_c2_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_c2_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_c2_2_1: "%"
    taxa_desconto_venda_media_tab_ix_c2_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_c2_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_d1_1_1: "%"
    taxa_desconto_compra_media_tab_ix_d1_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_d1_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_d1_2_1: "%"
    taxa_desconto_venda_media_tab_ix_d1_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_d1_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_d2_1_1: "%"
    taxa_desconto_compra_media_tab_ix_d2_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_d2_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_d2_2_1: "%"
    taxa_desconto_venda_media_tab_ix_d2_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_d2_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_e1_1_1: "%"
    taxa_desconto_compra_media_tab_ix_e1_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_e1_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_e1_2_1: "%"
    taxa_desconto_venda_media_tab_ix_e1_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_e1_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_e2_1_1: "%"
    taxa_desconto_compra_media_tab_ix_e2_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_e2_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_e2_2_1: "%"
    taxa_desconto_venda_media_tab_ix_e2_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_e2_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_f1_1_1: "%"
    taxa_desconto_compra_media_tab_ix_f1_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_f1_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_f1_2_1: "%"
    taxa_desconto_venda_media_tab_ix_f1_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_f1_2_3: "%"
    taxa_desconto_compra_minimo_tab_ix_f2_1_1: "%"
    taxa_desconto_compra_media_tab_ix_f2_1_2: "%"
    taxa_desconto_compra_maximo_tab_ix_f2_1_3: "%"
    taxa_desconto_venda_minimo_tab_ix_f2_2_1: "%"
    taxa_desconto_venda_media_tab_ix_f2_2_2: "%"
    taxa_desconto_venda_maximo_tab_ix_f2_2_3: "%"
    prazo_conversao_cota: "sem unidade definida pela fonte"
    prazo_pagto_resgate: "sem unidade definida pela fonte"
    valor_ativo_tab_i: "R$"
    valor_disp_tab_i1: "R$"
    valor_carteira_tab_i2: "R$"
    valor_direitos_creditorios_risco_tab_i2a: "R$"
    valor_credito_a_vencer_adimplente_tab_i2a1: "R$"
    valor_credito_a_vencer_inadimplente_tab_i2a2: "R$"
    valor_total_parcelas_inadimplentes_tab_i2a21: "R$"
    valor_credito_inadimplente_tab_i2a3: "R$"
    valor_credito_direitos_creditorios_performance_tab_i2a4: "R$"
    valor_credito_vencido_pendente_tab_i2a5: "R$"
    valor_credito_emp_recuperacao_tab_i2a6: "R$"
    valor_credito_receita_publica_tab_i2a7: "R$"
    valor_credito_acao_judic_tab_i2a8: "R$"
    valor_credito_fator_risco_tab_i2a9: "R$"
    valor_credito_diverso_tab_i2a10: "R$"
    valor_reducao_recuperacao_tab_i2a11: "R$"
    percentual_cedente_1_tab_i2a12: "%"
    percentual_cedente_2_tab_i2a12: "%"
    percentual_cedente_3_tab_i2a12: "%"
    percentual_cedente_4_tab_i2a12: "%"
    percentual_cedente_5_tab_i2a12: "%"
    percentual_cedente_6_tab_i2a12: "%"
    percentual_cedente_7_tab_i2a12: "%"
    percentual_cedente_8_tab_i2a12: "%"
    percentual_cedente_9_tab_i2a12: "%"
    valor_direitos_creditorios_sem_risco_tab_i2b: "R$"
    valor_credito_a_vencer_adimplente_tab_i2b1: "R$"
    valor_credito_a_vencer_inadimplente_tab_i2b2: "R$"
    valor_total_parcelas_inadimplentes_tab_i2b21: "R$"
    valor_credito_inadimplente_tab_i2b3: "R$"
    valor_credito_direitos_creditorios_performance_tab_i2b4: "R$"
    valor_credito_vencido_pendente_tab_i2b5: "R$"
    valor_credito_emp_recuperacao_tab_i2b6: "R$"
    valor_credito_receita_publica_tab_i2b7: "R$"
    valor_credito_acao_judic_tab_i2b8: "R$"
    valor_credito_fator_risco_tab_i2b9: "R$"
    valor_credito_diverso_tab_i2b10: "R$"
    valor_reducao_recuperacao_tab_i2b11: "R$"
    percentual_cedente_1_tab_i2b12: "%"
    percentual_cedente_2_tab_i2b12: "%"
    percentual_cedente_3_tab_i2b12: "%"
    percentual_cedente_4_tab_i2b12: "%"
    percentual_cedente_5_tab_i2b12: "%"
    percentual_cedente_6_tab_i2b12: "%"
    percentual_cedente_7_tab_i2b12: "%"
    percentual_cedente_8_tab_i2b12: "%"
    percentual_cedente_9_tab_i2b12: "%"
    valor_valores_mobiliarios_tab_i2c: "R$"
    valor_debenture_tab_i2c1: "R$"
    valor_cri_tab_i2c2: "R$"
    valor_nao_padronizado_comercial_tab_i2c3: "R$"
    valor_letra_financeiro_tab_i2c4: "R$"
    valor_cota_fundo_icvm555_tab_i2c5: "R$ por cota"
    valor_cota_fif_tab_i2c5: "R$ por cota"
    valor_outro_tab_i2c6: "R$"
    valor_titulo_publico_fed_tab_i2d: "R$"
    valor_cdb_tab_i2e: "R$"
    valor_operacao_comprom_tab_i2f: "R$"
    valor_outro_rf_tab_i2g: "R$"
    valor_cota_fidc_tab_i2h: "R$ por cota"
    valor_cota_fidc_nao_padronizado_tab_i2i: "R$ por cota"
    valor_contrato_futuro_tab_i2j: "R$"
    valor_debenture_cri_tab_i2: "R$"
    quantidade_cota_fidc_tab_i2: "cotas"
    valor_outro_ativo_tab_i2: "R$"
    valor_posicao_derivativos_tab_i3: "R$"
    valor_mercado_termo_tab_i3a: "R$"
    valor_mercado_opcao_tab_i3b: "R$"
    valor_mercado_futuro_tab_i3c: "R$"
    valor_difer_swap_tab_i3d: "R$"
    valor_cobertura_tab_i3e: "R$"
    valor_deposito_margem_tab_i3f: "R$"
    valor_outro_ativo_tab_i4: "R$"
    valor_curto_prazo_tab_i4a: "R$"
    valor_longo_prazo_tab_i4b: "R$"
    sequencial: "sem unidade definida pela fonte"
    valor: "R$"
    quantidade_direitos_creditorios_risco_tab_vii_a1_1: "unidades"
    valor_direitos_creditorios_risco_tab_vii_a1_2: "R$"
    quantidade_direitos_creditorios_sem_risco_tab_vii_a2_1: "unidades"
    valor_direitos_creditorios_sem_risco_tab_vii_a2_2: "R$"
    quantidade_dircredito_a_vencer_adimplente_tab_vii_a3_1: "unidades"
    valor_dircredito_a_vencer_adimplente_tab_vii_a3_2: "R$"
    quantidade_dircredito_a_vencer_inadimplente_tab_vii_a4_1: "unidades"
    valor_dircredito_a_vencer_inadimplente_tab_vii_a4_2: "R$"
    quantidade_dircredito_inadimplente_tab_vii_a5_1: "unidades"
    valor_dircredito_inadimplente_tab_vii_a5_2: "R$"
    quantidade_cedente_tab_vii_b1_1: "unidades"
    valor_cedente_tab_vii_b1_2: "R$"
    valor_contabil_cedente_tab_vii_b1_3: "R$"
    quantidade_prestador_tab_vii_b2_1: "unidades"
    valor_prestador_tab_vii_b2_2: "R$"
    valor_contabil_prestador_tab_vii_b2_3: "R$"
    quantidade_terceiro_tab_vii_b3_1: "unidades"
    valor_terceiro_tab_vii_b3_2: "R$"
    valor_contabil_terceiro_tab_vii_b3_3: "R$"
    quantidade_subst_tab_vii_c_1: "unidades"
    valor_subst_tab_vii_c_2: "R$"
    valor_contabil_subst_tab_vii_c_3: "R$"
    quantidade_recompra_tab_vii_d_1: "unidades"
    valor_recompra_tab_vii_d_2: "R$"
    valor_contabil_recompra_tab_vii_d_3: "R$"
    valor_direitos_creditorios_prazo_tab_vi_a: "R$"
    valor_prazo_vencimento_30_tab_vi_a1: "R$"
    valor_prazo_vencimento_60_tab_vi_a2: "R$"
    valor_prazo_vencimento_90_tab_vi_a3: "R$"
    valor_prazo_vencimento_120_tab_vi_a4: "R$"
    valor_prazo_vencimento_150_tab_vi_a5: "R$"
    valor_prazo_vencimento_180_tab_vi_a6: "R$"
    valor_prazo_vencimento_360_tab_vi_a7: "R$"
    valor_prazo_vencimento_720_tab_vi_a8: "R$"
    valor_prazo_vencimento_1080_tab_vi_a9: "R$"
    valor_prazo_vencimento_maior_1080_tab_vi_a10: "R$"
    valor_dircredito_inadimplente_tab_vi_b: "R$"
    valor_inadimplente_30_tab_vi_b1: "R$"
    valor_inadimplente_60_tab_vi_b2: "R$"
    valor_inadimplente_90_tab_vi_b3: "R$"
    valor_inadimplente_120_tab_vi_b4: "R$"
    valor_inadimplente_150_tab_vi_b5: "R$"
    valor_inadimplente_180_tab_vi_b6: "R$"
    valor_inadimplente_360_tab_vi_b7: "R$"
    valor_inadimplente_720_tab_vi_b8: "R$"
    valor_inadimplente_1080_tab_vi_b9: "R$"
    valor_inadimplente_maior_1080_tab_vi_b10: "R$"
    valor_direitos_creditorios_antecipado_tab_vi_c: "R$"
    valor_antecipado_30_tab_vi_c1: "R$"
    valor_antecipado_60_tab_vi_c2: "R$"
    valor_antecipado_90_tab_vi_c3: "R$"
    valor_antecipado_120_tab_vi_c4: "R$"
    valor_antecipado_150_tab_vi_c5: "R$"
    valor_antecipado_180_tab_vi_c6: "R$"
    valor_antecipado_360_tab_vi_c7: "R$"
    valor_antecipado_720_tab_vi_c8: "R$"
    valor_antecipado_1080_tab_vi_c9: "R$"
    valor_antecipado_maior_1080_tab_vi_c10: "R$"
    valor_direitos_creditorios_prazo_tab_v_a: "R$"
    valor_prazo_vencimento_30_tab_v_a1: "R$"
    valor_prazo_vencimento_60_tab_v_a2: "R$"
    valor_prazo_vencimento_90_tab_v_a3: "R$"
    valor_prazo_vencimento_120_tab_v_a4: "R$"
    valor_prazo_vencimento_150_tab_v_a5: "R$"
    valor_prazo_vencimento_180_tab_v_a6: "R$"
    valor_prazo_vencimento_360_tab_v_a7: "R$"
    valor_prazo_vencimento_720_tab_v_a8: "R$"
    valor_prazo_vencimento_1080_tab_v_a9: "R$"
    valor_prazo_vencimento_maior_1080_tab_v_a10: "R$"
    valor_dircredito_inadimplente_tab_v_b: "R$"
    valor_inadimplente_30_tab_v_b1: "R$"
    valor_inadimplente_60_tab_v_b2: "R$"
    valor_inadimplente_90_tab_v_b3: "R$"
    valor_inadimplente_120_tab_v_b4: "R$"
    valor_inadimplente_150_tab_v_b5: "R$"
    valor_inadimplente_180_tab_v_b6: "R$"
    valor_inadimplente_360_tab_v_b7: "R$"
    valor_inadimplente_720_tab_v_b8: "R$"
    valor_inadimplente_1080_tab_v_b9: "R$"
    valor_inadimplente_maior_1080_tab_v_b10: "R$"
    valor_direitos_creditorios_antecipado_tab_v_c: "R$"
    valor_antecipado_30_tab_v_c1: "R$"
    valor_antecipado_60_tab_v_c2: "R$"
    valor_antecipado_90_tab_v_c3: "R$"
    valor_antecipado_120_tab_v_c4: "R$"
    valor_antecipado_150_tab_v_c5: "R$"
    valor_antecipado_180_tab_v_c6: "R$"
    valor_antecipado_360_tab_v_c7: "R$"
    valor_antecipado_720_tab_v_c8: "R$"
    valor_antecipado_1080_tab_v_c9: "R$"
    valor_antecipado_maior_1080_tab_v_c10: "R$"
    numero_cotistas_senior_pessoa_fisica_tab_x: "cotistas"
    numero_cotistas_senior_pessoa_juridica_nao_financeira_tab_x: "cotistas"
    numero_cotistas_senior_banco_tab_x: "cotistas"
    numero_cotistas_senior_corretora_distribuicao_tab_x: "cotistas"
    numero_cotistas_senior_pessoa_juridica_financeira_tab_x: "cotistas"
    numero_cotistas_senior_invnr_tab_x: "cotistas"
    numero_cotistas_senior_eapc_tab_x: "cotistas"
    numero_cotistas_senior_efpc_tab_x: "cotistas"
    numero_cotistas_senior_rpps_tab_x: "cotistas"
    numero_cotistas_senior_seguradora_tab_x: "cotistas"
    numero_cotistas_senior_capitalizacao_tab_x: "cotistas"
    numero_cotistas_senior_cota_fidc_tab_x: "cotistas"
    numero_cotistas_senior_fii_tab_x: "cotistas"
    numero_cotistas_senior_outro_fi_tab_x: "cotistas"
    numero_cotistas_senior_clube_tab_x: "cotistas"
    numero_cotistas_senior_outro_tab_x: "cotistas"
    numero_cotistas_subord_pessoa_fisica_tab_x: "cotistas"
    numero_cotistas_subord_pessoa_juridica_nao_financeira_tab_x: "cotistas"
    numero_cotistas_subord_banco_tab_x: "cotistas"
    numero_cotistas_subord_corretora_distribuicao_tab_x: "cotistas"
    numero_cotistas_subord_pessoa_juridica_financeira_tab_x: "cotistas"
    numero_cotistas_subord_invnr_tab_x: "cotistas"
    numero_cotistas_subord_eapc_tab_x: "cotistas"
    numero_cotistas_subord_efpc_tab_x: "cotistas"
    numero_cotistas_subord_rpps_tab_x: "cotistas"
    numero_cotistas_subord_seguradora_tab_x: "cotistas"
    numero_cotistas_subord_capitalizacao_tab_x: "cotistas"
    numero_cotistas_subord_cota_fidc_tab_x: "cotistas"
    numero_cotistas_subord_fii_tab_x: "cotistas"
    numero_cotistas_subord_outro_fi_tab_x: "cotistas"
    numero_cotistas_subord_clube_tab_x: "cotistas"
    numero_cotistas_subord_outro_tab_x: "cotistas"
    numero_cotistas_tab_x: "cotistas"
    valor_scr_risco_devedor_aa_tab_x: "R$"
    valor_scr_risco_devedor_a_tab_x: "R$"
    valor_scr_risco_devedor_b_tab_x: "R$"
    valor_scr_risco_devedor_c_tab_x: "R$"
    valor_scr_risco_devedor_d_tab_x: "R$"
    valor_scr_risco_devedor_e_tab_x: "R$"
    valor_scr_risco_devedor_f_tab_x: "R$"
    valor_scr_risco_devedor_g_tab_x: "R$"
    valor_scr_risco_devedor_h_tab_x: "R$"
    valor_scr_risco_operacao_aa_tab_x: "R$"
    valor_scr_risco_operacao_a_tab_x: "R$"
    valor_scr_risco_operacao_b_tab_x: "R$"
    valor_scr_risco_operacao_c_tab_x: "R$"
    valor_scr_risco_operacao_d_tab_x: "R$"
    valor_scr_risco_operacao_e_tab_x: "R$"
    valor_scr_risco_operacao_f_tab_x: "R$"
    valor_scr_risco_operacao_g_tab_x: "R$"
    valor_scr_risco_operacao_h_tab_x: "R$"
    valor_debito_tributarios_tab_x: "R$"
    valor_cota_tab_x: "R$ por cota"
    valor_rentabilidade_mes_tab_x: "R$"
    valor_total_tab_x: "R$"
    valor_liquidez_0_tab_x: "R$"
    valor_liquidez_30_tab_x: "R$"
    valor_liquidez_60_tab_x: "R$"
    valor_liquidez_90_tab_x: "R$"
    valor_liquidez_180_tab_x: "R$"
    valor_liquidez_360_tab_x: "R$"
    valor_liquidez_maior_360_tab_x: "R$"
    percentual_desempenho_esperado_tab_x: "%"
    percentual_desempenho_real_tab_x: "%"
    valor_garantia_direitos_creditorios_tab_x: "R$"
    percentual_garantia_direitos_creditorios_tab_x: "%"
  dados_pessoais:
    - {coluna: cpf_cnpj_cedente_1_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_2_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_3_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_4_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_5_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_6_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_7_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_8_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_9_tab_i2a12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_1_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_2_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_3_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_4_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_5_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_6_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_7_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_8_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
    - {coluna: cpf_cnpj_cedente_9_tab_i2b12, categoria: "endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)"}
  eras: []
  revisado_em: 2026-11-16
  versao_fetcher: 0.4.0
---

# FIDC: Documentos: Informe Mensal

## Resumo

Informe mensal dos Fundos de Investimento em Direitos Creditórios (FIDC): carteira por segmento e por prazo, inadimplência, cotistas, cotas, rentabilidade, liquidez e garantias, em 18 tabelas que seguem os itens do Anexo A da Instrução CVM 489.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `cvm/fidc-inf-mensal` |
| Órgão | Comissão de Valores Mobiliários (CVM) |
| Página oficial | https://dados.cvm.gov.br/dataset/fidc-doc-inf_mensal |
| Licença | Open Data Commons Open Database License (ODbL), conforme o portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fidc-doc-inf_mensal |
| Periodicidade | mensal (um arquivo por mês); o portal declara atualização semanal para os últimos doze meses |
| Cobertura | 2025-01 a em-curso |
| Unidade (uma linha) | o informe mensal de uma classe de FIDC; nas tabelas `tab_viii`, `tab_x_1` a `tab_x_4` e `tab_x_6`, uma linha por classe e série (ou sequencial) |
| Granularidade | espacial: nacional (sem recorte geográfico); temporal: mensal (competência, `DT_COMPTC`) |
| Formato bruto | ZIP com um CSV por tabela (ponto e vírgula), um arquivo por período, no espelho público da CVM |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 390 |
| Unidades de medida | `quantidade_cota_tab_x`: cotas; `valor_passivo_tab_iii`: R$; `valor_pagar_tab_iii_a`: R$; `valor_curto_prazo_tab_iii_a1`: R$; `valor_longo_prazo_tab_iii_a2`: R$; `valor_posicao_derivativos_tab_iii_b`: R$; `valor_termo_tab_iii_b1`: R$; `valor_opcao_tab_iii_b2`: R$; `valor_futuro_tab_iii_b3`: R$; `valor_swap_pagar_tab_iii_b4`: R$; `valor_carteira_tab_ii`: R$; `valor_industrial_tab_ii_a`: R$; `valor_imobiliario_tab_ii_b`: R$; `valor_comercial_tab_ii_c`: R$; `valor_comercial_tab_ii_c1`: R$; `valor_varejo_tab_ii_c2`: R$; `valor_arrendamento_tab_ii_c3`: R$; `valor_servico_tab_ii_d`: R$; `valor_servico_tab_ii_d1`: R$; `valor_servico_publico_tab_ii_d2`: R$; `valor_servico_educacao_tab_ii_d3`: R$; `valor_entretenimento_tab_ii_d4`: R$; `valor_agronegocio_tab_ii_e`: R$; `valor_financeiro_tab_ii_f`: R$; `valor_credito_pessoa_tab_ii_f1`: R$; `valor_credito_pessoa_consignado_tab_ii_f2`: R$; `valor_credito_corp_tab_ii_f3`: R$; `valor_midmarket_tab_ii_f4`: R$; `valor_veiculo_tab_ii_f5`: R$; `valor_imobiliario_empresa_tab_ii_f6`: R$; `valor_imobiliario_resid_tab_ii_f7`: R$; `valor_outro_tab_ii_f8`: R$; `valor_credito_tab_ii_g`: R$; `valor_factor_tab_ii_h`: R$; `valor_pessoa_tab_ii_h1`: R$; `valor_corp_tab_ii_h2`: R$; `valor_setor_publico_tab_ii_i`: R$; `valor_precatorios_tab_ii_i1`: R$; `valor_tributarios_tab_ii_i2`: R$; `valor_royalties_tab_ii_i3`: R$; `valor_outro_tab_ii_i4`: R$; `valor_judicial_tab_ii_j`: R$; `valor_marca_tab_ii_k`: R$; `valor_patrimonio_liquido_tab_iv_a`: R$; `valor_patrimonio_liquido_medio_tab_iv_b`: R$; `taxa_desconto_compra_minimo_tab_ix_a1_1_1`: %; `taxa_desconto_compra_media_tab_ix_a1_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_a1_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_a1_2_1`: %; `taxa_desconto_venda_media_tab_ix_a1_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_a1_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_a2_1_1`: %; `taxa_desconto_compra_media_tab_ix_a2_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_a2_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_a2_2_1`: %; `taxa_desconto_venda_media_tab_ix_a2_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_a2_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_b1_1_1`: %; `taxa_desconto_compra_media_tab_ix_b1_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_b1_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_b1_2_1`: %; `taxa_desconto_venda_media_tab_ix_b1_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_b1_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_b2_1_1`: %; `taxa_desconto_compra_media_tab_ix_b2_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_b2_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_b2_2_1`: %; `taxa_desconto_venda_media_tab_ix_b2_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_b2_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_c1_1_1`: %; `taxa_desconto_compra_media_tab_ix_c1_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_c1_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_c1_2_1`: %; `taxa_desconto_venda_media_tab_ix_c1_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_c1_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_c2_1_1`: %; `taxa_desconto_compra_media_tab_ix_c2_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_c2_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_c2_2_1`: %; `taxa_desconto_venda_media_tab_ix_c2_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_c2_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_d1_1_1`: %; `taxa_desconto_compra_media_tab_ix_d1_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_d1_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_d1_2_1`: %; `taxa_desconto_venda_media_tab_ix_d1_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_d1_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_d2_1_1`: %; `taxa_desconto_compra_media_tab_ix_d2_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_d2_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_d2_2_1`: %; `taxa_desconto_venda_media_tab_ix_d2_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_d2_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_e1_1_1`: %; `taxa_desconto_compra_media_tab_ix_e1_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_e1_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_e1_2_1`: %; `taxa_desconto_venda_media_tab_ix_e1_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_e1_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_e2_1_1`: %; `taxa_desconto_compra_media_tab_ix_e2_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_e2_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_e2_2_1`: %; `taxa_desconto_venda_media_tab_ix_e2_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_e2_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_f1_1_1`: %; `taxa_desconto_compra_media_tab_ix_f1_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_f1_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_f1_2_1`: %; `taxa_desconto_venda_media_tab_ix_f1_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_f1_2_3`: %; `taxa_desconto_compra_minimo_tab_ix_f2_1_1`: %; `taxa_desconto_compra_media_tab_ix_f2_1_2`: %; `taxa_desconto_compra_maximo_tab_ix_f2_1_3`: %; `taxa_desconto_venda_minimo_tab_ix_f2_2_1`: %; `taxa_desconto_venda_media_tab_ix_f2_2_2`: %; `taxa_desconto_venda_maximo_tab_ix_f2_2_3`: %; `prazo_conversao_cota`: sem unidade definida pela fonte; `prazo_pagto_resgate`: sem unidade definida pela fonte; `valor_ativo_tab_i`: R$; `valor_disp_tab_i1`: R$; `valor_carteira_tab_i2`: R$; `valor_direitos_creditorios_risco_tab_i2a`: R$; `valor_credito_a_vencer_adimplente_tab_i2a1`: R$; `valor_credito_a_vencer_inadimplente_tab_i2a2`: R$; `valor_total_parcelas_inadimplentes_tab_i2a21`: R$; `valor_credito_inadimplente_tab_i2a3`: R$; `valor_credito_direitos_creditorios_performance_tab_i2a4`: R$; `valor_credito_vencido_pendente_tab_i2a5`: R$; `valor_credito_emp_recuperacao_tab_i2a6`: R$; `valor_credito_receita_publica_tab_i2a7`: R$; `valor_credito_acao_judic_tab_i2a8`: R$; `valor_credito_fator_risco_tab_i2a9`: R$; `valor_credito_diverso_tab_i2a10`: R$; `valor_reducao_recuperacao_tab_i2a11`: R$; `percentual_cedente_1_tab_i2a12`: %; `percentual_cedente_2_tab_i2a12`: %; `percentual_cedente_3_tab_i2a12`: %; `percentual_cedente_4_tab_i2a12`: %; `percentual_cedente_5_tab_i2a12`: %; `percentual_cedente_6_tab_i2a12`: %; `percentual_cedente_7_tab_i2a12`: %; `percentual_cedente_8_tab_i2a12`: %; `percentual_cedente_9_tab_i2a12`: %; `valor_direitos_creditorios_sem_risco_tab_i2b`: R$; `valor_credito_a_vencer_adimplente_tab_i2b1`: R$; `valor_credito_a_vencer_inadimplente_tab_i2b2`: R$; `valor_total_parcelas_inadimplentes_tab_i2b21`: R$; `valor_credito_inadimplente_tab_i2b3`: R$; `valor_credito_direitos_creditorios_performance_tab_i2b4`: R$; `valor_credito_vencido_pendente_tab_i2b5`: R$; `valor_credito_emp_recuperacao_tab_i2b6`: R$; `valor_credito_receita_publica_tab_i2b7`: R$; `valor_credito_acao_judic_tab_i2b8`: R$; `valor_credito_fator_risco_tab_i2b9`: R$; `valor_credito_diverso_tab_i2b10`: R$; `valor_reducao_recuperacao_tab_i2b11`: R$; `percentual_cedente_1_tab_i2b12`: %; `percentual_cedente_2_tab_i2b12`: %; `percentual_cedente_3_tab_i2b12`: %; `percentual_cedente_4_tab_i2b12`: %; `percentual_cedente_5_tab_i2b12`: %; `percentual_cedente_6_tab_i2b12`: %; `percentual_cedente_7_tab_i2b12`: %; `percentual_cedente_8_tab_i2b12`: %; `percentual_cedente_9_tab_i2b12`: %; `valor_valores_mobiliarios_tab_i2c`: R$; `valor_debenture_tab_i2c1`: R$; `valor_cri_tab_i2c2`: R$; `valor_nao_padronizado_comercial_tab_i2c3`: R$; `valor_letra_financeiro_tab_i2c4`: R$; `valor_cota_fundo_icvm555_tab_i2c5`: R$ por cota; `valor_cota_fif_tab_i2c5`: R$ por cota; `valor_outro_tab_i2c6`: R$; `valor_titulo_publico_fed_tab_i2d`: R$; `valor_cdb_tab_i2e`: R$; `valor_operacao_comprom_tab_i2f`: R$; `valor_outro_rf_tab_i2g`: R$; `valor_cota_fidc_tab_i2h`: R$ por cota; `valor_cota_fidc_nao_padronizado_tab_i2i`: R$ por cota; `valor_contrato_futuro_tab_i2j`: R$; `valor_debenture_cri_tab_i2`: R$; `quantidade_cota_fidc_tab_i2`: cotas; `valor_outro_ativo_tab_i2`: R$; `valor_posicao_derivativos_tab_i3`: R$; `valor_mercado_termo_tab_i3a`: R$; `valor_mercado_opcao_tab_i3b`: R$; `valor_mercado_futuro_tab_i3c`: R$; `valor_difer_swap_tab_i3d`: R$; `valor_cobertura_tab_i3e`: R$; `valor_deposito_margem_tab_i3f`: R$; `valor_outro_ativo_tab_i4`: R$; `valor_curto_prazo_tab_i4a`: R$; `valor_longo_prazo_tab_i4b`: R$; `sequencial`: sem unidade definida pela fonte; `valor`: R$; `quantidade_direitos_creditorios_risco_tab_vii_a1_1`: unidades; `valor_direitos_creditorios_risco_tab_vii_a1_2`: R$; `quantidade_direitos_creditorios_sem_risco_tab_vii_a2_1`: unidades; `valor_direitos_creditorios_sem_risco_tab_vii_a2_2`: R$; `quantidade_dircredito_a_vencer_adimplente_tab_vii_a3_1`: unidades; `valor_dircredito_a_vencer_adimplente_tab_vii_a3_2`: R$; `quantidade_dircredito_a_vencer_inadimplente_tab_vii_a4_1`: unidades; `valor_dircredito_a_vencer_inadimplente_tab_vii_a4_2`: R$; `quantidade_dircredito_inadimplente_tab_vii_a5_1`: unidades; `valor_dircredito_inadimplente_tab_vii_a5_2`: R$; `quantidade_cedente_tab_vii_b1_1`: unidades; `valor_cedente_tab_vii_b1_2`: R$; `valor_contabil_cedente_tab_vii_b1_3`: R$; `quantidade_prestador_tab_vii_b2_1`: unidades; `valor_prestador_tab_vii_b2_2`: R$; `valor_contabil_prestador_tab_vii_b2_3`: R$; `quantidade_terceiro_tab_vii_b3_1`: unidades; `valor_terceiro_tab_vii_b3_2`: R$; `valor_contabil_terceiro_tab_vii_b3_3`: R$; `quantidade_subst_tab_vii_c_1`: unidades; `valor_subst_tab_vii_c_2`: R$; `valor_contabil_subst_tab_vii_c_3`: R$; `quantidade_recompra_tab_vii_d_1`: unidades; `valor_recompra_tab_vii_d_2`: R$; `valor_contabil_recompra_tab_vii_d_3`: R$; `valor_direitos_creditorios_prazo_tab_vi_a`: R$; `valor_prazo_vencimento_30_tab_vi_a1`: R$; `valor_prazo_vencimento_60_tab_vi_a2`: R$; `valor_prazo_vencimento_90_tab_vi_a3`: R$; `valor_prazo_vencimento_120_tab_vi_a4`: R$; `valor_prazo_vencimento_150_tab_vi_a5`: R$; `valor_prazo_vencimento_180_tab_vi_a6`: R$; `valor_prazo_vencimento_360_tab_vi_a7`: R$; `valor_prazo_vencimento_720_tab_vi_a8`: R$; `valor_prazo_vencimento_1080_tab_vi_a9`: R$; `valor_prazo_vencimento_maior_1080_tab_vi_a10`: R$; `valor_dircredito_inadimplente_tab_vi_b`: R$; `valor_inadimplente_30_tab_vi_b1`: R$; `valor_inadimplente_60_tab_vi_b2`: R$; `valor_inadimplente_90_tab_vi_b3`: R$; `valor_inadimplente_120_tab_vi_b4`: R$; `valor_inadimplente_150_tab_vi_b5`: R$; `valor_inadimplente_180_tab_vi_b6`: R$; `valor_inadimplente_360_tab_vi_b7`: R$; `valor_inadimplente_720_tab_vi_b8`: R$; `valor_inadimplente_1080_tab_vi_b9`: R$; `valor_inadimplente_maior_1080_tab_vi_b10`: R$; `valor_direitos_creditorios_antecipado_tab_vi_c`: R$; `valor_antecipado_30_tab_vi_c1`: R$; `valor_antecipado_60_tab_vi_c2`: R$; `valor_antecipado_90_tab_vi_c3`: R$; `valor_antecipado_120_tab_vi_c4`: R$; `valor_antecipado_150_tab_vi_c5`: R$; `valor_antecipado_180_tab_vi_c6`: R$; `valor_antecipado_360_tab_vi_c7`: R$; `valor_antecipado_720_tab_vi_c8`: R$; `valor_antecipado_1080_tab_vi_c9`: R$; `valor_antecipado_maior_1080_tab_vi_c10`: R$; `valor_direitos_creditorios_prazo_tab_v_a`: R$; `valor_prazo_vencimento_30_tab_v_a1`: R$; `valor_prazo_vencimento_60_tab_v_a2`: R$; `valor_prazo_vencimento_90_tab_v_a3`: R$; `valor_prazo_vencimento_120_tab_v_a4`: R$; `valor_prazo_vencimento_150_tab_v_a5`: R$; `valor_prazo_vencimento_180_tab_v_a6`: R$; `valor_prazo_vencimento_360_tab_v_a7`: R$; `valor_prazo_vencimento_720_tab_v_a8`: R$; `valor_prazo_vencimento_1080_tab_v_a9`: R$; `valor_prazo_vencimento_maior_1080_tab_v_a10`: R$; `valor_dircredito_inadimplente_tab_v_b`: R$; `valor_inadimplente_30_tab_v_b1`: R$; `valor_inadimplente_60_tab_v_b2`: R$; `valor_inadimplente_90_tab_v_b3`: R$; `valor_inadimplente_120_tab_v_b4`: R$; `valor_inadimplente_150_tab_v_b5`: R$; `valor_inadimplente_180_tab_v_b6`: R$; `valor_inadimplente_360_tab_v_b7`: R$; `valor_inadimplente_720_tab_v_b8`: R$; `valor_inadimplente_1080_tab_v_b9`: R$; `valor_inadimplente_maior_1080_tab_v_b10`: R$; `valor_direitos_creditorios_antecipado_tab_v_c`: R$; `valor_antecipado_30_tab_v_c1`: R$; `valor_antecipado_60_tab_v_c2`: R$; `valor_antecipado_90_tab_v_c3`: R$; `valor_antecipado_120_tab_v_c4`: R$; `valor_antecipado_150_tab_v_c5`: R$; `valor_antecipado_180_tab_v_c6`: R$; `valor_antecipado_360_tab_v_c7`: R$; `valor_antecipado_720_tab_v_c8`: R$; `valor_antecipado_1080_tab_v_c9`: R$; `valor_antecipado_maior_1080_tab_v_c10`: R$; `numero_cotistas_senior_pessoa_fisica_tab_x`: cotistas; `numero_cotistas_senior_pessoa_juridica_nao_financeira_tab_x`: cotistas; `numero_cotistas_senior_banco_tab_x`: cotistas; `numero_cotistas_senior_corretora_distribuicao_tab_x`: cotistas; `numero_cotistas_senior_pessoa_juridica_financeira_tab_x`: cotistas; `numero_cotistas_senior_invnr_tab_x`: cotistas; `numero_cotistas_senior_eapc_tab_x`: cotistas; `numero_cotistas_senior_efpc_tab_x`: cotistas; `numero_cotistas_senior_rpps_tab_x`: cotistas; `numero_cotistas_senior_seguradora_tab_x`: cotistas; `numero_cotistas_senior_capitalizacao_tab_x`: cotistas; `numero_cotistas_senior_cota_fidc_tab_x`: cotistas; `numero_cotistas_senior_fii_tab_x`: cotistas; `numero_cotistas_senior_outro_fi_tab_x`: cotistas; `numero_cotistas_senior_clube_tab_x`: cotistas; `numero_cotistas_senior_outro_tab_x`: cotistas; `numero_cotistas_subord_pessoa_fisica_tab_x`: cotistas; `numero_cotistas_subord_pessoa_juridica_nao_financeira_tab_x`: cotistas; `numero_cotistas_subord_banco_tab_x`: cotistas; `numero_cotistas_subord_corretora_distribuicao_tab_x`: cotistas; `numero_cotistas_subord_pessoa_juridica_financeira_tab_x`: cotistas; `numero_cotistas_subord_invnr_tab_x`: cotistas; `numero_cotistas_subord_eapc_tab_x`: cotistas; `numero_cotistas_subord_efpc_tab_x`: cotistas; `numero_cotistas_subord_rpps_tab_x`: cotistas; `numero_cotistas_subord_seguradora_tab_x`: cotistas; `numero_cotistas_subord_capitalizacao_tab_x`: cotistas; `numero_cotistas_subord_cota_fidc_tab_x`: cotistas; `numero_cotistas_subord_fii_tab_x`: cotistas; `numero_cotistas_subord_outro_fi_tab_x`: cotistas; `numero_cotistas_subord_clube_tab_x`: cotistas; `numero_cotistas_subord_outro_tab_x`: cotistas; `numero_cotistas_tab_x`: cotistas; `valor_scr_risco_devedor_aa_tab_x`: R$; `valor_scr_risco_devedor_a_tab_x`: R$; `valor_scr_risco_devedor_b_tab_x`: R$; `valor_scr_risco_devedor_c_tab_x`: R$; `valor_scr_risco_devedor_d_tab_x`: R$; `valor_scr_risco_devedor_e_tab_x`: R$; `valor_scr_risco_devedor_f_tab_x`: R$; `valor_scr_risco_devedor_g_tab_x`: R$; `valor_scr_risco_devedor_h_tab_x`: R$; `valor_scr_risco_operacao_aa_tab_x`: R$; `valor_scr_risco_operacao_a_tab_x`: R$; `valor_scr_risco_operacao_b_tab_x`: R$; `valor_scr_risco_operacao_c_tab_x`: R$; `valor_scr_risco_operacao_d_tab_x`: R$; `valor_scr_risco_operacao_e_tab_x`: R$; `valor_scr_risco_operacao_f_tab_x`: R$; `valor_scr_risco_operacao_g_tab_x`: R$; `valor_scr_risco_operacao_h_tab_x`: R$; `valor_debito_tributarios_tab_x`: R$; `valor_cota_tab_x`: R$ por cota; `valor_rentabilidade_mes_tab_x`: R$; `valor_total_tab_x`: R$; `valor_liquidez_0_tab_x`: R$; `valor_liquidez_30_tab_x`: R$; `valor_liquidez_60_tab_x`: R$; `valor_liquidez_90_tab_x`: R$; `valor_liquidez_180_tab_x`: R$; `valor_liquidez_360_tab_x`: R$; `valor_liquidez_maior_360_tab_x`: R$; `percentual_desempenho_esperado_tab_x`: %; `percentual_desempenho_real_tab_x`: %; `valor_garantia_direitos_creditorios_tab_x`: R$; `percentual_garantia_direitos_creditorios_tab_x`: % |
| Dados pessoais | `cpf_cnpj_cedente_1_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_2_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_3_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_4_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_5_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_6_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_7_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_8_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_9_tab_i2a12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_1_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_2_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_3_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_4_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_5_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_6_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_7_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_8_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)); `cpf_cnpj_cedente_9_tab_i2b12` (endereço, telefone, e-mail ou CPF (pode ser de pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-11-16 |
| Versão do fetcher | 0.4.0 |

## Origem e coleta

- Fonte: Portal de Dados Abertos da CVM (https://dados.cvm.gov.br/dataset/fidc-doc-inf_mensal). Os arquivos ficam no espelho público `https://dados.cvm.gov.br/dados/FIDC/DOC/INF_MENSAL/DADOS/`.
- O catálogo do fetcher lista 23 arquivo(s): de `inf_mensal_fidc_202501.zip` a `inf_mensal_fidc_202611.zip`.
- Em 2026-11-16 conferimos 54 arquivos Parquet convertidos de 3 arquivo(s) de origem (amostra: 2025-01, 2025-12, 2026-10).
- No bruto, o arquivo fica em `fidc-inf-mensal/<arquivo>@AAAAMMDD.<csv|zip>`; o carimbo é a data da coleta, e a CVM reenvia os arquivos do ano ou mês corrente todos os dias.
- O dicionário de dados (arquivos `META` da CVM, em `.../META/`) não é baixado pelo fetcher; as descrições da seção Variáveis vêm dele, conferidas contra os cabeçalhos dos arquivos.

## Conteúdo

- Unidade de análise: o informe mensal de uma classe de FIDC; nas tabelas `tab_viii`, `tab_x_1` a `tab_x_4` e `tab_x_6`, uma linha por classe e série (ou sequencial).
- Particionado por `ano` e `mes`; o catálogo cobre 2025-01 a 2026-11, e conferimos as amostras 2025-01, 2025-12, 2026-10.
- Em 2026-10 há 4.490 classes (uma linha por classe nas tabelas de item único) e 41.210 linhas em `tab_viii`; em 2025-01, 3.214 linhas para 3.198 classes (16 linhas a mais que classes). O portal descreve novos campos a partir de 2019-11 (Instrução CVM 576) e uma mudança de versão do documento na competência 2023-10 (novas colunas `classe_unica`, `classe`, `cnpj_classe` e `valor_cota_fif_tab_i2c5` em `tab_i`); o catálogo do fetcher parte de 2025-01, quando o layout novo já vigorava (o histórico do portal começa em 2013).
- Os valores de cotas, patrimônio e carteira ficam em muitas colunas `TAB_*`, cujos nomes seguem a numeração dos itens do informe (por exemplo, `valor_patrimonio_liquido_tab_iv_a` é o item IV.a, patrimônio líquido).
- Este dataset reúne 18 tabelas (um arquivo por tabela em cada período), gravadas como arquivos Parquet separados no mesmo dataset; o nome do arquivo no lake é `<arquivo de origem>__<csv>.parquet` (ou só o nome do CSV, quando o arquivo não é ZIP):

| Tabela (nome do CSV sem o período) | Colunas | Linhas no maior arquivo convertido | Chave candidata (única no arquivo mais recente convertido) | O que é |
|---|---|---|---|---|
| `inf_mensal_fidc_tab_i` | 109 | 4.490 | `cnpj` | identificação da classe (administrador, condomínio, classe única) e itens de ativo, incluindo os principais cedentes (I.2.a e I.2.b) |
| `inf_mensal_fidc_tab_ii` | 37 | 4.490 | `cnpj` | carteira de direitos creditórios por segmento: industrial, imobiliário, comercial e outros (II.a a II.h) |
| `inf_mensal_fidc_tab_iii` | 13 | 4.490 | `cnpj` | valores a pagar, de curto e de longo prazo (III) |
| `inf_mensal_fidc_tab_iv` | 6 | 4.490 | `cnpj` | patrimônio líquido e patrimônio líquido médio dos últimos três meses (IV) |
| `inf_mensal_fidc_tab_ix` | 76 | 4.490 | `cnpj` | preços mínimo, médio e máximo de compra e venda de direitos creditórios (IX) |
| `inf_mensal_fidc_tab_v` | 37 | 4.490 | `cnpj` | valores por prazo de vencimento, de até 30 dias a acima de 1.080 dias (V.a) |
| `inf_mensal_fidc_tab_vi` | 37 | 4.490 | `cnpj` | valores por prazo de vencimento, de até 30 dias a acima de 1.080 dias (VI.a) |
| `inf_mensal_fidc_tab_vii` | 29 | 4.490 | `cnpj` | aquisições e alienações de direitos creditórios, em quantidade e valor (VII) |
| `inf_mensal_fidc_tab_viii` | 6 | 41.210 | `cnpj`, `sequencial` | valores sequenciais (VIII); o dicionário não descreve as colunas `valor` e `sequencial` |
| `inf_mensal_fidc_tab_x` | 23 | 4.490 | `cnpj` | direitos creditórios reportados ao SCR por faixa de risco do devedor e débito tributário (X.8 e X.9) |
| `inf_mensal_fidc_tab_x_1` | 7 | 11.976 | `cnpj`, `classe_serie_tab_x` | número de cotistas por classe e série (X.1) |
| `inf_mensal_fidc_tab_x_1_1` | 36 | 4.490 | `cnpj` | número de cotistas por tipo de cotista, nas classes sênior e subordinada (X.1.1) |
| `inf_mensal_fidc_tab_x_2` | 7 | 12.395 | `cnpj`, `classe_serie_tab_x` | quantidade de cotas por classe e série (X.2) |
| `inf_mensal_fidc_tab_x_3` | 6 | 12.342 | `cnpj`, `classe_serie_tab_x` | rentabilidade apurada no mês por classe e série (X.3) |
| `inf_mensal_fidc_tab_x_4` | 8 | 47.364 | `cnpj`, `tipo_operacao_tab_x`, `classe_serie_tab_x` | operações com cotas por tipo de operação, classe e série (X.4) |
| `inf_mensal_fidc_tab_x_5` | 11 | 4.490 | `cnpj` | liquidez dos ativos por faixa de prazo (X.5) |
| `inf_mensal_fidc_tab_x_6` | 7 | 12.136 | `cnpj`, `classe_serie_tab_x` | desempenho esperado e realizado por classe e série (X.6) |
| `inf_mensal_fidc_tab_x_7` | 6 | 4.490 | `cnpj` | garantias dos direitos creditórios (X.7) |

- Não há uma chave única comum às tabelas: cada tabela tem a sua (coluna acima).

## Variáveis

Descrições do dicionário de dados (arquivos `META`) da CVM, escritas no contrato de colunas; onde o dicionário não define a coluna, a célula diz "Sem descrição no dicionário da CVM". A coluna "Na fonte" traz o(s) cabeçalho(s) do CSV; "Tipo" é o do Parquet do lake. Colunas que não existem em todas as tabelas dizem em quais tabelas aparecem.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_fundo_classe` | `TP_FUNDO_CLASSE` | texto | Tipo do fundo ou da classe de cotas, como a fonte publica. Até 2023-11 a coluna da fonte é TP_FUNDO (Tipo_Fundo) e, de 2023-12 em diante, TP_FUNDO_CLASSE (Tipo_Fundo_Classe); os domínios de valores mudam entre as duas eras. No `fi-cad` corresponde a `tipo_classe` (a coluna da fonte é TP_FUNDO_CLASSE: o tipo da classe). | — | 2025-01 a 2026-11 |
| `cnpj` | `CNPJ_FUNDO_CLASSE` | texto | CNPJ da entidade a que o registro se refere (fundo, classe de fundo, companhia aberta ou instituição, conforme o dataset), sem máscara, com 14 posições (a fonte publica a máscara NN.NNN.NNN/NNNN-NN em parte das tabelas, que o conversor remove). Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. No `fi-cad` corresponde a `cnpj_classe` (a coluna da fonte é CNPJ_FUNDO_CLASSE: o CNPJ da classe de cotas). | — | 2025-01 a 2026-11 |
| `denominacao_social` | `DENOM_SOCIAL` | texto | Denominação Social. | — | 2025-01 a 2026-11 |
| `data_competencia` | `DT_COMPTC` | data | Data de competência do documento. | — | 2025-01 a 2026-11 |
| `classe_serie_tab_x` | `TAB_X_CLASSE_SERIE` | texto | (X) Classe/Série. Presente em 5 das 18 tabelas do dataset. | — | 2025-01 a 2026-11 |
| `quantidade_cota_tab_x` | `TAB_X_QT_COTA` | decimal | (X) Quantidade de Cotas. Só nas tabelas inf_mensal_fidc_tab_X_2, inf_mensal_fidc_tab_X_4. | cotas | 2025-01 a 2026-11 |
| `valor_passivo_tab_iii` | `TAB_III_VL_PASSIVO` | decimal | (Tabela III) Passivo. Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_pagar_tab_iii_a` | `TAB_III_A_VL_PAGAR` | decimal | (III.a) Valores a pagar. Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_curto_prazo_tab_iii_a1` | `TAB_III_A1_VL_CPRAZO` | decimal | (III.a.1) Curto Prazo. Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_longo_prazo_tab_iii_a2` | `TAB_III_A2_VL_LPRAZO` | decimal | (III.a.2) Longo Prazo. Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_posicao_derivativos_tab_iii_b` | `TAB_III_B_VL_POSICAO_DERIV` | decimal | (III.b) Posições Mantidas em Mercado de Derivativos. Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_termo_tab_iii_b1` | `TAB_III_B1_VL_TERMO` | decimal | (III.b.1) Mercado a termo (Posições vendidas). Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_opcao_tab_iii_b2` | `TAB_III_B2_VL_OPCAO` | decimal | (III.b.2) Mercado de Opções (Posições Lançadas). Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_futuro_tab_iii_b3` | `TAB_III_B3_VL_FUTURO` | decimal | (III.b.3) Mercado Futuro (Ajustes Negativos). Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_swap_pagar_tab_iii_b4` | `TAB_III_B4_VL_SWAP_PAGAR` | decimal | (III.b.4) Diferencial de Swap a Pagar. Só na tabela inf_mensal_fidc_tab_III. | R$ | 2025-01 a 2026-11 |
| `valor_carteira_tab_ii` | `TAB_II_VL_CARTEIRA` | decimal | (Tabela II) Carteira por Segmento. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_industrial_tab_ii_a` | `TAB_II_A_VL_INDUST` | decimal | (II.a) Industrial. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_imobiliario_tab_ii_b` | `TAB_II_B_VL_IMOBIL` | decimal | (II.b) Mercado Imobiliário (não financeiro - ver itens f6 e f7). Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_comercial_tab_ii_c` | `TAB_II_C_VL_COMERC` | decimal | (II.c) Comercial. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_comercial_tab_ii_c1` | `TAB_II_C1_VL_COMERC` | decimal | (II.c.1) Comercial. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_varejo_tab_ii_c2` | `TAB_II_C2_VL_VAREJO` | decimal | (II.c.2) Comercial - Varejo. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_arrendamento_tab_ii_c3` | `TAB_II_C3_VL_ARREND` | decimal | (II.c.3) Arrendamento Mercantil. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_servico_tab_ii_d` | `TAB_II_D_VL_SERV` | decimal | (II.d) Serviços. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_servico_tab_ii_d1` | `TAB_II_D1_VL_SERV` | decimal | (II.d.1) Serviços. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_servico_publico_tab_ii_d2` | `TAB_II_D2_VL_SERV_PUBLICO` | decimal | (II.d.2) Serviços Públicos (eletricidade, telefonia, transporte, saneamento, etc). Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_servico_educacao_tab_ii_d3` | `TAB_II_D3_VL_SERV_EDUC` | decimal | (II.d.3) Serviços Educacionais. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_entretenimento_tab_ii_d4` | `TAB_II_D4_VL_ENTRET` | decimal | (II.d.4) Entretenimento. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_agronegocio_tab_ii_e` | `TAB_II_E_VL_AGRONEG` | decimal | (II.e) Agronegócio. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_financeiro_tab_ii_f` | `TAB_II_F_VL_FINANC` | decimal | (II.f) Financeiro. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_credito_pessoa_tab_ii_f1` | `TAB_II_F1_VL_CRED_PESSOA` | decimal | (II.f.1) Crédito Pessoal. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_credito_pessoa_consignado_tab_ii_f2` | `TAB_II_F2_VL_CRED_PESSOA_CONSIG` | decimal | (II.f.2) Crédito Pessoal Consignado. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_credito_corp_tab_ii_f3` | `TAB_II_F3_VL_CRED_CORP` | decimal | (II.f.3) Direitos Crédito Corporativo. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_midmarket_tab_ii_f4` | `TAB_II_F4_VL_MIDMARKET` | decimal | (II.f.4) Middle Market. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_veiculo_tab_ii_f5` | `TAB_II_F5_VL_VEICULO` | decimal | (II.f.5) Veículos. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_imobiliario_empresa_tab_ii_f6` | `TAB_II_F6_VL_IMOBIL_EMPRESA` | decimal | (II.f.6) Carteira Imobiliária - Empresarial. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_imobiliario_resid_tab_ii_f7` | `TAB_II_F7_VL_IMOBIL_RESID` | decimal | (II.f.7) Carteira Imobiliária - Residencial. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_outro_tab_ii_f8` | `TAB_II_F8_VL_OUTRO` | decimal | (II.f.8) Outros. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_credito_tab_ii_g` | `TAB_II_G_VL_CREDITO` | decimal | (II.g) Cartão de Crédito. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_factor_tab_ii_h` | `TAB_II_H_VL_FACTOR` | decimal | (II.h) Factoring. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_pessoa_tab_ii_h1` | `TAB_II_H1_VL_PESSOA` | decimal | (II.h.1) Factoring - Pessoal (Perfil do Sacado). Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_corp_tab_ii_h2` | `TAB_II_H2_VL_CORP` | decimal | (II.h.2) Factoring - Corporativo (Perfil do Sacado). Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_setor_publico_tab_ii_i` | `TAB_II_I_VL_SETOR_PUBLICO` | decimal | (II.i) Setor Público (art. 1º, §1º, II, ICVM 444). Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_precatorios_tab_ii_i1` | `TAB_II_I1_VL_PRECAT` | decimal | (II.i.1) Precatórios. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_tributarios_tab_ii_i2` | `TAB_II_I2_VL_TRIBUT` | decimal | (II.i.2) Créditos Tributários. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_royalties_tab_ii_i3` | `TAB_II_I3_VL_ROYALTIES` | decimal | (II.i.3) Royalties. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_outro_tab_ii_i4` | `TAB_II_I4_VL_OUTRO` | decimal | (II.i.4) Outros. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_judicial_tab_ii_j` | `TAB_II_J_VL_JUDICIAL` | decimal | (II.j) Ações Judiciais (art. 1º, §1º, III, ICVM 444). Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_marca_tab_ii_k` | `TAB_II_K_VL_MARCA` | decimal | (II.k) Propriedade Intelectual e Marcas & Patentes. Só na tabela inf_mensal_fidc_tab_II. | R$ | 2025-01 a 2026-11 |
| `valor_patrimonio_liquido_tab_iv_a` | `TAB_IV_A_VL_PL` | decimal | (IV.a) Valor do Patrimônio Líquido. Só na tabela inf_mensal_fidc_tab_IV. | R$ | 2025-01 a 2026-11 |
| `valor_patrimonio_liquido_medio_tab_iv_b` | `TAB_IV_B_VL_PL_MEDIO` | decimal | (IV.b) Valor do Patrimônio Líquido Médio (últimos três meses). Só na tabela inf_mensal_fidc_tab_IV. | R$ | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_a1_1_1` | `TAB_IX_A1_1_1_COMPRA_MIN` | número | (IX.a.1.1.1) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_a1_1_2` | `TAB_IX_A1_1_2_COMPRA_MEDIA` | número | (IX.a.1.1.2) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_a1_1_3` | `TAB_IX_A1_1_3_COMPRA_MAX` | número | (IX.a.1.1.3) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_a1_2_1` | `TAB_IX_A1_2_1_VENDA_MIN` | número | (IX.a.1.2.1) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_a1_2_2` | `TAB_IX_A1_2_2_VENDA_MEDIA` | número | (IX.a.1.2.2) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_a1_2_3` | `TAB_IX_A1_2_3_VENDA_MAX` | número | (IX.a.1.2.3) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_a2_1_1` | `TAB_IX_A2_1_1_COMPRA_MIN` | número | (IX.a.2.1.1) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_a2_1_2` | `TAB_IX_A2_1_2_COMPRA_MEDIA` | número | (IX.a.2.1.2) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_a2_1_3` | `TAB_IX_A2_1_3_COMPRA_MAX` | número | (IX.a.2.1.3) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_a2_2_1` | `TAB_IX_A2_2_1_VENDA_MIN` | número | (IX.a.2.2.1) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_a2_2_2` | `TAB_IX_A2_2_2_VENDA_MEDIA` | número | (IX.a.2.2.2) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_a2_2_3` | `TAB_IX_A2_2_3_VENDA_MAX` | número | (IX.a.2.2.3) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_b1_1_1` | `TAB_IX_B1_1_1_COMPRA_MIN` | número | (IX.b.1.1.1) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_b1_1_2` | `TAB_IX_B1_1_2_COMPRA_MEDIA` | número | (IX.b.1.1.2) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_b1_1_3` | `TAB_IX_B1_1_3_COMPRA_MAX` | número | (IX.b.1.1.3) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_b1_2_1` | `TAB_IX_B1_2_1_VENDA_MIN` | número | (IX.b.1.2.1) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_b1_2_2` | `TAB_IX_B1_2_2_VENDA_MEDIA` | número | (IX.b.1.2.2) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_b1_2_3` | `TAB_IX_B1_2_3_VENDA_MAX` | número | (IX.b.1.2.3) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa desconto (da aquisição) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_b2_1_1` | `TAB_IX_B2_1_1_COMPRA_MIN` | número | (IX.b.2.1.1) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_b2_1_2` | `TAB_IX_B2_1_2_COMPRA_MEDIA` | número | (IX.b.2.1.2) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_b2_1_3` | `TAB_IX_B2_1_3_COMPRA_MAX` | número | (IX.b.2.1.3) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_b2_2_1` | `TAB_IX_B2_2_1_VENDA_MIN` | número | (IX.b.2.2.1) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_b2_2_2` | `TAB_IX_B2_2_2_VENDA_MEDIA` | número | (IX.b.2.2.2) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_b2_2_3` | `TAB_IX_B2_2_3_VENDA_MAX` | número | (IX.b.2.2.3) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Taxa de Juros(dos direitos creditórios) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_c1_1_1` | `TAB_IX_C1_1_1_COMPRA_MIN` | número | (IX.c.1.1.1) Valores Mobiliários \| Taxa desconto (da aquisição) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_c1_1_2` | `TAB_IX_C1_1_2_COMPRA_MEDIA` | número | (IX.c.1.1.2) Valores Mobiliários \| Taxa desconto (da aquisição) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_c1_1_3` | `TAB_IX_C1_1_3_COMPRA_MAX` | número | (IX.c.1.1.3) Valores Mobiliários \| Taxa desconto (da aquisição) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_c1_2_1` | `TAB_IX_C1_2_1_VENDA_MIN` | número | (IX.c.1.2.1) Valores Mobiliários \| Taxa desconto (da aquisição) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_c1_2_2` | `TAB_IX_C1_2_2_VENDA_MEDIA` | número | (IX.c.1.2.2) Valores Mobiliários \| Taxa desconto (da aquisição) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_c1_2_3` | `TAB_IX_C1_2_3_VENDA_MAX` | número | (IX.c.1.2.3) Valores Mobiliários \| Taxa desconto (da aquisição) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_c2_1_1` | `TAB_IX_C2_1_1_COMPRA_MIN` | número | (IX.c.2.1.1) Valores Mobiliários \| Taxa de Juros \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_c2_1_2` | `TAB_IX_C2_1_2_COMPRA_MEDIA` | número | (IX.c.2.1.2) Valores Mobiliários \| Taxa de Juros \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_c2_1_3` | `TAB_IX_C2_1_3_COMPRA_MAX` | número | (IX.c.2.1.3) Valores Mobiliários \| Taxa de Juros \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_c2_2_1` | `TAB_IX_C2_2_1_VENDA_MIN` | número | (IX.c.2.2.1) Valores Mobiliários \| Taxa de Juros \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_c2_2_2` | `TAB_IX_C2_2_2_VENDA_MEDIA` | número | (IX.c.2.2.2) Valores Mobiliários \| Taxa de Juros \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_c2_2_3` | `TAB_IX_C2_2_3_VENDA_MAX` | número | (IX.c.2.2.3) Valores Mobiliários \| Taxa de Juros \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_d1_1_1` | `TAB_IX_D1_1_1_COMPRA_MIN` | número | (IX.d.1.1.1) Títulos Públicos Federais \| Taxa desconto (da aquisição) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_d1_1_2` | `TAB_IX_D1_1_2_COMPRA_MEDIA` | número | (IX.d.1.1.2) Títulos Públicos Federais \| Taxa desconto (da aquisição) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_d1_1_3` | `TAB_IX_D1_1_3_COMPRA_MAX` | número | (IX.d.1.1.3) Títulos Públicos Federais \| Taxa desconto (da aquisição) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_d1_2_1` | `TAB_IX_D1_2_1_VENDA_MIN` | número | (IX.d.1.2.1) Títulos Públicos Federais \| Taxa desconto (da aquisição) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_d1_2_2` | `TAB_IX_D1_2_2_VENDA_MEDIA` | número | (IX.d.1.2.2) Títulos Públicos Federais \| Taxa desconto (da aquisição) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_d1_2_3` | `TAB_IX_D1_2_3_VENDA_MAX` | número | (IX.d.1.2.3) Títulos Públicos Federais \| Taxa desconto (da aquisição) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_d2_1_1` | `TAB_IX_D2_1_1_COMPRA_MIN` | número | (IX.d.2.1.1) Títulos Públicos Federais \| Taxa de Juros \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_d2_1_2` | `TAB_IX_D2_1_2_COMPRA_MEDIA` | número | (IX.d.2.1.2) Títulos Públicos Federais \| Taxa de Juros \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_d2_1_3` | `TAB_IX_D2_1_3_COMPRA_MAX` | número | (IX.d.2.1.3) Títulos Públicos Federais \| Taxa de Juros \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_d2_2_1` | `TAB_IX_D2_2_1_VENDA_MIN` | número | (IX.d.2.2.1) Títulos Públicos Federais \| Taxa de Juros \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_d2_2_2` | `TAB_IX_D2_2_2_VENDA_MEDIA` | número | (IX.d.2.2.2) Títulos Públicos Federais \| Taxa de Juros \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_d2_2_3` | `TAB_IX_D2_2_3_VENDA_MAX` | número | (IX.d.2.2.3) Títulos Públicos Federais \| Taxa de Juros \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_e1_1_1` | `TAB_IX_E1_1_1_COMPRA_MIN` | número | (IX.e.1.1.1) Certificados de Depósitos Bancários \| Taxa desconto (da aquisição) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_e1_1_2` | `TAB_IX_E1_1_2_COMPRA_MEDIA` | número | (IX.e.1.1.2) Certificados de Depósitos Bancários \| Taxa desconto (da aquisição) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_e1_1_3` | `TAB_IX_E1_1_3_COMPRA_MAX` | número | (IX.e.1.1.3) Certificados de Depósitos Bancários \| Taxa desconto (da aquisição) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_e1_2_1` | `TAB_IX_E1_2_1_VENDA_MIN` | número | (IX.e.1.2.1) Certificados de Depósitos Bancários \| Taxa desconto (da aquisição) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_e1_2_2` | `TAB_IX_E1_2_2_VENDA_MEDIA` | número | (IX.e.1.2.2) Certificados de Depósitos Bancários \| Taxa desconto (da aquisição) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_e1_2_3` | `TAB_IX_E1_2_3_VENDA_MAX` | número | (IX.e.1.2.3) Certificados de Depósitos Bancários \| Taxa desconto (da aquisição) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_e2_1_1` | `TAB_IX_E2_1_1_COMPRA_MIN` | número | (IX.e.2.1.1) Certificados de Depósitos Bancários \| Taxa de Juros \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_e2_1_2` | `TAB_IX_E2_1_2_COMPRA_MEDIA` | número | (IX.e.2.1.2) Certificados de Depósitos Bancários \| Taxa de Juros \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_e2_1_3` | `TAB_IX_E2_1_3_COMPRA_MAX` | número | (IX.e.2.1.3) Certificados de Depósitos Bancários \| Taxa de Juros \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_e2_2_1` | `TAB_IX_E2_2_1_VENDA_MIN` | número | (IX.e.2.2.1) Certificados de Depósitos Bancários \| Taxa de Juros \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_e2_2_2` | `TAB_IX_E2_2_2_VENDA_MEDIA` | número | (IX.e.2.2.2) Certificados de Depósitos Bancários \| Taxa de Juros \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_e2_2_3` | `TAB_IX_E2_2_3_VENDA_MAX` | número | (IX.e.2.2.3) Certificados de Depósitos Bancários \| Taxa de Juros \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_f1_1_1` | `TAB_IX_F1_1_1_COMPRA_MIN` | número | (IX.f.1.1.1) Outros Ativos Financeiros de Renda Fixa \| Taxa desconto (da aquisição) \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_f1_1_2` | `TAB_IX_F1_1_2_COMPRA_MEDIA` | número | (IX.f.1.1.2) Outros Ativos Financeiros de Renda Fixa \| Taxa desconto (da aquisição) \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_f1_1_3` | `TAB_IX_F1_1_3_COMPRA_MAX` | número | (IX.f.1.1.3) Outros Ativos Financeiros de Renda Fixa \| Taxa desconto (da aquisição) \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_f1_2_1` | `TAB_IX_F1_2_1_VENDA_MIN` | número | (IX.f.1.2.1) Outros Ativos Financeiros de Renda Fixa \| Taxa desconto (da aquisição) \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_f1_2_2` | `TAB_IX_F1_2_2_VENDA_MEDIA` | número | (IX.f.1.2.2) Outros Ativos Financeiros de Renda Fixa \| Taxa desconto (da aquisição) \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_f1_2_3` | `TAB_IX_F1_2_3_VENDA_MAX` | número | (IX.f.1.2.3) Outros Ativos Financeiros de Renda Fixa \| Taxa desconto (da aquisição) \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_minimo_tab_ix_f2_1_1` | `TAB_IX_F2_1_1_COMPRA_MIN` | número | (IX.f.2.1.1) Outros Ativos Financeiros de Renda Fixa \| Taxa de Juros \| Compra \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_media_tab_ix_f2_1_2` | `TAB_IX_F2_1_2_COMPRA_MEDIA` | número | (IX.f.2.1.2) Outros Ativos Financeiros de Renda Fixa \| Taxa de Juros \| Compra \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_compra_maximo_tab_ix_f2_1_3` | `TAB_IX_F2_1_3_COMPRA_MAX` | número | (IX.f.2.1.3) Outros Ativos Financeiros de Renda Fixa \| Taxa de Juros \| Compra \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_minimo_tab_ix_f2_2_1` | `TAB_IX_F2_2_1_VENDA_MIN` | número | (IX.f.2.2.1) Outros Ativos Financeiros de Renda Fixa \| Taxa de Juros \| Venda \| Mínina. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_media_tab_ix_f2_2_2` | `TAB_IX_F2_2_2_VENDA_MEDIA` | número | (IX.f.2.2.2) Outros Ativos Financeiros de Renda Fixa \| Taxa de Juros \| Venda \| Média (Ponderada). Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `taxa_desconto_venda_maximo_tab_ix_f2_2_3` | `TAB_IX_F2_2_3_VENDA_MAX` | número | (IX.f.2.2.3) Outros Ativos Financeiros de Renda Fixa \| Taxa de Juros \| Venda \| Máxima. Só na tabela inf_mensal_fidc_tab_IX. | % | 2025-01 a 2026-11 |
| `classe_unica` | `CLASSE_UNICA` | lógico | Sem descrição no dicionário da CVM; pelo nome da coluna: classe unica. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `cnpj_administrador` | `CNPJ_ADMIN` | texto | CNPJ do Administrador. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela inf_mensal_fidc_tab_I. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2025-01 a 2026-11 |
| `nome_administrador` | `ADMIN` | texto | Nome do Administrador. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `classe` | `CLASSE` | texto | Classe. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `cnpj_classe` | `CNPJ_CLASSE` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: cnpj classe. Sem máscara, com 14 posições (a máscara, quando a fonte a traz, é removida e o zero à esquerda perdido é reposto). Só na tabela inf_mensal_fidc_tab_I. Aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; de 11 a 13 dígitos repõe o zero à esquerda e com menos de 11 caracteres vira nulo e conta em `quantilica.cast_nulls`. | — | 2025-01 a 2026-11 |
| `condominio` | `CONDOM` | texto | Forma de condomínio. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `fundo_exclusivo` | `FUNDO_EXCLUSIVO` | lógico | Indica se é fundo exclusivo. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `cotistas_interesse` | `COTST_INTERESSE` | lógico | Indica se todos os cotistas são vinculados por interesse único e indissociável. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `prazo_conversao_cota` | `PRAZO_CONVERSAO_COTA` | inteiro | Prazo mínimo entre a data do pedido de resgate e a correspondente conversão em quantidade de cotas. Só na tabela inf_mensal_fidc_tab_I. | sem unidade definida pela fonte | 2025-01 a 2026-11 |
| `tipo_prazo_conversao_cota` | `TP_PRAZO_CONVERSAO_COTA` | texto | Tipo do prazo para conversão em quantidade de cotas. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `prazo_pagto_resgate` | `PRAZO_PAGTO_RESGATE` | inteiro | Prazo para o pagamento do resgate após a conversão em quantidade de cotas. Só na tabela inf_mensal_fidc_tab_I. | sem unidade definida pela fonte | 2025-01 a 2026-11 |
| `tipo_prazo_pagto_resgate` | `TP_PRAZO_PAGTO_RESGATE` | texto | Tipo do prazo para o pagamento do resgate. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `valor_ativo_tab_i` | `TAB_I_VL_ATIVO` | decimal | (Tabela I) Ativo. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_disp_tab_i1` | `TAB_I1_VL_DISP` | decimal | (I.1) Disponibilidades. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_carteira_tab_i2` | `TAB_I2_VL_CARTEIRA` | decimal | (I.2) Carteira. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_risco_tab_i2a` | `TAB_I2A_VL_DIRCRED_RISCO` | decimal | (I.2.a) Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_a_vencer_adimplente_tab_i2a1` | `TAB_I2A1_VL_CRED_VENC_AD` | decimal | (I.2.a.1) Créditos Existentes a Vencer e Adimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_a_vencer_inadimplente_tab_i2a2` | `TAB_I2A2_VL_CRED_VENC_INAD` | decimal | (I.2.a.2) Créditos Existentes a Vencer com Parcelas Inadimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_total_parcelas_inadimplentes_tab_i2a21` | `TAB_I2A21_VL_TOTAL_PARCELA_INAD` | decimal | (I.2.a.2.1) Valor Total das Parcelas Inadimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_inadimplente_tab_i2a3` | `TAB_I2A3_VL_CRED_INAD` | decimal | (I.2.a.3) Créditos Existentes Inadimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_direitos_creditorios_performance_tab_i2a4` | `TAB_I2A4_VL_CRED_DIRCRED_PERFM` | decimal | (I.2.a.4) Créditos Referentes a Direitos Creditórios a Performar. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_vencido_pendente_tab_i2a5` | `TAB_I2A5_VL_CRED_VENCIDO_PENDENTE` | decimal | (I.2.a.5) Créditos que estejam vencidos e pendentes de pagamento quando da sua cessão para o fundo. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_emp_recuperacao_tab_i2a6` | `TAB_I2A6_VL_CRED_EMP_RECUP` | decimal | (I.2.a.6) Créditos Originados de Empresas em Processo de Recuperação Judicial ou Extrajudicial. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_receita_publica_tab_i2a7` | `TAB_I2A7_VL_CRED_RECEITA_PUBLICA` | decimal | (I.2.a.7) Créditos decorrentes de receitas públicas originárias ou derivadas da União, Estados, Distrito Federal e Municípios, suas Autarquias e Fundações. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_acao_judic_tab_i2a8` | `TAB_I2A8_VL_CRED_ACAO_JUDIC` | decimal | (I.2.a.8) Créditos que resultem de ações judiciais em curso, constituam seu objeto de litígio ou tenham sido judicialmente penhorados ou dados em garantia. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_fator_risco_tab_i2a9` | `TAB_I2A9_VL_CRED_FATOR_RISCO` | decimal | (I.2.a.9) Créditos cuja constituição ou validade jurídica da cessão para o fundo seja considerada um fator preponderante de risco. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_diverso_tab_i2a10` | `TAB_I2A10_VL_CRED_DIVERSO` | decimal | (I.2.a.10) Outros créditos, de natureza diversa, não enquadráveis no disposto no inciso I do art. 2º da ICVM 356. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_reducao_recuperacao_tab_i2a11` | `TAB_I2A11_VL_REDUCAO_RECUP` | decimal | (I.2.a.11) Provisão para Redução no Valor de Recuperação (-). Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_1_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_1` | texto | (I.2.a.12) Direitos Creditórios: Cedente 1 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_1_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_1` | número | (I.2.a.12) Direitos Creditórios: Cedente 1 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_2_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_2` | texto | (I.2.a.12) Direitos Creditórios: Cedente 2 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_2_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_2` | número | (I.2.a.12) Direitos Creditórios: Cedente 2 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_3_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_3` | texto | (I.2.a.12) Direitos Creditórios: Cedente 3 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_3_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_3` | número | (I.2.a.12) Direitos Creditórios: Cedente 3 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_4_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_4` | texto | (I.2.a.12) Direitos Creditórios: Cedente 4 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_4_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_4` | número | (I.2.a.12) Direitos Creditórios: Cedente 4 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_5_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_5` | texto | (I.2.a.12) Direitos Creditórios: Cedente 5 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_5_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_5` | número | (I.2.a.12) Direitos Creditórios: Cedente 5 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_6_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_6` | texto | (I.2.a.12) Direitos Creditórios: Cedente 6 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_6_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_6` | número | (I.2.a.12) Direitos Creditórios: Cedente 6 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_7_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_7` | texto | (I.2.a.12) Direitos Creditórios: Cedente 7 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_7_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_7` | número | (I.2.a.12) Direitos Creditórios: Cedente 7 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_8_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_8` | texto | (I.2.a.12) Direitos Creditórios: Cedente 8 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_8_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_8` | número | (I.2.a.12) Direitos Creditórios: Cedente 8 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_9_tab_i2a12` | `TAB_I2A12_CPF_CNPJ_CEDENTE_9` | texto | (I.2.a.12) Direitos Creditórios: Cedente 9 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_9_tab_i2a12` | `TAB_I2A12_PR_CEDENTE_9` | número | (I.2.a.12) Direitos Creditórios: Cedente 9 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_sem_risco_tab_i2b` | `TAB_I2B_VL_DIRCRED_SEM_RISCO` | decimal | (I.2.b) Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_a_vencer_adimplente_tab_i2b1` | `TAB_I2B1_VL_CRED_VENC_AD` | decimal | (I.2.b.1) Créditos Existentes a Vencer e Adimplentes (ICVM 576). Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_a_vencer_inadimplente_tab_i2b2` | `TAB_I2B2_VL_CRED_VENC_INAD` | decimal | (I.2.b.2) Créditos Existentes a Vencer com Parcelas Inadimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_total_parcelas_inadimplentes_tab_i2b21` | `TAB_I2B21_VL_TOTAL_PARCELA_INAD` | decimal | (I.2.b.2.1) Valor Total das Parcelas Inadimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_inadimplente_tab_i2b3` | `TAB_I2B3_VL_CRED_INAD` | decimal | (I.2.b.3) Créditos Existentes Inadimplentes. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_direitos_creditorios_performance_tab_i2b4` | `TAB_I2B4_VL_CRED_DIRCRED_PERFM` | decimal | (I.2.b.4) Créditos Referentes a Direitos Creditórios a Performar. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_vencido_pendente_tab_i2b5` | `TAB_I2B5_VL_CRED_VENCIDO_PENDENTE` | decimal | (I.2.b.5) Créditos que estejam vencidos e pendentes de pagamento quando da sua cessão para o fundo. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_emp_recuperacao_tab_i2b6` | `TAB_I2B6_VL_CRED_EMP_RECUP` | decimal | (I.2.b.6) Créditos Originados de Empresas em Processo de Recuperação Judicial ou Extrajudicial. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_receita_publica_tab_i2b7` | `TAB_I2B7_VL_CRED_RECEITA_PUBLICA` | decimal | (I.2.b.7) Créditos decorrentes de receitas públicas originárias ou derivadas da União, Estados, Distrito Federal e Municípios, suas Autarquias e Fundações. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_acao_judic_tab_i2b8` | `TAB_I2B8_VL_CRED_ACAO_JUDIC` | decimal | (I.2.b.8) Créditos que resultem de ações judiciais em curso, constituam seu objeto de litígio ou tenham sido judicialmente penhorados ou dados em garantia. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_fator_risco_tab_i2b9` | `TAB_I2B9_VL_CRED_FATOR_RISCO` | decimal | (I.2.b.9) Créditos cuja constituição ou validade jurídica da cessão para o fundo seja considerada um fator preponderante de risco. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_credito_diverso_tab_i2b10` | `TAB_I2B10_VL_CRED_DIVERSO` | decimal | (I.2.b.10) Outros créditos, de natureza diversa, não enquadráveis no disposto no inciso I do art. 2º da ICVM 356. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_reducao_recuperacao_tab_i2b11` | `TAB_I2B11_VL_REDUCAO_RECUP` | decimal | (I.2.b.11) Provisão para Redução no Valor de Recuperação (-). Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_1_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_1` | texto | (I.2.b.12) Direitos Creditórios: Cedente 1 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_1_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_1` | número | (I.2.b.12) Direitos Creditórios: Cedente 1 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_2_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_2` | texto | (I.2.b.12) Direitos Creditórios: Cedente 2 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_2_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_2` | número | (I.2.b.12) Direitos Creditórios: Cedente 2 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_3_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_3` | texto | (I.2.b.12) Direitos Creditórios: Cedente 3 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_3_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_3` | número | (I.2.b.12) Direitos Creditórios: Cedente 3 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_4_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_4` | texto | (I.2.b.12) Direitos Creditórios: Cedente 4 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_4_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_4` | número | (I.2.b.12) Direitos Creditórios: Cedente 4 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_5_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_5` | texto | (I.2.b.12) Direitos Creditórios: Cedente 5 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_5_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_5` | número | (I.2.b.12) Direitos Creditórios: Cedente 5 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_6_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_6` | texto | (I.2.b.12) Direitos Creditórios: Cedente 6 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_6_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_6` | número | (I.2.b.12) Direitos Creditórios: Cedente 6 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_7_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_7` | texto | (I.2.b.12) Direitos Creditórios: Cedente 7 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_7_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_7` | número | (I.2.b.12) Direitos Creditórios: Cedente 7 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_8_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_8` | texto | (I.2.b.12) Direitos Creditórios: Cedente 8 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_8_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_8` | número | (I.2.b.12) Direitos Creditórios: Cedente 8 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `cpf_cnpj_cedente_9_tab_i2b12` | `TAB_I2B12_CPF_CNPJ_CEDENTE_9` | texto | (I.2.b.12) Direitos Creditórios: Cedente 9 - CPF ou CNPJ. Só na tabela inf_mensal_fidc_tab_I. | — | 2025-01 a 2026-11 |
| `percentual_cedente_9_tab_i2b12` | `TAB_I2B12_PR_CEDENTE_9` | número | (I.2.b.12) Direitos Creditórios: Cedente 9 - Valor do Percentual de Participação. Só na tabela inf_mensal_fidc_tab_I. | % | 2025-01 a 2026-11 |
| `valor_valores_mobiliarios_tab_i2c` | `TAB_I2C_VL_VLMOB` | decimal | (I.2.c) Valores Mobiliários. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_debenture_tab_i2c1` | `TAB_I2C1_VL_DEBENTURE` | decimal | (I.2.c.1) Debêntures. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_cri_tab_i2c2` | `TAB_I2C2_VL_CRI` | decimal | (I.2.c.2) CRI. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_nao_padronizado_comercial_tab_i2c3` | `TAB_I2C3_VL_NP_COMERC` | decimal | (I.2.c.3) Notas Promissórias Comerciais. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_letra_financeiro_tab_i2c4` | `TAB_I2C4_VL_LETRA_FINANC` | decimal | (I.2.c.4) Letras Financeiras. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_cota_fundo_icvm555_tab_i2c5` | `TAB_I2C5_VL_COTA_FUNDO_ICVM555` | decimal | (I.2.c.5) Cotas de Fundos da ICVM 555. Só na tabela inf_mensal_fidc_tab_I. | R$ por cota | 2025-01 a 2026-11 |
| `valor_cota_fif_tab_i2c5` | `TAB_I2C5_VL_COTA_FIF` | decimal | (I.2.c.5) Classes de Cotas dos FIF - Anexo I da RCVM 175. Só na tabela inf_mensal_fidc_tab_I. | R$ por cota | 2025-01 a 2026-11 |
| `valor_outro_tab_i2c6` | `TAB_I2C6_VL_OUTRO` | decimal | (I.2.c.6) Outros. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_titulo_publico_fed_tab_i2d` | `TAB_I2D_VL_TITPUB_FED` | decimal | (I.2.d) Títulos Públicos Federais. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_cdb_tab_i2e` | `TAB_I2E_VL_CDB` | decimal | (I.2.e) Certificados de Depósitos Bancários. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_operacao_comprom_tab_i2f` | `TAB_I2F_VL_OPER_COMPROM` | decimal | (I.2.f) Aplicações em Operações Compromissadas. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_outro_rf_tab_i2g` | `TAB_I2G_VL_OUTRO_RF` | decimal | (I.2.g) Outros Ativos Financeiros de Renda Fixa. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_cota_fidc_tab_i2h` | `TAB_I2H_VL_COTA_FIDC` | decimal | (I.2.h) Cotas de Fundos de Investimento em Direitos Creditórios. Só na tabela inf_mensal_fidc_tab_I. | R$ por cota | 2025-01 a 2026-11 |
| `valor_cota_fidc_nao_padronizado_tab_i2i` | `TAB_I2I_VL_COTA_FIDC_NP` | decimal | (I.2.i) Cotas de Fundos de Investimento em Direitos Creditórios Não Padronizados. Só na tabela inf_mensal_fidc_tab_I. | R$ por cota | 2025-01 a 2026-11 |
| `valor_contrato_futuro_tab_i2j` | `TAB_I2J_VL_CONTRATO_FUTURO` | decimal | (I.2.j) Warrants, Contrato de Compra e Venda de Produtos, Mercadorias e/ou Serviços para Entrega ou Prestação Futura. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_debenture_cri_tab_i2` | `TAB_I2_DEBENTURE_CRI` | decimal | (I.2) (-) Provisões sobre Debêntures, CRI, Notas Promissórias e Letras Financeiras. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `quantidade_cota_fidc_tab_i2` | `TAB_I2_COTA_FIDC` | decimal | (I.2) (-) Provisões sobre Cotas de Fundos de Investimento em Direitos Creditórios. Só na tabela inf_mensal_fidc_tab_I. | cotas | 2025-01 a 2026-11 |
| `valor_outro_ativo_tab_i2` | `TAB_I2_VL_OUTRO_ATIVO` | decimal | (I.2) (-) Provisões sobre outros ativos. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_posicao_derivativos_tab_i3` | `TAB_I3_VL_POSICAO_DERIV` | decimal | (I.3) Posições Mantidas em Mercados de Derivativos. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_mercado_termo_tab_i3a` | `TAB_I3A_VL_MERCADO_TERMO` | decimal | (I.3.a) Mercado a Termo - Posições Compradas. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_mercado_opcao_tab_i3b` | `TAB_I3B_VL_MERCADO_OPCAO` | decimal | (I.3.b) Mercado de Opções - Posições Titulares. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_mercado_futuro_tab_i3c` | `TAB_I3C_VL_MERCADO_FUTURO` | decimal | (I.3.c) Mercado Futuro - Ajustes Positivos. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_difer_swap_tab_i3d` | `TAB_I3D_VL_DIFER_SWAP` | decimal | (I.3.d) Diferencial de Swap a Receber. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_cobertura_tab_i3e` | `TAB_I3E_VL_COBERTURA` | decimal | (I.3.e) Coberturas Prestadas. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_deposito_margem_tab_i3f` | `TAB_I3F_VL_DEPOSITO_MARGEM` | decimal | (I.3.f) Depósitos de Margem. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_outro_ativo_tab_i4` | `TAB_I4_VL_OUTRO_ATIVO` | decimal | (I.4) Outros Ativos. Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_curto_prazo_tab_i4a` | `TAB_I4A_VL_CPRAZO` | decimal | (I.4.a) Curto Prazo (realização em até 12 meses da data do informe). Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `valor_longo_prazo_tab_i4b` | `TAB_I4B_VL_LPRAZO` | decimal | (I.4.b) Longo Prazo (realização após 12 meses da data do informe). Só na tabela inf_mensal_fidc_tab_I. | R$ | 2025-01 a 2026-11 |
| `sequencial` | `SEQUENCIAL` | inteiro | Sem descrição no dicionário da CVM; pelo nome da coluna: sequencial. Só na tabela inf_mensal_fidc_tab_VIII. | sem unidade definida pela fonte | 2025-01 a 2026-11 |
| `valor` | `VALOR` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: valor. Só na tabela inf_mensal_fidc_tab_VIII. | R$ | 2025-01 a 2026-11 |
| `quantidade_direitos_creditorios_risco_tab_vii_a1_1` | `TAB_VII_A1_1_QT_DIRCRED_RISCO` | decimal | (VII.a.1.1) Aquisições \| Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_risco_tab_vii_a1_2` | `TAB_VII_A1_2_VL_DIRCRED_RISCO` | decimal | (VII.a.1.2) Aquisições \| Direitos Creditórios com Aquisição Substancial dos Riscos e Benefícios \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_direitos_creditorios_sem_risco_tab_vii_a2_1` | `TAB_VII_A2_1_QT_DIRCRED_SEM_RISCO` | decimal | (VII.a.2.1) Aquisições \| Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_sem_risco_tab_vii_a2_2` | `TAB_VII_A2_2_VL_DIRCRED_SEM_RISCO` | decimal | (VII.a.2.2) Aquisições \| Direitos Creditórios sem Aquisição Substancial dos Riscos e Benefícios \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_dircredito_a_vencer_adimplente_tab_vii_a3_1` | `TAB_VII_A3_1_QT_DIRCRED_VENC_AD` | decimal | (VII.a.3.1) Aquisições \| Direitos Creditórios a Vencer e com parcela(s) Adimplentes \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_dircredito_a_vencer_adimplente_tab_vii_a3_2` | `TAB_VII_A3_2_VL_DIRCRED_VENC_AD` | decimal | (VII.a.3.2) Aquisições \| Direitos Creditórios a Vencer e com parcela(s) Adimplentes \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_dircredito_a_vencer_inadimplente_tab_vii_a4_1` | `TAB_VII_A4_1_QT_DIRCRED_VENC_INAD` | decimal | (VII.a.4.1) Aquisições \| Direitos Creditórios a Vencer com Parcelas Inadimplentes \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_dircredito_a_vencer_inadimplente_tab_vii_a4_2` | `TAB_VII_A4_2_VL_DIRCRED_VENC_INAD` | decimal | (VII.a.4.2) Aquisições \| Direitos Creditórios a Vencer com Parcelas Inadimplentes \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_dircredito_inadimplente_tab_vii_a5_1` | `TAB_VII_A5_1_QT_DIRCRED_INAD` | inteiro | (VII.a.5.1) Aquisições \| Direitos Creditórios Inadimplentes \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_dircredito_inadimplente_tab_vii_a5_2` | `TAB_VII_A5_2_VL_DIRCRED_INAD` | decimal | (VII.a.5.2) Aquisições \| Direitos Creditórios Inadimplentes \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_cedente_tab_vii_b1_1` | `TAB_VII_B1_1_QT_CEDENTE` | inteiro | (VII.b.1.1) Alienações \| Para o Cedente e Partes Relacionadas aos Cedentes \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_cedente_tab_vii_b1_2` | `TAB_VII_B1_2_VL_CEDENTE` | decimal | (VII.b.1.2) Alienações \| Para o Cedente e Partes Relacionadas aos Cedentes \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `valor_contabil_cedente_tab_vii_b1_3` | `TAB_VII_B1_3_VL_CONTAB_CEDENTE` | decimal | (VII.b.1.3) Alienações \| Para o Cedente e Partes Relacionadas aos Cedentes \| Valor Contábil. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_prestador_tab_vii_b2_1` | `TAB_VII_B2_1_QT_PREST` | inteiro | (VII.b.2.1) Alienações \| Para os Prestadores de Serviços e Partes Relacionadas aos Prestadores de Serviços \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_prestador_tab_vii_b2_2` | `TAB_VII_B2_2_VL_PREST` | decimal | (VII.b.2.2) Alienações \| Para os Prestadores de Serviços e Partes Relacionadas aos Prestadores de Serviços \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `valor_contabil_prestador_tab_vii_b2_3` | `TAB_VII_B2_3_VL_CONTAB_PREST` | decimal | (VII.b.2.3) Alienações \| Para os Prestadores de Serviços e Partes Relacionadas aos Prestadores de Serviços \| Valor Contábil. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_terceiro_tab_vii_b3_1` | `TAB_VII_B3_1_QT_TERCEIRO` | inteiro | (VII.b.3.1) Alienações \| Para Terceiros \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_terceiro_tab_vii_b3_2` | `TAB_VII_B3_2_VL_TERCEIRO` | decimal | (VII.b.3.2) Alienações \| Para Terceiros \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `valor_contabil_terceiro_tab_vii_b3_3` | `TAB_VII_B3_3_VL_CONTAB_TERCEIRO` | decimal | (VII.b.3.3) Alienações \| Para Terceiros \| Valor Contábil. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_subst_tab_vii_c_1` | `TAB_VII_C_1_QT_SUBST` | decimal | (VII.c.1) Substituições \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_subst_tab_vii_c_2` | `TAB_VII_C_2_VL_SUBST` | decimal | (VII.c.2) Substituições \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `valor_contabil_subst_tab_vii_c_3` | `TAB_VII_C_3_VL_CONTAB_SUBST` | decimal | (VII.c.3) Substituições \| Valor Contábil. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `quantidade_recompra_tab_vii_d_1` | `TAB_VII_D_1_QT_RECOMPRA` | decimal | (VII.d.1) Recompras \| Quantidade. Só na tabela inf_mensal_fidc_tab_VII. | unidades | 2025-01 a 2026-11 |
| `valor_recompra_tab_vii_d_2` | `TAB_VII_D_2_VL_RECOMPRA` | decimal | (VII.d.2) Recompras \| Valor. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `valor_contabil_recompra_tab_vii_d_3` | `TAB_VII_D_3_VL_CONTAB_RECOMPRA` | decimal | (VII.d.3) Recompras \| Valor Contábil. Só na tabela inf_mensal_fidc_tab_VII. | R$ | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_prazo_tab_vi_a` | `TAB_VI_A_VL_DIRCRED_PRAZO` | decimal | (VI.a) Por Prazo de Vencimento (R$). Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_30_tab_vi_a1` | `TAB_VI_A1_VL_PRAZO_VENC_30` | decimal | (VI.a.1) Até 30 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_60_tab_vi_a2` | `TAB_VI_A2_VL_PRAZO_VENC_60` | decimal | (VI.a.2) De 31 a 60 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_90_tab_vi_a3` | `TAB_VI_A3_VL_PRAZO_VENC_90` | decimal | (VI.a.3) De 61 a 90 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_120_tab_vi_a4` | `TAB_VI_A4_VL_PRAZO_VENC_120` | decimal | (VI.a.4) De 91 a 120 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_150_tab_vi_a5` | `TAB_VI_A5_VL_PRAZO_VENC_150` | decimal | (VI.a.5) De 121 a 150 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_180_tab_vi_a6` | `TAB_VI_A6_VL_PRAZO_VENC_180` | decimal | (VI.a.6) De 151 a 180 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_360_tab_vi_a7` | `TAB_VI_A7_VL_PRAZO_VENC_360` | decimal | (VI.a.7) De 181 a 360 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_720_tab_vi_a8` | `TAB_VI_A8_VL_PRAZO_VENC_720` | decimal | (VI.a.8) De 361 a 720 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_1080_tab_vi_a9` | `TAB_VI_A9_VL_PRAZO_VENC_1080` | decimal | (VI.a.9) De 721 a 1080 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_maior_1080_tab_vi_a10` | `TAB_VI_A10_VL_PRAZO_VENC_MAIOR_1080` | decimal | (VI.a.10) Acima de 1080 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_dircredito_inadimplente_tab_vi_b` | `TAB_VI_B_VL_DIRCRED_INAD` | decimal | (VI.b) Inadimplentes (Valor das Parcelas Inadimplentes, em R$). Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_30_tab_vi_b1` | `TAB_VI_B1_VL_INAD_30` | decimal | (VI.b.1) Vencidos e não Pagos entre 1 e 30 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_60_tab_vi_b2` | `TAB_VI_B2_VL_INAD_60` | decimal | (VI.b.2) Vencidos e não Pagos entre 31 e 60 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_90_tab_vi_b3` | `TAB_VI_B3_VL_INAD_90` | decimal | (VI.b.3) Vencidos e não Pagos entre 61 e 90 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_120_tab_vi_b4` | `TAB_VI_B4_VL_INAD_120` | decimal | (VI.b.4) Vencidos e não Pagos entre 91 e 120 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_150_tab_vi_b5` | `TAB_VI_B5_VL_INAD_150` | decimal | (VI.b.5) Vencidos e não Pagos entre 121 e 150 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_180_tab_vi_b6` | `TAB_VI_B6_VL_INAD_180` | decimal | (VI.b.6) Vencidos e não Pagos entre 151 e 180 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_360_tab_vi_b7` | `TAB_VI_B7_VL_INAD_360` | decimal | (VI.b.7) Vencidos e não Pagos entre 181 e 360 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_720_tab_vi_b8` | `TAB_VI_B8_VL_INAD_720` | decimal | (VI.b.8) Vencidos e não Pagos entre 361 e 720 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_1080_tab_vi_b9` | `TAB_VI_B9_VL_INAD_1080` | decimal | (VI.b.9) Vencidos e não Pagos entre 721 e 1080 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_maior_1080_tab_vi_b10` | `TAB_VI_B10_VL_INAD_MAIOR_1080` | decimal | (VI.b.10) Vencidos e não Pagos acima de 1080 dias. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_antecipado_tab_vi_c` | `TAB_VI_C_VL_DIRCRED_ANTECIPADO` | decimal | (VI.c) Pagos Antecipadamente (R$). Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_30_tab_vi_c1` | `TAB_VI_C1_VL_ANTECIPADO_30` | decimal | (VI.c.1) Pagos Antecipadamente entre 1 e 30 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_60_tab_vi_c2` | `TAB_VI_C2_VL_ANTECIPADO_60` | decimal | (VI.c.2) Pagos Antecipadamente entre 31 e 60 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_90_tab_vi_c3` | `TAB_VI_C3_VL_ANTECIPADO_90` | decimal | (VI.c.3) Pagos Antecipadamente entre 61 e 90 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_120_tab_vi_c4` | `TAB_VI_C4_VL_ANTECIPADO_120` | decimal | (VI.c.4) Pagos Antecipadamente entre 91 e 120 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_150_tab_vi_c5` | `TAB_VI_C5_VL_ANTECIPADO_150` | decimal | (VI.c.5) Pagos Antecipadamente entre 121 e 150 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_180_tab_vi_c6` | `TAB_VI_C6_VL_ANTECIPADO_180` | decimal | (VI.c.6) Pagos Antecipadamente entre 151 e 180 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_360_tab_vi_c7` | `TAB_VI_C7_VL_ANTECIPADO_360` | decimal | (VI.c.7) Pagos Antecipadamente entre 181 e 360 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_720_tab_vi_c8` | `TAB_VI_C8_VL_ANTECIPADO_720` | decimal | (VI.c.8) Pagos Antecipadamente entre 361 e 720 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_1080_tab_vi_c9` | `TAB_VI_C9_VL_ANTECIPADO_1080` | decimal | (VI.c.9) Pagos Antecipadamente entre 721 e 1080 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_maior_1080_tab_vi_c10` | `TAB_VI_C10_VL_ANTECIPADO_MAIOR_1080` | decimal | (VI.c.10) Pagos Antecipadamente acima de 1080 dias do vencimento. Só na tabela inf_mensal_fidc_tab_VI. | R$ | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_prazo_tab_v_a` | `TAB_V_A_VL_DIRCRED_PRAZO` | decimal | (V.a) Por Prazo de Vencimento (R$). Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_30_tab_v_a1` | `TAB_V_A1_VL_PRAZO_VENC_30` | decimal | (V.a.1) Até 30 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_60_tab_v_a2` | `TAB_V_A2_VL_PRAZO_VENC_60` | decimal | (V.a.2) De 31 a 60 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_90_tab_v_a3` | `TAB_V_A3_VL_PRAZO_VENC_90` | decimal | (V.a.3) De 61 a 90 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_120_tab_v_a4` | `TAB_V_A4_VL_PRAZO_VENC_120` | decimal | (V.a.4) De 91 a 120 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_150_tab_v_a5` | `TAB_V_A5_VL_PRAZO_VENC_150` | decimal | (V.a.5) De 121 a 150 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_180_tab_v_a6` | `TAB_V_A6_VL_PRAZO_VENC_180` | decimal | (V.a.6) De 151 a 180 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_360_tab_v_a7` | `TAB_V_A7_VL_PRAZO_VENC_360` | decimal | (V.a.7) De 181 a 360 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_720_tab_v_a8` | `TAB_V_A8_VL_PRAZO_VENC_720` | decimal | (V.a.8) De 361 a 720 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_1080_tab_v_a9` | `TAB_V_A9_VL_PRAZO_VENC_1080` | decimal | (V.a.9) De 721 a 1080 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_prazo_vencimento_maior_1080_tab_v_a10` | `TAB_V_A10_VL_PRAZO_VENC_MAIOR_1080` | decimal | (V.a.10) Acima de 1080 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_dircredito_inadimplente_tab_v_b` | `TAB_V_B_VL_DIRCRED_INAD` | decimal | (V.b) Inadimplentes (Valor das Parcelas Inadimplentes, em R$). Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_30_tab_v_b1` | `TAB_V_B1_VL_INAD_30` | decimal | (V.b.1) Vencidos e não Pagos entre 1 e 30 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_60_tab_v_b2` | `TAB_V_B2_VL_INAD_60` | decimal | (V.b.2) Vencidos e não Pagos entre 31 e 60 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_90_tab_v_b3` | `TAB_V_B3_VL_INAD_90` | decimal | (V.b.3) Vencidos e não Pagos entre 61 e 90 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_120_tab_v_b4` | `TAB_V_B4_VL_INAD_120` | decimal | (V.b.4) Vencidos e não Pagos entre 91 e 120 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_150_tab_v_b5` | `TAB_V_B5_VL_INAD_150` | decimal | (V.b.5) Vencidos e não Pagos entre 121 e 150 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_180_tab_v_b6` | `TAB_V_B6_VL_INAD_180` | decimal | (V.b.6) Vencidos e não Pagos entre 151 e 180 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_360_tab_v_b7` | `TAB_V_B7_VL_INAD_360` | decimal | (V.b.7) Vencidos e não Pagos entre 181 e 360 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_720_tab_v_b8` | `TAB_V_B8_VL_INAD_720` | decimal | (V.b.8) Vencidos e não Pagos entre 361 e 720 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_1080_tab_v_b9` | `TAB_V_B9_VL_INAD_1080` | decimal | (V.b.9) Vencidos e não Pagos entre 721 e 1080 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_inadimplente_maior_1080_tab_v_b10` | `TAB_V_B10_VL_INAD_MAIOR_1080` | decimal | (V.b.10) Vencidos e não Pagos acima de 1080 dias. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_direitos_creditorios_antecipado_tab_v_c` | `TAB_V_C_VL_DIRCRED_ANTECIPADO` | decimal | (V.c) Pagos Antecipadamente (R$). Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_30_tab_v_c1` | `TAB_V_C1_VL_ANTECIPADO_30` | decimal | (V.c.1) Pagos Antecipadamente entre 1 e 30 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_60_tab_v_c2` | `TAB_V_C2_VL_ANTECIPADO_60` | decimal | (V.c.2) Pagos Antecipadamente entre 31 e 60 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_90_tab_v_c3` | `TAB_V_C3_VL_ANTECIPADO_90` | decimal | (V.c.3) Pagos Antecipadamente entre 61 e 90 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_120_tab_v_c4` | `TAB_V_C4_VL_ANTECIPADO_120` | decimal | (V.c.4) Pagos Antecipadamente entre 91 e 120 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_150_tab_v_c5` | `TAB_V_C5_VL_ANTECIPADO_150` | decimal | (V.c.5) Pagos Antecipadamente entre 121 e 150 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_180_tab_v_c6` | `TAB_V_C6_VL_ANTECIPADO_180` | decimal | (V.c.6) Pagos Antecipadamente entre 151 e 180 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_360_tab_v_c7` | `TAB_V_C7_VL_ANTECIPADO_360` | decimal | (V.c.7) Pagos Antecipadamente entre 181 e 360 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_720_tab_v_c8` | `TAB_V_C8_VL_ANTECIPADO_720` | decimal | (V.c.8) Pagos Antecipadamente entre 361 e 720 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_1080_tab_v_c9` | `TAB_V_C9_VL_ANTECIPADO_1080` | decimal | (V.c.9) Pagos Antecipadamente entre 721 e 1080 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `valor_antecipado_maior_1080_tab_v_c10` | `TAB_V_C10_VL_ANTECIPADO_MAIOR_1080` | decimal | (V.c.10) Pagos Antecipadamente acima de 1080 dias do vencimento. Só na tabela inf_mensal_fidc_tab_V. | R$ | 2025-01 a 2026-11 |
| `numero_cotistas_senior_pessoa_fisica_tab_x` | `TAB_X_NR_COTST_SENIOR_PF` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Pessoa física. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_pessoa_juridica_nao_financeira_tab_x` | `TAB_X_NR_COTST_SENIOR_PJ_NAO_FINANC` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Pessoa jurídica não-financeira. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_banco_tab_x` | `TAB_X_NR_COTST_SENIOR_BANCO` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Banco comercial. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_corretora_distribuicao_tab_x` | `TAB_X_NR_COTST_SENIOR_CORRETORA_DISTRIB` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Corretora ou distribuidora. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_pessoa_juridica_financeira_tab_x` | `TAB_X_NR_COTST_SENIOR_PJ_FINANC` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Outras pessoas jurídicas financeiras. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_invnr_tab_x` | `TAB_X_NR_COTST_SENIOR_INVNR` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Investidores não residentes. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_eapc_tab_x` | `TAB_X_NR_COTST_SENIOR_EAPC` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Entidade aberta de previdência complementar. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_efpc_tab_x` | `TAB_X_NR_COTST_SENIOR_EFPC` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Entidade fechada de previdência complementar. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_rpps_tab_x` | `TAB_X_NR_COTST_SENIOR_RPPS` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Regime próprio de previdência dos servidores públicos. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_seguradora_tab_x` | `TAB_X_NR_COTST_SENIOR_SEGUR` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Sociedade seguradora ou resseguradora. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_capitalizacao_tab_x` | `TAB_X_NR_COTST_SENIOR_CAPITALIZ` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Sociedade de capitalização e de arrendamento mercantil. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_cota_fidc_tab_x` | `TAB_X_NR_COTST_SENIOR_COTA_FIDC` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Fundos de investimento em cotas de FIDC. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_fii_tab_x` | `TAB_X_NR_COTST_SENIOR_FII` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Fundos de investimento imobiliário. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_outro_fi_tab_x` | `TAB_X_NR_COTST_SENIOR_OUTRO_FI` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Outros fundos de investimento. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_clube_tab_x` | `TAB_X_NR_COTST_SENIOR_CLUBE` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Clubes de investimento. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_senior_outro_tab_x` | `TAB_X_NR_COTST_SENIOR_OUTRO` | inteiro | (X.1.1) Número de Cotistas (Classe Sênior) - Outros. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_pessoa_fisica_tab_x` | `TAB_X_NR_COTST_SUBORD_PF` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Pessoa física. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_pessoa_juridica_nao_financeira_tab_x` | `TAB_X_NR_COTST_SUBORD_PJ_NAO_FINANC` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Pessoa jurídica não-financeira. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_banco_tab_x` | `TAB_X_NR_COTST_SUBORD_BANCO` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Banco comercial. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_corretora_distribuicao_tab_x` | `TAB_X_NR_COTST_SUBORD_CORRETORA_DISTRIB` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Corretora ou distribuidora. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_pessoa_juridica_financeira_tab_x` | `TAB_X_NR_COTST_SUBORD_PJ_FINANC` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Outras pessoas jurídicas financeiras. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_invnr_tab_x` | `TAB_X_NR_COTST_SUBORD_INVNR` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Investidores não residentes. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_eapc_tab_x` | `TAB_X_NR_COTST_SUBORD_EAPC` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Entidade aberta de previdência complementar. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_efpc_tab_x` | `TAB_X_NR_COTST_SUBORD_EFPC` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Entidade fechada de previdência complementar. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_rpps_tab_x` | `TAB_X_NR_COTST_SUBORD_RPPS` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Regime próprio de previdência dos servidores públicos. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_seguradora_tab_x` | `TAB_X_NR_COTST_SUBORD_SEGUR` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Sociedade seguradora ou resseguradora. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_capitalizacao_tab_x` | `TAB_X_NR_COTST_SUBORD_CAPITALIZ` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Sociedade de capitalização e de arrendamento mercantil. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_cota_fidc_tab_x` | `TAB_X_NR_COTST_SUBORD_COTA_FIDC` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Fundos de investimento em cotas de FIDC. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_fii_tab_x` | `TAB_X_NR_COTST_SUBORD_FII` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Fundos de investimento imobiliário. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_outro_fi_tab_x` | `TAB_X_NR_COTST_SUBORD_OUTRO_FI` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Outros fundos de investimento. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_clube_tab_x` | `TAB_X_NR_COTST_SUBORD_CLUBE` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Clubes de investimento. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `numero_cotistas_subord_outro_tab_x` | `TAB_X_NR_COTST_SUBORD_OUTRO` | inteiro | (X.1.2) Número de Cotistas (Classe Subordinada) - Outros. Só na tabela inf_mensal_fidc_tab_X_1_1. | cotistas | 2025-01 a 2026-11 |
| `codigo_subclasse` | `ID_SUBCLASSE` | texto | Sem descrição no dicionário da CVM; pelo nome da coluna: id subclasse. Só na tabela inf_mensal_fidc_tab_X_1. | — | 2025-01 a 2026-11 |
| `numero_cotistas_tab_x` | `TAB_X_NR_COTST` | inteiro | (X.1) Número de Cotistas. Só na tabela inf_mensal_fidc_tab_X_1. | cotistas | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_aa_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_AA` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - AA. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_a_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_A` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - A. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_b_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_B` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - B. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_c_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_C` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - C. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_d_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_D` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - D. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_e_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_E` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - E. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_f_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_F` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - F. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_g_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_G` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - G. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_devedor_h_tab_x` | `TAB_X_SCR_RISCO_DEVEDOR_H` | decimal | (X.8.1) Valor Total dos direitos creditórios reportados ao SCR com base nas classificações de riscos dos devedores - H. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_aa_tab_x` | `TAB_X_SCR_RISCO_OPER_AA` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - AA. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_a_tab_x` | `TAB_X_SCR_RISCO_OPER_A` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - A. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_b_tab_x` | `TAB_X_SCR_RISCO_OPER_B` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - B. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_c_tab_x` | `TAB_X_SCR_RISCO_OPER_C` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - C. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_d_tab_x` | `TAB_X_SCR_RISCO_OPER_D` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - D. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_e_tab_x` | `TAB_X_SCR_RISCO_OPER_E` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - E. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_f_tab_x` | `TAB_X_SCR_RISCO_OPER_F` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - F. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_g_tab_x` | `TAB_X_SCR_RISCO_OPER_G` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - G. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_scr_risco_operacao_h_tab_x` | `TAB_X_SCR_RISCO_OPER_H` | decimal | (X.8.2) Valor total dos direitos creditórios reportados ao SCR com base nas classificações de risco das operações - H. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_debito_tributarios_tab_x` | `TAB_X_DEBITO_TRIBUT` | decimal | (X.9.1) Valor total dos direitos creditórios cedidos por cedentes que possuem débitos tributários inscritos em dívida Ativa da União. Só na tabela inf_mensal_fidc_tab_X. | R$ | 2025-01 a 2026-11 |
| `valor_cota_tab_x` | `TAB_X_VL_COTA` | decimal | (X.2) Valor da Cota. Só na tabela inf_mensal_fidc_tab_X_2. | R$ por cota | 2025-01 a 2026-11 |
| `valor_rentabilidade_mes_tab_x` | `TAB_X_VL_RENTAB_MES` | decimal | (X.3) Rentabilidade Apurada no Mês. Só na tabela inf_mensal_fidc_tab_X_3. | R$ | 2025-01 a 2026-11 |
| `tipo_operacao_tab_x` | `TAB_X_TP_OPER` | texto | (X.4) Tipo de Operação. Só na tabela inf_mensal_fidc_tab_X_4. | — | 2025-01 a 2026-11 |
| `valor_total_tab_x` | `TAB_X_VL_TOTAL` | decimal | (X.4) Valor Total. Só na tabela inf_mensal_fidc_tab_X_4. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_0_tab_x` | `TAB_X_VL_LIQUIDEZ_0` | decimal | (X.5) Ativos com liquidez imediata. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_30_tab_x` | `TAB_X_VL_LIQUIDEZ_30` | decimal | (X.5) Ativos que podem ser liquidados em até 30 dias. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_60_tab_x` | `TAB_X_VL_LIQUIDEZ_60` | decimal | (X.5) Ativos que podem ser liquidados em até 60 dias. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_90_tab_x` | `TAB_X_VL_LIQUIDEZ_90` | decimal | (X.5) Ativos que podem ser liquidados em até 90 dias. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_180_tab_x` | `TAB_X_VL_LIQUIDEZ_180` | decimal | (X.5) Ativos que podem ser liquidados em até 180 dias. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_360_tab_x` | `TAB_X_VL_LIQUIDEZ_360` | decimal | (X.5) Ativos que podem ser liquidados em até 360 dias. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `valor_liquidez_maior_360_tab_x` | `TAB_X_VL_LIQUIDEZ_MAIOR_360` | decimal | (X.5) Ativos que podem ser liquidados em mais de 360 dias. Só na tabela inf_mensal_fidc_tab_X_5. | R$ | 2025-01 a 2026-11 |
| `percentual_desempenho_esperado_tab_x` | `TAB_X_PR_DESEMP_ESPERADO` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: tab x pr desemp esperado. Só na tabela inf_mensal_fidc_tab_X_6. | % | 2025-01 a 2026-11 |
| `percentual_desempenho_real_tab_x` | `TAB_X_PR_DESEMP_REAL` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: tab x pr desemp real. Só na tabela inf_mensal_fidc_tab_X_6. | % | 2025-01 a 2026-11 |
| `valor_garantia_direitos_creditorios_tab_x` | `TAB_X_VL_GARANTIA_DIRCRED` | decimal | Sem descrição no dicionário da CVM; pelo nome da coluna: tab x vl garantia dircred. Só na tabela inf_mensal_fidc_tab_X_7. | R$ | 2025-01 a 2026-11 |
| `percentual_garantia_direitos_creditorios_tab_x` | `TAB_X_PR_GARANTIA_DIRCRED` | número | Sem descrição no dicionário da CVM; pelo nome da coluna: tab x pr garantia dircred. Só na tabela inf_mensal_fidc_tab_X_7. | % | 2025-01 a 2026-11 |

## No lake
- Dataset `cvm/fidc-inf-mensal`, particionado por `ano` e `mes`; um arquivo Parquet por CSV (membro do ZIP), com o nome `<arquivo>__<csv>.parquet` quando o bruto é um ZIP.
- O Parquet é tipado (`quantilica.schema_version` 2), guiado por um contrato de colunas (`contratos/fidc-inf-mensal.columns.toml`, empacotado com o fetcher): nomes por extenso (`DT_COMPTC` vira `data_competencia`, `TP_FUNDO_CLASSE` vira `tipo_fundo_classe`, `CNPJ_FUNDO_CLASSE` vira `cnpj`), datas `AAAA-MM-DD` como `date`, valores com ponto decimal como `decimal(p,s)` ou `float64`, sinalizadores `S`/`N` como `bool` e códigos (CNPJ, CEP, telefone, ISIN, código CVM) como texto, do jeito que a fonte publica. Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, e um valor que não converte vira nulo até 0,1% das linhas (`quantilica.cast_nulls` no rodapé).
- O contrato tem 388 colunas: é a união das colunas das 18 tabelas do dataset, e o Parquet de cada tabela traz todas, com as que a tabela não tem em nulo (`quantilica.missing_columns` no rodapé). A coluna "Descrição" da tabela Variáveis diz em que tabelas ela existe.
- O CSV é lido como texto (separador `;`, UTF-8 e, se falhar, ISO-8859-1) e linhas com `;` dentro de um campo de texto sem aspas (que a CVM publica em alguns arquivos) são reparadas sem descartar a linha.
- **Nomes antigos.** Até a versão 0.7.0 o lake guardava os cabeçalhos da fonte como vieram (`CNPJ_CIA`, `DT_REFER`...), com o tipo inferido de cada arquivo; a coluna "Na fonte" da tabela Variáveis traz, para cada coluna nova, o cabeçalho antigo (ou os cabeçalhos, quando a CVM mudou o nome entre eras). Os datasets só passam ao layout novo na reconstrução do lake da fonte a partir do bruto (data a registrar quando ela ocorrer).
- A partição vem do nome do arquivo (`..._AAAA` ou `..._AAAA-MM`) e não é gravada como coluna do Parquet.
- O esquema de referência (`fidc-inf-mensal.schema.json`) vem do Parquet tipado da conversão de amostra.

## Cuidados de uso

- **A CVM reenvia os arquivos todo dia.** Os arquivos do ano ou mês corrente mudam entre atualizações (reapresentações, correções e novos documentos); reconverta antes de fechar um período.
- **Layout de colunas muito largo.** `tab_i` tem 109 colunas e `tab_ix` 76; os nomes seguem os itens do informe, e o dicionário da CVM traz a numeração do item na descrição.
- **Classes repetidas nos meses anteriores.** Em 2025-01 e 2025-12, `cnpj` não é único nas tabelas de item único (3.214 linhas para 3.198 classes em 2025-01); no arquivo de 2026-10 é único. Confirme a unicidade por mês antes de juntar tabelas.
- **Colunas quase vazias.** 28 colunas de `tab_i` (as de cedentes de ordem 4 em diante e `valor_credito_diverso_tab_i2a10`, por exemplo) têm mais de 98% de nulos em 2026-10.
- **`cnpj`, `cnpj_administrador` e `cnpj_classe` só com dígitos; CPF/CNPJ de cedentes como a fonte publica.** A fonte traz `cnpj` com máscara e `cnpj_classe` quase sempre só com dígitos (152 com 13 dígitos, sem o zero à esquerda, que o conversor repõe). Há CPF de cedentes pessoa física em `TAB_I2A12_CPF_CNPJ_CEDENTE_*` e `TAB_I2B12_CPF_CNPJ_CEDENTE_*` (e valores de preenchimento com 1 dígito), por isso os `cpf_cnpj_cedente_*` ficam como a fonte publica.
- **Colunas de outras tabelas ficam nulas.** O Parquet de cada tabela traz as 388 colunas do dataset, e as que a tabela não tem saem nulas (`quantilica.missing_columns` no rodapé); a coluna "Descrição" da tabela Variáveis diz em que tabelas cada coluna existe. Ao ler um arquivo só, descarte as colunas que são todas nulas.
- **CNPJ, CPF e CEP sem máscara.** `cnpj`, `cnpj_administrador`, `cnpj_classe` saem sem máscara e com o comprimento do identificador (CNPJ 14, CPF 11, CEP 8): a fonte publica a máscara (`NN.NNN.NNN/NNNN-NN`) em parte das tabelas e perde o zero à esquerda em outras, e o conversor remove a máscara e repõe o zero. Valor vazio fica nulo. O CNPJ aceita letras (o CNPJ alfanumérico da Receita Federal), em maiúsculas; o CPF e o CEP, só dígitos. Só se repõe o zero que se perdeu: CNPJ de 11 a 13 dígitos e CEP de 7 dígitos; valor sem dígito, com letra num CPF ou CEP, curto demais (CNPJ com menos de 11 caracteres, CEP com menos de 7 dígitos) ou com mais que o comprimento vira nulo e é contado em `quantilica.cast_nulls` (acima de 0,1% o arquivo não converte). `cpf_cnpj_cedente_1_tab_i2a12`, `cpf_cnpj_cedente_2_tab_i2a12`, `cpf_cnpj_cedente_3_tab_i2a12`, `cpf_cnpj_cedente_4_tab_i2a12`, `cpf_cnpj_cedente_5_tab_i2a12`, `cpf_cnpj_cedente_6_tab_i2a12`, `cpf_cnpj_cedente_7_tab_i2a12`, `cpf_cnpj_cedente_8_tab_i2a12`, `cpf_cnpj_cedente_9_tab_i2a12`, `cpf_cnpj_cedente_1_tab_i2b12`, `cpf_cnpj_cedente_2_tab_i2b12`, `cpf_cnpj_cedente_3_tab_i2b12`, `cpf_cnpj_cedente_4_tab_i2b12`, `cpf_cnpj_cedente_5_tab_i2b12`, `cpf_cnpj_cedente_6_tab_i2b12`, `cpf_cnpj_cedente_7_tab_i2b12`, `cpf_cnpj_cedente_8_tab_i2b12`, `cpf_cnpj_cedente_9_tab_i2b12` continuam como a fonte publica (texto, com máscara e formatos misturados, sem normalização): normalize antes de juntar.

## Exemplos

Patrimônio líquido total dos FIDC por mês (item IV.a).

```python
import duckdb

duckdb.sql("""
    SELECT ano, mes, count(*) AS classes, sum(valor_patrimonio_liquido_tab_iv_a) AS pl
    FROM read_parquet('lake/cvm/fidc-inf-mensal/**/*__inf_mensal_fidc_tab_iv_*.parquet', hive_partitioning = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

## Referências

- Conjunto no portal de dados abertos da CVM: https://dados.cvm.gov.br/dataset/fidc-doc-inf_mensal
- Dados e dicionário (`META`): https://dados.cvm.gov.br/dados/FIDC/DOC/INF_MENSAL/
