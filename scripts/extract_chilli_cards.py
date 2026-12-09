import json
from pathlib import Path
from bs4 import BeautifulSoup

from identifiers import (
    generate_location_key,
    generate_record_signature
)

from validation import audit_duplicates


# 1. Configuração dos caminhos

input_path = Path(
    "data/raw/chilli_beans/sample_cards.html"
)

output_path = Path(
    "data/processed/chilli_beans/sample_extracted.json"
)


# 2. Leitura do HTML

html = input_path.read_text(encoding="utf-8")

soup = BeautifulSoup(html, "html.parser")

cards = soup.select("article.ns-lj")

if not cards:

    raise ValueError(
        "Nenhum cartão comercial encontrado."
    )


print("\n--- EXTRAÇÃO COMERCIAL ---")

print("Cartões encontrados:", len(cards))


# 3. Extração dos registros

records = []

rejected_records = []


for index, card in enumerate(cards, start=1):

    name_element = card.select_one("h2")

    tag_element = card.select_one(".ns-lj__tag")

    address_element = card.select_one("p")

    if name_element is None or tag_element is None:

        rejected_records.append({
            "card_index": index,
            "reason": "Elemento obrigatório ausente"
        })

        continue

    name = name_element.get_text(strip=True)

    tag = tag_element.get_text(strip=True)

    if "·" in tag:

        unit_format, location = tag.split("·", 1)

        unit_format = unit_format.strip()

    else:

        unit_format = "Não identificado"

        location = tag

    if unit_format not in [
        "Loja",
        "Quiosque",
        "Não identificado"
    ]:

        unit_format = "Não identificado"

    if "–" not in location:

        rejected_records.append({
            "card_index": index,
            "reason": "Localização fora do padrão"
        })

        continue

    city, state = location.rsplit("–", 1)

    city = city.strip()

    state = state.strip().upper()

    if not name or not city or not state:

        rejected_records.append({
            "card_index": index,
            "reason": "Informação obrigatória vazia"
        })

        continue

    address_raw = None

    if address_element is not None:

        address_lines = address_element.get_text(
            separator="\n",
            strip=True
        ).splitlines()

        if address_lines:

            address_raw = address_lines[0]

    record = {
        "card_index": index,
        "name": name,
        "format": unit_format,
        "city": city,
        "state": state,
        "address_raw": address_raw,
        "location_key": generate_location_key(
            name, city, state
        ),
        "record_signature": generate_record_signature(
            name, city, state, unit_format
        ),
        "is_simulated": True
    }

    records.append(record)


# 4. Auditoria dos registros

audit = audit_duplicates(records)

print("\n--- AUDITORIA ---")

print("Cartões encontrados:", len(cards))

print("Registros extraídos:", len(records))

print("Registros rejeitados:", len(rejected_records))

print(
    "Assinaturas distintas:",
    audit["unique_signatures"]
)

print(
    "Possíveis duplicidades:",
    len(audit["possible_duplicates"])
)


# 5. Validação da extração

checks = {
    "Todos os cartões contabilizados":
        len(records) + len(rejected_records)
        == len(cards),

    "Existência de registros extraídos":
        len(records) > 0,

    "Ausência de registros rejeitados":
        len(rejected_records) == 0,

    "Ausência de possíveis duplicidades":
        len(audit["possible_duplicates"]) == 0
}


print("\n--- VALIDAÇÕES ---")

for description, passed in checks.items():

    status = "OK" if passed else "FALHA"

    print(f"{description}: {status}")


if not all(checks.values()):

    print("\nRegistros rejeitados:")

    print(rejected_records)

    raise ValueError(
        "Extração requer investigação."
    )


# 6. Exportação JSON

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

with open(
    output_path,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        records,
        file,
        indent=4,
        ensure_ascii=False
    )


print("\n--- EXPORTAÇÃO ---")

print("Arquivo salvo:", output_path)

print("\nExtração concluída com sucesso!")