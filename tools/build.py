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
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib import points as pointslib  # noqa: E402
from lib.slug import Slugger  # noqa: E402

DATA = ROOT / "data"
FIGURE = "images/efficiency-scatter.png"
OVERVIEW_FIGURE = "images/overview.png"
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

- **Part I** — subsection = an **agent facet**. A work is usually several at once, so it is listed under each of its facets and the rows do not add up to the number of works. The Tags column shows the other facets each row also carries.
- **Part II** — subsection = the **system domain** being optimized; tags = the **optimization goals**. A special subsection lists **agent-landed PRs**: real pull requests merged into production OSS projects.
- **Part III** — subsection = the **system domain** under test; tags = what the benchmark **measures**.

Cross-view entries appear once per view but carry a single stable `id`, so the same work is recognizable across Part I, II and III."""

FOOTER = """## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) — in short: add one line to [`data/entries.jsonl`](data/entries.jsonl), run `python3 tools/build.py --write`, and open a PR containing both the data change and the regenerated README.

## Star History

If you find this list useful, please consider giving it a ⭐."""


def render_header(entries: list[dict]) -> str:
    """The title and the two badges under it.

    The list used to carry a "last updated" badge with a hand-written month in
    it. A generated file cannot honestly have one: the build has no clock (that
    would make every run produce a different file and `--check` could never
    pass), and a hand-maintained date is one nobody remembers to bump. What the
    data does know is the span the list covers, so that is what the badge says —
    derived, so it moves on its own, and it moves because someone added a work,
    not because a day passed.

    The span is in months, and stops there on purpose. The source sheet's date
    column is a real datetime, but a third of its rows fall on the 1st of a
    month, i.e. the day is a placeholder typed by someone who only knew the
    month; the rest of the column is not a date at all (`2026年07月`, `2025.9`,
    ranges like `2026-05-22 to 2026-05-23`). `migrate.py` resolves all of these
    to `YYYY-MM`. A day-precision badge would be inventing the digits.

    The upper bound in particular is not "today". It is the latest *scheduled*
    venue in the data, which can be a future date — the closing end of the span
    means the list reaches that far, not that anything was measured by then.

    The overview figure closes the masthead, with no heading and no prose of its
    own: it is a picture of the corpus, and it reads as part of the description
    above it rather than as a section a reader navigates to. tools/plot_overview.py
    draws the PNG; this function only emits the reference.

    There used to be a second blockquote here saying the file is generated and
    that editing it by hand is pointless. It moved to CONTRIBUTING.md, which has
    to teach the whole workflow anyway: a reader who needs that warning will
    not be reading the README's masthead, and a reader who is reading it has
    already decided whether to contribute. `--check` and CI are the actual
    enforcement; the sentence was only ever a signpost to them.
    """
    months = sorted({e["date"] for e in entries if e.get("date")})
    # shields.io: `_` renders as a space and a single `-` separates the label
    # from the message, so a literal hyphen in the message has to be doubled.
    # `2022--10_to_2026--11` renders as "2022-10 to 2026-11".
    if not months:
        coverage = "—"
    elif months[0] == months[-1]:
        coverage = months[0].replace("-", "--")
    else:
        coverage = months[0].replace("-", "--") + "_to_" + months[-1].replace("-", "--")
    return f"""# Awesome-Agent-for-System

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Entries](https://img.shields.io/badge/entries-{len(entries)}-blue)
![Coverage](https://img.shields.io/badge/covers-{coverage}-green)

> A curated list of papers, blogs, code and benchmarks on **LLM Agents for computer systems** — agents that optimize, generate, operate and evolve systems (kernels, compilers, OS, databases, networks, chips, LLM infra), and systems that are (re)designed to be agent-native.

![The four dimensions of this list]({OVERVIEW_FIGURE})"""


def render_taxonomy(tax: dict) -> str:
    rows = "\n".join(f"| `{l['id']}` | {l['name']} | {l['short']} |" for l in tax["levels"])
    return TAXONOMY_LEAD.format(level_rows=rows)


def heading_plan(tax: dict) -> list[tuple[int, str]]:
    """Every heading the finished README carries, in document order.

    Two things need this list and they must agree. The Contents block links to
    some of these headings, and GitHub decides an anchor by counting repeats of
    the heading *text* from the top of the document — so the same title gets a
    different anchor depending on where it sits. Eight section names appear
    under both Part II and Part III, which is exactly that case.

    That makes this order load-bearing, and it is why headings the Contents
    block never links to are in here too: `## Contents` itself, and the ones in
    the tail. Leaving them out would shift every count after them.

    It is also why build() re-derives the headings from the rendered text and
    compares: this list is a second copy of something the document already
    says, and a second copy is a thing that drifts.
    """
    plan: list[tuple[int, str]] = [(2, "Taxonomy"), (2, "Contents"), (2, EFFECT_HEADING)]
    plan.append((2, tax["parts"]["I"]["title"]))
    plan += [(3, f) for f in tax["vocabularies"]["facets"]]
    for key in ("II", "III"):
        plan.append((2, tax["parts"][key]["title"]))
        plan += [(3, s["name"]) for s in tax["parts"][key]["sections"]]
    plan += [(2, "Contributing"), (2, "Star History")]
    return plan


def anchored(plan: list[tuple[int, str]]) -> list[tuple[int, str, str]]:
    slug = Slugger()
    return [(level, text, slug.slug(text)) for level, text in plan]


def render_toc(tax: dict, anchors: list[tuple[int, str, str]]) -> str:
    """The Contents block, from the same heading list the document uses.

    Every `###` heading in the document sits under Part I, II or III — the
    masthead, Taxonomy, the effect section and the tail have no subsections — so
    the rule is just "link the four `##` headings that have content under them,
    and every `###`", with the subsections indented one step.
    """
    linked = {EFFECT_HEADING, tax["parts"]["I"]["title"],
              tax["parts"]["II"]["title"], tax["parts"]["III"]["title"]}
    lines = ["## Contents", ""]
    for level, text, anchor in anchors:
        if level == 2 and text not in linked:
            continue
        indent = "  " if level == 3 else ""
        lines.append(f"{indent}- [{text}](#{anchor})")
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
    if not plotted:
        return (
            f"## {EFFECT_HEADING}\n\n"
            "No measurements yet. Fill in `data/results.jsonl` and run "
            "`python3 tools/build.py --write`."
        )

    unknown = sum(1 for p in plotted if p["row"]["baseline_class"] == "unknown")
    per_scope = collections.Counter(p["scope"] for p in plotted)
    # The shape of the field is the point of the section: the evidence is dense
    # at the small end and thins out as the unit of work grows. Counted from the
    # same points the figure draws, so the sentence cannot outlive the picture.
    narrow = per_scope.get(pointslib.SCOPE_NARROWEST, 0)   # one operator, verified in isolation
    distributed = per_scope.get(pointslib.SCOPE_WIDEST, 0)
    gray = pointslib.gray_breakdown(plotted)
    unknown_clause = (
        f" A further {unknown} could not be classified either way."
        if unknown else ""
    )

    return f"""## {EFFECT_HEADING}

![Speedups reported by agents on systems tasks, relative to human SOTA]({FIGURE})

Agents are already beating tuned human implementations on systems work. This figure maps where. Horizontal position is the **scope** a method works at, narrowest on the left; vertical position is its **speedup over human SOTA** on a log scale. The dashed line at `1.0×` is human SOTA itself, so a point above it beat the best human-written implementation it was compared against.

**The results thin out as the scope widens.** {narrow} of the {len(plotted)} points target a single kernel — one operator, specifiable and verifiable in isolation — and only {distributed} reach a distributed system. Progress is densest exactly where the problem is smallest; the open question is no longer whether an agent can beat a human kernel, but how far up the stack that carries.

Faded points were measured against something other than a tuned human implementation — `torch.compile`, PyTorch eager, a compiler's defaults. Gray points are work the Part I tags do not reach: agent-landed pull requests, entries filed only under Part II or III, and work not yet cataloged below.{unknown_clause}

**Every value is the authors' own.** Reported on their hardware, at their shapes, against a baseline of their own choosing — never the largest of several numbers they gave. This is a map of what has been claimed, not a benchmark."""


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


def check_headings(text: str, plan: list[tuple[int, str]]) -> None:
    """The rendered document's headings must be the ones the plan promised.

    heading_plan() exists so the Contents block can compute GitHub's anchors,
    but it is a second copy of the document's own structure. If the two drift —
    a section renamed in taxonomy.json, a Part added without a plan entry — the
    Contents block silently links to anchors that do not exist. This turns that
    into a failure at build time.
    """
    found = [(len(m.group(1)), m.group(2))
             for m in re.finditer(r"^(#{2,3}) (.+)$", text, re.MULTILINE)]
    if found != plan:
        for i, (a, b) in enumerate(zip(found, plan)):
            if a != b:
                raise SystemExit(
                    f"heading {i} is {a} in the rendered README but {b} in "
                    "heading_plan(); the Contents anchors are computed from the "
                    "plan, so they would point at the wrong headings."
                )
        raise SystemExit(
            f"the README has {len(found)} `##`/`###` headings and heading_plan() "
            f"has {len(plan)}; the first {min(len(found), len(plan))} agree."
        )


def build(tax: dict, entries: list[dict], results: list[dict]) -> str:
    parts = tax["parts"]
    anchors = anchored(heading_plan(tax))
    blocks: list[str] = []

    blocks.append(render_header(entries))
    blocks.append(render_taxonomy(tax))
    blocks.append(RULE)
    blocks.append(render_toc(tax, anchors))
    blocks.append(RULE)
    blocks.append(render_effect_section(tax, entries, results))
    blocks.append(RULE)

    p1 = parts["I"]
    part1 = [e for e in entries if e.get("part1")]
    blocks.append(
        f"## {p1['title']}\n\n*{p1['blurb']}*\n\n"
        f"**{len(part1)} works, "
        f"{sum(len(e['part1'].get('facets') or []) for e in part1)} rows.**"
    )
    for facet in tax["vocabularies"]["facets"]:
        rows = [e for e in part1 if facet in (e["part1"].get("facets") or [])]
        blocks.append(f"### {facet}\n\n*{len(rows)} works*")
        blocks.append(render_works_table(rows, "part1", "facets"))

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
    text = text.rstrip("\n") + "\n"
    check_headings(text, heading_plan(tax))
    return text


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
