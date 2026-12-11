
import csv
from pathlib import Path
from collections import Counter


# ============================================================
# CHILLI BEANS | EXPANSAO INTELIGENTE
# Integracao da validacao humana
# Versao: 1.0
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

RAW = ROOT / "data" / "raw" / "market_research" / "human_validation"
PROCESSED = ROOT / "data" / "processed" / "market_research"

checks = []


# ============================================================
# FUNCOES AUXILIARES
# ============================================================

def read_csv(path):
    if not path.is_file():
        raise FileNotFoundError(f"Arquivo nao encontrado: {path}")

    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    if not rows:
        raise ValueError(f"Nenhum registro para exportar: {path.name}")

    with path.open(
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


def validate(description, condition):
    passed = bool(condition)

    checks.append({
        "description": description,
        "passed": passed
    })

    if not passed:
        print(f"[FALHA] {description}")


def unique_ids(rows, field):
    values = [row[field] for row in rows]

    return (
        all(value.strip() for value in values)
        and len(values) == len(set(values))
    )


def split_evidence_ids(value):
    return [
        item.strip()
        for item in value.split(";")
        if item.strip()
    ]


def is_false(value):
    return str(value).strip().lower() == "false"


# ============================================================
# 1. CARREGAMENTO
# ============================================================

investigations = read_csv(
    PROCESSED / "market_investigations.csv"
)

ai_operations = read_csv(
    PROCESSED / "market_candidate_operations.csv"
)

ai_evidence = read_csv(
    PROCESSED / "market_evidence_assessments.csv"
)

human_reviews = read_csv(
    RAW / "human_market_reviews.csv"
)

human_operations = read_csv(
    RAW / "human_operation_reviews.csv"
)

human_evidence = read_csv(
    RAW / "human_evidence_registry.csv"
)


# ============================================================
# 2. INDICES DE RELACIONAMENTO
# ============================================================

investigation_index = {
    row["investigation_id"]: row
    for row in investigations
}

review_index = {
    row["review_id"]: row
    for row in human_reviews
}

ai_operation_index = {
    (
        row["investigation_id"],
        row["candidate_id"]
    ): row
    for row in ai_operations
}

human_evidence_index = {
    row["human_evidence_id"]: row
    for row in human_evidence
}

ai_operation_counts = Counter(
    row["investigation_id"]
    for row in ai_operations
)

ai_evidence_counts = Counter(
    row["investigation_id"]
    for row in ai_evidence
)

human_operation_counts = Counter(
    row["review_id"]
    for row in human_operations
)

human_evidence_counts = Counter(
    row["review_id"]
    for row in human_evidence
)


# ============================================================
# 3. VALIDACOES DE INTEGRIDADE
# ============================================================

validate(
    "Identificadores unicos das investigacoes",
    unique_ids(investigations, "investigation_id")
)

validate(
    "Identificadores unicos das operacoes da IA",
    unique_ids(ai_operations, "operation_id")
)

validate(
    "Candidatas unicas dentro de cada investigacao",
    len(ai_operation_index) == len(ai_operations)
)

validate(
    "Identificadores unicos das evidencias da IA",
    unique_ids(ai_evidence, "evidence_record_id")
)

validate(
    "Identificadores unicos das revisoes humanas",
    unique_ids(human_reviews, "review_id")
)

validate(
    "Identificadores unicos das operacoes humanas",
    unique_ids(human_operations, "human_operation_id")
)

validate(
    "Identificadores unicos das evidencias humanas",
    unique_ids(human_evidence, "human_evidence_id")
)

validate(
    "Operacoes da IA vinculadas a investigacoes existentes",
    all(
        row["investigation_id"] in investigation_index
        for row in ai_operations
    )
)

validate(
    "Evidencias da IA vinculadas a investigacoes existentes",
    all(
        row["investigation_id"] in investigation_index
        for row in ai_evidence
    )
)

validate(
    "Revisoes vinculadas a investigacoes existentes",
    all(
        row["investigation_id"] in investigation_index
        for row in human_reviews
    )
)

validate(
    "Operacoes humanas vinculadas a revisoes existentes",
    all(
        row["review_id"] in review_index
        for row in human_operations
    )
)

validate(
    "Evidencias humanas vinculadas a revisoes existentes",
    all(
        row["review_id"] in review_index
        for row in human_evidence
    )
)

validate(
    "Identidade municipal preservada nas revisoes",
    all(
        row["investigation_id"] in investigation_index
        and all(
            row[field] ==
            investigation_index[row["investigation_id"]][field]
            for field in ("ibge_code", "city", "state")
        )
        for row in human_reviews
    )
)

validate(
    "Identidade municipal preservada nas operacoes da IA",
    all(
        row["investigation_id"] in investigation_index
        and all(
            row[field] ==
            investigation_index[row["investigation_id"]][field]
            for field in ("ibge_code", "city", "state")
        )
        for row in ai_operations
    )
)

validate(
    "Identidade municipal preservada nas evidencias da IA",
    all(
        row["investigation_id"] in investigation_index
        and all(
            row[field] ==
            investigation_index[row["investigation_id"]][field]
            for field in ("ibge_code", "city", "state")
        )
        for row in ai_evidence
    )
)

validate(
    "Quantidade de candidatas da IA reconciliada",
    all(
        int(row["candidate_operations"]) ==
        ai_operation_counts[row["investigation_id"]]
        for row in investigations
    )
)

validate(
    "Quantidade de evidencias da IA reconciliada",
    all(
        int(row["evidence_received"]) ==
        ai_evidence_counts[row["investigation_id"]]
        for row in investigations
    )
)

validate(
    "Quantidade de candidatas humanas reconciliada",
    all(
        int(row["documented_candidates"]) ==
        human_operation_counts[row["review_id"]]
        for row in human_reviews
    )
)

validate(
    "Todas as revisoes possuem evidencias humanas",
    all(
        human_evidence_counts[row["review_id"]] > 0
        for row in human_reviews
    )
)

validate(
    "Publicacao automatica permanece bloqueada na origem",
    all(
        is_false(row["ready_for_publication"])
        for row in investigations + ai_operations + ai_evidence
    )
)


# Interrompe antes de acessar relacionamentos invalidos.

if any(not check["passed"] for check in checks):
    raise ValueError("Falha nas validacoes iniciais de integridade.")


# ============================================================
# 4. VALIDACOES DAS OPERACOES REVISADAS
# ============================================================

validate(
    "Candidatas revisadas possuem vinculo valido com a IA",
    all(
        not row["ai_candidate_id"]
        or (
            review_index[row["review_id"]]["investigation_id"],
            row["ai_candidate_id"]
        ) in ai_operation_index
        for row in human_operations
    )
)

validate(
    "Operacoes revisadas possuem evidencias validas",
    all(
        bool(split_evidence_ids(row["evidence_ids"]))
        and all(
            evidence_id in human_evidence_index
            for evidence_id in split_evidence_ids(
                row["evidence_ids"]
            )
        )
        for row in human_operations
    )
)

validate(
    "Evidencias pertencem a mesma revisao da operacao",
    all(
        all(
            evidence_id in human_evidence_index
            and human_evidence_index[evidence_id]["review_id"]
            == row["review_id"]
            for evidence_id in split_evidence_ids(
                row["evidence_ids"]
            )
        )
        for row in human_operations
    )
)

linked_candidates = [
    (row["review_id"], row["ai_candidate_id"])
    for row in human_operations
    if row["ai_candidate_id"]
]

validate(
    "Candidatas da IA nao duplicadas na mesma revisao",
    len(linked_candidates) == len(set(linked_candidates))
)

validate(
    "Nenhuma confirmacao operacional presumida no piloto",
    all(
        row["operational_confirmation"] == "nao"
        for row in human_reviews
    )
)

validate(
    "Classificacao municipal coerente com candidatas documentadas",
    all(
        (
            row["human_presence_status"]
            == "presenca_corroborada_documentalmente"
            and int(row["documented_candidates"]) > 0
        )
        or (
            row["human_presence_status"]
            == "presenca_nao_localizada"
            and int(row["documented_candidates"]) == 0
        )
        for row in human_reviews
    )
)

if any(not check["passed"] for check in checks):
    raise ValueError("Falha nas validacoes da revisao humana.")


# ============================================================
# 5. INTELIGENCIA MUNICIPAL REVISADA
# ============================================================

validated_markets = []

for review in human_reviews:

    investigation = investigation_index[
        review["investigation_id"]
    ]

    ai_count = int(investigation["candidate_operations"])
    human_count = int(review["documented_candidates"])

    reviewed_operations = [
        row
        for row in human_operations
        if row["review_id"] == review["review_id"]
    ]

    linked_count = sum(
        bool(row["ai_candidate_id"])
        for row in reviewed_operations
    )

    additional_count = sum(
        not row["ai_candidate_id"]
        for row in reviewed_operations
    )

    validated_markets.append({

        **investigation,

        "review_id": review["review_id"],
        "review_date": review["review_date"],
        "review_status": review["review_status"],

        "ai_presence_status": investigation["presence_status"],
        "human_presence_status": review["human_presence_status"],

        "ai_candidate_operations": ai_count,
        "human_documented_candidates": human_count,

        "ai_candidates_linked_to_review": linked_count,
        "ai_candidates_not_linked_to_review": ai_count - linked_count,

        "additional_human_candidates": additional_count,
        "candidate_count_difference": human_count - ai_count,

        "human_evidence_count": human_evidence_counts[
            review["review_id"]
        ],

        "operational_confirmation": review[
            "operational_confirmation"
        ],

        "human_review_notes": review["review_notes"],

        "human_review_completed": (
            review["review_status"] == "revisado"
        ),

        "ready_for_publication": False

    })


# ============================================================
# 6. OPERACOES COMERCIAIS REVISADAS
# ============================================================

validated_operations = []

for operation in human_operations:

    review = review_index[operation["review_id"]]

    investigation_id = review["investigation_id"]

    ai_candidate = ai_operation_index.get(
        (
            investigation_id,
            operation["ai_candidate_id"]
        ),
        {}
    )

    has_ai_candidate = bool(ai_candidate)

    validated_operations.append({

        "human_operation_id": operation["human_operation_id"],
        "review_id": operation["review_id"],
        "investigation_id": investigation_id,

        "ibge_code": review["ibge_code"],
        "city": review["city"],
        "state": review["state"],

        "ai_operation_id": ai_candidate.get(
            "operation_id", ""
        ),

        "ai_candidate_id": operation["ai_candidate_id"],

        "discovery_origin": (
            "ia_com_revisao_humana"
            if has_ai_candidate
            else "complementacao_humana"
        ),

        "ai_commercial_name": ai_candidate.get(
            "commercial_name", ""
        ),

        "human_commercial_name": operation["commercial_name"],

        "ai_segment": ai_candidate.get("segment", ""),
        "human_segment": operation["segment"],

        "ai_format": ai_candidate.get("format", ""),
        "human_format": operation["format"],

        "ai_environment": ai_candidate.get("environment", ""),
        "human_environment": operation["environment"],

        "ai_presence_status": ai_candidate.get(
            "presence_status", ""
        ),

        "human_presence_status": operation[
            "human_presence_status"
        ],

        "segment_reclassified": (
            ai_candidate["segment"] != operation["segment"]
            if has_ai_candidate
            else ""
        ),

        "format_reclassified": (
            ai_candidate["format"] != operation["format"]
            if has_ai_candidate
            else ""
        ),

        "environment_reclassified": (
            ai_candidate["environment"] != operation["environment"]
            if has_ai_candidate
            else ""
        ),

        "location_reference": operation["location_reference"],

        "human_evidence_ids": operation["evidence_ids"],

        "human_evidence_count": len(
            split_evidence_ids(operation["evidence_ids"])
        ),

        "operational_confirmation": review[
            "operational_confirmation"
        ],

        "review_notes": operation["review_notes"],

        "ready_for_publication": False

    })


# ============================================================
# 7. EVIDENCIAS HUMANAS
# ============================================================

validated_evidence = []

for evidence in human_evidence:

    review = review_index[evidence["review_id"]]

    validated_evidence.append({

        **evidence,

        "investigation_id": review["investigation_id"],
        "ibge_code": review["ibge_code"],
        "city": review["city"],
        "state": review["state"],

        "ready_for_publication": False

    })


# ============================================================
# 8. VALIDACOES FINAIS
# ============================================================

validate(
    "Todas as revisoes municipais preservadas",
    len(validated_markets) == len(human_reviews)
)

validate(
    "Todas as operacoes humanas preservadas",
    len(validated_operations) == len(human_operations)
)

validate(
    "Todas as evidencias humanas preservadas",
    len(validated_evidence) == len(human_evidence)
)

validate(
    "Total de candidatas documentadas reconciliado",
    sum(
        row["human_documented_candidates"]
        for row in validated_markets
    ) == len(validated_operations)
)

validate(
    "Origem das operacoes reconciliada",
    sum(
        row["ai_candidates_linked_to_review"]
        + row["additional_human_candidates"]
        for row in validated_markets
    ) == len(validated_operations)
)

validate(
    "Classificacoes municipais originais da IA preservadas",
    all(
        row["ai_presence_status"]
        == investigation_index[
            row["investigation_id"]
        ]["presence_status"]
        for row in validated_markets
    )
)

validate(
    "Publicacao automatica bloqueada nas tabelas integradas",
    all(
        row["ready_for_publication"] is False
        for row in (
            validated_markets
            + validated_operations
            + validated_evidence
        )
    )
)

passed_checks = sum(
    check["passed"]
    for check in checks
)

if passed_checks != len(checks):
    raise ValueError("Integracao interrompida por falhas de validacao.")


# ============================================================
# 9. EXPORTACAO
# ============================================================

write_csv(
    PROCESSED / "validated_market_intelligence.csv",
    validated_markets
)

write_csv(
    PROCESSED / "validated_commercial_operations.csv",
    validated_operations
)

write_csv(
    PROCESSED / "validated_human_evidence.csv",
    validated_evidence
)


# ============================================================
# 10. RESUMO EXECUTIVO
# ============================================================

reviewed_investigation_ids = {
    row["investigation_id"]
    for row in human_reviews
}

corroborated_markets = sum(
    row["human_presence_status"]
    == "presenca_corroborada_documentalmente"
    for row in validated_markets
)

not_located_markets = sum(
    row["human_presence_status"]
    == "presenca_nao_localizada"
    for row in validated_markets
)

additional_candidates = sum(
    row["additional_human_candidates"]
    for row in validated_markets
)

linked_ai_candidates = sum(
    row["ai_candidates_linked_to_review"]
    for row in validated_markets
)

print()
print("CHILLI | EXPANSAO INTELIGENTE")
print("INTEGRACAO DA VALIDACAO HUMANA")
print("---------------------------------------------")
print(f"Investigacoes automatizadas: {len(investigations)}")
print(f"Investigacoes revisadas: {len(reviewed_investigation_ids)}")
print(f"Revisoes humanas: {len(validated_markets)}")
print(f"Presenca documental corroborada: {corroborated_markets}")
print(f"Presenca nao localizada: {not_located_markets}")
print(f"Operacoes da IA vinculadas: {linked_ai_candidates}")
print(f"Novas candidatas humanas: {additional_candidates}")
print(f"Operacoes candidatas revisadas: {len(validated_operations)}")
print(f"Evidencias humanas integradas: {len(validated_evidence)}")
print(f"Validacoes finais: {passed_checks}/{len(checks)}")
print("Arquivos CSV gerados: 3")
print("Publicacao automatica: bloqueada")
print("---------------------------------------------")
print("INTEGRACAO CONCLUIDA COM SUCESSO")
