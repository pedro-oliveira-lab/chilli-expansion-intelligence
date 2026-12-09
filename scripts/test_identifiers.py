
import os

from normalization import classify_format

from identifiers import (
    generate_location_key,
    generate_record_signature,
    generate_id
)

from storage import (
    load_registry,
    save_registry
)

from validation import (
    group_locations,
    audit_duplicates
)


# ==========================================
# 1. CONFIGURAÇÕES
# ==========================================

registry_path = "data/processed/location_registry.json"
unit_registry_path = "data/processed/unit_registry.json"

os.makedirs("data/processed", exist_ok=True)


# ==========================================
# 2. BASE DE DADOS FICTÍCIA
# ==========================================

stores = [
    {
        "name": "Shopping Exemplo QQ",
        "city": "Campinas",
        "state": "SP"
    },
    {
        "name": "Shopping Exemplo LJ",
        "city": "Campinas",
        "state": "SP"
    },
    {
        "name": "Shopping Central QSQ",
        "city": "Belo Horizonte",
        "state": "MG"
    },
    {
        "name": "Shopping das Flores",
        "city": "Curitiba",
        "state": "PR"
    },
    {
        "name": "Shopping Pimenta LJR",
        "city": "Barueri",
        "state": "SP"
    }
]


# ==========================================
# 3. RECUPERAÇÃO DO HISTÓRICO
# ==========================================

location_registry = load_registry(registry_path)
unit_registry = load_registry(unit_registry_path)

print("Registros históricos carregados!")

print(f"Localizações recuperadas: {len(location_registry)}")
print(f"Operações recuperadas: {len(unit_registry)}")


# ==========================================
# 4. IDENTIFICADORES DE LOCALIZAÇÃO
# ==========================================

def get_or_create_location_id(key):

    if key in location_registry:
        return location_registry[key]

    else:
        new_id = generate_id()
        location_registry[key] = new_id
        return new_id


# ==========================================
# 5. IDENTIFICADORES DE OPERAÇÃO
# ==========================================

def get_or_create_unit_id(signature):

    if signature in unit_registry:
        return unit_registry[signature]

    else:
        new_id = generate_id()
        unit_registry[signature] = new_id
        return new_id


# ==========================================
# 6. AGRUPAMENTO DE LOCALIZAÇÕES
# ==========================================

grouped_locations = group_locations(stores)

print("\n--- LOCALIZAÇÕES PARA INVESTIGAÇÃO ---")

for key, units in grouped_locations.items():

    if len(units) > 1:

        print(f"\nLocalização: {key}")
        print(f"Quantidade de registros: {len(units)}")

        for unit in units:
            print(unit["name"])


# ==========================================
# 7. AUDITORIA DE DUPLICIDADES
# ==========================================

test_stores = stores.copy()

test_stores.append({
    "name": "Shopping Exemplo QQ",
    "city": "Campinas",
    "state": "SP"
})

audit_result = audit_duplicates(test_stores)

print("\n--- AUDITORIA DE DUPLICIDADES ---")

print(f'Total de registros: {audit_result["total_records"]}')

print(f'Assinaturas distintas: {audit_result["unique_signatures"]}')

print(
    f'Possíveis duplicados: '
    f'{len(audit_result["possible_duplicates"])}'
)


# ==========================================
# 8. PROCESSAMENTO DOS REGISTROS
# ==========================================

identified_stores = []

for store in stores:

    key = generate_location_key(
        store["name"],
        store["city"],
        store["state"]
    )

    signature = generate_record_signature(
        store["name"],
        store["city"],
        store["state"]
    )

    identified_store = {
        "name": store["name"],
        "city": store["city"],
        "state": store["state"],
        "format": classify_format(store["name"]),
        "location_key": key,
        "record_signature": signature,
        "location_id": get_or_create_location_id(key),
        "unit_id": get_or_create_unit_id(signature)
    }

    identified_stores.append(identified_store)


print("\n--- IDENTIFICAÇÃO DE OPERAÇÕES ---")

for store in identified_stores:

    print(f'\nNome: {store["name"]}')
    print(f'Formato: {store["format"]}')
    print(f'Location ID: {store["location_id"]}')
    print(f'Unit ID: {store["unit_id"]}')


# ==========================================
# 9. SIMULAÇÃO DE NOVA COLETA
# ==========================================

print("\n--- SIMULAÇÃO DE NOVA COLETA ---")

new_store = {
    "name": "Shopping Brasil QQ",
    "city": "Santos",
    "state": "SP"
}

new_key = generate_location_key(
    new_store["name"],
    new_store["city"],
    new_store["state"]
)

new_signature = generate_record_signature(
    new_store["name"],
    new_store["city"],
    new_store["state"]
)

new_location_id = get_or_create_location_id(new_key)
new_unit_id = get_or_create_unit_id(new_signature)

print(f"Nova localização: {new_key}")
print(f"Location ID: {new_location_id}")
print(f"Unit ID: {new_unit_id}")


# ==========================================
# 10. SALVAMENTO DO HISTÓRICO
# ==========================================

save_registry(registry_path, location_registry)

save_registry(unit_registry_path, unit_registry)


# ==========================================
# 11. INDICADORES FINAIS
# ==========================================

print("\n--- RESUMO FINAL ---")

print(f"Registros da base original: {len(stores)}")
print(f"Localizações registradas: {len(location_registry)}")
print(f"Operações registradas: {len(unit_registry)}")

print("\nRegistros históricos salvos com sucesso!")
