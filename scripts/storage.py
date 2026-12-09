
import json
import os


def load_registry(path):

    if os.path.exists(path):

        with open(path, "r", encoding="utf-8") as file:
            registry = json.load(file)

        return registry

    else:
        return {}


def save_registry(path, registry):

    with open(path, "w", encoding="utf-8") as file:

        json.dump(
            registry,
            file,
            indent=4,
            ensure_ascii=False
        )
