from pathlib import Path
from collections import Counter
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

print("\n--- INVESTIGAÇÃO DO CÓDIGO ZERO ---")

# 1. Registro na base de atração

print("\nRegistro na base de atração:")

for row in attraction_data:

    if str(row["CODMUN"]) == "0":

        for field, value in row.items():

            print(f"{field}: {value}")


# 2. Ligações destinadas ao código zero

special_connections = [
    row
    for row in connections_data
    if str(row["MUN_DESTINO"]) == "0"
]

print("\nTotal de ligações para o código zero:")
print(len(special_connections))


# 3. Nomes atribuídos ao destino

destination_names = Counter(
    row["NOME_DESTINO"]
    for row in special_connections
)

print("\nNomes do destino:")
print(destination_names)


# 4. Questões associadas ao código zero

print("\nLigações com valores positivos por questão:")

for number in range(1, 11):

    field = f"Q{number}"

    positive_count = sum(
        isinstance(row[field], (int, float))
        and row[field] > 0
        for row in special_connections
    )

    print(f"{field}: {positive_count}")


# 5. Amostra dos registros

print("\nPrimeiros três registros:")

for row in special_connections[:3]:

    print(row)


print("\nInvestigação concluída!")