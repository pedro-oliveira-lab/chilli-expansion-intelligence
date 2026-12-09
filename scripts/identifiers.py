import uuid

from normalization import (
    normalize_text,
    extract_location_name,
    classify_format
)


def generate_location_key(name, city, state):

    location_name = extract_location_name(name)

    normalized_name = normalize_text(location_name)
    normalized_city = normalize_text(city)
    normalized_state = normalize_text(state)

    key = f"{normalized_name}_{normalized_city}_{normalized_state}"

    return key.replace(" ", "_")


def generate_record_signature(
    name,
    city,
    state,
    unit_format=None
):

    location_key = generate_location_key(
        name, city, state
    )

    location_name = extract_location_name(name)

    normalized_name = normalize_text(location_name)
    normalized_name = normalized_name.replace(" ", "_")

    if not unit_format or not unit_format.strip():

        unit_format = classify_format(name)

    normalized_format = normalize_text(
        unit_format.strip()
    )

    normalized_format = normalized_format.replace(
        " ", "_"
    )

    return (
        f"{location_key}|"
        f"{normalized_name}|"
        f"{normalized_format}"
    )


def generate_id():

    return str(uuid.uuid4())