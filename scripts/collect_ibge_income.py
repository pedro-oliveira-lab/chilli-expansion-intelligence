import requests
import json
import csv
import os

from datetime import date

# Fonte: SRC-003 — IBGE Rendimento Domiciliar

url = (
    "https://apisidra.ibge.gov.br/values"
    "/t/10296"
    "/n1/all/n6/all"
    "/v/allxp"
    "/p/all"
    "/c2/6794"
    "/c86/95251"
    "/c386/all"
    "?formato=json"
)

# 1. Coleta dos dados

response = requests.get(url, timeout=120)

print(f"Status HTTP: {response.status_code}")

response.raise_for_status()

income_data = response.json()
records = income_data[1:]

# 2. Transformação dos dados

processed_records = []
unexpected_values = []
converted_zeros = 0

for record in records:

    original_value = record["V"]

    if original_value == "-":
        residents = 0
        converted_zeros += 1

    elif original_value.lstrip("-").isdigit():
        residents = int(original_value)

    else:
        residents = None
        unexpected_values.append(record)

    processed_record = {
        "territorial_level": record["NC"],
        "ibge_code": record["D1C"],
        "territorial_name": record["D1N"],
        "reference_year": int(record["D3C"]),
        "income_class_code": record["D6C"],
        "income_class_name": record["D6N"],
        "residents": residents,
        "original_value": original_value
    }

    processed_records.append(processed_record)

# 3. Estruturas de auditoria

seen_keys = set()
duplicates = []
negative_values = []
territories = {}
municipal_codes = set()

expected_classes = {
    "9680", "9681", "9682", "9683",
    "9684", "9685", "9686", "9687",
    "9688", "9689", "9690", "9692"
}

# 4. Auditoria dos registros

for record in processed_records:

    code = record["ibge_code"]
    year = record["reference_year"]
    class_code = record["income_class_code"]
    residents = record["residents"]
    level = record["territorial_level"]

    key = (level, code, year, class_code)

    if key in seen_keys:
        duplicates.append(key)

    seen_keys.add(key)

    if residents is not None and residents < 0:
        negative_values.append(record)

    if level == "6":
        municipal_codes.add(code)

    territory_key = (level, code, year)

    if territory_key not in territories:
        territories[territory_key] = {}

    territories[territory_key][class_code] = residents

# 5. Auditoria das categorias e totais

incomplete_territories = []
total_divergences = []

for territory_key, classes in territories.items():

    if set(classes) != expected_classes:
        incomplete_territories.append(territory_key)
        continue

    if None in classes.values():
        incomplete_territories.append(territory_key)
        continue

    declared_total = classes["9680"]

    calculated_total = 0

    for class_code, residents in classes.items():

        if class_code != "9680":
            calculated_total += residents

    if declared_total != calculated_total:

        total_divergences.append({
            "territory": territory_key,
            "declared_total": declared_total,
            "calculated_total": calculated_total,
            "difference": calculated_total - declared_total
        })

# 6. Resultados da auditoria

print("\n--- AUDITORIA DE RENDIMENTO ---")

print(f"Registros recebidos: {len(records)}")
print(f"Registros processados: {len(processed_records)}")
print(f"Chaves únicas: {len(seen_keys)}")
print(f"Registros duplicados: {len(duplicates)}")
print(f"Zeros convertidos: {converted_zeros}")
print(f"Valores inesperados: {len(unexpected_values)}")
print(f"Valores negativos: {len(negative_values)}")
print(f"Municípios únicos: {len(municipal_codes)}")
print(f"Territórios por ano: {len(territories)}")
print(f"Territórios incompletos: {len(incomplete_territories)}")
print(f"Divergências nos totais: {len(total_divergences)}")

print("\n--- AMOSTRA DAS INCONSISTÊNCIAS ---")

print(f"Duplicidades: {duplicates[:5]}")
print(f"Territórios incompletos: {incomplete_territories[:5]}")
print(f"Divergências: {total_divergences[:5]}")

# 7. Investigação da magnitude das divergências

distribution = {}

max_absolute_difference = 0
max_relative_difference = 0

largest_absolute_case = None
largest_relative_case = None

for item in total_divergences:

    absolute_difference = abs(item["difference"])

    distribution[absolute_difference] = (
        distribution.get(absolute_difference, 0) + 1
    )

    if absolute_difference > max_absolute_difference:
        max_absolute_difference = absolute_difference
        largest_absolute_case = item

    declared_total = item["declared_total"]

    if declared_total > 0:

        relative_difference = (
            absolute_difference / declared_total
        ) * 100

        if relative_difference > max_relative_difference:
            max_relative_difference = relative_difference
            largest_relative_case = item

# 8. Resultados da investigação

print("\n--- MAGNITUDE DAS DIVERGÊNCIAS ---")

for difference in sorted(distribution):
    print(
        f"Diferença de {difference} pessoa(s): "
        f"{distribution[difference]} territórios"
    )

print("\n--- MAIORES DIVERGÊNCIAS ---")

print(f"Maior diferença absoluta: {max_absolute_difference}")

print(
    f"Maior diferença relativa: "
    f"{max_relative_difference:.6f}%"
)

print(f"Caso absoluto: {largest_absolute_case}")
print(f"Caso relativo: {largest_relative_case}")

# 9. Preparação do armazenamento

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

collection_date = date.today().isoformat()

raw_path = f"data/raw/ibge_income_{collection_date}.json"

processed_path = "data/processed/ibge_income.csv"

# 10. Armazenamento dos dados brutos

with open(raw_path, "w", encoding="utf-8") as file:

    json.dump(
        income_data,
        file,
        ensure_ascii=False,
        indent=4
    )

# 11. Verificação antes de salvar a base processada

if (
    not processed_records
    or duplicates
    or unexpected_values
    or negative_values
    or incomplete_territories
    or max_absolute_difference > 3
    or max_relative_difference > 0.2
    or any(
        item["declared_total"] <= 0
        for item in total_divergences
    )
):
    raise ValueError(
        "Auditoria exige investigação. "
        "JSON bruto salvo, CSV não atualizado."
    )

# 12. Armazenamento dos dados processados

fieldnames = [
    "territorial_level",
    "ibge_code",
    "territorial_name",
    "reference_year",
    "income_class_code",
    "income_class_name",
    "residents",
    "original_value"
]

with open(
    processed_path,
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(processed_records)

# 13. Confirmação do armazenamento

print("\n--- ARMAZENAMENTO ---")

print(f"Arquivo bruto: {raw_path}")
print(f"Arquivo processado: {processed_path}")
print(f"Registros armazenados: {len(processed_records)}")

print("\nArmazenamento concluído com sucesso!")