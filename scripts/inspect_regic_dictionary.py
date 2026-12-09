from pathlib import Path
from openpyxl import load_workbook

# 1. Diretório dos arquivos

raw_path = Path("data/raw/regic_2018")

excel_files = sorted(raw_path.glob("*.xlsx"))

if not excel_files:
    raise FileNotFoundError(
        "Nenhum arquivo Excel encontrado."
    )

# 2. Leitura dos arquivos

for file_path in excel_files:

    print("\n" + "=" * 60)
    print(f"Arquivo: {file_path.name}")

    workbook = load_workbook(
        file_path,
        read_only=True,
        data_only=True
    )

    # 3. Localização do dicionário de variáveis

    for sheet in workbook.worksheets:

        if "descrição" not in sheet.title.lower():
            continue

        print(f"\nAba: {sheet.title}")

        print("\n--- DICIONÁRIO DE VARIÁVEIS ---")

        # 4. Leitura das definições oficiais

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            variable = row[0]
            description = row[1]

            if variable is None:
                continue

            print(f"\n{variable}")
            print(f"Descrição: {description}")

    workbook.close()

print("\nInspeção dos dicionários concluída!")