import unittest

from pathlib import Path
from tempfile import TemporaryDirectory

from storage import (
    load_registry,
    save_registry
)

from identifiers import generate_id


class TestStorage(unittest.TestCase):

    def test_missing_registry(self):
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "registry.json"

            self.assertFalse(path.exists())
            self.assertEqual(load_registry(path), {})
            self.assertFalse(path.exists())

        self.assertFalse(Path(temp_dir).exists())

    def test_save_and_load_registry(self):
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "registry.json"

            original = {
                "Shopping Pátio": generate_id(),
                "São Paulo": generate_id()
            }

            save_registry(path, original)

            self.assertTrue(path.is_file())
            self.assertEqual(
                load_registry(path),
                original
            )

            content = path.read_text(encoding="utf-8")

            self.assertIn("Shopping Pátio", content)
            self.assertIn("São Paulo", content)

        self.assertFalse(Path(temp_dir).exists())

    def test_update_registry_preserves_history(self):
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "registry.json"

            original_id = generate_id()

            original = {
                "shopping_exemplo_campinas_sp": original_id
            }

            save_registry(path, original)

            recovered = load_registry(path)

            new_id = generate_id()

            recovered["shopping_brasil_santos_sp"] = new_id

            save_registry(path, recovered)

            updated = load_registry(path)

            self.assertEqual(len(updated), 2)

            self.assertEqual(
                updated["shopping_exemplo_campinas_sp"],
                original_id
            )

            self.assertEqual(
                updated["shopping_brasil_santos_sp"],
                new_id
            )

        self.assertFalse(Path(temp_dir).exists())


if __name__ == "__main__":
    unittest.main()