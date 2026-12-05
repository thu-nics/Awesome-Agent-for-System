"""Regression coverage for catalog page generation.

Run with: python3 -m unittest discover -s tools -p 'test_*.py'
"""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from build import render_org, render_pr_table, render_works_table


class GeneratedPageTests(unittest.TestCase):
    def test_crlf_page_fails_build_check(self):
        with TemporaryDirectory() as directory:
            command = [sys.executable, str(Path(__file__).with_name("build.py")),
                       "--out-dir", directory]
            subprocess.run([*command, "--write"], capture_output=True, check=True)
            page = Path(directory) / "agent-methods.md"
            contents = page.read_bytes()
            self.assertNotIn(b"\r", contents)
            page.write_bytes(contents.replace(b"\n", b"\r\n"))

            result = subprocess.run([*command, "--check"], capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"agent-methods.md", result.stderr)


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
            "pr": {"url": "https://example.org/pr/1", "repo_display": "example/repo",
                   "merge_status": "merged"},
        }
        tables = [render_works_table([entry], view, tags) for view, tags in
                  (("part1", "facets"), ("part2", "goals"), ("part3", "measures"))]
        tables.append(render_pr_table([entry]))
        for table in tables:
            with self.subTest(table=table):
                self.assertIn("| Example University |", table)
                self.assertNotIn("Ada Example", table)
                self.assertNotIn("Old Organization", table)


class LandedPRTests(unittest.TestCase):
    def test_only_confirmed_merges_are_published(self):
        def entry(title, **metadata):
            return {"id": title, "title": title, "year": 2026,
                    "pr": {"url": f"https://example.org/{title}", **metadata}}

        merged = entry("accepted", state="closed", merge_status="merged")
        others = [entry("declined", state="closed", merge_status="unmerged"),
                  entry("pending", state="open", merge_status="unmerged"),
                  entry("legacy", state="closed"), entry("unknown", merge_status="unknown"),
                  {"title": "paper", "pr": None}]
        table = render_pr_table([merged, *others])
        self.assertIn("[accepted](https://example.org/accepted)", table)
        for other in others:
            with self.subTest(title=other["title"]):
                self.assertNotIn(other["title"], table)


if __name__ == "__main__":
    unittest.main()
