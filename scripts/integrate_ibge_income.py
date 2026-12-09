import csv

# 1. Caminhos das bases

territorial_path = "data/processed/ibge_integrated.csv"
income_path = "data/processed/ibge_income.csv"

# 2. Carregamento das bases

with open(
    territorial_path,
    "r",
    encoding="utf-8-sig"
) as file:

    territorial_data = list(csv.DictReader(file))

with open(
    income_path,
    "r",
    encoding="utf-8-sig"
) as file:

    income_data = list(csv.DictReader(file))

# 3. Mapeamento das classes de rendimento

income_classes = {
    "9680": "income_total_residents",
    "9681": "income_up_to_025_sm",
    "9682": "income_025_to_05_sm",
    "9683": "income_05_to_1_sm",
    "9684": "income_1_to_2_sm",
    "9685": "income_2_to_3_sm",
    "9686": "income_3_to_5_sm",
    "9687": "income_5_to_10_sm",
    "9688": "income_10_to_15_sm",
    "9689": "income_15_to_20_sm",
    "9690": "income_above_20_sm",
    "9692": "income_without_income"
}

# 4. Transformação da base de rendimento

income_by_municipality = {}

for record in income_data:

    if record["territorial_level"] != "6":
        continue

    code = record["ibge_code"]
    class_code = record["income_class_code"]
    year = int(record["reference_year"])

    if code not in income_by_municipality:

        income_by_municipality[code] = {
            "income_reference_year": year
        }

    municipality = income_by_municipality[code]

    if municipality["income_reference_year"] != year:
        raise ValueError(
            f"Mais de um ano de rendimento: {code}"
        )

    column_name = income_classes[class_code]

    if column_name in municipality:
        raise ValueError(
            f"Classe duplicada: {code} - {class_code}"
        )

    municipality[column_name] = int(record["residents"])

# 5. Auditoria de compatibilidade

territorial_codes = {
    record["ibge_code"]
    for record in territorial_data
}

income_codes = set(income_by_municipality)

matching_codes = territorial_codes & income_codes
only_territorial = territorial_codes - income_codes
only_income = income_codes - territorial_codes

coverage = (
    len(matching_codes) / len(territorial_codes)
) * 100

print("\n--- COMPATIBILIDADE TERRITORIAL ---")

print(f"Municípios correspondentes: {len(matching_codes)}")
print(f"Somente na base territorial: {len(only_territorial)}")
print(f"Somente na base de rendimento: {len(only_income)}")
print(f"Cobertura econômica: {coverage:.4f}%")

# 6. Integração das bases — Left Join

enriched_data = []

for record in territorial_data:

    code = record["ibge_code"]

    enriched_record = record.copy()

    income_record = income_by_municipality.get(code)

    enriched_record["income_data_available"] = (
        income_record is not None
    )

    enriched_record["income_reference_year"] = None

    for column_name in income_classes.values():

        enriched_record[column_name] = None

    if income_record is not None:

        enriched_record.update(income_record)

    enriched_data.append(enriched_record)

# 7. Auditoria da base enriquecida

available_count = sum(
    1 for record in enriched_data
    if record["income_data_available"]
)

unavailable_count = sum(
    1 for record in enriched_data
    if not record["income_data_available"]
)

unique_codes = {
    record["ibge_code"]
    for record in enriched_data
}

print("\n--- AUDITORIA DA BASE ENRIQUECIDA ---")

print(f"Registros originais: {len(territorial_data)}")
print(f"Registros integrados: {len(enriched_data)}")
print(f"Códigos únicos: {len(unique_codes)}")
print(f"Com rendimento: {available_count}")
print(f"Sem rendimento: {unavailable_count}")

# 8. Amostra dos registros integrados

print("\n--- AMOSTRA DA BASE ENRIQUECIDA ---")

for record in enriched_data[:2]:

    print(record)

# 9. Municípios sem informações econômicas

print("\n--- MUNICÍPIOS SEM RENDIMENTO DISPONÍVEL ---")

for record in enriched_data:

    if not record["income_data_available"]:

        print(record)