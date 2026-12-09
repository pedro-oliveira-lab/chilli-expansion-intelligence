from pathlib import Path
from openpyxl import load_workbook

# 1. Diretório dos arquivos originais

raw_path = Path("data/raw/regic_2018")

# 2. Identificação dos arquivos Excel

excel_files = sorted(raw_path.glob("*.xlsx"))

if not excel_files:
    raise FileNotFoundError(
        "Nenhum arquivo Excel encontrado na pasta REGIC."
    )

print("\n--- INSPEÇÃO DA REGIC 2018 ---")

print(f"Arquivos encontrados: {len(excel_files)}")

# 3. Inspeção dos arquivos

for file_path in excel_files:

    print("\n" + "=" * 60)

    print(f"Arquivo: {file_path.name}")

    workbook = load_workbook(
        file_path,
        read_only=True,
        data_only=True
    )

    print(f"Abas disponíveis: {workbook.sheetnames}")

    # 4. Inspeção das abas

    for sheet in workbook.worksheets:

        print("\n" + "-" * 60)

        print(f"Aba: {sheet.title}")
        print(f"Total de linhas: {sheet.max_row}")
        print(f"Total de colunas: {sheet.max_column}")

        # 5. Identificação do cabeçalho

        headers = next(
            sheet.iter_rows(
                min_row=1,
                max_row=1,
                values_only=True
            )
        )

        print("\nColunas identificadas:")

        for position, header in enumerate(headers, start=1):

            print(f"{position}. {header}")

        # 6. Amostra dos registros

        print("\nPrimeiros três registros:")

        for row in sheet.iter_rows(
            min_row=2,
            max_row=4,
            values_only=True
        ):

            print(row)

    # 7. Encerramento da leitura

    workbook.close()

print("\nInspeção concluída!")