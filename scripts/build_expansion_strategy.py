
import csv
from pathlib import Path
from collections import Counter
from math import isfinite


# ============================================================
# CHILLI BEANS | EXPANSAO INTELIGENTE
# Matriz estrategica nacional de expansao
# Versao: 1.0
# ============================================================

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

DIAGNOSTICS = PROCESSED / "diagnostics"
OPPORTUNITIES = PROCESSED / "opportunities"
RESEARCH = PROCESSED / "market_research"

OUTPUT = PROCESSED / "municipal_expansion_strategy.csv"

checks = []


# ============================================================
# 1. FUNCOES AUXILIARES
# ============================================================

def read_csv(path):
    if not path.is_file():
        raise FileNotFoundError(f"Arquivo nao encontrado: {path}")

    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    if not rows:
        raise ValueError("Nenhum registro para exportacao.")

    temporary_path = path.with_suffix(".tmp")

    with temporary_path.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    temporary_path.replace(path)


def validate(description, condition):
    passed = bool(condition)
    checks.append(passed)

    if not passed:
        print(f"[FALHA] {description}")


def stop_if_invalid():
    if not all(checks):
        raise ValueError(
            "Processamento interrompido por falhas de validacao."
        )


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


def unique_ids(rows, field):
    values = [row[field] for row in rows]

    return (
        all(value.strip() for value in values)
        and len(values) == len(set(values))
    )


def same_municipality(first, second):
    return all(
        first[field] == second[field]
        for field in ("ibge_code", "city", "state")
    )


# ============================================================
# 2. CARREGAMENTO DAS BASES
# ============================================================

commercial = read_csv(
    PROCESSED / "municipal_commercial_intelligence.csv"
)

profiles = read_csv(
    DIAGNOSTICS / "municipal_profile.csv"
)

references = read_csv(
    OPPORTUNITIES / "market_reference_profile.csv"
)

comparisons = read_csv(
    OPPORTUNITIES / "market_comparison.csv"
)

reviews = read_csv(
    RESEARCH / "validated_market_intelligence.csv"
)


# ============================================================
# 3. INDICES E REFERENCIAS
# ============================================================

commercial_index = {
    row["ibge_code"]: row
    for row in commercial
}

profile_index = {
    row["ibge_code"]: row
    for row in profiles
}

comparison_index = {
    row["ibge_code"]: row
    for row in comparisons
}

review_index = {
    row["ibge_code"]: row
    for row in reviews
}

reference_index = {
    row["indicator"]: row
    for row in references
}

required_references = (
    "population",
    "income_priority_1_count",
    "income_priority_1_pct",
    "income_priority_2_count",
    "clothing_footwear_attraction_index",
    "commercial_records_per_100k"
)

view_fields = (
    "view_demographic_economic",
    "view_regional_economic",
    "view_economic_consistency",
    "view_multidimensional",
    "view_regional_alternative"
)

priority_fields = (
    "income_priority_1_count",
    "income_priority_2_count",
    "income_priority_3_count",
    "income_priority_1_pct",
    "income_priority_2_pct",
    "income_priority_3_pct",
    "population_group"
)

comparison_fields = (
    "arrangement_members_identified",
    "arrangement_members_with_presence",
    "arrangement_commercial_records",
    "other_identified_members_records",
    "population_band",
    "income_priority_1_count_band",
    "income_priority_1_pct_band",
    "income_priority_2_count_band",
    "income_priority_2_pct_band",
    "clothing_footwear_attraction_index_band",
    "territorial_context",
    "demographic_reference",
    "economic_volume_reference",
    "economic_concentration_reference",
    "regional_attraction_reference",
    "secondary_economic_reference"
) + view_fields


# ============================================================
# 4. VALIDACOES DAS FONTES
# ============================================================

validate(
    "Base comercial com 5571 municipios",
    len(commercial) == 5571
)

validate(
    "Codigos unicos na base comercial",
    unique_ids(commercial, "ibge_code")
)

validate(
    "Codigos unicos no perfil municipal",
    unique_ids(profiles, "ibge_code")
)

validate(
    "Codigos unicos na matriz comparativa",
    unique_ids(comparisons, "ibge_code")
)

validate(
    "Uma revisao por municipio no piloto",
    unique_ids(reviews, "ibge_code")
)

validate(
    "Indicadores de referencia unicos",
    unique_ids(references, "indicator")
)

validate(
    "Cobertura integral do perfil municipal",
    set(profile_index) == set(commercial_index)
)

unserved_codes = {
    row["ibge_code"]
    for row in commercial
    if integer(row["commercial_records"]) == 0
}

validate(
    "Matriz comparativa cobre municipios sem registros",
    set(comparison_index) == unserved_codes
)

validate(
    "Revisoes pertencem a municipios existentes",
    set(review_index).issubset(commercial_index)
)

validate(
    "Referencias estrategicas disponiveis",
    all(
        field in reference_index
        for field in required_references
    )
)

stop_if_invalid()

medians = {
    field: number(reference_index[field]["median"])
    for field in required_references
}

validate(
    "Medianas validas e nao negativas",
    all(
        value is not None and value >= 0
        for value in medians.values()
    )
)

validate(
    "Identidade municipal preservada nos perfis",
    all(
        same_municipality(
            row,
            commercial_index[row["ibge_code"]]
        )
        for row in profiles
    )
)

validate(
    "Identidade municipal preservada nas comparacoes",
    all(
        same_municipality(
            row,
            commercial_index[row["ibge_code"]]
        )
        for row in comparisons
    )
)

validate(
    "Identidade municipal preservada nas revisoes",
    all(
        same_municipality(
            row,
            commercial_index[row["ibge_code"]]
        )
        for row in reviews
    )
)

validate(
    "Registros comerciais reconciliados nos perfis",
    all(
        integer(row["commercial_records"])
        == integer(
            commercial_index[
                row["ibge_code"]
            ]["commercial_records"]
        )
        for row in profiles
    )
)

validate(
    "Registros originais preservados nas revisoes",
    all(
        integer(row["commercial_records"])
        == integer(
            commercial_index[
                row["ibge_code"]
            ]["commercial_records"]
        )
        for row in reviews
    )
)

validate(
    "Formatos comerciais reconciliados",
    all(
        integer(row["commercial_records"])
        == (
            integer(row["store_records"])
            + integer(row["kiosk_records"])
            + integer(row["unknown_format_records"])
        )
        for row in commercial
    )
)

validate(
    "Revisoes humanas concluidas",
    all(
        boolean(row["human_review_completed"])
        for row in reviews
    )
)

validate(
    "Publicacao automatica bloqueada nas revisoes",
    all(
        not boolean(row["ready_for_publication"])
        for row in reviews
    )
)

validate(
    "Classificacoes humanas reconhecidas",
    all(
        row["human_presence_status"] in (
            "presenca_corroborada_documentalmente",
            "presenca_nao_localizada"
        )
        for row in reviews
    )
)

validate(
    "Nenhuma confirmacao operacional presumida",
    all(
        row["operational_confirmation"] == "nao"
        for row in reviews
    )
)

stop_if_invalid()


# ============================================================
# 5. MATRIZ ESTRATEGICA
# ============================================================

strategy = []

for base in commercial:

    code = base["ibge_code"]

    profile = profile_index[code]
    comparison = comparison_index.get(code, {})
    review = review_index.get(code, {})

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

    strategy.append({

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

    })


# ============================================================
# 6. VALIDACOES FINAIS
# ============================================================

validate(
    "Cobertura nacional preservada",
    len(strategy) == len(commercial)
)

validate(
    "Codigos municipais unicos na matriz final",
    unique_ids(strategy, "ibge_code")
)

validate(
    "Todos os campos comerciais originais preservados",
    all(
        all(
            row[field] == original_value
            for field, original_value in
            commercial_index[row["ibge_code"]].items()
        )
        for row in strategy
    )
)

validate(
    "Total de registros comerciais preservado",
    sum(
        integer(row["commercial_records"])
        for row in strategy
    ) == 769
)

validate(
    "Populacao nacional preservada",
    sum(
        integer(row["population"])
        for row in strategy
    ) == sum(
        integer(row["population"])
        for row in commercial
    )
)

validate(
    "Conjunto exploratorio original preservado",
    sum(
        row["original_investigation_pool"]
        for row in strategy
    ) == 45
)

validate(
    "Revisoes humanas integradas integralmente",
    sum(
        row["external_human_review_available"]
        for row in strategy
    ) == len(reviews)
)

validate(
    "Candidatas documentais externas preservadas",
    sum(
        integer(row["external_documented_candidates"])
        for row in strategy
        if row["external_human_review_available"]
    ) == sum(
        integer(row["human_documented_candidates"])
        for row in reviews
    )
)

validate(
    "Novos mercados sem registros na captura",
    all(
        integer(row["commercial_records"]) == 0
        for row in strategy
        if row["front_new_market"]
    )
)

validate(
    "Presenca externa nao classificada como novo mercado",
    all(
        row["external_presence_status"]
        != "presenca_corroborada_documentalmente"
        for row in strategy
        if row["front_new_market"]
    )
)

validate(
    "Novos mercados pertencem ao recorte original",
    all(
        row["original_investigation_pool"]
        for row in strategy
        if row["front_new_market"]
    )
)

validate(
    "Expansao complementar possui contexto de presenca",
    all(
        integer(row["commercial_records"]) > 0
        or row["external_presence_status"]
        == "presenca_corroborada_documentalmente"
        for row in strategy
        if row["front_complementary_expansion"]
    )
)

validate(
    "Expansao por intensidade atende referencias",
    all(
        row["economic_volume_reference_met"]
        and row["territorial_reference_met"]
        and row["low_commercial_intensity_reference_met"]
        for row in strategy
        if row["front_complementary_status"]
        == "candidato_por_intensidade_comparativa"
    )
)

validate(
    "Intensidade nao recalculada com candidatas externas",
    all(
        row["low_commercial_intensity_reference_met"] == ""
        for row in strategy
        if integer(row["commercial_records"]) == 0
    )
)

validate(
    "Evolucao de formatos possui quiosques registrados",
    all(
        integer(row["kiosk_records"]) > 0
        for row in strategy
        if row["front_format_evolution"]
    )
)

validate(
    "Evolucao de formatos atende referencias",
    all(
        row["economic_volume_reference_met"]
        and row["territorial_reference_met"]
        for row in strategy
        if row["front_format_evolution"]
    )
)

validate(
    "Municipios nao revisados sem conclusao externa presumida",
    all(
        row["external_presence_status"]
        == "nao_investigado_externamente"
        and row["external_documented_candidates"] == ""
        for row in strategy
        if not row["external_human_review_available"]
    )
)

validate(
    "Quantidade de frentes reconciliada",
    all(
        row["strategic_front_count"]
        == sum((
            row["front_new_market"],
            row["front_complementary_expansion"],
            row["front_format_evolution"]
        ))
        for row in strategy
    )
)

validate(
    "Candidatos estrategicos reconciliados",
    all(
        row["strategic_candidate"]
        == (row["strategic_front_count"] > 0)
        for row in strategy
    )
)

validate(
    "Nenhuma recomendacao de abertura presumida",
    all(
        not row["opening_recommended"]
        and not row["commercial_feasibility_confirmed"]
        for row in strategy
    )
)

validate(
    "Publicacao automatica permanece bloqueada",
    all(
        not row["ready_for_publication"]
        for row in strategy
    )
)

stop_if_invalid()


# ============================================================
# 7. EXPORTACAO
# ============================================================

write_csv(OUTPUT, strategy)


# ============================================================
# 8. RESUMO EXECUTIVO
# ============================================================

front_distribution = Counter(
    row["strategic_front_count"]
    for row in strategy
)

new_markets = sum(
    row["front_new_market"]
    for row in strategy
)

complementary_markets = sum(
    row["front_complementary_expansion"]
    for row in strategy
)

complementary_snapshot_count = sum(
    row["front_complementary_status"]
    == "candidato_por_intensidade_comparativa"
    for row in strategy
)

complementary_external_count = sum(
    row["front_complementary_status"]
    == "investigacao_preliminar_mercado_existente"
    for row in strategy
)

format_markets = sum(
    row["front_format_evolution"]
    for row in strategy
)

format_without_stores = sum(
    row["front_format_evolution"]
    and integer(row["store_records"]) == 0
    for row in strategy
)

strategic_candidates = sum(
    row["strategic_candidate"]
    for row in strategy
)

redirected_markets = sum(
    row["front_new_market_status"]
    == "redirecionado_por_evidencia_externa"
    for row in strategy
)

print()
print("CHILLI | EXPANSAO INTELIGENTE")
print("MATRIZ ESTRATEGICA NACIONAL")
print("------------------------------------------------")
print(f"Municipios analisados: {len(strategy)}")
print(f"Colunas da matriz: {len(strategy[0])}")
print("Registros comerciais originais: 769")
print(f"Mercados no recorte original: 45")
print(f"Mercados redirecionados: {redirected_markets}")
print()
print("FRENTE 01 | NOVOS MERCADOS")
print(f"Candidatos: {new_markets}")
print()
print("FRENTE 02 | EXPANSAO COMPLEMENTAR")
print(f"Candidatos: {complementary_markets}")
print(f"Por intensidade: {complementary_snapshot_count}")
print(f"Por evidencia externa: {complementary_external_count}")
print()
print("FRENTE 03 | EVOLUCAO DE FORMATOS")
print(f"Candidatos: {format_markets}")
print(f"Sem registros de loja: {format_without_stores}")
print()
print("CONSOLIDACAO ESTRATEGICA")
print(f"Municipios candidatos distintos: {strategic_candidates}")
print(f"Em nenhuma frente: {front_distribution[0]}")
print(f"Em uma frente: {front_distribution[1]}")
print(f"Em duas frentes: {front_distribution[2]}")
print(f"Em tres frentes: {front_distribution[3]}")
print()
print(f"Revisoes humanas integradas: {len(reviews)}")
print(f"Validacoes aprovadas: {sum(checks)}/{len(checks)}")
print("Arquivos CSV gerados: 1")
print("Recomendacoes de abertura: nenhuma")
print("Publicacao automatica: bloqueada")
print("------------------------------------------------")
print("MATRIZ ESTRATEGICA CONCLUIDA COM SUCESSO")
