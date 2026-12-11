"""
CHILLI | EXPANSÃO INTELIGENTE

Consolidação das investigações comerciais
Versão: 1.0

Transforma investigações JSON em tabelas analíticas
relacionadas, preservando a rastreabilidade e o histórico.

A IA interpreta.
O código verifica.
O humano decide.
"""

import csv
import json
from pathlib import Path


# ==================================================
# 1. CONFIGURAÇÕES
# ==================================================

ROOT = Path(__file__).resolve().parents[1]

INPUT_DIR = (
    ROOT / "data" / "raw" /
    "market_research" / "accepted"
)

OUTPUT_DIR = (
    ROOT / "data" / "processed" /
    "market_research"
)

ACCEPTED_STATUSES = {
    "aprovado_tecnicamente",
    "aprovado_com_ressalvas"
}


# ==================================================
# 2. ESTRUTURAS DAS TABELAS
# ==================================================

INVESTIGATION_FIELDS = [
    "investigation_id",
    "ibge_code",
    "city",
    "state",
    "commercial_records",
    "validation_timestamp",
    "validation_version",
    "validation_status",
    "historical_replay",
    "evidence_received",
    "evidence_relevant",
    "evidence_irrelevant",
    "evidence_inconclusive",
    "candidate_operations",
    "presence_status",
    "original_base_divergence",
    "external_evidence_divergence",
    "total_checks",
    "passed_checks",
    "failed_checks",
    "total_warnings",
    "total_normalizations",
    "model",
    "prompt_tokens",
    "output_tokens",
    "total_tokens",
    "human_validation_required",
    "ready_for_publication",
    "source_file"
]

OPERATION_FIELDS = [
    "investigation_id",
    "operation_id",
    "candidate_id",
    "ibge_code",
    "city",
    "state",
    "commercial_name",
    "segment",
    "format",
    "environment",
    "presence_status",
    "evidence_count",
    "evidence_ids",
    "source_count",
    "human_validation_required",
    "ready_for_publication"
]

EVIDENCE_FIELDS = [
    "investigation_id",
    "evidence_record_id",
    "evidence_id",
    "ibge_code",
    "city",
    "state",
    "relevance",
    "evidence_strength",
    "reference_date",
    "temporal_context",
    "justification",
    "source_urls",
    "human_validation_required",
    "ready_for_publication"
]


# ==================================================
# 3. FUNÇÕES AUXILIARES
# ==================================================

def write_csv(path, rows, fields):
    """Grava uma tabela CSV com estrutura definida."""

    with path.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(rows)


def load_json(path):
    """Carrega uma investigação armazenada."""

    with path.open(encoding="utf-8-sig") as file:
        document = json.load(file)

    if not isinstance(document, dict):
        raise ValueError(
            f"Estrutura JSON inválida: {path.name}"
        )

    return document


def require(condition, message):
    """Interrompe a consolidação diante de inconsistências."""

    if not condition:
        raise ValueError(message)


# ==================================================
# 4. CONSOLIDAÇÃO
# ==================================================

def main():

    require(
        INPUT_DIR.exists(),
        f"Pasta de entrada não encontrada: {INPUT_DIR}"
    )

    files = sorted(INPUT_DIR.glob("*.json"))

    require(
        len(files) > 0,
        "Nenhuma investigação JSON encontrada."
    )

    investigations = []
    operations = []
    evidence_rows = []

    seen_investigations = set()

    expected_operations = 0
    expected_evidence = 0

    for path in files:

        document = load_json(path)

        storage = document["storage_metadata"]
        market = document["market"]
        validation = document["validation_summary"]
        analysis = document["analysis"]
        execution = document.get("execution_metadata", {})

        investigation_id = storage["investigation_id"]
        status = validation["status"]

        require(
            isinstance(investigation_id, str)
            and bool(investigation_id.strip()),
            f"Identificador inválido: {path.name}"
        )

        require(
            investigation_id not in seen_investigations,
            f"Investigação duplicada: {investigation_id}"
        )

        require(
            status in ACCEPTED_STATUSES,
            f"Status incompatível com accepted: {path.name}"
        )

        require(
            validation["failed_checks"] == 0,
            f"Investigação contém falhas: {path.name}"
        )

        require(
            document["human_validation_required"] is True,
            f"Validação humana não preservada: {path.name}"
        )

        require(
            document["ready_for_publication"] is False,
            f"Publicação indevida: {path.name}"
        )

        seen_investigations.add(investigation_id)

        summary = analysis["evidence_summary"]
        assessments = analysis["evidence_assessment"]
        candidates = analysis["candidate_operations"]

        ibge_code = str(market["ibge_code"])
        city = market["city"]
        state = market["state"]

        require(
            len(ibge_code) == 7 and ibge_code.isdigit(),
            f"Código IBGE inválido: {path.name}"
        )

        require(
            summary["received"] == len(assessments),
            f"Quantidade de evidências divergente: {path.name}"
        )

        evidence_ids = [
            item["id"] for item in assessments
        ]

        require(
            len(evidence_ids) == len(set(evidence_ids)),
            f"Evidências duplicadas: {path.name}"
        )

        candidate_ids = [
            item["candidate_id"] for item in candidates
        ]

        require(
            len(candidate_ids) == len(set(candidate_ids)),
            f"Operações duplicadas: {path.name}"
        )

        expected_operations += len(candidates)
        expected_evidence += len(assessments)

        # ------------------------------------------
        # TABELA 01 - INVESTIGAÇÕES
        # ------------------------------------------

        investigations.append({
            "investigation_id": investigation_id,
            "ibge_code": ibge_code,
            "city": city,
            "state": state,
            "commercial_records": market["commercial_records"],
            "validation_timestamp": document["validation_timestamp"],
            "validation_version": document["validation_version"],
            "validation_status": status,
            "historical_replay": storage["historical_replay"],
            "evidence_received": summary["received"],
            "evidence_relevant": summary["relevant"],
            "evidence_irrelevant": summary["irrelevant"],
            "evidence_inconclusive": summary["inconclusive"],
            "candidate_operations": len(candidates),
            "presence_status": analysis["presence_status"],
            "original_base_divergence": (
                analysis["original_base_divergence"]["identified"]
            ),
            "external_evidence_divergence": (
                analysis["external_evidence_divergence"]["identified"]
            ),
            "total_checks": validation["total_checks"],
            "passed_checks": validation["passed_checks"],
            "failed_checks": validation["failed_checks"],
            "total_warnings": validation["total_warnings"],
            "total_normalizations": validation.get(
                "total_normalizations", 0
            ),
            "model": execution.get("model"),
            "prompt_tokens": execution.get("prompt_tokens"),
            "output_tokens": execution.get("output_tokens"),
            "total_tokens": execution.get("total_tokens"),
            "human_validation_required": True,
            "ready_for_publication": False,
            "source_file": path.name
        })

        # ------------------------------------------
        # TABELA 02 - OPERAÇÕES CANDIDATAS
        # ------------------------------------------

        for operation in candidates:

            candidate_id = operation["candidate_id"]
            references = operation["evidence_ids"]
            source_urls = operation.get("source_urls", [])

            require(
                bool(references)
                and all(
                    reference in evidence_ids
                    for reference in references
                ),
                f"Referência inválida: {investigation_id}"
            )

            operations.append({
                "investigation_id": investigation_id,
                "operation_id": (
                    f"{investigation_id}|{candidate_id}"
                ),
                "candidate_id": candidate_id,
                "ibge_code": ibge_code,
                "city": city,
                "state": state,
                "commercial_name": operation["commercial_name"],
                "segment": operation["segment"],
                "format": operation["format"],
                "environment": operation["environment"],
                "presence_status": operation["presence_status"],
                "evidence_count": len(references),
                "evidence_ids": json.dumps(
                    references,
                    ensure_ascii=False
                ),
                "source_count": len(set(source_urls)),
                "human_validation_required": True,
                "ready_for_publication": False
            })

        # ------------------------------------------
        # TABELA 03 - EVIDÊNCIAS
        # ------------------------------------------

        for assessment in assessments:

            evidence_id = assessment["id"]

            evidence_rows.append({
                "investigation_id": investigation_id,
                "evidence_record_id": (
                    f"{investigation_id}|{evidence_id}"
                ),
                "evidence_id": evidence_id,
                "ibge_code": ibge_code,
                "city": city,
                "state": state,
                "relevance": assessment["relevance"],
                "evidence_strength": assessment["evidence_strength"],
                "reference_date": assessment.get("reference_date"),

                # Textos livres permanecem no JSON
                # até revisão humana de privacidade.
                "temporal_context": None,
                "justification": None,

                # Não atribuir URLs individuais sem
                # correspondência explícita no JSON.
                "source_urls": None,

                "human_validation_required": True,
                "ready_for_publication": False
            })

    # ==================================================
    # 5. VALIDAÇÕES FINAIS
    # ==================================================

    investigation_ids = {
        row["investigation_id"]
        for row in investigations
    }

    checks = [
        (
            "Total de investigações",
            len(investigations) == len(files)
        ),
        (
            "Identificadores de investigação únicos",
            len(investigation_ids) == len(investigations)
        ),
        (
            "Total de operações",
            len(operations) == expected_operations
        ),
        (
            "Total de evidências",
            len(evidence_rows) == expected_evidence
        ),
        (
            "Integridade relacional das operações",
            all(
                row["investigation_id"] in investigation_ids
                for row in operations
            )
        ),
        (
            "Integridade relacional das evidências",
            all(
                row["investigation_id"] in investigation_ids
                for row in evidence_rows
            )
        ),
        (
            "Identificadores de operações únicos",
            len({
                row["operation_id"] for row in operations
            }) == len(operations)
        ),
        (
            "Identificadores de evidências únicos",
            len({
                row["evidence_record_id"]
                for row in evidence_rows
            }) == len(evidence_rows)
        ),
        (
            "Validação humana preservada",
            all(
                row["human_validation_required"] is True
                for row in (
                    investigations + operations + evidence_rows
                )
            )
        ),
        (
            "Publicação automática bloqueada",
            all(
                row["ready_for_publication"] is False
                for row in (
                    investigations + operations + evidence_rows
                )
            )
        )
    ]

    failed = [
        name for name, passed in checks
        if not passed
    ]

    require(
        not failed,
        "Falhas na consolidação: " + "; ".join(failed)
    )

    # ==================================================
    # 6. EXPORTAÇÃO
    # ==================================================

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    write_csv(
        OUTPUT_DIR / "market_investigations.csv",
        investigations,
        INVESTIGATION_FIELDS
    )

    write_csv(
        OUTPUT_DIR / "market_candidate_operations.csv",
        operations,
        OPERATION_FIELDS
    )

    write_csv(
        OUTPUT_DIR / "market_evidence_assessments.csv",
        evidence_rows,
        EVIDENCE_FIELDS
    )

    # ==================================================
    # 7. RESUMO DA EXECUÇÃO
    # ==================================================

    print("\nCHILLI | EXPANSAO INTELIGENTE")
    print("CONSOLIDACAO DAS INVESTIGACOES")
    print("-" * 45)

    print(f"Arquivos JSON processados: {len(files)}")
    print(f"Investigacoes consolidadas: {len(investigations)}")

    print(
        "Municipios investigados:",
        len({
            row["ibge_code"] for row in investigations
        })
    )

    print(f"Operacoes candidatas: {len(operations)}")
    print(f"Evidencias consolidadas: {len(evidence_rows)}")

    print(
        "Reproducoes historicas:",
        sum(
            row["historical_replay"] is True
            for row in investigations
        )
    )

    print(
        f"Validacoes finais: "
        f"{len(checks)}/{len(checks)}"
    )

    print("Arquivos CSV gerados: 3")
    print("Publicacao automatica: bloqueada")
    print("-" * 45)
    print("CONSOLIDACAO CONCLUIDA COM SUCESSO")


if __name__ == "__main__":
    main()