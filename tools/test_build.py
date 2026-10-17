"""Regression coverage for institution-only Org cells.

Run with: python3 -m unittest discover -s tools -p 'test_*.py'
"""

import unittest

from build import render_org, render_pr_table, render_works_table


class OrganizationRenderingTests(unittest.TestCase):
    def test_affiliations_exclude_authors_and_legacy_raw_text(self):
        entry = {
            "institutions": ["Example University", "Research Lab"],
            "authors": ["Ada Example"],
            "org_raw": "Ada Example — Old Organization",
        }
        self.assertEqual(render_org(entry), "Example University / Research Lab")

    def test_unknown_affiliation_does_not_fall_back_to_names(self):
        for entry in ({}, {"institutions": [], "authors": ["Ada Example"]},
                      {"institutions": None, "org_raw": "Ada Example"}):
            with self.subTest(entry=entry):
                self.assertEqual(render_org(entry), "—")

    def test_affiliations_are_escaped_for_markdown_tables(self):
        self.assertEqual(render_org({"institutions": ["Lab | Group\nDivision"]}),
                         "Lab \\| Group Division")

    def test_all_catalog_views_and_prs_use_institution_only_cells(self):
        entry = {
            "id": "slug:2026-example", "title": "Example Work", "year": 2026,
            "institutions": ["Example University"], "authors": ["Ada Example"],
            "org_raw": "Ada Example — Old Organization",
            "pr": {"url": "https://example.org/pr/1", "repo_display": "example/repo"},
        }
        tables = [render_works_table([entry], view, tags) for view, tags in
                  (("part1", "facets"), ("part2", "goals"), ("part3", "measures"))]
        tables.append(render_pr_table([entry]))
        for table in tables:
            with self.subTest(table=table):
                self.assertIn("| Example University |", table)
                self.assertNotIn("Ada Example", table)
                self.assertNotIn("Old Organization", table)


if __name__ == "__main__":
    unittest.main()
