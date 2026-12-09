import csv

from integrate_ibge_income import enriched_data

# 1. Caminho do arquivo final

output_path = "data/processed/ibge_enriched.csv"

# 2. Validação antes do armazenamento

if not enriched_data:
    raise ValueError("A base enriquecida está vazia.")

unique_codes = {
    record["ibge_code"]
    for record in enriched_data
}

if len(unique_codes) != len(enriched_data):
    raise ValueError("Existem municípios duplicados.")

# 3. Identificação das colunas

fieldnames = list(enriched_data[0].keys())

# 4. Armazenamento da base enriquecida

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
    writer.writerows(enriched_data)

# 5. Confirmação

print("\n--- ARMAZENAMENTO DA BASE ENRIQUECIDA ---")

print(f"Arquivo: {output_path}")
print(f"Registros armazenados: {len(enriched_data)}")
print(f"Total de colunas: {len(fieldnames)}")

print("\nArmazenamento concluído com sucesso!")