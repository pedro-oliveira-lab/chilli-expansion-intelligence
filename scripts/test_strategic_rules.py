import unittest

from copy import deepcopy

from strategic_rules import (
    number,
    integer,
    boolean,
    at_least,
    below,
    classify_market
)


class TestStrategicRules(unittest.TestCase):

    def setUp(self):
        self.base = {
            "ibge_code": "SYN001",
            "city": "Vila Aurora",
            "state": "SP",
            "commercial_records": 0,
            "store_records": 0,
            "kiosk_records": 0,
            "unknown_format_records": 0,
            "population": 200000,
            "clothing_footwear_attraction_index": 120000,
            "commercial_records_per_100k": 0.0
        }

        self.profile = {
            "income_priority_1_count": 80000,
            "income_priority_1_pct": 45.0,
            "income_priority_2_count": 6000
        }

        self.medians = {
            "population": 150000,
            "income_priority_1_count": 60000,
            "income_priority_1_pct": 40.0,
            "income_priority_2_count": 5000,
            "clothing_footwear_attraction_index": 100000,
            "commercial_records_per_100k": 1.0
        }

        self.view_fields = [
            "view_demographic_economic",
            "view_regional_economic",
            "view_economic_consistency",
            "view_multidimensional",
            "view_regional_alternative"
        ]

        self.priority_fields = [
            "income_priority_1_count",
            "income_priority_1_pct",
            "income_priority_2_count"
        ]

        self.comparison_fields = self.view_fields.copy()

        self.comparison = {
            field: False
            for field in self.view_fields
        }

        self.comparison[
            "view_demographic_economic"
        ] = True

        self.review = {}

    def classify(self):
        return classify_market(
            self.base,
            self.profile,
            self.comparison,
            self.review,
            self.medians,
            self.view_fields,
            self.priority_fields,
            self.comparison_fields
        )

    def set_presence(self, stores=0, kiosks=0, unknown=0):
        total = stores + kiosks + unknown

        self.base.update({
            "commercial_records": total,
            "store_records": stores,
            "kiosk_records": kiosks,
            "unknown_format_records": unknown,
            "commercial_records_per_100k":
                total / self.base["population"] * 100000
        })

        self.comparison = {}

    def assert_fronts(
        self,
        result,
        new=False,
        complementary=False,
        evolution=False
    ):
        self.assertIs(
            result["front_new_market"],
            new
        )

        self.assertIs(
            result["front_complementary_expansion"],
            complementary
        )

        self.assertIs(
            result["front_format_evolution"],
            evolution
        )

        expected_fronts = []

        if new:
            expected_fronts.append("novos_mercados")

        if complementary:
            expected_fronts.append(
                "expansao_complementar"
            )

        if evolution:
            expected_fronts.append(
                "evolucao_de_formatos"
            )

        self.assertEqual(
            result["strategic_front_count"],
            len(expected_fronts)
        )

        self.assertEqual(
            result["strategic_fronts"],
            ";".join(expected_fronts)
        )

        self.assertIs(
            result["strategic_candidate"],
            bool(expected_fronts)
        )

    def test_number_conversion(self):
        cases = [
            ("100", 100.0),
            (" 10.5 ", 10.5),
            (0, 0.0),
            (-1, -1.0)
        ]

        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(number(value), expected)

        for value in [
            None, "", " ", "nan", "NaN",
            "none", "null", "n/d"
        ]:
            with self.subTest(value=value):
                self.assertIsNone(number(value))

        for value in ["abc", "inf", "-inf", "1e999"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    number(value)

    def test_integer_conversion(self):
        for value in [10, "10", "10.0", 0]:
            with self.subTest(value=value):
                self.assertIsInstance(integer(value), int)
                self.assertEqual(
                    integer(value),
                    int(float(value))
                )

        for value in [None, "", "10.5", "abc", "inf"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    integer(value)

    def test_boolean_conversion(self):
        for value in [True, "true", "TRUE", "1", 1, "sim"]:
            with self.subTest(value=value):
                self.assertIs(boolean(value), True)

        for value in [
            False, "false", "FALSE",
            "0", 0, "nao", "não"
        ]:
            with self.subTest(value=value):
                self.assertIs(boolean(value), False)

        for value in [None, "", "talvez", "2"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    boolean(value)

    def test_reference_boundaries(self):
        cases = [
            (99, False, True),
            (100, True, False),
            (101, True, False),
            (None, False, False)
        ]

        for value, expected_min, expected_below in cases:
            with self.subTest(value=value):
                self.assertIs(
                    at_least(value, 100),
                    expected_min
                )

                self.assertIs(
                    below(value, 100),
                    expected_below
                )

    def test_new_market_with_comparative_view(self):
        result = self.classify()

        self.assert_fronts(result, new=True)

        self.assertIs(
            result["original_investigation_pool"],
            True
        )

        self.assertEqual(
            result["original_comparative_view_count"],
            1
        )

        self.assertEqual(
            result["front_new_market_status"],
            "candidato_pendente_investigacao_externa"
        )

        self.assertEqual(
            result["presence_context"],
            "sem_registros_nao_investigado"
        )

        self.assertEqual(
            result["low_commercial_intensity_reference_met"],
            ""
        )

    def test_no_market_without_comparative_view(self):
        self.comparison = {
            field: False
            for field in self.view_fields
        }

        result = self.classify()

        self.assert_fronts(result)

        self.assertIs(
            result["original_investigation_pool"],
            False
        )

        self.assertEqual(
            result["front_new_market_status"],
            "fora_do_recorte_exploratorio"
        )

    def test_complementary_expansion_low_intensity(self):
        self.set_presence(stores=1)

        result = self.classify()

        self.assert_fronts(
            result,
            complementary=True
        )

        self.assertIs(
            result["low_commercial_intensity_reference_met"],
            True
        )

        self.assertEqual(
            result["front_complementary_status"],
            "candidato_por_intensidade_comparativa"
        )

        self.assertEqual(
            result["presence_context"],
            "registros_na_captura_original"
        )

    def test_intensity_equal_to_median(self):
        self.set_presence(stores=2)

        self.assertEqual(
            self.base["commercial_records_per_100k"],
            1.0
        )

        result = self.classify()

        self.assert_fronts(result)

        self.assertIs(
            result["low_commercial_intensity_reference_met"],
            False
        )

    def test_format_evolution_without_low_intensity(self):
        self.set_presence(stores=1, kiosks=1)

        result = self.classify()

        self.assert_fronts(
            result,
            evolution=True
        )

        self.assertEqual(
            result["format_context"],
            "lojas_e_quiosques_na_captura"
        )

        self.assertEqual(
            result["front_format_status"],
            "candidato_a_investigacao_de_formatos"
        )

    def test_overlapping_strategic_fronts(self):
        self.set_presence(kiosks=1)

        result = self.classify()

        self.assert_fronts(
            result,
            complementary=True,
            evolution=True
        )

        self.assertEqual(
            result["format_context"],
            "quiosques_sem_registros_de_loja"
        )

        self.assertEqual(
            result["strategic_front_count"],
            2
        )

    def test_inclusive_economic_and_territorial_medians(self):
        self.base["population"] = 150000

        self.base[
            "clothing_footwear_attraction_index"
        ] = 100000

        self.profile["income_priority_1_count"] = 60000
        self.profile["income_priority_1_pct"] = 40.0
        self.profile["income_priority_2_count"] = 5000

        self.set_presence(kiosks=1)

        result = self.classify()

        for field in [
            "population_reference_met",
            "economic_volume_reference_met",
            "economic_concentration_reference_met",
            "secondary_economic_reference_met",
            "regional_attraction_reference_met",
            "territorial_reference_met"
        ]:
            with self.subTest(field=field):
                self.assertIs(result[field], True)

        self.assert_fronts(
            result,
            complementary=True,
            evolution=True
        )

        self.profile["income_priority_1_count"] = 59999

        result = self.classify()

        self.assert_fronts(result)

        self.assertIs(
            result["economic_volume_reference_met"],
            False
        )

    def test_attraction_reference_without_population(self):
        self.set_presence(kiosks=1)

        self.base["population"] = None

        self.base[
            "commercial_records_per_100k"
        ] = None

        result = self.classify()

        self.assertIs(
            result["population_reference_met"],
            False
        )

        self.assertIs(
            result["regional_attraction_reference_met"],
            True
        )

        self.assertIs(
            result["territorial_reference_met"],
            True
        )

        self.assert_fronts(
            result,
            evolution=True
        )

        self.assertEqual(
            result["front_complementary_status"],
            "dados_insuficientes_para_avaliacao"
        )

    def test_insufficient_economic_data(self):
        self.set_presence(kiosks=1)

        self.profile["income_priority_1_count"] = None

        result = self.classify()

        self.assert_fronts(result)

        self.assertEqual(
            result["front_complementary_status"],
            "dados_insuficientes_para_avaliacao"
        )

        self.assertEqual(
            result["front_format_status"],
            "dados_insuficientes_para_avaliacao"
        )

        self.assertIs(
            result["economic_volume_reference_met"],
            False
        )

    def test_external_evidence_redirects_market(self):
        before = self.classify()

        self.assert_fronts(before, new=True)

        self.review = {
            "review_id": "DEMO-REVIEW-001",
            "human_presence_status":
                "presenca_corroborada_documentalmente",
            "human_documented_candidates": 1,
            "human_evidence_count": 1,
            "operational_confirmation": "nao"
        }

        after = self.classify()

        self.assert_fronts(
            after,
            complementary=True
        )

        self.assertEqual(
            after["front_new_market_status"],
            "redirecionado_por_evidencia_externa"
        )

        self.assertEqual(
            after["front_complementary_status"],
            "investigacao_preliminar_mercado_existente"
        )

        self.assertEqual(
            after["presence_context"],
            "presenca_documental_externa"
        )

        self.assertEqual(
            after["front_format_status"],
            "pendente_inventario_de_formatos"
        )

        self.assertEqual(
            after["format_context"],
            "inventario_de_formatos_nao_estabelecido"
        )

        self.assertEqual(
            after["external_review_id"],
            "DEMO-REVIEW-001"
        )

        self.assertEqual(
            after["external_operational_confirmation"],
            "nao"
        )

        for field in [
            "commercial_records",
            "store_records",
            "kiosk_records",
            "commercial_records_per_100k"
        ]:
            with self.subTest(field=field):
                self.assertEqual(
                    after[field],
                    before[field]
                )

        self.assertEqual(
            after["low_commercial_intensity_reference_met"],
            ""
        )

    def test_review_without_located_presence(self):
        self.review = {
            "review_id": "DEMO-REVIEW-002",
            "human_presence_status":
                "presenca_nao_localizada",
            "human_documented_candidates": 0,
            "operational_confirmation": "nao"
        }

        result = self.classify()

        self.assert_fronts(result, new=True)

        self.assertEqual(
            result["front_new_market_status"],
            "candidato_com_presenca_nao_localizada"
        )

        self.assertEqual(
            result["presence_context"],
            "presenca_nao_localizada_na_revisao"
        )

        self.assertIs(
            result["external_human_review_available"],
            True
        )

    def test_input_preservation_and_governance(self):
        scenarios = [
            (0, 0, True, False),
            (0, 0, True, True),
            (1, 0, False, False),
            (0, 1, False, False),
            (1, 1, False, False),
            (0, 0, False, False)
        ]

        for stores, kiosks, active_view, external in scenarios:
            with self.subTest(
                stores=stores,
                kiosks=kiosks,
                active_view=active_view,
                external=external
            ):
                self.set_presence(
                    stores=stores,
                    kiosks=kiosks
                )

                self.comparison = {
                    field: active_view
                    for field in self.view_fields
                }

                self.review = (
                    {
                        "human_presence_status":
                            "presenca_corroborada_documentalmente",
                        "operational_confirmation": "nao"
                    }
                    if external else {}
                )

                inputs = (
                    self.base,
                    self.profile,
                    self.comparison,
                    self.review,
                    self.medians,
                    self.view_fields,
                    self.priority_fields,
                    self.comparison_fields
                )

                original = deepcopy(inputs)

                result = self.classify()

                self.assertEqual(inputs, original)

                for field, value in self.base.items():
                    self.assertEqual(result[field], value)

                for field in [
                    "commercial_feasibility_confirmed",
                    "opening_recommended",
                    "ready_for_publication"
                ]:
                    self.assertIs(result[field], False)


if __name__ == "__main__":
    unittest.main()