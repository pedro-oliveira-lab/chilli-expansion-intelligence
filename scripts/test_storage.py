
import os

from tempfile import TemporaryDirectory

from storage import (
    load_registry,
    save_registry
)

from identifiers import generate_id


with TemporaryDirectory() as temp_dir:

    test_path = os.path.join(
        temp_dir,
        "test_registry.json"
    )

    # ==========================================
    # 1. TESTE DE ARQUIVO INEXISTENTE
    # ==========================================

    assert not os.path.exists(test_path)

    assert load_registry(test_path) == {}

    print("Teste de arquivo inexistente aprovado!")


    # ==========================================
    # 2. TESTE DE SALVAMENTO
    # ==========================================

    original_id = generate_id()

    registry = {
        "shopping_exemplo_campinas_sp": original_id
    }

    save_registry(test_path, registry)

    assert os.path.exists(test_path)

    print("Teste de salvamento aprovado!")


    # ==========================================
    # 3. TESTE DE RECUPERAÇÃO
    # ==========================================

    recovered_registry = load_registry(test_path)

    assert recovered_registry == registry

    assert (
        recovered_registry["shopping_exemplo_campinas_sp"]
        == original_id
    )

    print("Teste de recuperação aprovado!")


    # ==========================================
    # 4. TESTE DE ATUALIZAÇÃO DO HISTÓRICO
    # ==========================================

    new_id = generate_id()

    recovered_registry["shopping_brasil_santos_sp"] = new_id

    save_registry(test_path, recovered_registry)

    updated_registry = load_registry(test_path)

    assert len(updated_registry) == 2

    assert (
        updated_registry["shopping_exemplo_campinas_sp"]
        == original_id
    )

    assert (
        updated_registry["shopping_brasil_santos_sp"]
        == new_id
    )

    print("Teste de atualização aprovado!")


# ==========================================
# 5. TESTE DE LIMPEZA AUTOMÁTICA
# ==========================================

assert not os.path.exists(temp_dir)

print("Teste de limpeza automática aprovado!")

print("\nTodos os testes de armazenamento foram aprovados!")
