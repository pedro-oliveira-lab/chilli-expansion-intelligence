import unittest
import subprocess
import sys

from copy import deepcopy
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import run_demo

from run_demo import (
    DEMO_PATH,
    MUNICIPALITIES_PATH,
    COMMERCIAL_PATH,
    load_demo_data,
    process_commercial_records,
    integrate_municipalities,
    build_demo_indicators,
    summarize_results,
    validate_demo,
    validate_strategy
)


class TestDemo(unittest.TestCase):

    def setUp(self):
        self.municipalities, self.raw_records = (
            load_demo_data()
        )

    def build_pipeline(self):
        processed = process_commercial_records(
            self.raw_records
        )

        integrated = integrate_municipalities(
            self.municipalities,
            processed
        )

        results = build_demo_indicators(
            self.municipalities,
            integrated
        )

        summary = summarize_results(results)

        return processed, integrated, results, summary

    def execute_demo(self, working_directory):
        script = Path(run_demo.__file__).resolve()

        return subprocess.run(
            [
                sys.executable,
                "-B",
                "-X",
                "utf8",
                str(script)
            ],
            cwd=working_directory,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
            check=False
        )

    def test_load_synthetic_data(self):
        self.assertTrue(
            MUNICIPALITIES_PATH.is_file()
        )

        self.assertTrue(
            COMMERCIAL_PATH.is_file()
        )

        self.assertTrue(
            (
                DEMO_PATH / "strategic_scenarios.json"
            ).is_file()
        )

        self.assertEqual(
            len(self.municipalities),
            6
        )

        self.assertEqual(
            len(self.raw_records),
            7
        )

        self.assertEqual(
            {
                row["ibge_code"]
                for row in self.municipalities
            },
            {
                "SYN001",
                "SYN002",
                "SYN003",
                "SYN004",
                "SYN005",
                "SYN006"
            }
        )

    def test_normalization_and_identification(self):
        original = deepcopy(self.raw_records)

        processed = process_commercial_records(
            self.raw_records
        )

        self.assertEqual(len(processed), 7)

        self.assertEqual(
            [row["state"] for row in processed],
            ["SP", "SP", "SP", "SP", "MG", "PR", "BA"]
        )

        self.assertEqual(
            [row["format"] for row in processed],
            [
                "Loja",
                "Loja",
                "Quiosque",
                "Quiosque",
                "Loja",
                "Quiosque",
                "Não identificado"
            ]
        )

        self.assertEqual(
            [
                row["snapshot_record_id"]
                for row in processed
            ],
            [
                f"DEMO-{index:03d}"
                for index in range(1, 8)
            ]
        )

        self.assertEqual(
            len({
                row["record_signature"]
                for row in processed
            }),
            7
        )

        self.assertEqual(
            len({
                row["location_key"]
                for row in processed
            }),
            6
        )

        self.assertEqual(
            processed[0]["location_key"],
            processed[2]["location_key"]
        )

        self.assertNotEqual(
            processed[0]["record_signature"],
            processed[2]["record_signature"]
        )

        self.assertTrue(
            all(
                row["snapshot_date"] is None
                for row in processed
            )
        )

        self.assertEqual(
            self.raw_records,
            original
        )

    def test_reject_invalid_state(self):
        records = deepcopy(self.raw_records)

        records[0]["state"] = "XX"

        with self.assertRaisesRegex(
            ValueError,
            "UF inválida no registro 1"
        ):
            process_commercial_records(records)

    def test_municipal_integration(self):
        processed = process_commercial_records(
            self.raw_records
        )

        original_municipalities = deepcopy(
            self.municipalities
        )

        original_processed = deepcopy(processed)

        integrated = integrate_municipalities(
            self.municipalities,
            processed
        )

        self.assertEqual(len(integrated), 7)

        self.assertEqual(
            [
                row["ibge_code"]
                for row in integrated
            ],
            [
                "SYN001",
                "SYN001",
                "SYN001",
                "SYN001",
                "SYN002",
                "SYN003",
                "SYN005"
            ]
        )

        self.assertTrue(
            all(
                row["match_status"] == "matched"
                for row in integrated
            )
        )

        for before, after in zip(
            processed,
            integrated
        ):
            for field, value in before.items():
                self.assertEqual(
                    after[field],
                    value
                )

        self.assertEqual(
            self.municipalities,
            original_municipalities
        )

        self.assertEqual(
            processed,
            original_processed
        )

    def test_reject_duplicate_municipal_code(self):
        municipalities = deepcopy(
            self.municipalities
        )

        municipalities.append(
            municipalities[0].copy()
        )

        processed = process_commercial_records(
            self.raw_records
        )

        with self.assertRaisesRegex(
            ValueError,
            "Código sintético duplicado"
        ):
            integrate_municipalities(
                municipalities,
                processed
            )

    def test_reject_ambiguous_municipality(self):
        municipalities = deepcopy(
            self.municipalities
        )

        ambiguous = municipalities[0].copy()

        ambiguous["ibge_code"] = "SYN999"

        ambiguous["city"] = (
            ambiguous["city"].upper()
        )

        municipalities.append(ambiguous)

        processed = process_commercial_records(
            self.raw_records
        )

        with self.assertRaisesRegex(
            ValueError,
            "Município ambíguo"
        ):
            integrate_municipalities(
                municipalities,
                processed
            )

    def test_reject_unmatched_municipality(self):
        records = deepcopy(self.raw_records)

        records[0]["city"] = (
            "Município Fictício Inexistente"
        )

        processed = process_commercial_records(
            records
        )

        with self.assertRaisesRegex(
            ValueError,
            "Município não localizado"
        ):
            integrate_municipalities(
                self.municipalities,
                processed
            )

    def test_integrated_commercial_indicators(self):
        _, integrated, results, summary = (
            self.build_pipeline()
        )

        expected_counts = {
            "SYN001": (2, 2, 0),
            "SYN002": (1, 0, 0),
            "SYN003": (0, 1, 0),
            "SYN004": (0, 0, 0),
            "SYN005": (0, 0, 1),
            "SYN006": (0, 0, 0)
        }

        actual_counts = {
            row["ibge_code"]: (
                row["store_records"],
                row["kiosk_records"],
                row["unknown_format_records"]
            )
            for row in results
        }

        self.assertEqual(
            actual_counts,
            expected_counts
        )

        expected_summary = {
            "municipalities": 6,
            "commercial_records": 7,
            "stores": 3,
            "kiosks": 3,
            "unknown_formats": 1,
            "with_presence": 4,
            "without_presence": 2,
            "population": 805000,
            "population_with_presence": 660000
        }

        for field, expected in expected_summary.items():
            with self.subTest(field=field):
                self.assertEqual(
                    summary[field],
                    expected
                )

        self.assertAlmostEqual(
            summary["municipal_coverage"],
            66.6666666667,
            places=6
        )

        self.assertAlmostEqual(
            summary["population_coverage"],
            81.9875776398,
            places=6
        )

        checks = validate_demo(
            self.municipalities,
            integrated,
            results,
            summary
        )

        self.assertEqual(len(checks), 28)

        failed = [
            description
            for description, passed in checks.items()
            if not passed
        ]

        self.assertEqual(failed, [])

    def test_integrated_strategic_classification(self):
        _, _, results, _ = self.build_pipeline()

        original = deepcopy(results)

        output = StringIO()

        with redirect_stdout(output):
            checks = validate_strategy(results)

        self.assertEqual(len(checks), 21)

        failed = [
            description
            for description, passed in checks.items()
            if not passed
        ]

        self.assertEqual(failed, [])

        expected_lines = [
            "Vila Aurora: evolucao_de_formatos",
            "Nova Horizonte: expansao_complementar",
            (
                "Vale das Flores: "
                "expansao_complementar;"
                "evolucao_de_formatos"
            ),
            "Serra Cristal: novos_mercados",
            "Porto Solar: nenhuma frente",
            "Campo das Águas: nenhuma frente",
            "Revisão simulada: Serra Cristal",
            "Antes: novos_mercados",
            "Depois: expansao_complementar",
            "Registros originais: 0"
        ]

        actual_lines = output.getvalue().splitlines()

        for line in expected_lines:
            with self.subTest(line=line):
                self.assertIn(
                    line,
                    actual_lines
                )

        self.assertEqual(
            results,
            original
        )

    def test_independent_execution(self):
        with TemporaryDirectory() as temp_dir:

            execution = self.execute_demo(
                temp_dir
            )

            self.assertEqual(
                execution.returncode,
                0,
                msg=(
                    execution.stdout
                    + "\n"
                    + execution.stderr
                )
            )

            self.assertEqual(
                execution.stderr,
                ""
            )

            expected_messages = [
                "DEMONSTRAÇÃO COM DADOS SINTÉTICOS",
                "Municípios: 6",
                "Registros comerciais: 7",
                "Lojas: 3",
                "Quiosques: 3",
                "Validações aprovadas: 49/49",
                "DEMONSTRAÇÃO CONCLUÍDA COM SUCESSO",
                "Todos os resultados são fictícios."
            ]

            for message in expected_messages:
                with self.subTest(message=message):
                    self.assertIn(
                        message,
                        execution.stdout
                    )

            self.assertNotIn(
                "[FALHA]",
                execution.stdout
            )

            self.assertEqual(
                list(Path(temp_dir).iterdir()),
                []
            )

    def test_synthetic_files_remain_unchanged(self):
        paths = [
            MUNICIPALITIES_PATH,
            COMMERCIAL_PATH,
            DEMO_PATH / "strategic_scenarios.json"
        ]

        before = {
            path: sha256(
                path.read_bytes()
            ).hexdigest()
            for path in paths
        }

        with TemporaryDirectory() as temp_dir:

            execution = self.execute_demo(
                temp_dir
            )

            self.assertEqual(
                execution.returncode,
                0,
                msg=(
                    execution.stdout
                    + "\n"
                    + execution.stderr
                )
            )

        after = {
            path: sha256(
                path.read_bytes()
            ).hexdigest()
            for path in paths
        }

        self.assertEqual(before, after)

    def test_demo_rejects_failed_validation(self):
        output = StringIO()

        with patch.object(
            run_demo,
            "validate_demo",
            return_value={
                "Falha simulada de integração": False
            }
        ):
            with redirect_stdout(output):

                with self.assertRaisesRegex(
                    RuntimeError,
                    "A demonstração apresentou inconsistências"
                ):
                    run_demo.main()

        self.assertIn(
            "[FALHA] Falha simulada de integração",
            output.getvalue()
        )

        self.assertNotIn(
            "DEMONSTRAÇÃO CONCLUÍDA COM SUCESSO",
            output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()