
import unicodedata
import uuid
import json
import os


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
# 3. CLASSIFICAÇÃO COMERCIAL
# ==========================================

def classify_format(name):

    parts = name.split()

    if not parts:
        return "Não identificado"

    last_word = parts[-1].upper()

    if last_word in ["QQ", "QSQ"]:
        return "Quiosque"

    elif last_word in ["LJ", "LJR"]:
        return "Loja"

    else:
        return "Não identificado"


# ==========================================
# 4. NORMALIZAÇÃO DE TEXTOS
# ==========================================

def normalize_text(text):

    normalized = unicodedata.normalize("NFD", text)

    clean_text = ""

    for char in normalized:
        if not unicodedata.combining(char):
            clean_text += char

    return clean_text.lower()


# ==========================================
# 5. IDENTIFICAÇÃO DO LOCAL COMERCIAL
# ==========================================

def extract_location_name(name):

    parts = name.split()

    suffixes = ["QQ", "QSQ", "LJ", "LJR"]

    if len(parts) > 1:
        if parts[-1].upper() in suffixes:
            return " ".join(parts[:-1])

    return name


def generate_location_key(name, city, state):

    location_name = extract_location_name(name)

    normalized_name = normalize_text(location_name)
    normalized_city = normalize_text(city)
    normalized_state = normalize_text(state)

    key = f"{normalized_name}_{normalized_city}_{normalized_state}"

    return key.replace(" ", "_")


# ==========================================
# 6. ASSINATURA CADASTRAL
# ==========================================

def generate_record_signature(name, city, state):

    location_key = generate_location_key(
        name, city, state
    )

    normalized_name = normalize_text(name)
    normalized_name = normalized_name.replace(" ", "_")

    return f"{location_key}|{normalized_name}"


# ==========================================
# 7. GERAÇÃO DE IDENTIFICADORES
# ==========================================

def generate_id():

    return str(uuid.uuid4())


# ==========================================
# 8. RECUPERAÇÃO DO HISTÓRICO
# ==========================================

if os.path.exists(registry_path):

    with open(registry_path, "r", encoding="utf-8") as file:
        location_registry = json.load(file)

    print("Registro histórico de localizações recuperado!")

else:

    location_registry = {}

    print("Novo registro de localizações iniciado!")


if os.path.exists(unit_registry_path):

    with open(unit_registry_path, "r", encoding="utf-8") as file:
        unit_registry = json.load(file)

    print("Registro histórico de operações recuperado!")

else:

    unit_registry = {}

    print("Novo registro de operações iniciado!")


# ==========================================
# 9. IDENTIFICADORES DE LOCALIZAÇÃO
# ==========================================

def get_or_create_location_id(key):

    if key in location_registry:
        return location_registry[key]

    else:

        new_id = generate_id()

        location_registry[key] = new_id

        return new_id


# ==========================================
# 10. IDENTIFICADORES DE OPERAÇÃO
# ==========================================

def get_or_create_unit_id(signature):

    if signature in unit_registry:
        return unit_registry[signature]

    else:

        new_id = generate_id()

        unit_registry[signature] = new_id

        return new_id


# ==========================================
# 11. AGRUPAMENTO DE LOCALIZAÇÕES
# ==========================================

grouped_locations = {}

for store in stores:

    key = generate_location_key(
        store["name"],
        store["city"],
        store["state"]
    )

    if key not in grouped_locations:
        grouped_locations[key] = []

    grouped_locations[key].append(store)


print("\n--- LOCALIZAÇÕES PARA INVESTIGAÇÃO ---")

for key, units in grouped_locations.items():

    if len(units) > 1:

        print(f"\nLocalização: {key}")
        print(f"Quantidade de registros: {len(units)}")

        for unit in units:
            print(unit["name"])


# ==========================================
# 12. AUDITORIA DE DUPLICIDADES
# ==========================================

test_stores = stores.copy()

test_stores.append({
    "name": "Shopping Exemplo QQ",
    "city": "Campinas",
    "state": "SP"
})

seen_signatures = set()
possible_duplicates = []

for store in test_stores:

    signature = generate_record_signature(
        store["name"],
        store["city"],
        store["state"]
    )

    if signature in seen_signatures:
        possible_duplicates.append(store)

    else:
        seen_signatures.add(signature)


print("\n--- AUDITORIA DE DUPLICIDADES ---")

print(f"Total de registros: {len(test_stores)}")
print(f"Assinaturas distintas: {len(seen_signatures)}")
print(f"Possíveis duplicados: {len(possible_duplicates)}")


# ==========================================
# 13. PROCESSAMENTO DOS REGISTROS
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
# 14. SIMULAÇÃO DE NOVA COLETA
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
# 15. SALVAMENTO DO HISTÓRICO
# ==========================================

with open(registry_path, "w", encoding="utf-8") as file:

    json.dump(
        location_registry,
        file,
        indent=4,
        ensure_ascii=False
    )


with open(unit_registry_path, "w", encoding="utf-8") as file:

    json.dump(
        unit_registry,
        file,
        indent=4,
        ensure_ascii=False
    )


# ==========================================
# 16. INDICADORES FINAIS
# ==========================================

print("\n--- RESUMO FINAL ---")

print(f"Registros da base original: {len(stores)}")
print(f"Localizações registradas: {len(location_registry)}")
print(f"Operações registradas: {len(unit_registry)}")

print("\nRegistros históricos salvos com sucesso!")
