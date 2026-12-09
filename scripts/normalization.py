
import unicodedata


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


def normalize_text(text):

    normalized = unicodedata.normalize("NFD", text)

    clean_text = ""

    for char in normalized:
        if not unicodedata.combining(char):
            clean_text += char

    return clean_text.lower()


def extract_location_name(name):

    parts = name.split()

    suffixes = ["QQ", "QSQ", "LJ", "LJR"]

    if len(parts) > 1:
        if parts[-1].upper() in suffixes:
            return " ".join(parts[:-1])

    return name
