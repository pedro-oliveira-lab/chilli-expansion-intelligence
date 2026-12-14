import unittest

from collections import Counter
from copy import deepcopy

from build_commercial_indicators import (
    SNAPSHOT_DATE,
    COMMERCIAL_FIELDS,
    parse_population,
    calculate_percentage,
    aggregate_commercial_records,
    build_indicators,
    validate_format_percentages,
    validate_population_indicators
)


class TestCommercialIndicators(unittest.TestCase):

    def setUp(self):
        self.municipality = {
            "ibge_code": "SYN001",
            "city": "Vila Aurora",
            "state": "SP",
            "population": "200000"
        }

        self.valid_codes = {"SYN001", "SYN002"}

    def make_record(
        self,
        record_id="DEMO-001",
        code="SYN001",
        unit_format="Loja",
        snapshot_date=SNAPSHOT_DATE,
        match_status="matched"
    ):
        return {
            "snapshot_record_id": record_id,
            "snapshot_date": snapshot_date,
            "match_status": match_status,
            "ibge_code": code,
            "format": unit_format
        }

    def test_parse_valid_population(self):
        for value in ["200000", 200000, "1"]:
            with self.subTest(value=value):
                self.assertEqual(
                    parse_population(value),
                    int(value)
                )

    def test_parse_invalid_population(self):
        for value in [
            None, "", "abc", "100.5",
            "0", 0, "-100", -100
        ]:
            with self.subTest(value=value):
                self.assertIsNone(
                    parse_population(value)
                )

    def test_calculate_percentage(self):
        self.assertEqual(
            calculate_percentage(1, 4),
            25.0
        )

        self.assertEqual(
            calculate_percentage(1, 3),
            33.333333
        )

        self.assertEqual(
            calculate_percentage(0, 4),
            0.0
        )

        self.assertIsNone(
            calculate_percentage(0, 0)
        )

    def test_aggregate_by_municipality_and_format(self):
        records = [
            self.make_record("DEMO-001"),
            self.make_record("DEMO-002"),
            self.make_record(
                "DEMO-003",
                unit_format="Quiosque"
            ),
            self.make_record(
                "DEMO-004",
                unit_format="Não identificado"
            ),
            self.make_record(
                "DEMO-005",
                code="SYN002",
                unit_format="Quiosque"
            )
        ]

        original = deepcopy(records)

        result = aggregate_commercial_records(
            records,
            self.valid_codes
        )

        self.assertEqual(
            result["SYN001"],
            Counter({
                "Loja": 2,
                "Quiosque": 1,
                "Não identificado": 1
            })
        )

        self.assertEqual(
            result["SYN002"],
            Counter({"Quiosque": 1})
        )

        self.assertEqual(
            sum(
                sum(counts.values())
                for counts in result.values()
            ),
            5
        )

        self.assertEqual(records, original)

    def test_aggregate_empty_input(self):
        result = aggregate_commercial_records(
            [],
            self.valid_codes
        )

        self.assertEqual(result, {})

    def test_reject_incompatible_snapshot_date(self):
        record = self.make_record(
            snapshot_date="2000-01-01"
        )

        with self.assertRaisesRegex(
            ValueError,
            "Data incompatível"
        ):
            aggregate_commercial_records(
                [record],
                self.valid_codes
            )

    def test_reject_unmatched_record(self):
        record = self.make_record(
            match_status="unmatched"
        )

        with self.assertRaisesRegex(
            ValueError,
            "Registro não associado"
        ):
            aggregate_commercial_records(
                [record],
                self.valid_codes
            )

    def test_reject_invalid_municipal_code(self):
        record = self.make_record(
            code="SYN999"
        )

        with self.assertRaisesRegex(
            ValueError,
            "Código IBGE inválido"
        ):
            aggregate_commercial_records(
                [record],
                self.valid_codes
            )

    def test_reject_unexpected_format(self):
        record = self.make_record(
            unit_format="Formato inexistente"
        )

        with self.assertRaisesRegex(
            ValueError,
            "Formato comercial inesperado"
        ):
            aggregate_commercial_records(
                [record],
                self.valid_codes
            )

    def test_synthetic_snapshot_date(self):
        record = self.make_record(
            snapshot_date=None
        )

        result = aggregate_commercial_records(
            [record],
            self.valid_codes,
            expected_snapshot_date=None
        )

        self.assertEqual(
            result["SYN001"]["Loja"],
            1
        )

        indicators = build_indicators(
            self.municipality,
            result["SYN001"],
            snapshot_date=None
        )

        self.assertIsNone(
            indicators["commercial_snapshot_date"]
        )

        with self.assertRaisesRegex(
            ValueError,
            "Data incompatível"
        ):
            aggregate_commercial_records(
                [record],
                self.valid_codes
            )

    def test_build_commercial_indicators(self):
        counts = Counter({
            "Loja": 2,
            "Quiosque": 1,
            "Não identificado": 1
        })

        result = build_indicators(
            self.municipality,
            counts
        )

        self.assertEqual(
            result["commercial_snapshot_date"],
            SNAPSHOT_DATE
        )

        self.assertEqual(
            result["commercial_records"], 4
        )

        self.assertEqual(result["store_records"], 2)
        self.assertEqual(result["kiosk_records"], 1)

        self.assertEqual(
            result["unknown_format_records"], 1
        )

        self.assertIs(result["commercial_presence"], True)
        self.assertIs(result["store_presence"], True)
        self.assertIs(result["kiosk_presence"], True)

        self.assertEqual(result["store_share_pct"], 50.0)
        self.assertEqual(result["kiosk_share_pct"], 25.0)

        self.assertEqual(
            result["unknown_format_share_pct"], 25.0
        )

        self.assertEqual(
            result["commercial_records_per_100k"], 2.0
        )

        self.assertEqual(
            result["population_per_commercial_record"],
            50000.0
        )

    def test_municipality_without_records(self):
        result = build_indicators(
            self.municipality,
            Counter()
        )

        for field in [
            "commercial_records",
            "store_records",
            "kiosk_records",
            "unknown_format_records"
        ]:
            with self.subTest(field=field):
                self.assertEqual(result[field], 0)

        for field in [
            "commercial_presence",
            "store_presence",
            "kiosk_presence"
        ]:
            with self.subTest(field=field):
                self.assertIs(result[field], False)

        for field in [
            "store_share_pct",
            "kiosk_share_pct",
            "unknown_format_share_pct",
            "population_per_commercial_record"
        ]:
            with self.subTest(field=field):
                self.assertIsNone(result[field])

        self.assertEqual(
            result["commercial_records_per_100k"],
            0.0
        )

        self.assertTrue(
            validate_format_percentages(result)
        )

        self.assertTrue(
            validate_population_indicators(result)
        )

    def test_missing_or_invalid_population(self):
        for population in [None, "", "0", "-1", "abc"]:
            with self.subTest(population=population):
                municipality = {
                    **self.municipality,
                    "population": population
                }

                result = build_indicators(
                    municipality,
                    Counter({"Loja": 1})
                )

                self.assertEqual(
                    result["commercial_records"], 1
                )

                self.assertIs(
                    result["commercial_presence"], True
                )

                self.assertIs(
                    result["store_presence"], True
                )

                self.assertIs(
                    result["kiosk_presence"], False
                )

                self.assertEqual(
                    result["store_share_pct"], 100.0
                )

                self.assertIsNone(
                    result["commercial_records_per_100k"]
                )

                self.assertIsNone(
                    result["population_per_commercial_record"]
                )

                self.assertTrue(
                    validate_population_indicators(result)
                )

    def test_preserve_input_and_output_structure(self):
        municipality = deepcopy(self.municipality)
        counts = Counter({"Quiosque": 2})

        original_municipality = deepcopy(municipality)
        original_counts = counts.copy()

        result = build_indicators(
            municipality,
            counts
        )

        self.assertEqual(
            municipality,
            original_municipality
        )

        self.assertEqual(counts, original_counts)

        self.assertEqual(
            set(result),
            set(municipality) | set(COMMERCIAL_FIELDS)
        )

        self.assertEqual(len(COMMERCIAL_FIELDS), 13)

        for field, value in municipality.items():
            with self.subTest(field=field):
                self.assertEqual(result[field], value)

    def test_validate_format_percentages(self):
        result = build_indicators(
            self.municipality,
            Counter({
                "Loja": 1,
                "Quiosque": 1,
                "Não identificado": 1
            })
        )

        self.assertTrue(
            validate_format_percentages(result)
        )

        for value in [None, 50.0]:
            with self.subTest(value=value):
                incorrect = {
                    **result,
                    "store_share_pct": value
                }

                self.assertFalse(
                    validate_format_percentages(incorrect)
                )

        empty = build_indicators(
            self.municipality,
            Counter()
        )

        empty["store_share_pct"] = 0.0

        self.assertFalse(
            validate_format_percentages(empty)
        )

    def test_validate_population_indicators(self):
        result = build_indicators(
            self.municipality,
            Counter({"Loja": 2})
        )

        self.assertTrue(
            validate_population_indicators(result)
        )

        cases = [
            ("commercial_records_per_100k", None),
            ("commercial_records_per_100k", 99.0),
            ("population_per_commercial_record", None),
            ("population_per_commercial_record", 1.0)
        ]

        for field, value in cases:
            with self.subTest(field=field, value=value):
                incorrect = {
                    **result,
                    field: value
                }

                self.assertFalse(
                    validate_population_indicators(
                        incorrect
                    )
                )


if __name__ == "__main__":
    unittest.main()