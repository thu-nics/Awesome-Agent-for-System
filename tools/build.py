#!/usr/bin/env python3
"""Render README.md from data/.

The README is a build artifact now: `data/entries.jsonl` is the source of
truth, and every table in it is a projection of that file. Hand-editing the
README is the thing this script exists to make pointless — `--check` fails CI
when the file on disk disagrees with what the data renders.

Two modes, one code path:

    python3 tools/build.py --write     # write README.md
    python3 tools/build.py --check     # compare in memory, exit 1 on drift

Determinism is a requirement, not a nicety: no clock, no set iteration, no
reliance on JSON dict order. Every ordering below is an explicit sort key.

The output is assembled as a list of blocks joined by blank lines, with the
horizontal rules inserted by hand. Joining *every* block with `---` is the
easy mistake here: it renders fine and quietly turns 3 rules into 25.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib import points as pointslib  # noqa: E402
from lib.slug import slugify  # noqa: E402

DATA = ROOT / "data"
FIGURE = "images/efficiency-scatter.png"
RULE = "---"

EFFECT_HEADING = "What Agents Have Achieved So Far"

# How each `derivation` value turns a `metric_raw` cell into the number on the
# y axis. The README does not print this breakdown — it is a table of how the
# data is filed, not a sentence a reader of the list needs. The registry stays
# so that a value nobody has described is a hard failure rather than a number
# that quietly reaches the figure with no stated provenance.
DERIVATION_NOTES = {
    "single": "the cell is one speedup",
    "geomean": "the cell gave several speedups; their geometric mean is used",
    "pct": "the cell is a percentage gain, converted as 1 + p%",
    "none": "the cell carries no speed figure, only a correctness or behavior claim",
    "unparsed": "the cell has digits in a shape that is not a parseable multiple",
}


def check_derivations(results: list[dict]) -> None:
    counts: dict[str, int] = {}
    for r in results:
        key = str(r.get("derivation") or "")
        counts[key] = counts.get(key, 0) + 1
    missing = sorted(k for k in counts if k not in DERIVATION_NOTES)
    if missing:
        raise SystemExit(
            "data/results.jsonl has `derivation` values build.py does not describe: "
            f"{missing}. Add them to DERIVATION_NOTES — otherwise a number reaches "
            "the figure with no stated provenance."
        )


# --- loading ---------------------------------------------------------------


def load_jsonl(path: Path) -> list[dict]:
    rows: list[dict] = []
    with path.open(encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{path}:{lineno}: 不是合法 JSON：{exc}") from exc
    return rows


# --- cell helpers ----------------------------------------------------------


def esc(text: str) -> str:
    """A bare pipe or newline would break out of the table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def code(tag: str) -> str:
    return f"`{tag}`"


def join_code(items: list[str]) -> str:
    return " ".join(code(i) for i in items)


def dash(value) -> str:
    return esc(value) if value not in (None, "", []) else "—"


def render_org(entry: dict) -> str:
    """`org_raw` when the cell was never split, otherwise the split parts.

    The raw value wins because splitting is lossy in punctuation and the Org
    column is free-form by design — it holds institutions, author lists, and
    sometimes an institution followed by the authors who did the work.
    """
    if entry.get("org_raw"):
        return esc(entry["org_raw"])
    institutions = list(entry.get("institutions") or [])
    authors = list(entry.get("authors") or [])
    if not institutions and not authors:
        return "—"
    head = " / ".join(institutions)
    tail = "; ".join(authors)
    return esc(f"{head}; {tail}" if head and tail else (head or tail))


def render_venue(entry: dict) -> str:
    """The primary venue, plus any other venue the same work was listed under.

    A work the team listed twice — once at the conference, once at its workshop
    or as a preprint — is one entry carrying `venue_occurrences`, not two rows.
    The occurrences are rendered rather than dropped: they were visible in the
    hand-maintained table, and a merge that loses them is a silent deletion.
    """
    venues = [entry.get("venue")] + [o.get("venue") for o in (entry.get("venue_occurrences") or [])]
    venues = list(dict.fromkeys(v for v in venues if v))

    def is_unqualified(v: str) -> bool:
        # `ACL` next to `ACL (Findings)` names one venue at two precisions, and
        # printing both reads "ACL (also ACL (Findings))". Drop the bare form.
        # `ICLR` next to `ICLR 2025 DL4C` is *not* this case — those are the
        # main conference and its workshop, and both belong in the cell.
        return any(w != v and w.startswith(v) and w[len(v):].lstrip().startswith("(") for w in venues)

    venues = [v for v in venues if not is_unqualified(v)]
    if not venues:
        return "—"
    primary, others = venues[0], venues[1:]
    return esc(f"{primary} (also {', '.join(others)})") if others else esc(primary)


def render_links(links: list[dict]) -> str:
    if not links:
        return "—"
    return " · ".join(f"[{esc(l['kind'])}]({l['url']})" for l in links)


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda e: (-(e.get("year") or 0), e["title"].casefold(), e["id"]))


# --- tables ----------------------------------------------------------------


def render_works_table(entries: list[dict], view: str, tags_key: str) -> str:
    out = ["| Year | Work | Venue | Org | Level | Tags | Links |", "|---|---|---|---|---|---|---|"]
    for e in sort_entries(entries):
        block = e.get(view) or {}
        out.append(
            "| {year} | {title} | {venue} | {org} | {levels} | {tags} | {links} |".format(
                year=dash(e.get("year")),
                title=esc(e["title"]),
                venue=render_venue(e),
                org=render_org(e),
                levels=join_code(e.get("levels") or []) or "—",
                tags=join_code(block.get(tags_key) or []) or "—",
                links=render_links(e.get("links") or []),
            )
        )
    return "\n".join(out)


def render_pr_table(entries: list[dict]) -> str:
    out = ["| Year | PR | Repo | Org | Level | Goal |", "|---|---|---|---|---|---|"]
    for e in sort_entries(entries):
        pr = e.get("pr") or {}
        title = esc(e["title"])
        url = pr.get("url") or ""
        cell = f"[{title}]({url})" if url else title
        out.append(
            "| {year} | {pr} | {repo} | {org} | {levels} | {tags} |".format(
                year=dash(e.get("year")),
                pr=cell,
                repo=dash(pr.get("repo_display")),
                org=render_org(e),
                levels=join_code(e.get("levels") or []) or "—",
                tags=join_code((e.get("part2") or {}).get("goals") or []) or "—",
            )
        )
    return "\n".join(out)


# --- prose blocks ----------------------------------------------------------

TAXONOMY_LEAD = """## Taxonomy

Every entry carries a **research level**, which distinguishes *what is being measured or optimized*:

| Level | Name | What it covers |
|---|---|---|
{level_rows}

L1/L2 measure the **agent**; L3/L4 measure the **system**.

**How to read the tables.**

- **Part I** is one flat, year-sorted table: agent-method works are hard to sort into a single "primary" bucket, so instead of subsections every entry carries up to 3 **facet tags** describing all the agent aspects it involves — filter by scanning tags, not sections.
- **Part II** — subsection = the **system domain** being optimized; tags = the **optimization goals**. A special subsection lists **agent-landed PRs**: real pull requests merged into production OSS projects.
- **Part III** — subsection = the **system domain** under test; tags = what the benchmark **measures**.

Cross-view entries appear once per view but carry a single stable `id`, so the same work is recognizable across Part I, II and III."""

FOOTER = """## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) — in short: add one line to [`data/entries.jsonl`](data/entries.jsonl), run `python3 tools/build.py --write`, and open a PR containing both the data change and the regenerated README.

## Star History

If you find this list useful, please consider giving it a ⭐."""


def render_header(n_entries: int) -> str:
    return f"""# Awesome-Agent-for-System

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Entries](https://img.shields.io/badge/entries-{n_entries}-blue)

> A curated list of papers, blogs, code and benchmarks on **LLM Agents for computer systems** — agents that optimize, generate, operate and evolve systems (kernels, compilers, OS, databases, networks, chips, LLM infra), and systems that are (re)designed to be agent-native.

> **This file is generated.** Edit [`data/entries.jsonl`](data/entries.jsonl) and run `python3 tools/build.py --write`; CI rejects a README that disagrees with the data."""


def render_taxonomy(tax: dict) -> str:
    rows = "\n".join(f"| `{l['id']}` | {l['name']} | {l['short']} |" for l in tax["levels"])
    return TAXONOMY_LEAD.format(level_rows=rows)


def render_toc(tax: dict) -> str:
    lines = ["## Contents", ""]
    lines.append(f"- [{EFFECT_HEADING}](#{slugify(EFFECT_HEADING)})")
    for key in ("I", "II", "III"):
        title = tax["parts"][key]["title"]
        lines.append(f"- [{title}](#{slugify(title)})")
    return "\n".join(lines)


def render_effect_section(tax: dict, entries: list[dict], results: list[dict]) -> str:
    """The 'what has Agent-for-System actually achieved' section.

    Every number is derived from data/results.jsonl; the prose around it is the
    disclosure that has to sit next to the figure for it to be honest.

    The counts come from tools/lib/points.py — the same function tools/plot.py
    draws from. If the two disagreed, the prose would describe a figure that
    does not exist.
    """
    vocabulary = tax["vocabularies"]["facets"]
    plotted, _dropped = pointslib.collect_points(results, entries, vocabulary)
    check_derivations(results)
    excluded = [r for r in results if r.get("selection") == "excluded"]
    candidates = len(results) - len(excluded)
    if not plotted:
        return (
            f"## {EFFECT_HEADING}\n\n"
            "No measurements yet. Fill in `data/results.jsonl` and run "
            "`python3 tools/build.py --write`."
        )

    counts: dict[str, int] = {}
    for p in plotted:
        cls = p["row"]["baseline_class"]
        counts[cls] = counts.get(cls, 0) + 1
    humans = counts.get("human_sota", 0)
    nonsota = counts.get("non_sota", 0)
    unknown = counts.get("unknown", 0)
    scopes = pointslib.scope_order({p["scope"] for p in plotted})
    gray = pointslib.gray_breakdown(plotted)
    gray_n, gray_pr = gray["gray"], gray["pr"]
    gray_else, gray_draft = gray["elsewhere"], gray["draft"]
    unknown_clause = f", and {unknown} whose baseline could not be classified" if unknown else ""

    return f"""## {EFFECT_HEADING}

![Speedups reported by agents on systems tasks, relative to human SOTA]({FIGURE})

**How to read this figure.** The horizontal axis is the **scope** a method works at, narrowest first: {' → '.join(code(s) for s in scopes)}. The vertical axis is **speedup relative to human SOTA**, on a log scale — and the dashed line at `1.0×` *is* human SOTA. **A point above the line beat the best human-written implementation it was compared against; a point below it did not.**

The figure holds **{len(plotted)} points** — {humans} measured against a human SOTA baseline and {nonsota} against a weaker, non-human one{unknown_clause}. They come from the {candidates} measurements the team has collected so far.

**These are the authors' own numbers, not a benchmark.** Every value is the one the work's authors reported, on their own hardware, at their own shapes, against a baseline of their own choosing. This is a collection of published claims, not a reproduction. Two points far apart vertically may not be measuring the same thing at all — read the figure for order of magnitude, not for a ranking.

- **Faded points are not read the same way as solid ones.** A faded point was measured against something other than a tuned human implementation — `torch.compile`, PyTorch eager, a compiler's default settings, a single frontier model. The speedup is real, but it is a speedup over a weak default; those points share the axis so that they stay visible, not so that they can be ranked against the solid ones.
- **Color is the work's topic**, taken from its Part I tags. {gray_n} of the points are gray because those works do not carry the tags the colors are drawn from: {gray_pr} are agent-landed pull requests, {gray_else} are filed only under Part II or III, and {gray_draft} are not in the catalog below yet. Gray means *not yet categorized*, not *not measured*.
- **A work can appear more than once.** A method that reported results at two scopes — a single kernel *and* a whole model — is plotted at both, because those are two different experiments. Where one cell gave several speedups for the same experiment, the point shows their geometric mean.
- **No point is the best of several.** Where the same comparison was reported more than once, the figure keeps the measurement made against the stronger baseline. A number is never swapped for a larger one.
- **One measurement is deliberately absent**, as out of scope: the work is a general agent rather than a systems optimization. Its entry still appears in the tables below."""


# --- document --------------------------------------------------------------


def _render_talks(entry: dict) -> str:
    """The reports a rolled-up workshop row swallowed, folded away.

    Folded because a row like "NVIDIA GTC 2026" stands for a dozen talks, and
    printing them inline would bury the table. Folded with `<details>` rather
    than an indent: a blank line followed by a 4-space-indented list is an
    *indented code block* in GFM, so the talks would render as monospace text.
    """
    talks = entry.get("talks") or []
    if not talks:
        return ""
    lines = [
        "<details>",
        f"<summary><b>{esc(entry['title'])}</b> — {len(talks)} {'talk' if len(talks) == 1 else 'talks'}</summary>",
        "",
    ]
    for t in talks:
        speakers = t.get("speakers") or []
        suffix = f" — {'; '.join(esc(s) for s in speakers)}" if speakers else ""
        lines.append(f"- {esc(t['title'])}{suffix} ({render_links(t.get('links') or [])})")
    lines += ["", "</details>"]
    return "\n".join(lines)


def build(tax: dict, entries: list[dict], results: list[dict]) -> str:
    parts = tax["parts"]
    blocks: list[str] = []

    blocks.append(render_header(len(entries)))
    blocks.append(render_taxonomy(tax))
    blocks.append(RULE)
    blocks.append(render_toc(tax))
    blocks.append(RULE)
    blocks.append(render_effect_section(tax, entries, results))
    blocks.append(RULE)

    p1 = parts["I"]
    facet_line = " · ".join(code(v) for v in tax["vocabularies"]["facets"])
    blocks.append(
        f"## {p1['title']}\n\n*{p1['blurb']}*\n\n**{p1['tag_label']}:** {facet_line}"
    )
    blocks.append(render_works_table([e for e in entries if e.get("part1")], "part1", "facets"))

    p2 = parts["II"]
    blocks.append(f"## {p2['title']}\n\n*{p2['blurb']}*")
    for section in p2["sections"]:
        blocks.append(f"### {section['name']}\n\n*{section['blurb']}*")
        if section.get("kind") == "pr":
            blocks.append(render_pr_table([e for e in entries if e.get("pr")]))
            continue
        rows = [
            e for e in entries
            if e.get("part2") and e["part2"].get("section") == section["name"]
        ]
        blocks.append(render_works_table(rows, "part2", "goals"))
        folded = [_render_talks(e) for e in sort_entries(rows)]
        folded = [f for f in folded if f]
        if folded:
            blocks.append("\n\n".join(folded))

    blocks.append(RULE)

    p3 = parts["III"]
    blocks.append(f"## {p3['title']}\n\n*{p3['blurb']}*")
    for section in p3["sections"]:
        blocks.append(f"### {section['name']}\n\n*{section['blurb']}*")
        rows = [e for e in entries if e.get("part3") and e["part3"].get("section") == section["name"]]
        blocks.append(render_works_table(rows, "part3", "measures"))

    blocks.append(RULE)
    blocks.append(FOOTER)

    text = "\n\n".join(b.strip("\n") for b in blocks if b.strip())
    return text.rstrip("\n") + "\n"


# --- entry point -----------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="写入 README.md")
    mode.add_argument("--check", action="store_true", help="只比对，不一致则退出码 1")
    ap.add_argument("--data", type=Path, default=DATA)
    ap.add_argument("--out", type=Path, default=ROOT / "README.md")
    args = ap.parse_args()

    tax = json.loads((args.data / "taxonomy.json").read_text(encoding="utf-8"))
    entries = load_jsonl(args.data / "entries.jsonl")
    results_path = args.data / "results.jsonl"
    results = load_jsonl(results_path) if results_path.exists() else []

    text = build(tax, entries, results)

    if args.write:
        args.out.write_text(text, encoding="utf-8")
        print(f"写入 {args.out.name}：{len(entries)} 条目、{len(results)} 次测量、{len(text.splitlines())} 行")
        return 0

    current = args.out.read_text(encoding="utf-8") if args.out.exists() else ""
    if current == text:
        print(f"{args.out.name} 与 data/ 一致")
        return 0

    import difflib

    diff = list(
        difflib.unified_diff(
            current.splitlines(), text.splitlines(),
            fromfile=f"{args.out.name}（现状）", tofile=f"{args.out.name}（由 data/ 重算）",
            lineterm="", n=2,
        )
    )
    head = diff[:400]
    sys.stderr.write("\n".join(head) + "\n")
    if len(diff) > len(head):
        sys.stderr.write(f"...（另有 {len(diff) - len(head)} 行未显示）\n")
    sys.stderr.write(f"\n{args.out.name} 与 data/ 不一致：共 {len(diff)} 行差异。\n")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
