import csv
import json

from pathlib import Path
from collections import Counter, defaultdict

from normalization import normalize_text, normalize_state
from identifiers import generate_location_key, generate_record_signature


# CONFIGURAÇÕES

SNAPSHOT_DATE = "2026-12-09"

EXPECTED_RECORDS = 769
EXPECTED_MUNICIPALITIES = 5571
EXPECTED_OVERRIDES = 17

COMMERCIAL_PATH = Path(
    f"data/raw/chilli_beans/commercial_snapshot_{SNAPSHOT_DATE}.json"
)

IBGE_PATH = Path(
    "data/processed/ibge_territorial_intelligence.csv"
)

OVERRIDES_PATH = Path(
    "config/chilli_municipality_overrides.json"
)

OUTPUT_DIR = Path(
    "data/processed/chilli_beans"
)

OUTPUT_PATH = OUTPUT_DIR / "commercial_municipalities.csv"


# FUNÇÕES AUXILIARES

def municipality_key(city, state):

    normalized_city = " ".join(
        normalize_text(city).split()
    )

    normalized_state = normalize_state(state)

    return normalized_city, normalized_state


def load_json(path):

    with path.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def load_territorial_base():

    with IBGE_PATH.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        municipalities = list(csv.DictReader(file))

    by_code = {}
    by_location = defaultdict(list)

    for municipality in municipalities:

        code = municipality["ibge_code"].strip()

        if len(code) != 7 or not code.isdigit():
            raise ValueError(
                f"Código IBGE inválido: {code}"
            )

        if code in by_code:
            raise ValueError(
                f"Código IBGE duplicado: {code}"
            )

        by_code[code] = municipality

        key = municipality_key(
            municipality["city"],
            municipality["state"]
        )

        by_location[key].append(municipality)

    return municipalities, by_code, by_location


def load_overrides(by_code):

    raw_overrides = load_json(OVERRIDES_PATH)

    if not isinstance(raw_overrides, list):
        raise ValueError(
            "O dicionário deve conter uma lista."
        )

    overrides = {}

    required_fields = {
        "source_index",
        "snapshot_date",
        "name",
        "city_raw",
        "state_raw",
        "city_ibge",
        "state_ibge",
        "ibge_code",
        "reason",
        "source",
        "evidence_type",
        "confidence"
    }

    for override in raw_overrides:

        missing = required_fields - override.keys()

        if missing:
            raise ValueError(
                f"Campos ausentes no dicionário: {missing}"
            )

        index = override["source_index"]

        if type(index) is not int:
            raise ValueError(
                f"Índice inválido: {index}"
            )

        if not 1 <= index <= EXPECTED_RECORDS:
            raise ValueError(
                f"Índice fora do snapshot: {index}"
            )

        if index in overrides:
            raise ValueError(
                f"Correção duplicada: {index}"
            )

        if override["snapshot_date"] != SNAPSHOT_DATE:
            raise ValueError(
                f"Data incompatível: registro {index}"
            )

        code = override["ibge_code"]

        if code not in by_code:
            raise ValueError(
                f"Código IBGE inexistente: {code}"
            )

        target = by_code[code]

        if target["city"] != override["city_ibge"]:
            raise ValueError(
                f"Município de destino incompatível: {index}"
            )

        if target["state"] != override["state_ibge"]:
            raise ValueError(
                f"UF de destino incompatível: {index}"
            )

        if override["confidence"] not in {
            "high",
            "medium",
            "low"
        }:
            raise ValueError(
                f"Nível de confiança inválido: {index}"
            )

        for field in (
            "reason",
            "source",
            "evidence_type"
        ):
            if not str(override[field]).strip():
                raise ValueError(
                    f"Evidência incompleta: {index}"
                )

        overrides[index] = override

    return overrides


def parse_commercial_record(raw_record, index):

    name = raw_record["name"].strip()
    tag = raw_record["tag"].strip()

    if "·" in tag:

        unit_format, location = tag.split("·", 1)

        unit_format = unit_format.strip()
        location = location.strip()

    else:

        unit_format = "Não identificado"
        location = tag

    if unit_format not in {
        "Loja",
        "Quiosque",
        "Não identificado"
    }:

        raise ValueError(
            f"Formato inesperado no registro {index}"
        )

    if "–" not in location:

        raise ValueError(
            f"Localidade inválida no registro {index}"
        )

    city_raw, state_raw = location.rsplit("–", 1)

    city_raw = city_raw.strip()
    state_raw = state_raw.strip()

    state = normalize_state(state_raw)

    if not name or not city_raw or not state:

        raise ValueError(
            f"Registro comercial inválido: {index}"
        )

    return {
        "snapshot_date": SNAPSHOT_DATE,
        "snapshot_record_id": (
            f"{SNAPSHOT_DATE}-{index:04d}"
        ),
        "source_index": index,
        "name": name,
        "tag_raw": tag,
        "format": unit_format,
        "city_raw": city_raw,
        "state_raw": state_raw,
        "state": state,
        "location_key": generate_location_key(
            name,
            city_raw,
            state
        ),
        "record_signature": generate_record_signature(
            name,
            city_raw,
            state,
            unit_format
        )
    }


def validate_override_identity(record, override):

    identity_fields = (
        "source_index",
        "snapshot_date",
        "name",
        "city_raw",
        "state_raw"
    )

    for field in identity_fields:

        if record[field] != override[field]:

            raise ValueError(
                f"Correção incompatível com o registro "
                f"{record['source_index']}: {field}"
            )


def assign_municipality(
    record,
    by_location,
    by_code,
    overrides
):

    index = record["source_index"]

    key = municipality_key(
        record["city_raw"],
        record["state"]
    )

    candidates = by_location.get(key, [])

    # Valores padrão para registros sem associação.

    record.update({
        "ibge_code": "",
        "city_ibge": "",
        "state_ibge": "",
        "match_status": "unmatched",
        "match_method": "",
        "match_confidence": "",
        "match_evidence_type": "",
        "match_source": "",
        "match_reason": "",
        "state_corrected": False
    })

    # Associação automática.

    if len(candidates) == 1:

        if index in overrides:
            raise ValueError(
                f"Correção desnecessária: {index}"
            )

        target = candidates[0]

        record.update({
            "ibge_code": target["ibge_code"],
            "city_ibge": target["city"],
            "state_ibge": target["state"],
            "match_status": "matched",
            "match_method": "normalized_city_state",
            "match_confidence": "high",
            "match_evidence_type": "exact_normalized_match",
            "match_source": "IBGE - Base territorial do projeto",
            "match_reason": "Correspondência municipal normalizada"
        })

    # Associação por dicionário de exceções.

    elif index in overrides:

        override = overrides[index]

        validate_override_identity(
            record,
            override
        )

        target = by_code[override["ibge_code"]]

        record.update({
            "ibge_code": target["ibge_code"],
            "city_ibge": target["city"],
            "state_ibge": target["state"],
            "match_status": "matched",
            "match_method": "manual_override",
            "match_confidence": override["confidence"],
            "match_evidence_type": override["evidence_type"],
            "match_source": override["source"],
            "match_reason": override["reason"]
        })

    elif len(candidates) > 1:

        record["match_status"] = "ambiguous"

    if record["match_status"] == "matched":

        record["state_corrected"] = (
            record["state"] != record["state_ibge"]
        )

    return record


# PROCESSAMENTO PRINCIPAL

def main():

    print("=" * 65)
    print("CHILLI BEANS - INTEGRAÇÃO TERRITORIAL")
    print("=" * 65)

    municipalities, by_code, by_location = (
        load_territorial_base()
    )

    overrides = load_overrides(by_code)

    raw_records = load_json(COMMERCIAL_PATH)

    if not isinstance(raw_records, list):
        raise ValueError(
            "Snapshot comercial inválido."
        )

    print(
        f"\nMunicípios IBGE: {len(municipalities)}"
    )

    print(
        f"Registros comerciais: {len(raw_records)}"
    )

    print(
        f"Correções cadastradas: {len(overrides)}"
    )

    records = []

    for index, raw_record in enumerate(
        raw_records,
        start=1
    ):

        record = parse_commercial_record(
            raw_record,
            index
        )

        records.append(record)

    signature_counts = Counter(
        record["record_signature"]
        for record in records
    )

    for record in records:

        record["signature_repeated"] = (
            signature_counts[
                record["record_signature"]
            ] > 1
        )

        assign_municipality(
            record,
            by_location,
            by_code,
            overrides
        )

    # INDICADORES DA INTEGRAÇÃO

    status_counts = Counter(
        record["match_status"]
        for record in records
    )

    method_counts = Counter(
        record["match_method"]
        for record in records
    )

    format_counts = Counter(
        record["format"]
        for record in records
    )

    original_state_counts = Counter(
        record["state"]
        for record in records
    )

    geographic_state_counts = Counter(
        record["state_ibge"]
        for record in records
        if record["match_status"] == "matched"
    )

    matched_records = [
        record
        for record in records
        if record["match_status"] == "matched"
    ]

    manual_records = [
        record
        for record in records
        if record["match_method"] == "manual_override"
    ]

    corrected_states = [
        record
        for record in records
        if record["state_corrected"]
    ]

    used_overrides = {
        record["source_index"]
        for record in manual_records
    }

    matched_codes = {
        record["ibge_code"]
        for record in matched_records
    }

    coverage = (
        len(matched_records) / len(records) * 100
        if records else 0
    )

    print("\nRESULTADOS DA INTEGRAÇÃO")

    print(
        f"Associados: {status_counts['matched']}"
    )

    print(
        f"Não associados: {status_counts['unmatched']}"
    )

    print(
        f"Ambíguos: {status_counts['ambiguous']}"
    )

    print(
        f"Associações automáticas: "
        f"{method_counts['normalized_city_state']}"
    )

    print(
        f"Associações por dicionário: "
        f"{method_counts['manual_override']}"
    )

    print(
        f"Cobertura municipal: {coverage:.2f}%"
    )

    print(
        f"Municípios distintos associados: "
        f"{len(matched_codes)}"
    )

    print(
        f"Assinaturas distintas: "
        f"{len(signature_counts)}"
    )

    print(
        f"Registros com assinaturas repetidas: "
        f"{sum(r['signature_repeated'] for r in records)}"
    )

    print("\nCONFIANÇA DAS ASSOCIAÇÕES MANUAIS")

    confidence_counts = Counter(
        record["match_confidence"]
        for record in manual_records
    )

    for confidence, count in sorted(
        confidence_counts.items()
    ):

        print(f"{confidence}: {count}")

    print("\nCORREÇÕES DE UF")

    for record in corrected_states:

        print(
            f"Registro {record['source_index']}: "
            f"{record['name']} | "
            f"{record['state']} -> "
            f"{record['state_ibge']}"
        )

    print("\nDISTRIBUIÇÃO TERRITORIAL")

    print(
        f"{'UF':<5}"
        f"{'Original':>12}"
        f"{'Geográfica':>15}"
        f"{'Diferença':>12}"
    )

    states = sorted(
        set(original_state_counts)
        | set(geographic_state_counts)
    )

    for state in states:

        original = original_state_counts[state]
        geographic = geographic_state_counts[state]

        print(
            f"{state:<5}"
            f"{original:>12}"
            f"{geographic:>15}"
            f"{geographic - original:>+12}"
        )

    # VALIDAÇÕES

    checks = {

        "Base territorial com 5571 municípios":
            len(municipalities) == EXPECTED_MUNICIPALITIES,

        "Códigos IBGE únicos":
            len(by_code) == len(municipalities),

        "Snapshot com 769 registros":
            len(raw_records) == EXPECTED_RECORDS,

        "Todos os registros preservados":
            len(records) == len(raw_records),

        "Identificadores do snapshot únicos":
            len({
                r["snapshot_record_id"]
                for r in records
            }) == len(records),

        "Status contabilizam todos os registros":
            sum(status_counts.values()) == len(records),

        "Formatos comerciais preservados":
            format_counts == Counter({
                "Loja": 481,
                "Quiosque": 245,
                "Não identificado": 43
            }),

        "Distribuição original preservada":
            sum(original_state_counts.values())
            == EXPECTED_RECORDS,

        "Códigos associados existem no IBGE":
            matched_codes.issubset(by_code),

        "Assinaturas comerciais preservadas":
            len(signature_counts) == 762,

        "Dicionário contém 17 correções":
            len(overrides) == EXPECTED_OVERRIDES,

        "Todas as correções foram utilizadas":
            used_overrides == set(overrides),

        "Associações automáticas preservadas":
            method_counts["normalized_city_state"] == 752,

        "Associações manuais contabilizadas":
            len(manual_records) == EXPECTED_OVERRIDES,

        "Todos os registros associados":
            len(matched_records) == EXPECTED_RECORDS,

        "Nenhuma associação ambígua":
            status_counts["ambiguous"] == 0,

        "Distribuição geográfica completa":
            sum(geographic_state_counts.values())
            == len(matched_records),

        "Somente Itaituba apresenta alteração de UF":
            len(corrected_states) == 1
            and corrected_states[0]["source_index"] == 602
            and corrected_states[0]["state"] == "SP"
            and corrected_states[0]["state_ibge"] == "PA",

        "Distribuição original de SP e PA preservada":
            original_state_counts["SP"] == 227
            and original_state_counts["PA"] == 21,

        "Distribuição geográfica de SP e PA reconciliada":
            geographic_state_counts["SP"] == 226
            and geographic_state_counts["PA"] == 22

    }

    print("\nVALIDAÇÕES")

    for description, passed in checks.items():

        status = "OK" if passed else "FALHA"

        print(f"[{status}] {description}")

    passed_checks = sum(checks.values())

    print(
        f"\nValidações aprovadas: "
        f"{passed_checks}/{len(checks)}"
    )

    if not all(checks.values()):

        raise RuntimeError(
            "Integração interrompida. "
            "O arquivo de saída não foi atualizado."
        )

    # EXPORTAÇÃO

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    fieldnames = list(records[0].keys())

    with OUTPUT_PATH.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(records)

    print("\nEXPORTAÇÃO CONCLUÍDA")

    print(f"Arquivo: {OUTPUT_PATH}")
    print(f"Registros: {len(records)}")
    print(f"Colunas: {len(fieldnames)}")

    print("=" * 65)


if __name__ == "__main__":
    main()