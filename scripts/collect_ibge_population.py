import requests
import json
import csv
import os

from datetime import date

# Fonte: SRC-002 — IBGE Estimativas da População
url = "https://apisidra.ibge.gov.br/values/t/6579/n6/all/v/9324/p/last?formato=json"

# Data da coleta
collection_date = date.today().isoformat()

# Criar diretórios de armazenamento
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# Realizar a requisição
response = requests.get(url, timeout=30)

print(f"Status HTTP: {response.status_code}")

response.raise_for_status()

population_data = response.json()

# Salvar dados brutos
raw_path = f"data/raw/ibge_population_{collection_date}.json"

with open(raw_path, "w", encoding="utf-8") as file:
    json.dump(
        population_data,
        file,
        indent=4,
        ensure_ascii=False
    )

print(f"Dados brutos salvos: {raw_path}")

# Separar o cabeçalho dos registros
header = population_data[0]
municipalities = population_data[1:]

# Criar a base populacional
population_base = []

for municipality in municipalities:

    population_record = {
        "ibge_code": int(municipality["D1C"]),
        "population": int(municipality["V"]),
        "reference_year": int(municipality["D3C"])
    }

    population_base.append(population_record)

# Estruturas para validação
municipal_codes = set()
reference_years = set()

duplicate_codes = []
invalid_codes = []
negative_population = []
zero_population = []

# Validar a base populacional
for municipality in population_base:

    code = municipality["ibge_code"]
    population = municipality["population"]
    year = municipality["reference_year"]

    if code in municipal_codes:
        duplicate_codes.append(code)

    municipal_codes.add(code)

    if len(str(code)) != 7 or not str(code).isdigit():
        invalid_codes.append(code)

    if population < 0:
        negative_population.append(code)

    if population == 0:
        zero_population.append(code)

    reference_years.add(year)

# Calcular a população total
total_population = sum(
    municipality["population"]
    for municipality in population_base
)

# Exibir auditoria
print("\n--- AUDITORIA POPULACIONAL ---")

print(f"Registros recebidos: {len(municipalities)}")
print(f"Registros processados: {len(population_base)}")
print(f"Códigos únicos: {len(municipal_codes)}")
print(f"Códigos duplicados: {len(duplicate_codes)}")
print(f"Códigos inválidos: {len(invalid_codes)}")
print(f"Populações negativas: {len(negative_population)}")
print(f"Populações iguais a zero: {len(zero_population)}")
print(f"Anos de referência: {sorted(reference_years)}")

print("\n--- INDICADOR POPULACIONAL ---")
print(f"População total: {total_population:,}")

# Verificar se a base pode ser salva
if (
    not population_base
    or duplicate_codes
    or invalid_codes
    or negative_population
    or zero_population
    or len(reference_years) != 1
    or len(population_base) != len(municipalities)
):
    print("\n--- INCONSISTÊNCIAS ---")
    print(f"Duplicidades: {duplicate_codes}")
    print(f"Códigos inválidos: {invalid_codes}")
    print(f"Populações negativas: {negative_population}")
    print(f"Populações iguais a zero: {zero_population}")

    raise ValueError("Base populacional não aprovada.")

# Definir o arquivo tratado
processed_path = "data/processed/ibge_population.csv"

# Salvar a base populacional em CSV
with open(
    processed_path,
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=population_base[0].keys()
    )

    writer.writeheader()
    writer.writerows(population_base)

print("\n--- ARMAZENAMENTO ---")
print(f"Base populacional salva: {processed_path}")
print("Processamento concluído com sucesso!")