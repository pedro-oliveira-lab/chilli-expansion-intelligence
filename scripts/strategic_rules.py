from math import isfinite


def number(value):
    if value is None:
        return None

    text = str(value).strip()

    if text.lower() in ("", "nan", "none", "null", "n/d"):
        return None

    result = float(text)

    if not isfinite(result):
        raise ValueError(f"Valor numerico invalido: {value}")

    return result


def integer(value):
    result = number(value)

    if result is None or not result.is_integer():
        raise ValueError(f"Valor inteiro invalido: {value}")

    return int(result)


def boolean(value):
    text = str(value).strip().lower()

    if text in ("true", "1", "sim"):
        return True

    if text in ("false", "0", "nao", "não"):
        return False

    raise ValueError(f"Valor booleano desconhecido: {value}")


def at_least(value, reference):
    return value is not None and value >= reference


def below(value, reference):
    return value is not None and value < reference


def classify_market(base, profile, comparison, review, medians, view_fields, priority_fields, comparison_fields):
    records = integer(base["commercial_records"])
    stores = integer(base["store_records"])
    kiosks = integer(base["kiosk_records"])

    population = number(base["population"])

    priority_1_count = number(
        profile["income_priority_1_count"]
    )

    priority_1_pct = number(
        profile["income_priority_1_pct"]
    )

    priority_2_count = number(
        profile["income_priority_2_count"]
    )

    attraction = number(
        base["clothing_footwear_attraction_index"]
    )

    intensity = number(
        base["commercial_records_per_100k"]
    )

    # --------------------------------------------------------
    # Referencias comparativas
    # --------------------------------------------------------

    population_reference = at_least(
        population,
        medians["population"]
    )

    economic_volume_reference = at_least(
        priority_1_count,
        medians["income_priority_1_count"]
    )

    economic_concentration_reference = at_least(
        priority_1_pct,
        medians["income_priority_1_pct"]
    )

    secondary_economic_reference = at_least(
        priority_2_count,
        medians["income_priority_2_count"]
    )

    attraction_reference = at_least(
        attraction,
        medians["clothing_footwear_attraction_index"]
    )

    low_intensity = (
        records > 0
        and below(
            intensity,
            medians["commercial_records_per_100k"]
        )
    )

    territorial_reference = (
        population_reference
        or attraction_reference
    )

    economic_territorial_reference = (
        economic_volume_reference
        and territorial_reference
    )

    # --------------------------------------------------------
    # Situacao documental da presenca
    # --------------------------------------------------------

    reviewed = bool(review)

    human_status = review.get(
        "human_presence_status",
        "nao_investigado_externamente"
    )

    external_presence = (
        human_status
        == "presenca_corroborada_documentalmente"
    )

    if records > 0:
        presence_context = "registros_na_captura_original"

    elif external_presence:
        presence_context = "presenca_documental_externa"

    elif reviewed:
        presence_context = "presenca_nao_localizada_na_revisao"

    else:
        presence_context = "sem_registros_nao_investigado"

    # --------------------------------------------------------
    # Visao comparativa original
    # --------------------------------------------------------

    active_views = [
        field
        for field in view_fields
        if comparison
        and boolean(comparison[field])
    ]

    original_investigation_pool = bool(active_views)

    # --------------------------------------------------------
    # FRENTE 01: NOVOS MERCADOS
    # --------------------------------------------------------

    new_market = (
        records == 0
        and original_investigation_pool
        and not external_presence
    )

    if new_market and reviewed:

        new_market_status = (
            "candidato_com_presenca_nao_localizada"
        )

    elif new_market:

        new_market_status = (
            "candidato_pendente_investigacao_externa"
        )

    elif external_presence and original_investigation_pool:

        new_market_status = (
            "redirecionado_por_evidencia_externa"
        )

    elif records > 0:

        new_market_status = "fora_do_contexto_de_novo_mercado"

    else:

        new_market_status = "fora_do_recorte_exploratorio"

    # --------------------------------------------------------
    # FRENTE 02: EXPANSAO COMPLEMENTAR
    # --------------------------------------------------------

    complementary_snapshot = (
        records > 0
        and economic_territorial_reference
        and low_intensity
    )

    complementary_external = (
        records == 0
        and external_presence
        and original_investigation_pool
    )

    complementary_expansion = (
        complementary_snapshot
        or complementary_external
    )

    if complementary_snapshot:

        complementary_status = (
            "candidato_por_intensidade_comparativa"
        )

    elif complementary_external:

        complementary_status = (
            "investigacao_preliminar_mercado_existente"
        )

    elif records > 0 and (
        priority_1_count is None
        or intensity is None
        or (
            not territorial_reference
            and (
                population is None
                or attraction is None
            )
        )
    ):

        complementary_status = (
            "dados_insuficientes_para_avaliacao"
        )

    else:

        complementary_status = "fora_do_recorte_exploratorio"

    # --------------------------------------------------------
    # FRENTE 03: EVOLUCAO DE FORMATOS
    # --------------------------------------------------------

    format_evolution = (
        kiosks > 0
        and economic_territorial_reference
    )

    if kiosks > 0 and stores > 0:

        format_context = "lojas_e_quiosques_na_captura"

    elif kiosks > 0:

        format_context = "quiosques_sem_registros_de_loja"

    elif stores > 0:

        format_context = "lojas_sem_registros_de_quiosque"

    elif records > 0:

        format_context = "formatos_nao_identificados"

    elif external_presence:

        format_context = "inventario_de_formatos_nao_estabelecido"

    else:

        format_context = "sem_registros_na_captura"

    if format_evolution:

        format_status = "candidato_a_investigacao_de_formatos"

    elif external_presence and records == 0:

        format_status = "pendente_inventario_de_formatos"

    elif kiosks > 0 and (
        priority_1_count is None
        or (
            not territorial_reference
            and (
                population is None
                or attraction is None
            )
        )
    ):

        format_status = "dados_insuficientes_para_avaliacao"

    else:

        format_status = "fora_do_recorte_exploratorio"

    # --------------------------------------------------------
    # Contexto estrategico consolidado
    # --------------------------------------------------------

    strategic_fronts = []

    if new_market:
        strategic_fronts.append("novos_mercados")

    if complementary_expansion:
        strategic_fronts.append("expansao_complementar")

    if format_evolution:
        strategic_fronts.append("evolucao_de_formatos")

    reasons = []

    if new_market:
        reasons.append(
            "Mercado integrante das visoes comparativas "
            "sem presenca corroborada externamente"
        )

    if complementary_snapshot:
        reasons.append(
            "Volume economico e referencia territorial "
            "com intensidade comercial abaixo da mediana"
        )

    if complementary_external:
        reasons.append(
            "Presenca documental externa identificada; "
            "inventario comercial ainda nao estabelecido"
        )

    if format_evolution:
        reasons.append(
            "Quiosques registrados e referencias "
            "economica e territorial atendidas"
        )

    # --------------------------------------------------------
    # Registro municipal
    # --------------------------------------------------------

    return {

        **base,

        **{
            field: profile[field]
            for field in priority_fields
        },

        **{
            field: comparison.get(field, "")
            for field in comparison_fields
        },

        "strategy_version": "1.0",

        "population_reference_met": population_reference,

        "economic_volume_reference_met":
            economic_volume_reference,

        "economic_concentration_reference_met":
            economic_concentration_reference,

        "secondary_economic_reference_met":
            secondary_economic_reference,

        "regional_attraction_reference_met":
            attraction_reference,

        "low_commercial_intensity_reference_met":
            low_intensity if records > 0 else "",

        "territorial_reference_met":
            territorial_reference,

        "original_investigation_pool":
            original_investigation_pool,

        "original_comparative_view_count":
            len(active_views),

        "external_human_review_available":
            reviewed,

        "external_review_id":
            review.get("review_id", ""),

        "external_review_date":
            review.get("review_date", ""),

        "external_presence_status":
            human_status,

        "external_documented_candidates":
            review.get("human_documented_candidates", ""),

        "external_human_evidence_count":
            review.get("human_evidence_count", ""),

        "external_operational_confirmation":
            review.get("operational_confirmation", ""),

        "presence_context":
            presence_context,

        "front_new_market":
            new_market,

        "front_new_market_status":
            new_market_status,

        "front_complementary_expansion":
            complementary_expansion,

        "front_complementary_status":
            complementary_status,

        "front_format_evolution":
            format_evolution,

        "front_format_status":
            format_status,

        "format_context":
            format_context,

        "strategic_front_count":
            len(strategic_fronts),

        "strategic_fronts":
            ";".join(strategic_fronts),

        "strategic_candidate":
            bool(strategic_fronts),

        "strategic_reason":
            " | ".join(reasons),

        "commercial_feasibility_confirmed":
            False,

        "opening_recommended":
            False,

        "ready_for_publication":
            False

    }
