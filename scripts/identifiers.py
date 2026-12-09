
import uuid

from normalization import (
    normalize_text,
    extract_location_name
)


def generate_location_key(name, city, state):

    location_name = extract_location_name(name)

    normalized_name = normalize_text(location_name)
    normalized_city = normalize_text(city)
    normalized_state = normalize_text(state)

    key = f"{normalized_name}_{normalized_city}_{normalized_state}"

    return key.replace(" ", "_")


def generate_record_signature(name, city, state):

    location_key = generate_location_key(
        name, city, state
    )

    normalized_name = normalize_text(name)
    normalized_name = normalized_name.replace(" ", "_")

    return f"{location_key}|{normalized_name}"


def generate_id():

    return str(uuid.uuid4())
