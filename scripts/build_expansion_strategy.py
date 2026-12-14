
import csv
from pathlib import Path
from collections import Counter
from strategic_rules import classify_market, number, integer, boolean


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

def main():
    checks.clear()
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

        strategy.append(classify_market(
            base, profile, comparison, review, medians,
            view_fields, priority_fields, comparison_fields
        ))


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


if __name__ == "__main__":
    main()
