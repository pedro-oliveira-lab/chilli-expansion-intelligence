import unittest

from copy import deepcopy

from validation import (
    group_locations,
    audit_duplicates
)


class TestValidation(unittest.TestCase):

    def setUp(self):
        self.stores = [
            {
                "name": "Shopping Exemplo QQ",
                "city": "Campinas",
                "state": "SP"
            },
            {
                "name": "Shopping Exemplo LJ",
                "city": "Campinas",
                "state": "SP"
            },
            {
                "name": "Shopping Central QSQ",
                "city": "Belo Horizonte",
                "state": "MG"
            }
        ]

    def test_group_locations(self):
        groups = group_locations(self.stores)

        self.assertEqual(len(groups), 2)

        self.assertIn(
            "shopping_exemplo_campinas_sp",
            groups
        )

        self.assertEqual(
            len(groups["shopping_exemplo_campinas_sp"]),
            2
        )

        self.assertEqual(
            len(
                groups[
                    "shopping_central_belo_horizonte_mg"
                ]
            ),
            1
        )

    def test_audit_without_duplicates(self):
        result = audit_duplicates(self.stores)

        self.assertEqual(result["total_records"], 3)
        self.assertEqual(result["unique_signatures"], 3)
        self.assertEqual(result["possible_duplicates"], [])

    def test_audit_with_duplicates(self):
        duplicate = self.stores[0].copy()

        records = self.stores + [duplicate]

        result = audit_duplicates(records)

        self.assertEqual(result["total_records"], 4)
        self.assertEqual(result["unique_signatures"], 3)

        self.assertEqual(
            result["possible_duplicates"],
            [duplicate]
        )

    def test_explicit_commercial_formats(self):
        records = [
            {
                "name": "Shopping Exemplo",
                "city": "Campinas",
                "state": "SP",
                "format": "Quiosque"
            },
            {
                "name": "Shopping Exemplo",
                "city": "Campinas",
                "state": "SP",
                "format": "Loja"
            },
            {
                "name": "Shopping Teste",
                "city": "Manaus",
                "state": "AM",
                "format": "Não identificado"
            }
        ]

        groups = group_locations(records)

        self.assertEqual(len(groups), 2)

        original = audit_duplicates(records)

        self.assertEqual(original["total_records"], 3)
        self.assertEqual(original["unique_signatures"], 3)
        self.assertEqual(original["possible_duplicates"], [])

        duplicate = records[0].copy()

        repeated = audit_duplicates(
            records + [duplicate]
        )

        self.assertEqual(repeated["total_records"], 4)
        self.assertEqual(repeated["unique_signatures"], 3)

        self.assertEqual(
            repeated["possible_duplicates"],
            [duplicate]
        )

    def test_empty_input_and_record_preservation(self):
        self.assertEqual(group_locations([]), {})

        self.assertEqual(
            audit_duplicates([]),
            {
                "total_records": 0,
                "unique_signatures": 0,
                "possible_duplicates": []
            }
        )

        original = deepcopy(self.stores)

        records = self.stores + [
            self.stores[0].copy()
        ]

        original_records = deepcopy(records)

        group_locations(records)
        audit_duplicates(records)

        self.assertEqual(self.stores, original)
        self.assertEqual(records, original_records)

        self.assertEqual(len(self.stores), 3)
        self.assertEqual(len(records), 4)


if __name__ == "__main__":
    unittest.main()