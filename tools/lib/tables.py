"""Parsing of the hand-maintained README markdown tables.

The README is the *derived* artifact once migration is done, but it is the only
place the normalized tag vocabularies exist (the team's xlsx holds free text),
so migration reads it back. Cell splitting has to survive two things the naive
`line.split("|")` does not: escaped pipes inside Org cells, and pipes inside
link syntax in the Agent-Landed-PRs titles.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

PART_I = "I"
PART_II = "II"
PART_III = "III"

WORK_COLUMNS = ["Year", "Work", "Venue", "Org", "Level", "Tags", "Links"]
PR_COLUMNS = ["Year", "PR", "Repo", "Org", "Level", "Goal"]


@dataclass
class Row:
    line: int
    part: str
    section: str | None
    is_pr_table: bool
    cells: list[str] = field(default_factory=list)

    def get(self, column: str) -> str:
        cols = PR_COLUMNS if self.is_pr_table else WORK_COLUMNS
        if column not in cols:
            return ""
        idx = cols.index(column)
        return self.cells[idx] if idx < len(self.cells) else ""


def split_cells(line: str) -> list[str]:
    """Split a markdown table row on unescaped pipes outside of link syntax."""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]

    cells: list[str] = []
    buf: list[str] = []
    depth = 0
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth = max(0, depth - 1)
        elif ch == "(" and depth == 0:
            # URLs never contain a bare pipe we care about, but enter parens
            # so a stray one inside a URL does not split the cell.
            depth += 100
        elif ch == ")" and depth >= 100:
            depth -= 100
        if ch == "|" and depth == 0:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def _is_separator(line: str) -> bool:
    return bool(re.fullmatch(r"\|[\s\-:|]+\|", line.strip()))


def _is_header(line: str) -> bool:
    cells = split_cells(line)
    return bool(cells) and cells[0] in ("Year",)


def parse_readme(text: str) -> list[Row]:
    """Return every data row, tagged with its part and subsection."""
    rows: list[Row] = []
    part: str | None = None
    section: str | None = None
    expect_header = False
    is_pr_table = False

    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## Part I:"):
            part, section = PART_I, None
            continue
        if line.startswith("## Part II:"):
            part, section = PART_II, None
            continue
        if line.startswith("## Part III:"):
            part, section = PART_III, None
            continue
        if line.startswith("## "):
            part, section = None, None
            continue
        if line.startswith("### "):
            section = line[4:].strip()
            expect_header = True
            continue
        if not line.startswith("|") or part is None:
            continue
        if _is_header(line):
            is_pr_table = split_cells(line)[1] == "PR"
            expect_header = False
            continue
        if _is_separator(line) or expect_header:
            continue
        cells = split_cells(line)
        # The Agent-Landed-PRs table has 6 columns, the work tables 7.
        if len(cells) < (6 if is_pr_table else 7):
            continue
        if not re.fullmatch(r"\d{4}", cells[0]):
            continue
        rows.append(Row(lineno, part, section, is_pr_table, cells))

    return rows


_BACKTICK = re.compile(r"`([^`]+)`")
_MD_LINK = re.compile(r"\[([^\]]*)\]\(([^)]*)\)")


def parse_levels(cell: str) -> list[str]:
    return sorted({t for t in _BACKTICK.findall(cell) if re.fullmatch(r"L[1-4]", t)})


def parse_tags(cell: str) -> list[str]:
    seen: list[str] = []
    for tag in _BACKTICK.findall(cell):
        tag = tag.strip()
        if tag and tag not in seen:
            seen.append(tag)
    return seen


def parse_links(cell: str) -> list[dict]:
    """`[paper](url) · [code](url)` -> [{'kind','url'}]."""
    links: list[dict] = []
    for kind, url in _MD_LINK.findall(cell):
        url = url.strip()
        if not url.startswith("http"):
            continue
        links.append({"kind": kind.strip().lower(), "url": url})
    return links


def _split_md_link(cell: str) -> tuple[str, str] | None:
    """`[text](url)` where the text may itself contain brackets.

    `[[moe training] Optimize FP8...](https://github.com/pytorch/torchao/pull/4069)`
    is the common shape here (real PR titles start with a `[tag]`), and a
    `\\[([^\\]]*)\\]\\(` regex silently returns no match for it, because the first
    `]` is the tag's, not the link's.
    """
    s = cell.strip()
    if not s.startswith("["):
        return None
    depth = 0
    for i, ch in enumerate(s):
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                if i + 1 < len(s) and s[i + 1] == "(":
                    end = s.rfind(")")
                    if end > i + 1:
                        return s[1:i].strip(), s[i + 2:end].strip()
                return None
    return None


def parse_pr_cell(cell: str) -> tuple[str, str]:
    """Agent-Landed-PRs titles are a single markdown link."""
    split = _split_md_link(cell)
    if split:
        return split
    return cell.strip(), ""
