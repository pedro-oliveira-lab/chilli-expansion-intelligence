
from normalization import (
    classify_format,
    normalize_text,
    extract_location_name
)


# ==========================================
# 1. TESTES DE CLASSIFICAÇÃO COMERCIAL
# ==========================================

assert classify_format("Shopping Exemplo QQ") == "Quiosque"
assert classify_format("Shopping Central QSQ") == "Quiosque"
assert classify_format("Shopping Exemplo LJ") == "Loja"
assert classify_format("Shopping Pimenta LJR") == "Loja"
assert classify_format("Shopping das Flores") == "Não identificado"
assert classify_format("") == "Não identificado"

print("Testes de classificação aprovados!")


# ==========================================
# 2. TESTES DE NORMALIZAÇÃO
# ==========================================

assert normalize_text("São Paulo") == "sao paulo"
assert normalize_text("SÃO PAULO") == "sao paulo"
assert normalize_text("Brasília") == "brasilia"
assert normalize_text("Shopping Pátio") == "shopping patio"

print("Testes de normalização aprovados!")


# ==========================================
# 3. TESTES DE EXTRAÇÃO DO LOCAL COMERCIAL
# ==========================================

assert extract_location_name("Shopping Exemplo QQ") == "Shopping Exemplo"
assert extract_location_name("Shopping Exemplo LJ") == "Shopping Exemplo"
assert extract_location_name("Shopping das Flores") == "Shopping das Flores"

print("Testes de extração aprovados!")


# ==========================================
# 4. RESULTADO FINAL
# ==========================================

print("\nTodos os testes de normalização foram aprovados!")
