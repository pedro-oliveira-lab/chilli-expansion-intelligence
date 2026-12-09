import csv

# 1. Caminhos dos arquivos

input_path = "data/processed/ibge_enriched.csv"
output_path = "data/processed/ibge_economic_indicators.csv"

# 2. Carregamento da base

with open(
    input_path,
    "r",
    encoding="utf-8-sig"
) as file:

    municipal_data = list(csv.DictReader(file))

# 3. Definição dos agrupamentos econômicos

income_groups = {
    "a": [
        "income_without_income",
        "income_up_to_025_sm",
        "income_025_to_05_sm",
        "income_05_to_1_sm"
    ],
    "b": [
        "income_1_to_2_sm"
    ],
    "c": [
        "income_2_to_3_sm",
        "income_3_to_5_sm"
    ],
    "d": [
        "income_5_to_10_sm",
        "income_10_to_15_sm",
        "income_15_to_20_sm",
        "income_above_20_sm"
    ]
}

# 4. Construção dos indicadores

economic_data = []

for record in municipal_data:

    economic_record = record.copy()

    income_available = (
        record["income_data_available"] == "True"
    )

    for group, columns in income_groups.items():

        count_column = f"income_group_{group}_count"
        pct_column = f"income_group_{group}_pct"

        economic_record[count_column] = None
        economic_record[pct_column] = None

        if not income_available:
            continue

        total_residents = int(
            record["income_total_residents"]
        )

        if total_residents <= 0:
            raise ValueError(
                f"Total inválido: {record['ibge_code']}"
            )

        group_count = sum(
            int(record[column])
            for column in columns
        )

        group_percentage = (
            group_count / total_residents
        ) * 100

        economic_record[count_column] = group_count

        economic_record[pct_column] = round(
            group_percentage, 6
        )

    economic_data.append(economic_record)

# 5. Auditoria dos indicadores

available_count = 0
unavailable_count = 0
divergent_count = 0
invalid_count = 0

max_absolute_difference = 0
max_percentage_difference = 0

for record in economic_data:

    if record["income_data_available"] != "True":

        unavailable_count += 1
        continue

    available_count += 1

    total_residents = int(
        record["income_total_residents"]
    )

    group_counts = [
        record[f"income_group_{group}_count"]
        for group in income_groups
    ]

    group_percentages = [
        record[f"income_group_{group}_pct"]
        for group in income_groups
    ]

    grouped_total = sum(group_counts)

    absolute_difference = abs(
        grouped_total - total_residents
    )

    percentage_difference = (
        absolute_difference / total_residents
    ) * 100

    if absolute_difference > 0:
        divergent_count += 1

    max_absolute_difference = max(
        max_absolute_difference,
        absolute_difference
    )

    max_percentage_difference = max(
        max_percentage_difference,
        percentage_difference
    )

    if (
        absolute_difference > 3
        or percentage_difference > 0.2
        or any(value < 0 for value in group_counts)
        or any(
            not 0 <= value <= 100
            for value in group_percentages
        )
    ):

        invalid_count += 1

# 6. Exibição da auditoria

print("\n--- AUDITORIA DOS INDICADORES ECONÔMICOS ---")

print(f"Registros originais: {len(municipal_data)}")
print(f"Registros processados: {len(economic_data)}")
print(f"Com indicadores: {available_count}")
print(f"Sem indicadores: {unavailable_count}")
print(f"Municípios com divergências: {divergent_count}")
print(f"Registros inválidos: {invalid_count}")

print(
    f"Maior divergência absoluta: "
    f"{max_absolute_difference}"
)

print(
    f"Maior divergência percentual: "
    f"{max_percentage_difference:.6f}%"
)

# 7. Validação antes da exportação

unique_codes = {
    record["ibge_code"]
    for record in economic_data
}

if (
    not economic_data
    or invalid_count > 0
    or len(economic_data) != len(municipal_data)
    or len(unique_codes) != len(economic_data)
):

    raise ValueError(
        "A base não passou na auditoria."
    )

# 8. Exportação da base

fieldnames = list(economic_data[0].keys())

with open(
    output_path,
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(economic_data)

# 9. Confirmação

print("\n--- ARMAZENAMENTO ---")

print(f"Arquivo: {output_path}")
print(f"Registros armazenados: {len(economic_data)}")
print(f"Total de colunas: {len(fieldnames)}")

# 10. Amostra dos indicadores

print("\n--- AMOSTRA DOS INDICADORES ---")

for record in economic_data[:3]:

    print(f"\nMunicípio: {record['city']}")

    for group in income_groups:

        count = record[f"income_group_{group}_count"]
        percentage = record[f"income_group_{group}_pct"]

        print(
            f"Grupo {group.upper()}: "
            f"{count} moradores | {percentage}%"
        )