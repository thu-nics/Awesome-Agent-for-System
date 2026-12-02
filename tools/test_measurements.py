"""Regression tests for the scatter data, its calculations and the evidence table."""

import unittest

from build import render_effect_section
from validate import calculated_speedup, check_results


class MeasurementTests(unittest.TestCase):
    def test_source_values_reproduce_the_plotted_ratio(self):
        self.assertAlmostEqual(calculated_speedup("ratio", [2242, 961]), 2.333, places=4)
        self.assertAlmostEqual(calculated_speedup("pct", 115.61), 2.1561)
        self.assertAlmostEqual(calculated_speedup("geomean", [[8, 2], 0.25]), 1.0)

    def test_invalid_operands_are_rejected(self):
        for method, values in (("ratio", [1, 0]), ("ratio", [[2, 1], 4]),
                               ("geomean", []), ("geomean", [True]), ("pct", -101)):
            with self.subTest(method=method, values=values), self.assertRaises(ValueError):
                calculated_speedup(method, values)

    def test_table_and_validator_use_the_selected_measurement(self):
        row = dict(id="result:example", scope="Single Instance", work_label="Example",
                   plot_label="Example (H100)", derivation="ratio", speedup=0.7008,
                   speedup_inputs=[8.08, 11.53], verified_metric="8.08 vs 11.53",
                   selection="selected", baseline_raw="SMAC", baseline_class="non_sota",
                   baseline_reason="Automated search", source_note="Same four workloads.",
                   links=[{"url": "https://example.org/table2"}])
        errors = []
        check_results([(1, row)], [], errors)
        self.assertEqual(errors, [])
        check_results([(1, dict(row, speedup=1.99))], [], errors)
        self.assertTrue(any("differs from source inputs" in e for e in errors))

        hidden = dict(row, id="result:old", selection="superseded", plot_label="Old result")
        rendered = render_effect_section({"vocabularies": {"facets": []}}, [], [row, hidden])
        self.assertIn("| Single Instance | Example (H100) | 0.7008× | SMAC |", rendered)
        self.assertIn("8.08 vs 11.53", rendered)
        self.assertIn("[source](https://example.org/table2)", rendered)
        self.assertNotIn("Old result", rendered)
