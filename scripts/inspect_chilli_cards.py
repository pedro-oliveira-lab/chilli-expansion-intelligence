from pathlib import Path
from bs4 import BeautifulSoup


HTML_PATH = Path(
    "data/raw/chilli_beans/sample_cards.html"
)


print("\n--- INSPEÇÃO DOS CARTÕES COMERCIAIS ---")


html = HTML_PATH.read_text(encoding="utf-8")

soup = BeautifulSoup(html, "html.parser")

cards = soup.select("article.ns-lj")


print(f"Cartões encontrados: {len(cards)}")


for index, card in enumerate(cards, start=1):

    name_element = card.select_one("h2")

    tag_element = card.select_one(".ns-lj__tag")

    address_element = card.select_one("p")

    name = name_element.get_text(strip=True)

    tag = tag_element.get_text(strip=True)

    address_lines = address_element.get_text(
        separator="\n",
        strip=True
    ).splitlines()

    if "·" in tag:

        unit_format, location = tag.split("·", 1)

        unit_format = unit_format.strip()

    else:

        unit_format = "Não identificado"

        location = tag

    city, state = location.rsplit("–", 1)

    record = {
        "name": name,
        "format": unit_format,
        "city": city.strip(),
        "state": state.strip(),
        "address_raw": address_lines[0]
    }

    print(f"\n--- CARTÃO {index} ---")

    print(record)


print("\nInspeção concluída!")