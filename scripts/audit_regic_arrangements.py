from pathlib import Path
from collections import defaultdict
from openpyxl import load_workbook


raw_path = Path("data/raw/regic_2018")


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


attraction_data = read_excel(
    raw_path / "REGIC2018_Quest_Atracao_Municipios.xlsx",
    "BD_MUN_QUEST"
)

connections_data = read_excel(
    raw_path / "REGIC2018_Quest_Ligacoes_entre_Municipios.xlsx",
    "BD_LIG_MUN_QUEST"
)


# 1. Estruturas de armazenamento

attraction_members = set()

origin_members = set()

destination_members = set()

municipal_arrangements = defaultdict(set)

arrangement_names = defaultdict(set)


# 2. Função para registrar os vínculos

def register_arrangement(
    municipal_code,
    arrangement_code,
    arrangement_name,
    members
):

    if municipal_code is None:
        return

    if arrangement_code is None:
        return

    municipal_code = str(municipal_code).strip()

    arrangement_code = str(arrangement_code).strip()

    if municipal_code in ("", "0"):
        return

    if arrangement_code in ("", "0"):
        return

    members.add(municipal_code)

    municipal_arrangements[municipal_code].add(
        arrangement_code
    )

    if arrangement_name:

        arrangement_names[arrangement_code].add(
            str(arrangement_name).strip()
        )


# 3. Vínculos da base de atração

for row in attraction_data:

    register_arrangement(
        row["CODMUN"],
        row["COD_ARR"],
        row["NOME_ARR"],
        attraction_members
    )


# 4. Vínculos da base de ligações

for row in connections_data:

    register_arrangement(
        row["MUN_ORIGEM"],
        row["COD_ARR_O"],
        row["NOME_ARR_O"],
        origin_members
    )

    register_arrangement(
        row["MUN_DESTINO"],
        row["COD_ARR_D"],
        row["NOME_ARR_D"],
        destination_members
    )


# 5. Consolidação dos vínculos

all_members = (
    attraction_members
    | origin_members
    | destination_members
)

additional_members = all_members - attraction_members


# 6. Identificação de conflitos

conflicting_members = {
    code: arrangements
    for code, arrangements
    in municipal_arrangements.items()
    if len(arrangements) > 1
}

conflicting_names = {
    code: names
    for code, names
    in arrangement_names.items()
    if len(names) > 1
}


# 7. Agrupamento por arranjo

arrangements = defaultdict(set)

for municipal_code, codes in municipal_arrangements.items():

    for arrangement_code in codes:

        arrangements[arrangement_code].add(
            municipal_code
        )


# 8. Resultados da auditoria

print("\n--- AUDITORIA DOS ARRANJOS POPULACIONAIS ---")

print("\n--- COBERTURA ---")

print("Municípios vinculados na atração:",
      len(attraction_members))

print("Municípios vinculados nas origens:",
      len(origin_members))

print("Municípios vinculados nos destinos:",
      len(destination_members))

print("Total de municípios vinculados:",
      len(all_members))

print("Municípios adicionais à base de atração:",
      len(additional_members))

print("Total de arranjos identificados:",
      len(arrangements))


print("\n--- CONSISTÊNCIA ---")

print("Municípios com múltiplos códigos de arranjo:",
      len(conflicting_members))

print("Arranjos com múltiplos nomes:",
      len(conflicting_names))


print("\nConflitos de vínculos:")

for code, values in conflicting_members.items():

    print(code, values)


print("\nConflitos de nomes:")

for code, values in conflicting_names.items():

    print(code, values)


print("\n--- DEZ MAIORES ARRANJOS POR MEMBROS IDENTIFICADOS ---")

sorted_arrangements = sorted(
    arrangements.items(),
    key=lambda item: len(item[1]),
    reverse=True
)

for code, members in sorted_arrangements[:10]:

    print(
        code,
        sorted(arrangement_names[code]),
        len(members),
        "municípios"
    )


print("\n--- MUNICÍPIOS ADICIONAIS ---")

for code in sorted(additional_members):

    print(
        code,
        sorted(municipal_arrangements[code])
    )


print("\nAuditoria concluída!")