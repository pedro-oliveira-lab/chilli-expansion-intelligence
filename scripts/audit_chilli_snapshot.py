import json
from pathlib import Path
from collections import Counter

from normalization import (
    normalize_state,
    STATE_NAMES
)

from identifiers import (
    generate_location_key,
    generate_record_signature
)

from validation import audit_duplicates


# 1. Configuração da fonte

INPUT_PATH = Path(
    "data/raw/chilli_beans/"
    "commercial_snapshot_2026-12-09.json"
)

EXPECTED_TOTAL = 769

VALID_STATES = set(STATE_NAMES)


# Referência observada no localizador
# em 09/12/2026

EXPECTED_STATE_COUNTS = {
    "AC": 3,
    "AL": 5,
    "AP": 0,
    "AM": 9,
    "BA": 40,
    "CE": 19,
    "DF": 19,
    "ES": 15,
    "GO": 27,
    "MA": 20,
    "MT": 23,
    "MS": 11,
    "MG": 80,
    "PA": 21,
    "PB": 12,
    "PR": 40,
    "PE": 26,
    "PI": 12,
    "RJ": 52,
    "RN": 13,
    "RS": 32,
    "RO": 9,
    "RR": 4,
    "SC": 42,
    "SP": 227,
    "SE": 3,
    "TO": 5
}


# 2. Carregamento do snapshot

with open(INPUT_PATH, encoding="utf-8") as file:

    raw_records = json.load(file)


if not isinstance(raw_records, list):

    raise ValueError(
        "O snapshot precisa conter uma lista."
    )


print("\n--- AUDITORIA COMERCIAL CHILLI BEANS ---")

print("Registros esperados:", EXPECTED_TOTAL)

print("Registros encontrados:", len(raw_records))


# 3. Preparação dos registros

records = []

rejected_records = []

state_transformations = []

unrecognized_formats = Counter()


for index, raw in enumerate(raw_records, start=1):

    if not isinstance(raw, dict):

        rejected_records.append({
            "index": index,
            "reason": "Registro fora do padrão"
        })

        continue

    name = str(raw.get("name") or "").strip()

    tag = str(raw.get("tag") or "").strip()

    if not name or not tag:

        rejected_records.append({
            "index": index,
            "reason": "Nome ou etiqueta ausente"
        })

        continue

    if "·" in tag:

        unit_format, location = tag.split("·", 1)

        unit_format = unit_format.strip().capitalize()

    else:

        unit_format = "Não identificado"

        location = tag

    if unit_format not in [
        "Loja",
        "Quiosque",
        "Não identificado"
    ]:

        unrecognized_formats[unit_format] += 1

        unit_format = "Não identificado"

    if "–" not in location:

        rejected_records.append({
            "index": index,
            "reason": "Localização fora do padrão"
        })

        continue

    city, state_raw = location.rsplit("–", 1)

    city = city.strip()

    state_raw = state_raw.strip()

    state = normalize_state(state_raw)

    if not city or state not in VALID_STATES:

        rejected_records.append({
            "index": index,
            "reason": "Município vazio ou UF inválida",
            "state_raw": state_raw
        })

        continue

    if state_raw != state:

        state_transformations.append({
            "index": index,
            "original": state_raw,
            "normalized": state
        })

    record = {
        "source_index": index,
        "name": name,
        "tag_raw": tag,
        "format": unit_format,
        "city": city,
        "state_raw": state_raw,
        "state": state,
        "location_key": generate_location_key(
            name, city, state
        ),
        "record_signature": generate_record_signature(
            name, city, state, unit_format
        ),
        "is_simulated": False
    }

    records.append(record)


# 4. Auditoria de possíveis duplicidades

audit = audit_duplicates(records)


# 5. Indicadores comerciais

format_counts = Counter(
    record["format"]
    for record in records
)

state_counts = Counter(
    record["state"]
    for record in records
)

municipalities = set(
    (record["city"], record["state"])
    for record in records
)

location_keys = set(
    record["location_key"]
    for record in records
)


# 6. Resumo da auditoria

print("\n--- RESUMO GERAL ---")

print("Registros originais:", len(raw_records))

print("Registros interpretados:", len(records))

print("Registros rejeitados:", len(rejected_records))

print("Assinaturas distintas:", audit["unique_signatures"])

print(
    "Possíveis duplicidades:",
    len(audit["possible_duplicates"])
)

print("Localizações candidatas:", len(location_keys))

print("Municípios distintos na fonte:", len(municipalities))

print("UFs identificadas:", len(state_counts))


# 7. Distribuição por formato

print("\n--- DISTRIBUIÇÃO POR FORMATO ---")

for unit_format, count in format_counts.most_common():

    percentage = count / len(records) * 100

    print(f"{unit_format}: {count} ({percentage:.2f}%)")


# 8. Distribuição estadual e reconciliação

print("\n--- DISTRIBUIÇÃO POR UF ---")

state_differences = []


for state in sorted(VALID_STATES):

    observed = state_counts[state]

    expected = EXPECTED_STATE_COUNTS[state]

    difference = observed - expected

    status = "OK" if difference == 0 else "ATENÇÃO"

    print(
        f"{state}: {observed} | "
        f"Esperado: {expected} | "
        f"Diferença: {difference} | "
        f"{status}"
    )

    if difference != 0:

        state_differences.append({
            "state": state,
            "observed": observed,
            "expected": expected,
            "difference": difference
        })


# 9. UFs sem registros

missing_states = VALID_STATES - set(state_counts)

print("\n--- UFs SEM REGISTROS NA FONTE ---")

print(sorted(missing_states))


# 10. Transformações de UF

print("\n--- NORMALIZAÇÃO DE UFs ---")

print(
    "Transformações realizadas:",
    len(state_transformations)
)

for transformation in state_transformations:

    print(transformation)


# 11. Formatos não reconhecidos

print("\n--- FORMATOS NÃO RECONHECIDOS ---")

print(dict(unrecognized_formats))


# 12. Possíveis duplicidades

print("\n--- POSSÍVEIS DUPLICIDADES ---")

for record in audit["possible_duplicates"]:

    print(
        record["source_index"],
        record["name"],
        record["format"],
        record["city"],
        record["state"]
    )


# 13. Registros rejeitados

print("\n--- REGISTROS REJEITADOS ---")

for record in rejected_records:

    print(record)


# 14. Validações quantitativas

checks = {
    "Total corresponde ao snapshot esperado":
        len(raw_records) == EXPECTED_TOTAL,

    "Todos os registros contabilizados":
        len(records) + len(rejected_records)
        == len(raw_records),

    "Ausência de registros rejeitados":
        len(rejected_records) == 0,

    "Distribuição por formato reconciliada":
        sum(format_counts.values()) == len(records),

    "Distribuição estadual reconciliada":
        sum(state_counts.values()) == len(records),

    "Referência estadual corresponde ao total esperado":
        sum(EXPECTED_STATE_COUNTS.values())
        == EXPECTED_TOTAL,

    "Distribuição corresponde ao localizador":
        len(state_differences) == 0
}


print("\n--- VALIDAÇÕES ---")

for description, passed in checks.items():

    status = "OK" if passed else "ATENÇÃO"

    print(f"{description}: {status}")


print("\nAuditoria concluída!")