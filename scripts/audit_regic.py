import csv
from pathlib import Path
from collections import Counter, defaultdict
from openpyxl import load_workbook

# 1. Caminhos dos arquivos

raw_path = Path("data/raw/regic_2018")

attraction_path = (
    raw_path / "REGIC2018_Quest_Atracao_Municipios.xlsx"
)

connections_path = (
    raw_path / "REGIC2018_Quest_Ligacoes_entre_Municipios.xlsx"
)

municipal_path = Path(
    "data/processed/ibge_economic_indicators.csv"
)


# 2. Função de leitura das planilhas

def read_excel(file_path, sheet_name):

    workbook = load_workbook(
        file_path,
        read_only=True,
        data_only=True
    )

    sheet = workbook[sheet_name]

    rows = sheet.iter_rows(values_only=True)

    headers = next(rows)

    records = [
        dict(zip(headers, row))
        for row in rows
        if any(value is not None for value in row)
    ]

    workbook.close()

    return records


# 3. Carregamento das bases

attraction_data = read_excel(
    attraction_path,
    "BD_MUN_QUEST"
)

connections_data = read_excel(
    connections_path,
    "BD_LIG_MUN_QUEST"
)

with open(
    municipal_path,
    "r",
    encoding="utf-8-sig"
) as file:

    municipal_data = list(csv.DictReader(file))


# 4. Auditoria estrutural

attraction_codes = Counter(
    str(row["CODMUN"])
    for row in attraction_data
)

connection_ids = Counter(
    str(row["ID"])
    for row in connections_data
)

municipal_codes = {
    row["ibge_code"]
    for row in municipal_data
}

origin_codes = {
    str(row["MUN_ORIGEM"])
    for row in connections_data
}

destination_codes = {
    str(row["MUN_DESTINO"])
    for row in connections_data
}

print("\n--- AUDITORIA REGIC 2018 ---")

print(f"Registros de atração: {len(attraction_data)}")
print(f"Registros de ligações: {len(connections_data)}")

print("\n--- UNICIDADE ---")

print(f"Códigos de atração únicos: {len(attraction_codes)}")
print(f"IDs de ligação únicos: {len(connection_ids)}")

print(
    "Códigos de atração duplicados:",
    sum(count > 1 for count in attraction_codes.values())
)

print(
    "IDs de ligação duplicados:",
    sum(count > 1 for count in connection_ids.values())
)


# 5. Compatibilidade territorial

print("\n--- COBERTURA TERRITORIAL ---")

print(f"Municípios da base atual: {len(municipal_codes)}")
print(f"Municípios de origem: {len(origin_codes)}")
print(f"Municípios de destino: {len(destination_codes)}")

for name, codes in [
    ("Atração", set(attraction_codes)),
    ("Origens", origin_codes),
    ("Destinos", destination_codes)
]:

    matching = municipal_codes & codes

    coverage = (
        len(matching) / len(municipal_codes)
    ) * 100

    print(f"\nBase: {name}")
    print(f"Correspondências: {len(matching)}")
    print(f"Cobertura: {coverage:.4f}%")

    print(
        "Ausentes na REGIC:",
        len(municipal_codes - codes)
    )

    print(
        "Exclusivos da REGIC:",
        sorted(codes - municipal_codes)
    )


# 6. Auditoria dos indicadores

print("\n--- INDICADORES ---")

for field in ["Q1", "PERC_LIG", "IA", "IA_Q1"]:

    values = [
        row[field]
        for row in connections_data
    ]

    numeric_values = [
        value
        for value in values
        if isinstance(value, (int, float))
    ]

    print(f"\nVariável: {field}")

    print(
        "Valores nulos:",
        sum(value is None for value in values)
    )

    print(
        "Valores não numéricos e não nulos:",
        sum(
            value is not None
            and not isinstance(value, (int, float))
            for value in values
        )
    )

    print(
        "Valores negativos:",
        sum(value < 0 for value in numeric_values)
    )

    if numeric_values:

        print(f"Mínimo: {min(numeric_values)}")
        print(f"Máximo: {max(numeric_values)}")


# 7. Arranjos populacionais

arrangements = defaultdict(set)

for row in attraction_data:

    arrangement_code = row["COD_ARR"]

    if arrangement_code is not None:

        arrangements[str(arrangement_code)].add(
            str(row["CODMUN"])
        )

print("\n--- ARRANJOS POPULACIONAIS ---")

print(f"Arranjos identificados: {len(arrangements)}")

print(
    "Municípios vinculados na base de atração:",
    sum(len(codes) for codes in arrangements.values())
)


# 8. Validação cruzada do índice temático

destination_totals = defaultdict(float)

for row in connections_data:

    value = row["IA_Q1"]

    if isinstance(value, (int, float)):

        destination_totals[
            str(row["MUN_DESTINO"])
        ] += value

differences = []

compared = 0
not_compared = 0

for row in attraction_data:

    code = str(row["CODMUN"])
    official_value = row["IA_Q1"]

    if (
        code not in destination_totals
        or not isinstance(official_value, (int, float))
    ):

        not_compared += 1
        continue

    calculated_value = destination_totals[code]

    difference = abs(
        official_value - calculated_value
    )

    compared += 1

    if difference > 0.01:

        differences.append({
            "ibge_code": code,
            "city": row["NOME_MUN"],
            "official": official_value,
            "calculated": calculated_value,
            "difference": difference
        })

print("\n--- VALIDAÇÃO CRUZADA DO IA_Q1 ---")

print(f"Registros comparados: {compared}")
print(f"Registros não comparados: {not_compared}")
print(f"Divergências superiores a 0.01: {len(differences)}")

if differences:

    differences.sort(
        key=lambda row: row["difference"],
        reverse=True
    )

    print("\nCinco maiores divergências:")

    for row in differences[:5]:

        print(row)

print("\nAuditoria concluída!")