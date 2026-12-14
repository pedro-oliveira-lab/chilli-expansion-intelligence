import json
from copy import deepcopy
from strategic_rules import classify_market

from pathlib import Path
from collections import Counter, defaultdict
from math import isclose

from normalization import (
    classify_format,
    normalize_state,
    normalize_text
)

from identifiers import (
    generate_location_key,
    generate_record_signature
)

from validation import (
    group_locations,
    audit_duplicates
)

from build_commercial_indicators import (
    load_csv,
    build_indicators,
    validate_format_percentages,
    validate_population_indicators
)


# ==========================================
# 1. CONFIGURAÇÕES
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DEMO_PATH = (
    PROJECT_ROOT / "examples" / "synthetic"
)

MUNICIPALITIES_PATH = (
    DEMO_PATH / "municipalities.csv"
)

COMMERCIAL_PATH = (
    DEMO_PATH / "commercial_records.json"
)

EXPECTED_COUNTS = {
    "SYN001": (2, 2, 0),
    "SYN002": (1, 0, 0),
    "SYN003": (0, 1, 0),
    "SYN004": (0, 0, 0),
    "SYN005": (0, 0, 1),
    "SYN006": (0, 0, 0)
}


# ==========================================
# 2. CARREGAMENTO DOS DADOS
# ==========================================

def load_demo_data():

    municipalities, _ = load_csv(
        MUNICIPALITIES_PATH
    )

    with COMMERCIAL_PATH.open(
        "r",
        encoding="utf-8-sig"
    ) as file:

        commercial_records = json.load(file)

    return municipalities, commercial_records


# ==========================================
# 3. NORMALIZAÇÃO E IDENTIFICAÇÃO
# ==========================================

def process_commercial_records(records):

    processed = []

    for index, record in enumerate(
        records,
        start=1
    ):

        state = normalize_state(
            record["state"]
        )

        if state is None:

            raise ValueError(
                f"UF inválida no registro {index}"
            )

        name = record["name"]
        city = record["city"]

        unit_format = classify_format(name)

        location_key = generate_location_key(
            name,
            city,
            state
        )

        signature = generate_record_signature(
            name,
            city,
            state,
            unit_format
        )

        processed.append({
            **record,
            "snapshot_record_id": f"DEMO-{index:03d}",
            "state": state,
            "format": unit_format,
            "location_key": location_key,
            "record_signature": signature
        })

    return processed


# ==========================================
# 4. INTEGRAÇÃO TERRITORIAL
# ==========================================

def integrate_municipalities(
    municipalities,
    commercial_records
):

    municipality_index = {}

    municipal_codes = set()

    for municipality in municipalities:

        code = municipality["ibge_code"]

        if code in municipal_codes:

            raise ValueError(
                f"Código sintético duplicado: {code}"
            )

        municipal_codes.add(code)

        state = normalize_state(
            municipality["state"]
        )

        if state is None:

            raise ValueError(
                f"UF municipal inválida: {code}"
            )

        key = (
            normalize_text(municipality["city"]),
            state
        )

        if key in municipality_index:

            raise ValueError(
                f"Município ambíguo: {key}"
            )

        municipality_index[key] = code

    integrated = []

    for record in commercial_records:

        key = (
            normalize_text(record["city"]),
            record["state"]
        )

        if key not in municipality_index:

            raise ValueError(
                f"Município não localizado: {key}"
            )

        integrated.append({
            **record,
            "ibge_code": municipality_index[key],
            "match_status": "matched"
        })

    return integrated


# ==========================================
# 5. AGREGAÇÃO COMERCIAL SINTÉTICA
# ==========================================

def aggregate_demo_records(records):

    counts = defaultdict(Counter)

    for record in records:

        code = record["ibge_code"]

        unit_format = record["format"]

        counts[code][unit_format] += 1

    return counts


# ==========================================
# 6. CONSTRUÇÃO DOS INDICADORES
# ==========================================

def build_demo_indicators(
    municipalities,
    commercial_records
):

    counts = aggregate_demo_records(
        commercial_records
    )

    results = []

    for municipality in municipalities:

        code = municipality["ibge_code"]

        municipal_counts = counts.get(
            code,
            Counter()
        )

        indicators = build_indicators(
            municipality,
            municipal_counts
        )

        # A demonstração não possui uma data
        # real de coleta comercial.

        indicators["commercial_snapshot_date"] = None

        results.append(indicators)

    return results


# ==========================================
# 7. CONSOLIDAÇÃO DOS RESULTADOS
# ==========================================

def summarize_results(results):

    total_population = sum(
        int(record["population"])
        for record in results
    )

    with_presence = [
        record
        for record in results
        if record["commercial_presence"]
    ]

    population_with_presence = sum(
        int(record["population"])
        for record in with_presence
    )

    return {
        "municipalities": len(results),

        "commercial_records": sum(
            record["commercial_records"]
            for record in results
        ),

        "stores": sum(
            record["store_records"]
            for record in results
        ),

        "kiosks": sum(
            record["kiosk_records"]
            for record in results
        ),

        "unknown_formats": sum(
            record["unknown_format_records"]
            for record in results
        ),

        "with_presence": len(with_presence),

        "without_presence": (
            len(results) - len(with_presence)
        ),

        "population": total_population,

        "population_with_presence":
            population_with_presence,

        "municipal_coverage": (
            len(with_presence) / len(results) * 100
            if results else 0
        ),

        "population_coverage": (
            population_with_presence
            / total_population * 100
            if total_population else 0
        )
    }


# ==========================================
# 8. VALIDAÇÕES DA DEMONSTRAÇÃO
# ==========================================

def validate_demo(
    municipalities,
    commercial_records,
    results,
    summary
):

    audit = audit_duplicates(
        commercial_records
    )

    grouped_locations = group_locations(
        commercial_records
    )

    # Cenário adicional de duplicidade.
    # Não modifica a base original.

    duplicate_sample = [
        *commercial_records,
        commercial_records[0].copy()
    ]

    duplicate_audit = audit_duplicates(
        duplicate_sample
    )

    actual_counts = {
        record["ibge_code"]: (
            record["store_records"],
            record["kiosk_records"],
            record["unknown_format_records"]
        )
        for record in results
    }

    checks = {

        "Seis municípios carregados":
            len(municipalities) == 6,

        "Sete registros comerciais":
            len(commercial_records) == 7,

        "Códigos municipais sintéticos":
            all(
                record["ibge_code"].startswith("SYN")
                for record in municipalities
            ),

        "Códigos municipais únicos":
            len({
                record["ibge_code"]
                for record in municipalities
            }) == len(municipalities),

        "Identificadores comerciais únicos":
            len({
                record["snapshot_record_id"]
                for record in commercial_records
            }) == 7,

        "Todas as UFs normalizadas":
            all(
                record["state"] in {
                    "SP", "MG", "PR", "BA"
                }
                for record in commercial_records
            ),

        "Todos os registros associados":
            all(
                record["match_status"] == "matched"
                for record in commercial_records
            ),

        "Sete assinaturas distintas":
            audit["unique_signatures"] == 7,

        "Nenhuma duplicidade na base original":
            len(audit["possible_duplicates"]) == 0,

        "Duplicidade simulada identificada":
            (
                duplicate_audit["total_records"] == 8
                and duplicate_audit["unique_signatures"] == 7
                and len(
                    duplicate_audit["possible_duplicates"]
                ) == 1
            ),

        "Seis localizações candidatas":
            len(grouped_locations) == 6,

        "Mesma localização com formatos distintos":
            (
                commercial_records[0]["location_key"]
                == commercial_records[2]["location_key"]
                and commercial_records[0]["record_signature"]
                != commercial_records[2]["record_signature"]
            ),

        "Todos os municípios preservados":
            len(results) == 6,

        "Distribuição municipal esperada":
            actual_counts == EXPECTED_COUNTS,

        "Total comercial reconciliado":
            summary["commercial_records"] == 7,

        "Três lojas":
            summary["stores"] == 3,

        "Três quiosques":
            summary["kiosks"] == 3,

        "Um formato não identificado":
            summary["unknown_formats"] == 1,

        "Quatro municípios com presença":
            summary["with_presence"] == 4,

        "Dois municípios sem presença":
            summary["without_presence"] == 2,

        "População total reconciliada":
            summary["population"] == 805000,

        "População em municípios com presença":
            summary["population_with_presence"] == 660000,

        "Cobertura municipal consistente":
            isclose(
                summary["municipal_coverage"],
                4 / 6 * 100,
                rel_tol=0,
                abs_tol=0.000001
            ),

        "Cobertura populacional consistente":
            isclose(
                summary["population_coverage"],
                660000 / 805000 * 100,
                rel_tol=0,
                abs_tol=0.000001
            ),

        "Percentuais de formatos consistentes":
            all(
                validate_format_percentages(record)
                for record in results
            ),

        "Indicadores populacionais consistentes":
            all(
                validate_population_indicators(record)
                for record in results
            ),

        "Municípios sem registros preservados":
            all(
                record["commercial_records_per_100k"] == 0
                and record["population_per_commercial_record"] is None
                and record["store_share_pct"] is None
                and record["kiosk_share_pct"] is None
                and record["unknown_format_share_pct"] is None
                for record in results
                if not record["commercial_presence"]
            ),

        "Nenhuma data real de coleta atribuída":
            all(
                record["commercial_snapshot_date"] is None
                for record in results
            )
    }

    return checks


# ==========================================
# 9. EXECUÇÃO PRINCIPAL
# ==========================================

# ==========================================
# CLASSIFICAÇÃO ESTRATÉGICA SINTÉTICA
# ==========================================

VIEW_FIELDS = (
    "view_demographic_economic",
    "view_regional_economic",
    "view_economic_consistency",
    "view_multidimensional",
    "view_regional_alternative",
)

FRONT_FIELDS = {
    "new_market": "front_new_market",
    "complementary_expansion": "front_complementary_expansion",
    "format_evolution": "front_format_evolution",
}


def validate_strategy(results):
    with (DEMO_PATH / "strategic_scenarios.json").open(
        encoding="utf-8-sig"
    ) as file:
        scenarios = json.load(file)

    original = deepcopy(results)
    codes = {row["ibge_code"] for row in results}
    if scenarios["synthetic"] is not True:
        raise ValueError("Cenários não identificados como sintéticos.")
    if set(scenarios["municipal_profiles"]) != codes:
        raise ValueError("Perfis sintéticos incompletos.")
    if set(scenarios["expected_fronts"]) != codes:
        raise ValueError("Resultados esperados incompletos.")

    def classify(base, review=None):
        code = base["ibge_code"]
        profile = {
            "income_priority_1_count": base["income_priority_1_count"],
            **scenarios["municipal_profiles"][code],
        }
        return classify_market(
            base, profile,
            scenarios["comparative_views"].get(code, {}),
            review or {}, scenarios["references"],
            VIEW_FIELDS, tuple(profile), VIEW_FIELDS,
        )

    strategy = [classify(base) for base in results]
    by_code = {row["ibge_code"]: row for row in strategy}
    external = scenarios["external_review_scenario"]
    code = external["ibge_code"]
    reviewed = classify(next(row for row in results if row["ibge_code"] == code), external["review"])
    expected = external["expected"]
    checks = {}
    print("\nCLASSIFICAÇÃO ESTRATÉGICA SINTÉTICA")
    for row in strategy:
        code_row = row["ibge_code"]
        checks[f"Frentes esperadas: {code_row}"] = all(
            row[field] == scenarios["expected_fronts"][code_row][name]
            for name, field in FRONT_FIELDS.items()
        )
        print(f"{row['city']}: {row['strategic_fronts'] or 'nenhuma frente'}")

    checks.update({
        "Estratégia: quatro candidatos distintos": sum(r["strategic_candidate"] for r in strategy) == 4,
        "Estratégia: um novo mercado": sum(r["front_new_market"] for r in strategy) == 1,
        "Estratégia: duas expansões complementares": sum(r["front_complementary_expansion"] for r in strategy) == 2,
        "Estratégia: duas evoluções de formatos": sum(r["front_format_evolution"] for r in strategy) == 2,
        "Estratégia: uma sobreposição de frentes": sum(r["strategic_front_count"] == 2 for r in strategy) == 1,
        "Estratégia: campos comerciais preservados": all(all(by_code[b["ibge_code"]][k] == v for k, v in b.items()) for b in original),
        "Estratégia: base de entrada intacta": results == original,
        "Estratégia: revisão externa simulada integrada": reviewed["external_human_review_available"] and reviewed["external_presence_status"] == "presenca_corroborada_documentalmente",
        "Estratégia: redirecionamento das frentes": by_code[code]["front_new_market"] and all(reviewed[field] == expected[name] for name, field in FRONT_FIELDS.items()),
        "Estratégia: status de redirecionamento": reviewed["front_new_market_status"] == expected["new_market_status"],
        "Estratégia: registros originais após revisão": reviewed["commercial_records"] == expected["commercial_records"] == by_code[code]["commercial_records"],
        "Estratégia: intensidade não recalculada": reviewed["commercial_records_per_100k"] == by_code[code]["commercial_records_per_100k"] and reviewed["low_commercial_intensity_reference_met"] == "",
        "Estratégia: nenhuma confirmação operacional": reviewed["external_operational_confirmation"] == "nao",
        "Estratégia: nenhuma abertura recomendada": all(not r["opening_recommended"] and not r["commercial_feasibility_confirmed"] for r in [*strategy, reviewed]),
        "Estratégia: publicação bloqueada": all(not r["ready_for_publication"] for r in [*strategy, reviewed]),
    })
    print(f"\nRevisão simulada: {reviewed['city']}")
    print(f"Antes: {by_code[code]['strategic_fronts']}")
    print(f"Depois: {reviewed['strategic_fronts']}")
    print(f"Registros originais: {reviewed['commercial_records']}")
    return checks


def main():

    print("=" * 65)
    print("CHILLI BEANS | EXPANSÃO INTELIGENTE")
    print("DEMONSTRAÇÃO COM DADOS SINTÉTICOS")
    print("=" * 65)

    municipalities, raw_records = load_demo_data()

    processed_records = process_commercial_records(
        raw_records
    )

    integrated_records = integrate_municipalities(
        municipalities,
        processed_records
    )

    results = build_demo_indicators(
        municipalities,
        integrated_records
    )

    summary = summarize_results(results)

    print("\nRESULTADOS DA DEMONSTRAÇÃO")

    print(
        f"Municípios: {summary['municipalities']}"
    )

    print(
        f"Registros comerciais: "
        f"{summary['commercial_records']}"
    )

    print(f"Lojas: {summary['stores']}")
    print(f"Quiosques: {summary['kiosks']}")

    print(
        f"Formatos não identificados: "
        f"{summary['unknown_formats']}"
    )

    print(
        f"Municípios com presença: "
        f"{summary['with_presence']}"
    )

    print(
        f"Municípios sem presença: "
        f"{summary['without_presence']}"
    )

    print(
        f"População total: "
        f"{summary['population']}"
    )

    print(
        f"População em municípios com presença: "
        f"{summary['population_with_presence']}"
    )

    print(
        f"Cobertura municipal: "
        f"{summary['municipal_coverage']:.2f}%"
    )

    print(
        f"Cobertura populacional: "
        f"{summary['population_coverage']:.2f}%"
    )

    print("\nDISTRIBUIÇÃO MUNICIPAL")

    for record in results:

        print(
            f"{record['city']}: "
            f"{record['commercial_records']} registros | "
            f"{record['commercial_records_per_100k']:.2f} "
            f"por 100 mil habitantes"
        )

    checks = validate_demo(
        municipalities,
        integrated_records,
        results,
        summary
    )

    checks.update(validate_strategy(results))

    print("\nVALIDAÇÕES")

    for description, passed in checks.items():

        status = "OK" if passed else "FALHA"

        print(f"[{status}] {description}")

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    if not all(checks.values()):

        raise RuntimeError(
            "A demonstração apresentou inconsistências."
        )

    print("\nDEMONSTRAÇÃO CONCLUÍDA COM SUCESSO")

    print("Nenhuma base original foi modificada.")
    print("Nenhuma API externa foi utilizada.")
    print("Todos os resultados são fictícios.")

    print("=" * 65)


if __name__ == "__main__":

    main()