import requests
import json
import csv
import os

from datetime import date

# Fonte: SRC-001 — IBGE Localidades
url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"

# Data da coleta
collection_date = date.today().isoformat()

# Criar diretórios de armazenamento
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# Realizar a requisição
response = requests.get(url, timeout=30)

print(f"Status HTTP: {response.status_code}")

response.raise_for_status()

municipalities = response.json()

# Salvar os dados brutos
raw_path = f"data/raw/ibge_localities_{collection_date}.json"

with open(raw_path, "w", encoding="utf-8") as file:
    json.dump(
        municipalities,
        file,
        indent=4,
        ensure_ascii=False
    )

print(f"Dados brutos salvos: {raw_path}")

# Criar a base territorial
territorial_base = []

for municipality in municipalities:

    immediate_region = municipality["regiao-imediata"]
    intermediate_region = immediate_region["regiao-intermediaria"]
    state = intermediate_region["UF"]
    region = state["regiao"]

    territorial_data = {
        "ibge_code": municipality["id"],
        "city": municipality["nome"],
        "state": state["sigla"],
        "state_name": state["nome"],
        "region": region["nome"],
        "immediate_region": immediate_region["nome"],
        "intermediate_region": intermediate_region["nome"]
    }

    territorial_base.append(territorial_data)

# Estruturas para validação
municipal_codes = set()
states = set()
regions = set()

duplicate_codes = []
invalid_codes = []
empty_fields = []

# Validar a base territorial
for municipality in territorial_base:

    code = municipality["ibge_code"]

    if code in municipal_codes:
        duplicate_codes.append(code)

    municipal_codes.add(code)

    if len(str(code)) != 7 or not str(code).isdigit():
        invalid_codes.append(code)

    for key, value in municipality.items():

        if value is None or str(value).strip() == "":
            empty_fields.append({
                "ibge_code": code,
                "field": key
            })

    states.add(municipality["state"])
    regions.add(municipality["region"])

# Exibir auditoria
print("\n--- AUDITORIA TERRITORIAL ---")
print(f"Registros recebidos: {len(municipalities)}")
print(f"Registros processados: {len(territorial_base)}")
print(f"Códigos únicos: {len(municipal_codes)}")
print(f"Códigos duplicados: {len(duplicate_codes)}")
print(f"Códigos inválidos: {len(invalid_codes)}")
print(f"Campos vazios: {len(empty_fields)}")
print(f"Unidades federativas: {len(states)}")
print(f"Regiões brasileiras: {len(regions)}")

# Verificar se a base pode ser salva
if (
    not territorial_base
    or duplicate_codes
    or invalid_codes
    or empty_fields
    or len(territorial_base) != len(municipalities)
    or len(states) != 27
    or len(regions) != 5
):
    print("\nInconsistências identificadas:")
    print(f"Duplicidades: {duplicate_codes}")
    print(f"Códigos inválidos: {invalid_codes}")
    print(f"Campos vazios: {empty_fields}")

    raise ValueError("Base territorial não aprovada.")

# Definir o arquivo tratado
processed_path = "data/processed/ibge_localities.csv"

# Salvar a base territorial em CSV
with open(
    processed_path,
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=territorial_base[0].keys()
    )

    writer.writeheader()
    writer.writerows(territorial_base)

print("\n--- ARMAZENAMENTO ---")
print(f"Base territorial salva: {processed_path}")
print("Processamento concluído com sucesso!")