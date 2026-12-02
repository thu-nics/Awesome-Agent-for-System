"""Regression tests for the scatter data, its calculations and the evidence table."""

import unittest

from build import render_effect_section
from lib.points import chronological_groups, collect_points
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
        self.assertIn("| Single Instance | Undated | Example (H100) | 0.7008× | SMAC |", rendered)
        self.assertIn("8.08 vs 11.53", rendered)
        self.assertIn("[source](https://example.org/table2)", rendered)
        self.assertNotIn("Old result", rendered)

    def test_scope_timeline_keeps_variants_together_and_uses_day_precision(self):
        def row(label, date=None, **fields):
            return dict(id=label, work_label=label, scope="Single Kernel", selection="selected",
                        speedup=1, work_date=date, **fields)

        entries = [dict(id="paper", title="Catalog work", date="2025-11")]
        rows = [row("Variant Z", "2026-07-22", plot_group="Team"),
                row("Between", "2026-07-11"), row("First", "2026-07-09"),
                row("Variant A", "2026-07-10", plot_group="Team"),
                row("Undated"), row("Catalog work", entry_id="paper")]
        other = dict(rows[0], id="other", scope="Single Instance")
        for sequence in (rows, list(reversed(rows))):
            points, _ = collect_points(sequence + [other], entries, [])
            groups = chronological_groups(points, "Single Kernel")
            self.assertEqual([[p["label"] for p in group] for group in groups],
                             [["Catalog work"], ["First"], ["Variant A", "Variant Z"],
                              ["Between"], ["Undated"]])
            self.assertEqual(chronological_groups(points, "Multi Kernel"), [])
            self.assertEqual(chronological_groups(points, "Single Instance")[0][0]["row"], other)

    def test_work_dates_reject_invalid_calendar_days(self):
        row = dict(id="date", work_label="Date", scope="Single Kernel", selection="selected",
                   speedup=1, derivation="single", baseline_class="unknown", baseline_reason="N/A")
        for date, valid in [("2026-07", True), ("2024-02-29", True), ("2026-02-29", False)]:
            errors = []
            check_results([(1, dict(row, work_date=date))], [], errors)
            self.assertEqual(not errors, valid, errors)
