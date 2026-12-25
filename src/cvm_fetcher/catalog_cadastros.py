"""Catálogo de cadastros de entidades reguladas pela CVM.

Macro-domínio ``cadastros``: companhias abertas, fundos de investimento
(ICVM 555 / RCVM 175), intermediários financeiros, auditores, agentes
autônomos, consultores, administradores de carteira e agentes fiduciários, e os
cadastros menores: administradores de FII, companhias estrangeiras e
incentivadas, coordenadores de ofertas, plataformas de crowdfunding, emissores de
CEPAC, representantes de investidores não residentes, atos declaratórios e o
cadastro geral de pessoas da CVM. Todos os conjuntos são estáticos (arquivo único
por cadastro, reenviado pela CVM todo dia).
"""

from __future__ import annotations

from ._catalog_base import static_dataset
from .contracts import DatasetEntry, GroupInfo

macro = "cadastros"

_CIA_CAD: list[DatasetEntry] = [
    static_dataset(
        "cia-cad",
        slug="cad_cia_aberta",
        path="CIA_ABERTA/CAD/DADOS/cad_cia_aberta.csv",
        description="Cadastro de companhias abertas.",
    ),
]

_FI_CAD: list[DatasetEntry] = [
    static_dataset(
        "fi-cad",
        slug="cad_fi",
        path="FI/CAD/DADOS/cad_fi.csv",
        description="Cadastro de fundos de investimento (versão vigente).",
    ),
    static_dataset(
        "fi-cad",
        slug="cad_fi_hist",
        path="FI/CAD/DADOS/cad_fi_hist.zip",
        description="Histórico de cadastro de fundos de investimento.",
    ),
    static_dataset(
        "fi-cad",
        slug="registro_fundo_classe",
        path="FI/CAD/DADOS/registro_fundo_classe.zip",
        description="Registro de fundos por classe (RCVM 175).",
    ),
]

_INTERMED_CAD: list[DatasetEntry] = [
    static_dataset(
        "intermed-cad",
        slug="cad_intermed",
        path="INTERMED/CAD/DADOS/cad_intermed.zip",
        description="Cadastro de intermediários financeiros.",
    ),
]

_AUDITOR_CAD: list[DatasetEntry] = [
    static_dataset(
        "auditor-cad",
        slug="cad_auditor",
        path="AUDITOR/CAD/DADOS/cad_auditor.zip",
        description="Cadastro de auditores independentes.",
    ),
]

_AGENTE_AUTON_CAD: list[DatasetEntry] = [
    static_dataset(
        "agente-auton-cad",
        slug="cad_agente_auton",
        path="AGENTE_AUTON/CAD/DADOS/cad_agente_auton.zip",
        description="Cadastro de agentes autônomos de investimento.",
    ),
]

_CONSULTOR_CAD: list[DatasetEntry] = [
    static_dataset(
        "consultor-cad",
        slug="cad_consultor_vlmob",
        path="CONSULTOR_VLMOB/CAD/DADOS/cad_consultor_vlmob.zip",
        description="Cadastro de consultores de valores mobiliários.",
    ),
]

_ADM_CART_CAD: list[DatasetEntry] = [
    static_dataset(
        "adm-cart-cad",
        slug="cad_adm_cart",
        path="ADM_CART/CAD/DADOS/cad_adm_cart.zip",
        description="Cadastro de administradores de carteira.",
    ),
]

_AGENTE_FIDUC_CAD: list[DatasetEntry] = [
    static_dataset(
        "agente-fiduc-cad",
        slug="cad_agente_fiduc",
        path="AGENTE_FIDUC/CAD/DADOS/cad_agente_fiduc.zip",
        description="Cadastro de agentes fiduciários.",
    ),
]

_ADM_FII_CAD: list[DatasetEntry] = [
    static_dataset(
        "adm-fii-cad",
        slug="adm-fii-cad",
        path="ADM_FII/CAD/DADOS/cad_adm_fii.csv",
        description=(
            "Cadastro de administradores de fundos de investimento imobiliário."
        ),
    ),
]

_ATO_DECLR_INTERMED: list[DatasetEntry] = [
    static_dataset(
        "ato-declr-intermed",
        slug="ato-declr-intermed",
        path="ATO_DECLR/INTERMED/DADOS/ato_declr.csv",
        description=(
            "Atos declaratórios que suspendem a intermediação irregular de valores "
            "mobiliários."
        ),
    ),
]

_CADASTRO_REGISTRO: list[DatasetEntry] = [
    static_dataset(
        "cadastro-registro",
        slug="cadastro-registro",
        path="CADASTRO/DADOS/registro_cadastro.csv",
        description="Cadastro geral de pessoas da CVM (reguladas ou não).",
    ),
]

_CIA_ESTRANG_CAD: list[DatasetEntry] = [
    static_dataset(
        "cia-estrang-cad",
        slug="cia-estrang-cad",
        path="CIA_ESTRANG/CAD/DADOS/cad_cia_estrang.csv",
        description="Cadastro de companhias estrangeiras.",
    ),
]

_CIA_INCENT_CAD: list[DatasetEntry] = [
    static_dataset(
        "cia-incent-cad",
        slug="cia-incent-cad",
        path="CIA_INCENT/CAD/DADOS/cad_cia_incent.csv",
        description=(
            "Cadastro de companhias incentivadas (registradas e não registradas)."
        ),
    ),
]

_COORD_OFERTA_CAD: list[DatasetEntry] = [
    static_dataset(
        "coord-oferta-cad",
        slug="coord-oferta-cad",
        path="COORD_OFERTA/CAD/DADOS/cad_coord_oferta.zip",
        description="Cadastro de coordenadores de ofertas de valores mobiliários.",
    ),
]

_CROWDFUNDING_CAD: list[DatasetEntry] = [
    static_dataset(
        "crowdfunding-cad",
        slug="crowdfunding-cad",
        path="CROWDFUNDING/CAD/DADOS/cad_crowdfunding.zip",
        description="Cadastro de plataformas de crowdfunding de investimento.",
    ),
]

_EMISSOR_CEPAC_CAD: list[DatasetEntry] = [
    static_dataset(
        "emissor-cepac-cad",
        slug="emissor-cepac-cad",
        path="EMISSOR_CEPAC/CAD/DADOS/cad_emissor_cepac.csv",
        description="Cadastro de emissores de CEPAC.",
    ),
]

_INVNR_CAD: list[DatasetEntry] = [
    static_dataset(
        "invnr-cad",
        slug="invnr-cad",
        path="INVNR/CAD/DADOS/cad_invnr_repres.zip",
        description="Cadastro de representantes de investidores não residentes.",
    ),
]

_ENTRIES: dict[str, list[DatasetEntry]] = {
    "cia-cad": _CIA_CAD,
    "fi-cad": _FI_CAD,
    "intermed-cad": _INTERMED_CAD,
    "auditor-cad": _AUDITOR_CAD,
    "agente-auton-cad": _AGENTE_AUTON_CAD,
    "consultor-cad": _CONSULTOR_CAD,
    "adm-cart-cad": _ADM_CART_CAD,
    "agente-fiduc-cad": _AGENTE_FIDUC_CAD,
    "adm-fii-cad": _ADM_FII_CAD,
    "ato-declr-intermed": _ATO_DECLR_INTERMED,
    "cadastro-registro": _CADASTRO_REGISTRO,
    "cia-estrang-cad": _CIA_ESTRANG_CAD,
    "cia-incent-cad": _CIA_INCENT_CAD,
    "coord-oferta-cad": _COORD_OFERTA_CAD,
    "crowdfunding-cad": _CROWDFUNDING_CAD,
    "emissor-cepac-cad": _EMISSOR_CEPAC_CAD,
    "invnr-cad": _INVNR_CAD,
}

GROUPS: dict[str, GroupInfo] = {
    "cia-cad": GroupInfo(
        id="cia-cad",
        name="Cadastro de Companhias Abertas",
        description="Cadastro vigente de companhias abertas (CVM).",
        macro=macro,
        partition="static",
    ),
    "fi-cad": GroupInfo(
        id="fi-cad",
        name="Cadastro de Fundos de Investimento",
        description="Cadastro e histórico de fundos de investimento "
        "(ICVM 555 / RCVM 175).",
        macro=macro,
        partition="static",
    ),
    "intermed-cad": GroupInfo(
        id="intermed-cad",
        name="Cadastro de Intermediários Financeiros",
        description="Corretoras, distribuidoras e demais intermediários.",
        macro=macro,
        partition="static",
    ),
    "auditor-cad": GroupInfo(
        id="auditor-cad",
        name="Cadastro de Auditores Independentes",
        description="Auditoras independentes registradas na CVM.",
        macro=macro,
        partition="static",
    ),
    "agente-auton-cad": GroupInfo(
        id="agente-auton-cad",
        name="Cadastro de Agentes Autônomos",
        description="Agentes autônomos de investimento.",
        macro=macro,
        partition="static",
    ),
    "consultor-cad": GroupInfo(
        id="consultor-cad",
        name="Cadastro de Consultores de Valores Mobiliários",
        description="Consultores de valores mobiliários.",
        macro=macro,
        partition="static",
    ),
    "adm-cart-cad": GroupInfo(
        id="adm-cart-cad",
        name="Cadastro de Administradores de Carteira",
        description="Administradoras de carteira de terceiros.",
        macro=macro,
        partition="static",
    ),
    "agente-fiduc-cad": GroupInfo(
        id="agente-fiduc-cad",
        name="Cadastro de Agentes Fiduciários",
        description="Agentes fiduciários (RCVM 35).",
        macro=macro,
        partition="static",
    ),
    "adm-fii-cad": GroupInfo(
        id="adm-fii-cad",
        name="Administradores de FII",
        description="Administradores de fundos de investimento imobiliário (FII).",
        macro=macro,
        partition="static",
    ),
    "ato-declr-intermed": GroupInfo(
        id="ato-declr-intermed",
        name="Atos Declaratórios de Intermediação",
        description=(
            "Atos declaratórios da CVM contra a intermediação irregular de valores "
            "mobiliários."
        ),
        macro=macro,
        partition="static",
    ),
    "cadastro-registro": GroupInfo(
        id="cadastro-registro",
        name="Cadastro Geral de Pessoas",
        description=(
            "Registros de todas as pessoas do cadastro da CVM, reguladas ou não."
        ),
        macro=macro,
        partition="static",
    ),
    "cia-estrang-cad": GroupInfo(
        id="cia-estrang-cad",
        name="Cadastro de Companhias Estrangeiras",
        description="Companhias estrangeiras com registro na CVM.",
        macro=macro,
        partition="static",
    ),
    "cia-incent-cad": GroupInfo(
        id="cia-incent-cad",
        name="Cadastro de Companhias Incentivadas",
        description="Companhias incentivadas, registradas ou não.",
        macro=macro,
        partition="static",
    ),
    "coord-oferta-cad": GroupInfo(
        id="coord-oferta-cad",
        name="Cadastro de Coordenadores de Ofertas",
        description=(
            "Coordenadores de ofertas de valores mobiliários e seus responsáveis."
        ),
        macro=macro,
        partition="static",
    ),
    "crowdfunding-cad": GroupInfo(
        id="crowdfunding-cad",
        name="Cadastro de Plataformas de Crowdfunding",
        description=(
            "Plataformas de crowdfunding, administradores responsáveis e sócios."
        ),
        macro=macro,
        partition="static",
    ),
    "emissor-cepac-cad": GroupInfo(
        id="emissor-cepac-cad",
        name="Cadastro de Emissores de CEPAC",
        description=(
            "Emissores de certificados de potencial adicional de construção (CEPAC)."
        ),
        macro=macro,
        partition="static",
    ),
    "invnr-cad": GroupInfo(
        id="invnr-cad",
        name="Cadastro de Representantes de Investidores Não Residentes",
        description=(
            "Representantes de investidores não residentes (pessoas físicas e "
            "jurídicas)."
        ),
        macro=macro,
        partition="static",
    ),
}


def list_datasets(group: str) -> list[DatasetEntry]:
    """Listar as entradas de um grupo do macro-domínio cadastros.

    Args:
        group: Grupo canônico (ex.: ``"fi-cad"``).

    Returns:
        list[DatasetEntry]: Entradas do grupo.

    Raises:
        ValueError: Se o grupo não pertencer a este domínio.
    """
    try:
        return list(_ENTRIES[group])
    except KeyError:
        raise ValueError(f"Unknown group: {group!r}") from None
