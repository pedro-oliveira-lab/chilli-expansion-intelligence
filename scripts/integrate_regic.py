import csv
from pathlib import Path
from collections import defaultdict
from math import isclose, isfinite


# 1. Configuração dos caminhos

processed_path = Path("data/processed")

municipal_path = (
    processed_path / "ibge_economic_indicators.csv"
)

attraction_path = (
    processed_path / "regic_attraction.csv"
)

connections_path = (
    processed_path / "regic_connections.csv"
)

arrangements_path = (
    processed_path / "regic_arrangements.csv"
)

output_path = (
    processed_path / "ibge_territorial_intelligence.csv"
)


# 2. Função de leitura dos arquivos CSV

def read_csv(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8-sig"
    ) as file:

        return list(csv.DictReader(file))


# 3. Carregamento das bases

print("\n--- INTEGRAÇÃO MUNICIPAL REGIC 2018 ---")

municipal_data = read_csv(municipal_path)

attraction_data = read_csv(attraction_path)

connections_data = read_csv(connections_path)

arrangements_data = read_csv(arrangements_path)

print("Registros municipais:", len(municipal_data))
print("Registros de atração:", len(attraction_data))
print("Registros de ligações:", len(connections_data))
print("Registros de arranjos:", len(arrangements_data))


# 4. Criação dos índices de consulta

def create_index(records, key):

    index = {}

    for row in records:

        code = row[key]

        if not code:

            raise ValueError(
                f"Código ausente na coluna {key}"
            )

        if code in index:

            raise ValueError(
                f"Código duplicado: {code}"
            )

        index[code] = row

    return index


municipal_index = create_index(
    municipal_data,
    "ibge_code"
)

attraction_index = create_index(
    attraction_data,
    "ibge_code"
)

arrangement_index = create_index(
    arrangements_data,
    "ibge_code"
)

connection_index = create_index(
    connections_data,
    "connection_id"
)


# 5. Separação da categoria especial

municipal_attraction = {
    code: row
    for code, row in attraction_index.items()
    if row["destination_type"] == "municipality"
}

special_attraction = {
    code: row
    for code, row in attraction_index.items()
    if row["destination_type"] == "special_category"
}


# 6. Identificação dos municípios de origem

origin_codes = {
    row["origin_ibge_code"]
    for row in connections_data
}

municipal_codes = set(municipal_index)

attraction_codes = set(municipal_attraction)

arrangement_codes = set(arrangement_index)

destination_codes = {
    row["destination_ibge_code"]
    for row in connections_data
    if row["destination_type"] == "municipality"
}


# 7. Auditoria da correspondência territorial

print("\n--- CORRESPONDÊNCIA TERRITORIAL ---")

territorial_checks = {
    "Municípios na base principal":
        len(municipal_codes) == 5571,

    "Municípios com atração":
        len(attraction_codes) == 5276,

    "Municípios de origem":
        len(origin_codes) == 5503,

    "Municípios vinculados a arranjos":
        len(arrangement_codes) == 938,

    "Categoria especial preservada":
        set(special_attraction) == {"0"},

    "Atrações reconhecidas na base municipal":
        attraction_codes <= municipal_codes,

    "Origens reconhecidas na base municipal":
        origin_codes <= municipal_codes,

    "Destinos reconhecidos na base municipal":
        destination_codes <= municipal_codes,

    "Vínculos reconhecidos na base municipal":
        arrangement_codes <= municipal_codes,

    "Correspondência entre atração e destinos":
        attraction_codes == destination_codes,

    "Quantidade de ligações":
        len(connection_index) == 67376
}

for description, passed in territorial_checks.items():

    status = "OK" if passed else "FALHA"

    print(f"{description}: {status}")


if not all(territorial_checks.values()):

    raise ValueError(
        "Falha na correspondência territorial."
    )


# 8. Validação dos indicadores exportados

def read_number(value):

    number = float(value)

    if not isfinite(number) or number < 0:

        raise ValueError(
            f"Valor numérico inválido: {value}"
        )

    return number


destination_totals = defaultdict(float)

general_totals = defaultdict(float)

for row in connections_data:

    destination = row["destination_ibge_code"]

    q1 = read_number(
        row["clothing_footwear_percentage"]
    )

    proportion = read_number(
        row["general_connection_proportion"]
    )

    if q1 > 100 or proportion > 1:

        raise ValueError(
            "Percentual fora da escala esperada."
        )

    destination_totals[destination] += read_number(
        row["clothing_footwear_attraction_index"]
    )

    general_totals[destination] += read_number(
        row["general_attraction_index"]
    )


thematic_divergences = []

general_divergences = []

for code, row in attraction_index.items():

    if code not in destination_totals:

        raise ValueError(
            f"Destino sem ligações: {code}"
        )

    official_thematic = read_number(
        row["clothing_footwear_attraction_index"]
    )

    official_general = read_number(
        row["general_attraction_index"]
    )

    if not isclose(
        official_thematic,
        destination_totals[code],
        rel_tol=0,
        abs_tol=0.01
    ):

        thematic_divergences.append(code)

    if not isclose(
        official_general,
        general_totals[code],
        rel_tol=0,
        abs_tol=0.01
    ):

        general_divergences.append(code)


print("\n--- VALIDAÇÃO DOS INDICADORES ---")

print(
    "Divergências no índice temático:",
    len(thematic_divergences)
)

print(
    "Divergências no índice geral:",
    len(general_divergences)
)

if thematic_divergences or general_divergences:

    print(
        "Exemplos de divergências temáticas:",
        thematic_divergences[:5]
    )

    print(
        "Exemplos de divergências gerais:",
        general_divergences[:5]
    )

    raise ValueError(
        "Divergências nos indicadores exportados."
    )


# 9. Integração municipal

integrated_records = []

for row in municipal_data:

    code = row["ibge_code"]

    attraction = municipal_attraction.get(code, {})

    arrangement = arrangement_index.get(code, {})

    has_attraction = code in attraction_codes

    has_origin = code in origin_codes

    has_arrangement = code in arrangement_codes

    has_regic = (
        has_attraction
        or has_origin
        or has_arrangement
    )

    new_fields = {
        "regic_reference_year":
            2018 if has_regic else None,

        "regic_attraction_available":
            has_attraction,

        "regic_origin_available":
            has_origin,

        "general_attraction_index":
            attraction.get("general_attraction_index"),

        "clothing_footwear_attraction_index":
            attraction.get(
                "clothing_footwear_attraction_index"
            ),

        "municipal_hierarchy":
            attraction.get("municipal_hierarchy"),

        "urban_hierarchy_code":
            attraction.get("urban_hierarchy_code"),

        "urban_hierarchy_name":
            attraction.get("urban_hierarchy_name"),

        "arrangement_code":
            arrangement.get("arrangement_code"),

        "arrangement_name":
            arrangement.get("arrangement_name"),

        "arrangement_link_identified":
            has_arrangement,

        "membership_sources":
            arrangement.get("membership_sources")
    }

    overlapping_fields = (
        set(row) & set(new_fields)
    )

    if overlapping_fields:

        raise ValueError(
            f"Colunas já existentes: {overlapping_fields}"
        )

    record = row.copy()

    record.update(new_fields)

    integrated_records.append(record)


# 10. Auditoria da base integrada

print("\n--- AUDITORIA DA BASE INTEGRADA ---")

integrated_index = create_index(
    integrated_records,
    "ibge_code"
)

attraction_available = sum(
    row["regic_attraction_available"]
    for row in integrated_records
)

origin_available = sum(
    row["regic_origin_available"]
    for row in integrated_records
)

arrangement_available = sum(
    row["arrangement_link_identified"]
    for row in integrated_records
)

missing_attraction = sum(
    not row["regic_attraction_available"]
    for row in integrated_records
)

missing_origin = sum(
    not row["regic_origin_available"]
    for row in integrated_records
)

preserved_original_fields = all(
    integrated_index[code][field] == value
    for code, row in municipal_index.items()
    for field, value in row.items()
)

missing_indicators_preserved = all(
    row["general_attraction_index"] is None
    and row["clothing_footwear_attraction_index"] is None
    for row in integrated_records
    if not row["regic_attraction_available"]
)

final_checks = {
    "Quantidade final de municípios":
        len(integrated_records) == 5571,

    "Preservação dos códigos municipais":
        set(integrated_index) == municipal_codes,

    "Preservação dos dados anteriores":
        preserved_original_fields,

    "Municípios com atração disponível":
        attraction_available == 5276,

    "Municípios presentes como origem":
        origin_available == 5503,

    "Municípios com vínculo identificado":
        arrangement_available == 938,

    "Municípios sem registro de atração":
        missing_attraction == 295,

    "Municípios ausentes como origem":
        missing_origin == 68,

    "Preservação dos indicadores ausentes":
        missing_indicators_preserved,

    "Categoria especial fora da base municipal":
        "0" not in integrated_index
}

for description, passed in final_checks.items():

    status = "OK" if passed else "FALHA"

    print(f"{description}: {status}")


if not all(final_checks.values()):

    raise ValueError(
        "Falha na auditoria da base integrada."
    )


# 11. Exportação

with open(
    output_path,
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=list(integrated_records[0].keys())
    )

    writer.writeheader()

    writer.writerows(integrated_records)


print("\n--- EXPORTAÇÃO ---")

print("Arquivo salvo:", output_path)


# 12. Resumo final

print("\n--- RESUMO FINAL ---")

print("Municípios:", len(integrated_records))

print("Colunas:", len(integrated_records[0]))

print("Com atração disponível:", attraction_available)

print("Sem registro de atração:", missing_attraction)

print("Presentes como origem:", origin_available)

print("Ausentes como origem:", missing_origin)

print("Com vínculo identificado:", arrangement_available)


# 13. Inspeção de municípios selecionados

print("\n--- AMOSTRA DA BASE INTEGRADA ---")

sample_codes = [
    "3550308",  # São Paulo
    "1100015",  # Alta Floresta D'Oeste
    "5101837"   # Boa Esperança do Norte
]

for code in sample_codes:

    print(integrated_index[code])


print("\nIntegração concluída com sucesso!")