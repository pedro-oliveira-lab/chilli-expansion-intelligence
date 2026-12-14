import unittest

from normalization import (
    classify_format,
    normalize_text,
    extract_location_name,
    normalize_state,
    STATE_NAMES
)


class TestNormalization(unittest.TestCase):

    def test_classify_commercial_formats(self):
        cases = [
            ("Shopping Exemplo QQ", "Quiosque"),
            ("Shopping Central QSQ", "Quiosque"),
            ("Shopping Exemplo LJ", "Loja"),
            ("Shopping Pimenta LJR", "Loja"),
            ("Shopping Exemplo qq", "Quiosque"),
            ("Shopping Exemplo ljr", "Loja"),
            ("Shopping das Flores", "Não identificado"),
            ("Shopping QQ Central", "Não identificado"),
            ("", "Não identificado"),
            ("   ", "Não identificado")
        ]

        for name, expected in cases:
            with self.subTest(name=name):
                self.assertEqual(
                    classify_format(name),
                    expected
                )

    def test_normalize_text(self):
        cases = [
            ("São Paulo", "sao paulo"),
            ("SÃO PAULO", "sao paulo"),
            ("Brasília", "brasilia"),
            ("Shopping Pátio", "shopping patio"),
            ("Açúcar", "acucar"),
            ("", "")
        ]

        for original, expected in cases:
            with self.subTest(original=original):
                self.assertEqual(
                    normalize_text(original),
                    expected
                )

    def test_extract_location_name(self):
        cases = [
            ("Shopping Exemplo QQ", "Shopping Exemplo"),
            ("Shopping Exemplo QSQ", "Shopping Exemplo"),
            ("Shopping Exemplo LJ", "Shopping Exemplo"),
            ("Shopping Exemplo LJR", "Shopping Exemplo"),
            ("Shopping Exemplo qq", "Shopping Exemplo"),
            ("Shopping das Flores", "Shopping das Flores"),
            ("Shopping QQ Central", "Shopping QQ Central"),
            ("QQ", "QQ"),
            ("", "")
        ]

        for original, expected in cases:
            with self.subTest(original=original):
                self.assertEqual(
                    extract_location_name(original),
                    expected
                )

    def test_normalize_all_federative_units(self):
        expected_codes = set(
            "AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB "
            "PR PE PI RJ RN RS RO RR SC SP SE TO".split()
        )

        self.assertEqual(set(STATE_NAMES), expected_codes)
        self.assertEqual(len(STATE_NAMES), 27)

        for code, name in STATE_NAMES.items():
            with self.subTest(code=code, name=name):
                self.assertEqual(normalize_state(code), code)
                self.assertEqual(normalize_state(name), code)
                self.assertEqual(
                    normalize_state(code.lower()), code
                )

    def test_normalize_state_variations(self):
        cases = [
            ("São Paulo", "SP"),
            ("SAO PAULO", "SP"),
            ("  sp  ", "SP"),
            ("Minas   Gerais", "MG"),
            ("Distrito Federal", "DF"),
            ("ESPIRITO SANTO", "ES"),
            ("Pará", "PA"),
            ("Mato Grosso do Sul", "MS")
        ]

        for original, expected in cases:
            with self.subTest(original=original):
                self.assertEqual(
                    normalize_state(original),
                    expected
                )

    def test_reject_invalid_states(self):
        for value in [
            None, 123, "", "   ", "XX",
            "Estado inexistente", [], {}
        ]:
            with self.subTest(value=value):
                self.assertIsNone(normalize_state(value))


if __name__ == "__main__":
    unittest.main()