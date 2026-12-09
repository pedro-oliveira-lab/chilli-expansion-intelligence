from identifiers import (
    generate_location_key,
    generate_record_signature
)

from validation import (
    group_locations,
    audit_duplicates
)


print("\n--- TESTES DE IDENTIFICAÇÃO COMERCIAL ---")


# 1. Base fictícia

stores = [
    {
        "name": "Shopping Exemplo",
        "city": "Campinas",
        "state": "SP",
        "format": "Quiosque"
    },
    {
        "name": "Shopping Exemplo",
        "city": "Campinas",
        "state": "SP",
        "format": "Loja"
    },
    {
        "name": "Shopping Teste",
        "city": "Manaus",
        "state": "AM",
        "format": "Não identificado"
    }
]


# 2. Geração das chaves de localização

location_keys = []

for store in stores:

    key = generate_location_key(
        store["name"],
        store["city"],
        store["state"]
    )

    location_keys.append(key)


# 3. Geração das assinaturas comerciais

signatures = []

for store in stores:

    signature = generate_record_signature(
        store["name"],
        store["city"],
        store["state"],
        store["format"]
    )

    signatures.append(signature)

    print(f"\nUnidade: {store['name']}")
    print(f"Formato: {store['format']}")
    print(f"Assinatura: {signature}")


# 4. Compatibilidade com a estrutura anterior

legacy_signature = generate_record_signature(
    "Shopping Exemplo QQ",
    "Campinas",
    "SP"
)


# 5. Agrupamento das localizações

grouped_locations = group_locations(stores)


# 6. Auditoria sem duplicidades

original_audit = audit_duplicates(stores)


# 7. Simulação de possível duplicidade

duplicate_stores = stores.copy()

duplicate_stores.append(stores[0].copy())

duplicate_audit = audit_duplicates(
    duplicate_stores
)


# 8. Verificações

checks = {
    "Mesma chave para loja e quiosque":
        location_keys[0] == location_keys[1],

    "Assinaturas diferentes por formato":
        signatures[0] != signatures[1],

    "Formato não identificado preservado":
        signatures[2].endswith("|nao_identificado"),

    "Compatibilidade com sufixos anteriores":
        legacy_signature == signatures[0],

    "Agrupamento correto das localizações":
        len(grouped_locations) == 2,

    "Auditoria de possíveis duplicidades":
        len(original_audit["possible_duplicates"]) == 0
        and len(duplicate_audit["possible_duplicates"]) == 1
}


print("\n--- RESULTADOS DOS TESTES ---")

for description, passed in checks.items():

    status = "OK" if passed else "FALHA"

    print(f"{description}: {status}")


if not all(checks.values()):

    raise ValueError(
        "Falha nos testes de identificação comercial."
    )


print("\nTodos os testes foram aprovados!")