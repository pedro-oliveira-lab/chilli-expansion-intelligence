import unittest

from uuid import UUID

from identifiers import (
    generate_location_key,
    generate_record_signature,
    generate_id
)


class TestIdentifiers(unittest.TestCase):

    def test_location_key_expected_value(self):
        self.assertEqual(
            generate_location_key(
                "Shopping Exemplo QQ", "Campinas", "SP"
            ),
            "shopping_exemplo_campinas_sp"
        )

    def test_same_location_different_formats(self):
        self.assertEqual(
            generate_location_key(
                "Shopping Exemplo QQ", "Campinas", "SP"
            ),
            generate_location_key(
                "Shopping Exemplo LJ", "Campinas", "SP"
            )
        )

    def test_location_distinguishes_city_and_state(self):
        original = generate_location_key(
            "Shopping Exemplo QQ", "Campinas", "SP"
        )

        for city, state in [
            ("Santos", "SP"),
            ("Campinas", "MG")
        ]:
            with self.subTest(city=city, state=state):
                self.assertNotEqual(
                    original,
                    generate_location_key(
                        "Shopping Exemplo QQ", city, state
                    )
                )

    def test_location_normalization(self):
        self.assertEqual(
            generate_location_key(
                "Shopping Pátio QQ", "São Paulo", "SP"
            ),
            generate_location_key(
                "SHOPPING PATIO QQ", "SAO PAULO", "sp"
            )
        )

    def test_signature_distinguishes_formats(self):
        kiosk = generate_record_signature(
            "Shopping Exemplo", "Campinas", "SP", "Quiosque"
        )

        store = generate_record_signature(
            "Shopping Exemplo", "Campinas", "SP", "Loja"
        )

        self.assertNotEqual(kiosk, store)

    def test_signature_consistency(self):
        original = generate_record_signature(
            "Shopping Exemplo QQ", "Campinas", "SP"
        )

        self.assertEqual(
            original,
            generate_record_signature(
                "Shopping Exemplo QQ", "Campinas", "SP"
            )
        )

        self.assertNotEqual(
            original,
            generate_record_signature(
                "Shopping Exemplo QQ", "Santos", "SP"
            )
        )

    def test_signature_format_compatibility(self):
        legacy = generate_record_signature(
            "Shopping Exemplo QQ", "Campinas", "SP"
        )

        explicit = generate_record_signature(
            "Shopping Exemplo", "Campinas", "SP", "Quiosque"
        )

        self.assertEqual(legacy, explicit)

        for value in [None, "", "   "]:
            with self.subTest(value=value):
                self.assertEqual(
                    legacy,
                    generate_record_signature(
                        "Shopping Exemplo QQ",
                        "Campinas",
                        "SP",
                        value
                    )
                )

        unknown = generate_record_signature(
            "Shopping Exemplo", "Campinas", "SP",
            "Não identificado"
        )

        self.assertTrue(
            unknown.endswith("|nao_identificado")
        )

    def test_generate_uuid4(self):
        first = generate_id()
        second = generate_id()

        self.assertIsInstance(first, str)
        self.assertIsInstance(second, str)
        self.assertEqual(UUID(first).version, 4)
        self.assertEqual(UUID(second).version, 4)
        self.assertNotEqual(first, second)


if __name__ == "__main__":
    unittest.main()