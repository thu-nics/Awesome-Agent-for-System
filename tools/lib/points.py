"""Which measurements become figure points, and what they are attached to.

Both `tools/plot.py` (which draws them) and `tools/build.py` (which has to
describe them in prose) need the same answer to "how many points are there, and
how many of them does the facet vocabulary fail to reach". Two copies of that
rule would drift the moment either side changed, so it lives here once.

Stdlib only: the README build chain must not acquire a matplotlib dependency.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib import ids  # noqa: E402

NO_FACET = "no Part I facet tag"

# The x axis of the effect figure, narrowest unit of work first. Shared, because
# the figure renders the bands in this order and the README prose lists them in
# the same order — a sentence that lists them alphabetically describes a picture
# nobody is looking at.
SCOPE_ORDER = [
    "Single Kernel",
    "Multi Kernel",
    "Single Instance",
    "Multi-Instance / Distributed",
]

# The two ends of that axis, named, because the README's claim about the shape
# of the field is a claim about these two bands specifically.
SCOPE_NARROWEST = SCOPE_ORDER[0]
SCOPE_WIDEST = SCOPE_ORDER[-1]


def scope_order(present) -> list[str]:
    """`present` in canonical order, then anything the canonical list omits.

    A scope that appears in the measurement layer but not in SCOPE_ORDER would
    otherwise vanish from the prose while still being drawn.
    """
    known = [s for s in SCOPE_ORDER if s in present]
    return known + sorted(set(present) - set(SCOPE_ORDER))


def entry_index(entries: list[dict]) -> tuple[dict[str, dict], dict[str, dict]]:
    """Return (by id, by normalized title-or-alias).

    The second index is a fallback for measurements whose `entry_id` is empty —
    results drafted before their entry was merged into the catalog. It is an
    exact match on a normalized title, never a fuzzy ratio.
    """
    by_id = {e["id"]: e for e in entries}
    by_name: dict[str, dict] = {}
    for e in entries:
        for name in [e["title"]] + list(e.get("aliases") or []):
            key = ids.normalize_title(name)
            if key:
                by_name.setdefault(key, e)
    return by_id, by_name


def is_pr_entry(entry: dict | None) -> bool:
    return bool(entry) and (entry.get("part2") or {}).get("kind") == "pr"


def facets_of(entry: dict | None) -> list[str]:
    return list(((entry or {}).get("part1") or {}).get("facets") or [])


def short_label(row: dict) -> str:
    label = row.get("plot_label")
    if label:
        return label
    text = row["work_label"].strip()
    # "[moe training] Foo: bar" → strip the repo prefix, keep the first clause.
    text = text.split("] ", 1)[1] if text.startswith("[") and "] " in text else text
    for sep in (": ", "："):
        if sep in text:
            text = text.split(sep)[0]
            break
    for sep in ("（", "("):
        if sep in text:
            text = text.split(sep)[0]
    return text.strip()[:30]


def collect_points(results: list[dict], entries: list[dict],
                   vocabulary: list[str]) -> tuple[list[dict], list[dict]]:
    """Attach every plottable measurement to its entry.

    A point qualifies when the row is `selection: "selected"` and carries a
    usable `speedup` — an excluded row is out of scope by definition, and a
    superseded row lost to another measurement of the same work at the same
    scope. Anything selected but unplottable is returned separately rather than
    silently skipped.

    `vocabulary` is the controlled facet list from data/taxonomy.json. It is
    passed in rather than hardcoded so that the set of facets the figure can
    color is exactly the set the tables are allowed to use; a facet added to
    the taxonomy but not to the plot's palette shows up as a gray point, not as
    a silently uncolored one.
    """
    by_id, by_name = entry_index(entries)
    points: list[dict] = []
    dropped: list[dict] = []
    for row in results:
        if row.get("selection") != "selected":
            continue
        speedup = row.get("speedup")
        if not isinstance(speedup, (int, float)) or speedup <= 0:
            dropped.append(row)
            continue
        entry = by_id.get(row.get("entry_id") or "")
        linked = "entry_id"
        if entry is None:
            entry = by_name.get(ids.normalize_title(row["work_label"]))
            linked = "title" if entry else "none"
        facets = [f for f in facets_of(entry) if f in set(vocabulary)]
        points.append({
            "row": row,
            "label": short_label(row),
            "date": row.get("work_date") or (entry or {}).get("date"),
            "entry": entry,
            "linked": linked,
            "facets": facets,
            "facet": facets[0] if facets else NO_FACET,
            "scope": row["scope"],
            "y": float(speedup),
            "is_pr": is_pr_entry(entry),
        })
    points.sort(key=lambda p: (p["scope"], -p["y"], p["row"]["id"]))
    dropped.sort(key=lambda r: r["id"])
    return points, dropped


def chronological_groups(points: list[dict], scope: str) -> list[list[dict]]:
    """Order works within a scope by their earliest dated point, with variants together."""
    groups = {}
    for p in points:
        if p["scope"] == scope:
            row = p["row"]
            work = (row.get("plot_group") or (p["entry"] or {}).get("id")
                    or row.get("entry_id") or ids.normalize_title(row["work_label"]))
            groups.setdefault(work, []).append(p)

    def order(p):
        # ISO dates sort lexically; undated works follow all dated works.
        return (p["date"] is None, p["date"] or "", p["label"].casefold(), p["row"]["id"])

    ordered = [sorted(group, key=order) for group in groups.values()]
    return sorted(ordered, key=lambda group: order(group[0]))


def gray_breakdown(points: list[dict]) -> dict:
    """Why a point has no facet color.

    Three distinct reasons, and they mean different things to a maintainer:
    a PR row is filed by `goals`, a Part II/III entry likewise, and a drafted
    measurement has no catalog entry at all yet.
    """
    gray = [p for p in points if p["facet"] == NO_FACET]
    n_pr = sum(1 for p in gray if p["is_pr"])
    n_draft = sum(1 for p in gray if p["linked"] == "none")
    return {
        "gray": len(gray),
        "pr": n_pr,
        "draft": n_draft,
        "elsewhere": len(gray) - n_pr - n_draft,
    }
