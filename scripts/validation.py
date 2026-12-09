from identifiers import (
    generate_location_key,
    generate_record_signature
)


def group_locations(stores):

    grouped_locations = {}

    for store in stores:

        key = generate_location_key(
            store["name"],
            store["city"],
            store["state"]
        )

        if key not in grouped_locations:
            grouped_locations[key] = []

        grouped_locations[key].append(store)

    return grouped_locations


def audit_duplicates(stores):

    seen_signatures = set()

    possible_duplicates = []

    for store in stores:

        signature = generate_record_signature(
            store["name"],
            store["city"],
            store["state"],
            store.get("format")
        )

        if signature in seen_signatures:

            possible_duplicates.append(store)

        else:

            seen_signatures.add(signature)

    return {
        "total_records": len(stores),
        "unique_signatures": len(seen_signatures),
        "possible_duplicates": possible_duplicates
    }