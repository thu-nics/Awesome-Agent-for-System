#!/usr/bin/env python3
"""Render images/overview.png from data/entries.jsonl and data/taxonomy.json.

The figure tools/build.py puts above the Taxonomy section: a reader should be
able to see the shape of the corpus before scrolling it. Four branches, in four
columns, and they are deliberately not all the same kind of thing:

    How it was published      venue_type — a partition of the corpus
    Which system it targets   Part II section — a partition of Part II
    What the agent does       Part I facet — multi-label, entries carry up to 3
    Research level            L1-L4 — multi-label

Two of those sum to the corpus and two do not. Drawing them as four identical
branches would imply they do, so each branch carries its own denominator, and
the README's lead sentence says which is which.

Bars are scaled within a branch: the largest leaf in each branch fills the bar
column. Counts are printed on every leaf, so the length is a reading aid rather
than the measurement. Narrow bars cost the tail its visual weight — `Code /
thesis 5` is a sliver — which is why the count is on every row and not only on
the long ones.

matplotlib, and not in CI — the same rule as tools/plot.py. build.py only emits
the `<img>` reference, so the stdlib-only build chain stays stdlib-only. Unlike
tools/plot.py there is no `figure_source_sha256` for this one: nothing checks
whether the PNG is stale against data/entries.jsonl, so re-run this by hand
after a migration or a taxonomy change.

    python3 tools/plot_overview.py
"""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

DATA = ROOT / "data"
OUT = ROOT / "images/overview.png"

# One hue per branch, in the order the branches are stacked.
BRANCH_COLOR = ["#1F77B4", "#2CA02C", "#FF7F0E", "#9467BD"]

# Columns, left to right: one branch per column. The four are laid out rather
# than stacked because the branches are read as alternatives to each other, and
# a reader comparing "which system" against "what the agent does" should not
# have to scroll past twelve rows of kernels to do it.
N_COLS = 4
COL_W = 1.0 / N_COLS
COL_PAD = 0.010       # gutter on each side of a column, in axes fraction
LEAF_H = 1.0          # vertical slot per leaf
HEAD_H = 2.3          # header + note slot, above a column's leaves
LBL_SPACE = 0.126     # label column width, wide enough for the longest leaf
BAR_MAX = 0.062       # bar column width; count sits after the bar
COUNT_GAP = 0.008


def load(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def count(rows, predicate, key) -> collections.Counter:
    return collections.Counter(key(r) for r in rows if predicate(r))


def tag_count(rows, view: str, field: str) -> collections.Counter:
    """Multi-label counts: an entry contributes to each of its tags."""
    c: collections.Counter = collections.Counter()
    for r in rows:
        block = r.get(view) or {}
        for t in block.get(field) or []:
            c[t] += 1
    return c


def build_branches(tax: dict, rows: list[dict]) -> list[dict]:
    n = len(rows)
    n_part1 = sum(bool(r.get("part1")) for r in rows)

    venue = count(rows, lambda r: True, lambda r: r.get("venue_type") or "unknown")
    # Collapse to the names a reader would use. `conference` and `journal` both
    # mean "a paper someone reviewed"; keeping them apart hides the point that
    # the peer-reviewed share is otherwise invisible next to the arXiv share.
    published = [
        ("Peer-reviewed paper", venue["conference"] + venue["journal"]),
        ("Preprint (arXiv)", venue["preprint"]),
        ("Workshop / tutorial", venue["workshop"]),
        ("Blog / tech report", venue["blog"] + venue["tech_report"]),
        ("Other venue", venue["other"] + venue["competition"]),
        ("Code / thesis", venue["code"] + venue["thesis"]),
        ("Unclassified", venue["unknown"]),
    ]

    p2 = count(rows, lambda r: r.get("part2"), lambda r: r["part2"]["section"])
    n_pr = p2.pop("Agent-Landed PRs", 0)      # a delivery channel, not a domain
    sections = [(s["name"], p2.get(s["name"], 0)) for s in tax["parts"]["II"]["sections"]
                if s["name"] != "Agent-Landed PRs"]

    facets = tag_count(rows, "part1", "facets")
    facet_rows = [(f, facets.get(f, 0)) for f in tax["vocabularies"]["facets"]]

    lv = collections.Counter(l for r in rows for l in r.get("levels") or [])
    level_rows = [(f"{l['id']} {l['name']}", lv.get(l["id"], 0)) for l in tax["levels"]]

    def rank(pairs):
        return sorted(pairs, key=lambda kv: (-kv[1], kv[0]))

    return [
        {"name": "How it was published", "note": f"all {n} works, one bar each",
         "leaves": rank(published), "denom": n},
        {"name": "Which system it targets",
         "note": f"the {sum(p2.values())} in Part II, less {n_pr} agent-landed PRs",
         "leaves": rank(sections), "denom": sum(p2.values())},
        {"name": "What the agent does", "note": f"the {n_part1} in Part I, multi-label",
         "leaves": rank(facet_rows), "denom": sum(facets.values())},
        {"name": "Research level", "note": f"all {n}, multi-label",
         "leaves": rank(level_rows), "denom": sum(lv.values())},
    ]


def draw(branches: list[dict], n_entries: int) -> None:
    # One column per branch. Headers all sit on the same line so the four can be
    # compared across, and rows descend independently below them.
    depth = max(len(b["leaves"]) for b in branches)
    ymax = HEAD_H + depth * LEAF_H

    fig, ax = plt.subplots(figsize=(22.0, 0.33 * (ymax + 2.4)))
    ax.set_xlim(0, 1)
    ax.set_ylim(ymax + 0.5, -3.9)
    ax.axis("off")

    lefts = [i * COL_W + COL_PAD for i in range(N_COLS)]

    # 1.0 slot between the title and its subtitle: at this figure scale that is
    # about 0.33in, which is what a 19pt title with descenders needs. Closer and
    # the `g` of "Agent" lands on the subtitle.
    ax.text(0.006, -3.25, "Awesome-Agent-for-System", fontsize=19, fontweight="bold",
            va="center", ha="left")
    ax.text(0.006, -2.40, f"{n_entries} works, in four dimensions", fontsize=12,
            color="#555555", va="center", ha="left")

    # The rail spans the four column origins and no further, so its right end
    # reads as "four branches" rather than as a rule under the title. The drops
    # stop short of the headers: at 0.33in of clearance a 13.5pt header clears it.
    rail_y = -1.15
    ax.plot([0.006, lefts[-1]], [rail_y, rail_y], color="#CCCCCC", lw=1.4, zorder=0)
    for x in lefts:
        ax.plot([x, x], [rail_y, -0.45], color="#CCCCCC", lw=1.4, zorder=0)

    for bi, b in enumerate(branches):
        color = BRANCH_COLOR[bi]
        x = lefts[bi]
        ax.text(x, 0.0, b["name"], fontsize=13.5, fontweight="bold", color=color,
                va="center", ha="left")
        ax.text(x, 0.95, b["note"], fontsize=9.5, color="#888888",
                va="center", ha="left")

        bar_x = x + LBL_SPACE
        cmax = max(c for _, c in b["leaves"]) or 1
        for i, (name, c) in enumerate(b["leaves"]):
            ly = HEAD_H + i * LEAF_H
            ax.text(x, ly, name, fontsize=10, va="center", ha="left")
            w = BAR_MAX * c / cmax
            ax.add_patch(plt.Rectangle((bar_x, ly - 0.30), max(w, 0.003), 0.60,
                                       color=color, alpha=0.78, zorder=2))
            ax.text(bar_x + w + COUNT_GAP, ly, str(c), fontsize=10, va="center",
                    ha="left", color="#333333")

    ax.text(0.006, ymax + 0.15,
            "Bar lengths are scaled within each branch; the count is printed on every leaf.",
            fontsize=9.5, color="#888888", va="center", ha="left")
    fig.tight_layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=200, bbox_inches="tight", facecolor="white")
    print(f"wrote {OUT.relative_to(ROOT)}")


def main() -> int:
    tax = json.loads((DATA / "taxonomy.json").read_text(encoding="utf-8"))
    rows = load(DATA / "entries.jsonl")
    draw(build_branches(tax, rows), len(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
