import unicodedata


# 1. Classificação do formato comercial

def classify_format(name):

    parts = name.split()

    if not parts:

        return "Não identificado"

    suffix = parts[-1].upper()

    if suffix in ["QQ", "QSQ"]:

        return "Quiosque"

    if suffix in ["LJ", "LJR"]:

        return "Loja"

    return "Não identificado"


# 2. Normalização textual

def normalize_text(text):

    normalized = unicodedata.normalize(
        "NFD", text
    )

    normalized = "".join(
        char for char in normalized
        if not unicodedata.combining(char)
    )

    return normalized.lower()


# 3. Extração do nome da localização

def extract_location_name(name):

    parts = name.split()

    if len(parts) > 1:

        suffix = parts[-1].upper()

        if suffix in ["QQ", "QSQ", "LJ", "LJR"]:

            return " ".join(parts[:-1])

    return name


# 4. Referência das unidades federativas

STATE_NAMES = {
    "AC": "Acre",
    "AL": "Alagoas",
    "AP": "Amapá",
    "AM": "Amazonas",
    "BA": "Bahia",
    "CE": "Ceará",
    "DF": "Distrito Federal",
    "ES": "Espírito Santo",
    "GO": "Goiás",
    "MA": "Maranhão",
    "MT": "Mato Grosso",
    "MS": "Mato Grosso do Sul",
    "MG": "Minas Gerais",
    "PA": "Pará",
    "PB": "Paraíba",
    "PR": "Paraná",
    "PE": "Pernambuco",
    "PI": "Piauí",
    "RJ": "Rio de Janeiro",
    "RN": "Rio Grande do Norte",
    "RS": "Rio Grande do Sul",
    "RO": "Rondônia",
    "RR": "Roraima",
    "SC": "Santa Catarina",
    "SP": "São Paulo",
    "SE": "Sergipe",
    "TO": "Tocantins"
}


# 5. Normalização das unidades federativas

def normalize_state(state):

    if not isinstance(state, str):

        return None

    cleaned_state = " ".join(state.split())

    if not cleaned_state:

        return None

    state_code = cleaned_state.upper()

    if state_code in STATE_NAMES:

        return state_code

    normalized_state = normalize_text(
        cleaned_state
    )

    for code, name in STATE_NAMES.items():

        if normalize_text(name) == normalized_state:

            return code

    return None