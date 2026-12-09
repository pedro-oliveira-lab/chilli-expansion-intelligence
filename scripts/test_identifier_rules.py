
from uuid import UUID

from identifiers import (
    generate_location_key,
    generate_record_signature,
    generate_id
)


# ==========================================
# 1. TESTES DE CHAVES DE LOCALIZAÇÃO
# ==========================================

key_1 = generate_location_key(
    "Shopping Exemplo QQ", "Campinas", "SP"
)

key_2 = generate_location_key(
    "Shopping Exemplo LJ", "Campinas", "SP"
)

key_3 = generate_location_key(
    "Shopping Exemplo QQ", "Santos", "SP"
)

key_4 = generate_location_key(
    "Shopping Exemplo QQ", "Campinas", "MG"
)

assert key_1 == "shopping_exemplo_campinas_sp"
assert key_1 == key_2
assert key_1 != key_3
assert key_1 != key_4

assert generate_location_key(
    "Shopping Pátio QQ", "São Paulo", "SP"
) == generate_location_key(
    "SHOPPING PATIO QQ", "SAO PAULO", "sp"
)

print("Testes de localização aprovados!")


# ==========================================
# 2. TESTES DE ASSINATURAS CADASTRAIS
# ==========================================

signature_1 = generate_record_signature(
    "Shopping Exemplo QQ", "Campinas", "SP"
)

signature_2 = generate_record_signature(
    "Shopping Exemplo LJ", "Campinas", "SP"
)

signature_3 = generate_record_signature(
    "Shopping Exemplo QQ", "Campinas", "SP"
)

signature_4 = generate_record_signature(
    "Shopping Exemplo QQ", "Santos", "SP"
)

assert signature_1 != signature_2
assert signature_1 == signature_3
assert signature_1 != signature_4

print("Testes de assinaturas aprovados!")


# ==========================================
# 3. TESTES DE UUID
# ==========================================

id_1 = generate_id()
id_2 = generate_id()

assert isinstance(id_1, str)
assert UUID(id_1).version == 4
assert id_1 != id_2

print("Testes de UUID aprovados!")


# ==========================================
# 4. RESULTADO FINAL
# ==========================================

print("\nTodos os testes de identificação foram aprovados!")
