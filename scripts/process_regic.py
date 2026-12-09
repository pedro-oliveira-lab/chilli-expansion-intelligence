import csv
from pathlib import Path
from collections import defaultdict
from openpyxl import load_workbook


# 1. Configuração dos caminhos

raw_path = Path("data/raw/regic_2018")

processed_path = Path("data/processed")

reference_year = 2018


# 2. Função de leitura dos arquivos Excel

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


# 3. Padronização dos códigos

def normalize_code(value):

    if value is None:
        return None

    if isinstance(value, float) and value.is_integer():
        value = int(value)

    code = str(value).strip()

    return code if code else None


# 4. Classificação dos destinos

def classify_destination(code):

    if code == "0":
        return "special_category"

    if code and len(code) == 7 and code.isdigit():
        return "municipality"

    raise ValueError(
        f"Código de destino inesperado: {code}"
    )


# 5. Leitura das bases originais

print("\n--- PROCESSAMENTO REGIC 2018 ---")

attraction_data = read_excel(
    raw_path / "REGIC2018_Quest_Atracao_Municipios.xlsx",
    "BD_MUN_QUEST"
)

connections_data = read_excel(
    raw_path / "REGIC2018_Quest_Ligacoes_entre_Municipios.xlsx",
    "BD_LIG_MUN_QUEST"
)

print("Registros originais de atração:",
      len(attraction_data))

print("Registros originais de ligações:",
      len(connections_data))


# 6. Transformação da base de atração

attraction_records = []

for row in attraction_data:

    code = normalize_code(row["CODMUN"])

    record = {
        "ibge_code": code,
        "territorial_name": row["NOME_MUN"],
        "destination_type": classify_destination(code),
        "municipal_hierarchy": row["HIERAR_MUN"],
        "arrangement_membership": row["INT_ARR"],
        "urban_hierarchy_code": row["HIERAR_CID"],
        "urban_hierarchy_name": row["NOME_HIERAR_CID"],
        "arrangement_code": normalize_code(row["COD_ARR"]),
        "arrangement_name": row["NOME_ARR"],
        "population_2018": row["POP2018"],
        "general_attraction_index": row["IA"],
        "clothing_footwear_attraction_index": row["IA_Q1"],
        "reference_year": reference_year
    }

    attraction_records.append(record)


# 7. Transformação da base de ligações

connection_records = []

for row in connections_data:

    origin_code = normalize_code(row["MUN_ORIGEM"])

    destination_code = normalize_code(
        row["MUN_DESTINO"]
    )

    record = {
        "connection_id": normalize_code(row["ID"]),
        "origin_ibge_code": origin_code,
        "origin_name": row["NOME_ORIGEM"],
        "origin_state": row["UF_ORIGEM"],
        "origin_population_2018": row["POP2018_O"],
        "origin_arrangement_code": normalize_code(
            row["COD_ARR_O"]
        ),
        "origin_arrangement_name": row["NOME_ARR_O"],
        "destination_ibge_code": destination_code,
        "destination_name": row["NOME_DESTINO"],
        "destination_state": row["UF_DESTINO"],
        "destination_type": classify_destination(
            destination_code
        ),
        "destination_population_2018": row["POP2018_D"],
        "destination_arrangement_code": normalize_code(
            row["COD_ARR_D"]
        ),
        "destination_arrangement_name": row["NOME_ARR_D"],
        "clothing_footwear_percentage": row["Q1"],
        "general_connection_proportion": row["PERC_LIG"],
        "general_attraction_index": row["IA"],
        "clothing_footwear_attraction_index": row["IA_Q1"],
        "origin_longitude": row["X_ORIGEM"],
        "origin_latitude": row["Y_ORIGEM"],
        "destination_longitude": row["X_DESTINO"],
        "destination_latitude": row["Y_DESTINO"],
        "reference_year": reference_year
    }

    connection_records.append(record)


# 8. Consolidação dos Arranjos Populacionais

municipal_arrangements = defaultdict(set)

arrangement_names = defaultdict(set)

membership_sources = defaultdict(set)


def register_arrangement(
    municipal_code,
    arrangement_code,
    arrangement_name,
    source
):

    municipal_code = normalize_code(municipal_code)

    arrangement_code = normalize_code(arrangement_code)

    if municipal_code in (None, "0"):
        return

    if arrangement_code in (None, "0"):
        return

    municipal_arrangements[municipal_code].add(
        arrangement_code
    )

    if arrangement_name:

        arrangement_names[arrangement_code].add(
            str(arrangement_name).strip()
        )

    membership_sources[municipal_code].add(source)


# Vínculos provenientes da atração

for row in attraction_records:

    register_arrangement(
        row["ibge_code"],
        row["arrangement_code"],
        row["arrangement_name"],
        "attraction"
    )


# Vínculos provenientes das ligações

for row in connection_records:

    register_arrangement(
        row["origin_ibge_code"],
        row["origin_arrangement_code"],
        row["origin_arrangement_name"],
        "origin"
    )

    register_arrangement(
        row["destination_ibge_code"],
        row["destination_arrangement_code"],
        row["destination_arrangement_name"],
        "destination"
    )


# 9. Validação dos vínculos

for municipal_code, codes in municipal_arrangements.items():

    if len(codes) != 1:

        raise ValueError(
            f"Conflito de arranjo: {municipal_code}"
        )


for arrangement_code, names in arrangement_names.items():

    if len(names) > 1:

        raise ValueError(
            f"Conflito de nomes: {arrangement_code}"
        )


# 10. Construção da base consolidada

arrangement_records = []

for municipal_code in sorted(municipal_arrangements):

    arrangement_code = next(
        iter(municipal_arrangements[municipal_code])
    )

    names = arrangement_names[arrangement_code]

    arrangement_name = (
        next(iter(names)) if names else None
    )

    record = {
        "ibge_code": municipal_code,
        "arrangement_code": arrangement_code,
        "arrangement_name": arrangement_name,
        "membership_sources": "|".join(
            sorted(membership_sources[municipal_code])
        ),
        "reference_year": reference_year
    }

    arrangement_records.append(record)


# 11. Auditoria dos dados processados

print("\n--- AUDITORIA DO PROCESSAMENTO ---")

attraction_codes = {
    row["ibge_code"]
    for row in attraction_records
}

connection_ids = {
    row["connection_id"]
    for row in connection_records
}

arrangement_municipal_codes = {
    row["ibge_code"]
    for row in arrangement_records
}

arrangement_codes = {
    row["arrangement_code"]
    for row in arrangement_records
}

special_attraction = sum(
    row["destination_type"] == "special_category"
    for row in attraction_records
)

special_connections = sum(
    row["destination_type"] == "special_category"
    for row in connection_records
)

municipal_connections = sum(
    row["destination_type"] == "municipality"
    for row in connection_records
)

checks = {
    "Quantidade de registros de atração":
        len(attraction_records) == 5277,

    "Quantidade de registros de ligações":
        len(connection_records) == 67376,

    "Unicidade dos códigos de atração":
        len(attraction_codes) == len(attraction_records),

    "Unicidade dos IDs de ligação":
        len(connection_ids) == len(connection_records),

    "IDs de ligação preenchidos":
        None not in connection_ids,

    "Categoria especial na atração":
        special_attraction == 1,

    "Categoria especial nas ligações":
        special_connections == 3888,

    "Ligações municipais":
        municipal_connections == 63488,

    "Municípios vinculados a arranjos":
        len(arrangement_records) == 938,

    "Unicidade dos municípios vinculados":
        len(arrangement_municipal_codes)
        == len(arrangement_records),

    "Quantidade de arranjos":
        len(arrangement_codes) == 267
}

for description, passed in checks.items():

    status = "OK" if passed else "FALHA"

    print(f"{description}: {status}")


if not all(checks.values()):

    raise ValueError(
        "Falha na auditoria. Arquivos não serão salvos."
    )


# 12. Função de exportação CSV

def save_csv(file_path, records):

    if not records:

        raise ValueError(
            f"Base vazia: {file_path}"
        )

    with open(
        file_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(records[0].keys())
        )

        writer.writeheader()

        writer.writerows(records)

    print(f"Arquivo salvo: {file_path}")


# 13. Exportação dos arquivos

processed_path.mkdir(
    parents=True,
    exist_ok=True
)

print("\n--- EXPORTAÇÃO ---")

save_csv(
    processed_path / "regic_attraction.csv",
    attraction_records
)

save_csv(
    processed_path / "regic_connections.csv",
    connection_records
)

save_csv(
    processed_path / "regic_arrangements.csv",
    arrangement_records
)


# 14. Resumo final

print("\n--- RESUMO FINAL ---")

print("Registros de atração:",
      len(attraction_records))

print("Registros de ligações:",
      len(connection_records))

print("Ligações municipais:",
      municipal_connections)

print("Ligações especiais:",
      special_connections)

print("Municípios vinculados:",
      len(arrangement_records))

print("Arranjos identificados:",
      len(arrangement_codes))

print("\nProcessamento concluído com sucesso!")