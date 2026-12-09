
from validation import (
    group_locations,
    audit_duplicates
)


# ==========================================
# 1. BASE DE DADOS FICTÍCIA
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
    }
]


# ==========================================
# 2. TESTES DE AGRUPAMENTO
# ==========================================

groups = group_locations(stores)

assert len(groups) == 2

assert "shopping_exemplo_campinas_sp" in groups

assert len(groups["shopping_exemplo_campinas_sp"]) == 2

assert len(groups["shopping_central_belo_horizonte_mg"]) == 1

print("Testes de agrupamento aprovados!")


# ==========================================
# 3. TESTES SEM DUPLICIDADES
# ==========================================

result = audit_duplicates(stores)

assert result["total_records"] == 3

assert result["unique_signatures"] == 3

assert len(result["possible_duplicates"]) == 0

print("Testes sem duplicidades aprovados!")


# ==========================================
# 4. TESTES COM DUPLICIDADES
# ==========================================

test_stores = stores.copy()

test_stores.append({
    "name": "Shopping Exemplo QQ",
    "city": "Campinas",
    "state": "SP"
})

result = audit_duplicates(test_stores)

assert result["total_records"] == 4

assert result["unique_signatures"] == 3

assert len(result["possible_duplicates"]) == 1

assert (
    result["possible_duplicates"][0]["name"]
    == "Shopping Exemplo QQ"
)

print("Testes com duplicidades aprovados!")


# ==========================================
# 5. TESTES COM BASE VAZIA
# ==========================================

empty_groups = group_locations([])

empty_result = audit_duplicates([])

assert empty_groups == {}

assert empty_result["total_records"] == 0

assert empty_result["unique_signatures"] == 0

assert empty_result["possible_duplicates"] == []

print("Testes com base vazia aprovados!")


# ==========================================
# 6. PRESERVAÇÃO DOS REGISTROS
# ==========================================

assert len(stores) == 3

assert len(test_stores) == 4

print("Testes de preservação aprovados!")


# ==========================================
# 7. RESULTADO FINAL
# ==========================================

print("\nTodos os testes de validação foram aprovados!")
