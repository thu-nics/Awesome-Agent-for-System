#!/usr/bin/env python3
"""Render the list pages from data/.

The pages are build artifacts now: `data/entries.jsonl` is the source of truth,
and every table on every page is a projection of that file. Hand-editing a page
is the thing this script exists to make pointless — `--check` fails CI when a
page on disk disagrees with what the data renders.

Four pages come out of the one data set. The three Parts are 95% of the output,
and a reader who wants Part II should not have to scroll past Part I to reach it:

    README.md          masthead, Taxonomy, Contents, the effect figure, footer
    agent-methods.md   Part I
    system-domains.md  Part II
    benchmarks.md      Part III

Two modes, one code path:

    python3 tools/build.py --write     # write all four pages
    python3 tools/build.py --check     # compare in memory, exit 1 on drift

Determinism is a requirement, not a nicety: no clock, no set iteration, no
reliance on JSON dict order. Every ordering below is an explicit sort key.

Each page is assembled as a list of blocks joined by blank lines, with the
horizontal rules inserted by hand. Joining *every* block with `---` is the easy
mistake here: it renders fine and quietly turns 3 rules into 25.
"""

from __future__ import annotations

import argparse
import collections
import itertools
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

README_PAGE = "README.md"
TITLE = "Awesome-Agent-for-System"

# The keys `taxonomy.json` uses for the three Parts. They are also the values
# the pages carry, so this is the one place a filename becomes a Part.
PART_I = "I"
PART_II = "II"
PART_III = "III"

# The heading of a page's own table of contents. On the Part pages it sits at
# the same level as the sections, so anything that walks headings has to be
# able to tell it apart from one.
TOC_HEADING = "Contents"

# The pages, in the order a reader meets them. The filenames are literals and
# not derived from the Part titles in taxonomy.json: a title is prose that gets
# reworded, and every Contents link and every outside deep link points at these
# names.
PAGES = [
    (README_PAGE, None),
    ("agent-methods.md", PART_I),
    ("system-domains.md", PART_II),
    ("benchmarks.md", PART_III),
]

# The only two README headings its Contents links to. The page's own Contents
# heading and the tail sit in the plan too — they have to, or the anchor counts
# would shift — but they are not navigation targets.
README_LINKED = ("Taxonomy", EFFECT_HEADING)

# How each `derivation` value turns a `metric_raw` cell into the number on the
# y axis. The README does not print this breakdown — it is a table of how the
# data is filed, not a sentence a reader of the list needs. The registry stays
# so that a value nobody has described is a hard failure rather than a number
# that quietly reaches the figure with no stated provenance.
DERIVATION_NOTES = {
    "single": "the cell is one speedup",
    "geomean": "the cell gave several speedups; their geometric mean is used",
    "ratio": "ratio of two matched measurements or two scores against a common reference",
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
    """Show work affiliations only; authors and legacy raw text are metadata.

    An unknown affiliation stays unknown rather than falling back to a person
    or an unreviewed migration cell that may contain author names.
    """
    institutions = entry.get("institutions") or []
    return esc(" / ".join(institutions)) if institutions else "—"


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
    """Render the Agent-Landed table from confirmed upstream merges."""
    merged = [e for e in entries if (e.get("pr") or {}).get("merge_status") == "merged"]
    out = ["| Year | PR | Repo | Org | Level | Goal |", "|---|---|---|---|---|---|"]
    for e in sort_entries(merged):
        pr = e["pr"]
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

- **Part I** ([agent-methods.md](agent-methods.md)) — subsection = an **agent facet**. A work is usually several at once, so it is listed under each of its facets and the rows do not add up to the number of works. The Tags column shows the other facets each row also carries.
- **Part II** ([system-domains.md](system-domains.md)) — subsection = the **system domain** being optimized; tags = the **optimization goals**. A special subsection lists **agent-landed PRs**: real pull requests merged into production OSS projects.
- **Part III** ([benchmarks.md](benchmarks.md)) — subsection = the **system domain** under test; tags = what the benchmark **measures**.

Cross-view entries appear once per view but carry a single stable `id`, so the same work is recognizable across all three pages."""

FOOTER = """## Contributing

Have a paper, benchmark, measurement, or correction to share? **Ask your agent** to read [CONTRIBUTING.md](CONTRIBUTING.md), verify the change against the original source, and open a pull request.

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
    ranges like `2026-05-22 to 2026-05-23`). The one-time migration resolved all
    of these to `YYYY-MM`. A day-precision badge would be inventing the digits.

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
    return f"""# {TITLE}

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Entries](https://img.shields.io/badge/entries-{len(entries)}-blue)
![Coverage](https://img.shields.io/badge/covers-{coverage}-green)

> AI agents collect every entry and maintain the entire catalog for researchers studying **LLM agents for computer systems**. Explore papers, technical posts, code, and benchmarks on how agents build, optimize, and operate systems, from kernels and compilers to databases, networks, chips, and LLM infrastructure. The catalog also covers systems designed around agents.

![The four dimensions of this list]({OVERVIEW_FIGURE})"""


def render_taxonomy(tax: dict) -> str:
    rows = "\n".join(f"| `{l['id']}` | {l['name']} | {l['short']} |" for l in tax["levels"])
    return TAXONOMY_LEAD.format(level_rows=rows)


def page_plan(tax: dict, part: str | None) -> list[tuple[int, str]]:
    """Every heading one page carries, in document order.

    Two things need this list and they must agree. The Contents blocks link to
    some of these headings, and GitHub decides an anchor by counting repeats of
    the heading *text* from the top of the **file** — so the same title gets a
    different anchor depending on where it sits.

    That counter being per file is the reason this is now a plan per page rather
    than one for the whole README. Eight section names appear under both Part II
    and Part III; while both lived in one file, the Part III copies needed `-1`
    suffixes. Apart, each page counts from zero and they get plain anchors.

    Order is load-bearing all the same (the counting is positional), and it is
    why headings a Contents block never links to are in here too: `Contents`
    itself, and the ones in the tail. Leaving them out would shift every count
    after them.

    It is also why build() re-derives the headings from the rendered text and
    compares: this list is a second copy of something the page already says, and
    a second copy is a thing that drifts.
    """
    if part is None:
        # The masthead title is an `#`, so it is in the plan like any other
        # heading. Nothing links to its anchor, but the plan has to be complete:
        # a heading the page carries and the plan omits is exactly the drift
        # check_headings() exists to catch.
        return [(1, TITLE), (2, "Taxonomy"), (2, TOC_HEADING),
                (2, EFFECT_HEADING), (2, "Contributing")]
    # The Part pages invert the levels the single file used: the Part title is
    # the page's `#`, and its sections are `##` — level with the Contents block.
    if part == PART_I:
        sections = list(tax["vocabularies"]["facets"])
    else:
        sections = [s["name"] for s in tax["parts"][part]["sections"]]
    return ([(1, tax["parts"][part]["title"]), (2, TOC_HEADING)]
            + [(2, name) for name in sections])


def anchored(plan: list[tuple[int, str]]) -> list[tuple[int, str, str]]:
    """Headings → (level, text, anchor). One Slugger per page, never shared.

    Reusing one across pages would keep counting after the first page's repeats,
    so `benchmarks.md` would inherit the `-1` suffixes that Part III only needed
    while it shared a file with Part II — anchors that do not exist in it.
    """
    slug = Slugger()
    return [(level, text, slug.slug(text)) for level, text in plan]


def render_readme_toc(tax: dict, anchors: dict[str, list[tuple[int, str, str]]]) -> str:
    """README's Contents: two of its own headings, then the three Part pages.

    A Part links to its *file* rather than to an anchor inside it — the reader
    lands at the top of the page either way, and a bare filename cannot rot the
    way a fragment can. Each section below it links into that page's anchors.
    """
    lines = [f"## {TOC_HEADING}", ""]
    for _level, text, anchor in anchors[README_PAGE]:
        if text in README_LINKED:
            lines.append(f"- [{text}](#{anchor})")
    for filename, part in PAGES:
        if part is None:
            continue
        lines.append(f"- [{tax['parts'][part]['title']}]({filename})")
        for level, text, anchor in anchors[filename]:
            if level != 2 or text == TOC_HEADING:
                continue
            lines.append(f"  - [{text}]({filename}#{anchor})")
    return "\n".join(lines)


def render_page_toc(anchors: list[tuple[int, str, str]]) -> str:
    """A Part page's own Contents, all of it in the same file.

    Same-file anchors, so the fragments are bare. The page title is not listed:
    it is the top of the file the reader is already on.
    """
    lines = [f"## {TOC_HEADING}", ""]
    for level, text, anchor in anchors:
        if level != 2 or text == TOC_HEADING:
            continue
        lines.append(f"- [{text}](#{anchor})")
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
    measurements = []
    for scope in pointslib.scope_order(per_scope):
        groups = pointslib.chronological_groups(plotted, scope)
        for point in itertools.chain.from_iterable(groups):
            row = point["row"]
            links = row.get("links") or (point["entry"] or {}).get("links") or []
            source = f"[source]({links[0]['url']})" if links else "—"
            work = esc(point["label"])
            work_date = point["date"] or "Undated"
            if row.get("work_date_source"):
                work_date = f"[{work_date}]({row['work_date_source']})"
            note = row.get("source_note") or ""
            if "speedup_inputs" in row:
                reported = row.get("verified_metric") or row.get("metric_raw")
                if reported:
                    note = f"{reported.rstrip('.')}. {note}".strip()
            note = note or row.get("metric_raw") or "—"
            measurements.append(
                f"| {scope} | {work_date} | {work} | {point['y']:g}× | {esc(row.get('baseline_raw') or '—')} | "
                f"{esc(note)} | {source} |"
            )
    table = "\n".join(measurements)
    unknown_clause = f" {unknown} comparisons have an unclassified baseline." if unknown else ""

    return f"""## {EFFECT_HEADING}

![Speedups on systems tasks relative to each measurement's stated baseline]({FIGURE})

The figure contains **{len(plotted)} measurements**, including {narrow} at single-operator scope and {distributed} at multi-instance or distributed scope. Within each column, works run from earlier to later by work date. Preprints use their v1 submission date, PRs their opening date, and competition entries the public event date. Month-only dates retain the precision of the catalog. Horizontal spacing shows order. Variants of a work sit together, and a work evaluated at multiple scopes appears in each applicable column. Multi-kernel includes operator sequences and suites that span single and fused operators. Distributed includes coordinated ranks or parallel devices on a single node.

The dashed **1×** line means parity with each point’s own baseline. Solid markers use expert implementations or production software. Faded markers use other comparators such as eager execution, compiler defaults, initial implementations or automated search. Squares identify pull request benchmarks, including unmerged submissions. Colors identify the first [agent method tag](agent-methods.md) assigned to each work. Gray marks measurements with no assigned method tag.{unknown_clause}

<details>
<summary>Measurements, baselines and sources ({len(plotted)} points)</summary>

Larger values indicate higher throughput or shorter runtime. Some papers report benchmark scores with fallback for failed runs. The notes identify the reported statistic or the source values used in our calculation. Ratios and geometric means computed here use the published precision and are rounded to at most four decimal places.

| Scope | Work date | Plot label | Speedup | Baseline | Measurement | Evidence |
|---|---|---|---:|---|---|---|
{table}

</details>"""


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


def check_headings(text: str, plan: list[tuple[int, str]], page: str) -> None:
    """The rendered page's headings must be the ones the plan promised.

    page_plan() exists so the Contents blocks can compute GitHub's anchors, but
    it is a second copy of the page's own structure. If the two drift — a
    section renamed in taxonomy.json, a Part added without a plan entry — a
    Contents block silently links to anchors that do not exist. This turns that
    into a failure at build time.

    The regex covers `#` as well as `##`/`###` because a Part page's title is an
    `#`. The page name is in every message: there are four plans now, and
    "heading 3 is wrong" would not say whose.
    """
    found = [(len(m.group(1)), m.group(2))
             for m in re.finditer(r"^(#{1,3}) (.+)$", text, re.MULTILINE)]
    if found != plan:
        for i, (a, b) in enumerate(zip(found, plan)):
            if a != b:
                raise SystemExit(
                    f"{page}: heading {i} is {a} on the page but {b} in its "
                    "plan; the Contents anchors are computed from the plan, so "
                    "they would point at the wrong headings."
                )
        raise SystemExit(
            f"{page} has {len(found)} headings and its plan has {len(plan)}; "
            f"the first {min(len(found), len(plan))} agree."
        )


def check_links(text: str, page: str,
                anchors: dict[str, list[tuple[int, str, str]]]) -> None:
    """Every Contents link must land on a heading that exists, self or cross-file.

    GitHub degrades a fragment it cannot find *silently*: the reader arrives at
    the top of the file and nothing says the anchor was wrong. Within one file
    the links and the headings come from the same list, so they cannot drift —
    but a link that names a *file* can name the wrong file, or a page that is
    not one of ours at all. That is a new way to be wrong, so it gets a check.

    Reads the emitted markdown back rather than the plan, the same way
    check_headings does, so it can only pass if the links actually got written.
    """
    known = {name: {anchor for _level, _text, anchor in plan}
             for name, plan in anchors.items()}
    for target in re.findall(r"\]\(([^)]*)\)", text):
        filename, _hash, fragment = target.partition("#")
        if filename and not filename.endswith(".md"):
            continue          # images, `data/` paths, external URLs
        if filename and filename not in known:
            continue          # CONTRIBUTING.md and friends, which we do not render
        target_page = filename or page
        if fragment and fragment not in known[target_page]:
            raise SystemExit(
                f"{page} links to `{target}`, but {target_page} has no heading "
                "with that anchor — GitHub would drop the reader at the top of "
                "the file without saying so."
            )


def join_blocks(blocks: list[str]) -> str:
    """Blocks joined by blank lines, blank ones dropped, one trailing newline."""
    return "\n\n".join(b.strip("\n") for b in blocks if b.strip()).rstrip("\n") + "\n"


def build_readme(tax: dict, entries: list[dict], results: list[dict],
                 anchors: dict[str, list[tuple[int, str, str]]]) -> str:
    return join_blocks([
        render_header(entries),
        render_taxonomy(tax),
        RULE,
        render_readme_toc(tax, anchors),
        RULE,
        render_effect_section(tax, entries, results),
        RULE,
        FOOTER,
    ])


def build_part(tax: dict, entries: list[dict], part: str,
               anchors: list[tuple[int, str, str]]) -> str:
    """One Part page. Part I keys off facets, Part II and III off their sections."""
    p = tax["parts"][part]
    blocks = [f"# {p['title']}\n\n*{p['blurb']}*"]

    if part == PART_I:
        part1 = [e for e in entries if e.get("part1")]
        blocks.append(
            f"**{len(part1)} works, "
            f"{sum(len(e['part1'].get('facets') or []) for e in part1)} rows.**"
        )
        blocks.append(render_page_toc(anchors))
        for facet in tax["vocabularies"]["facets"]:
            rows = [e for e in part1 if facet in (e["part1"].get("facets") or [])]
            blocks.append(f"## {facet}\n\n*{len(rows)} works*")
            blocks.append(render_works_table(rows, "part1", "facets"))
    else:
        blocks.append(render_page_toc(anchors))
        view, tag_field = ("part2", "goals") if part == PART_II else ("part3", "measures")
        for section in p["sections"]:
            blocks.append(f"## {section['name']}\n\n*{section['blurb']}*")
            if section.get("kind") == "pr":
                blocks.append(render_pr_table(entries))
                continue
            rows = [e for e in entries
                    if e.get(view) and e[view].get("section") == section["name"]]
            blocks.append(render_works_table(rows, view, tag_field))
            if part != PART_II:
                continue
            # A rolled-up workshop row stands for a dozen talks; they fold away
            # under it rather than burying the table.
            folded = [f for f in (_render_talks(e) for e in sort_entries(rows)) if f]
            if folded:
                blocks.append("\n\n".join(folded))

    blocks += [RULE, f"[← Back to the README]({README_PAGE})"]
    return join_blocks(blocks)


def build(tax: dict, entries: list[dict], results: list[dict]) -> list[tuple[str, str]]:
    """All four pages in reading order, as (filename, markdown).

    Each page gets its own heading plan and its own anchor numbering, and both
    checks run per page: the plan against the rendered headings, and the emitted
    links (which now cross files) against every page's anchors.
    """
    anchors = {name: anchored(page_plan(tax, part)) for name, part in PAGES}

    pages: list[tuple[str, str]] = []
    for name, part in PAGES:
        if part is None:
            text = build_readme(tax, entries, results, anchors)
        else:
            text = build_part(tax, entries, part, anchors[name])
        check_headings(text, page_plan(tax, part), name)
        check_links(text, name, anchors)
        pages.append((name, text))
    return pages


# --- entry point -----------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="写入四个生成页面")
    mode.add_argument("--check", action="store_true", help="只比对，不一致则退出码 1")
    ap.add_argument("--data", type=Path, default=DATA)
    ap.add_argument("--out-dir", type=Path, default=ROOT,
                    help="四个生成页面写到哪个目录（默认仓库根）")
    args = ap.parse_args()

    tax = json.loads((args.data / "taxonomy.json").read_text(encoding="utf-8"))
    entries = load_jsonl(args.data / "entries.jsonl")
    results_path = args.data / "results.jsonl"
    results = load_jsonl(results_path) if results_path.exists() else []

    pages = build(tax, entries, results)

    if args.write:
        for name, text in pages:
            (args.out_dir / name).write_bytes(text.encode("utf-8"))
        written = "、".join(f"{name} {len(text.splitlines())} 行" for name, text in pages)
        print(f"写入 {len(pages)} 个页面：{len(entries)} 条目、{len(results)} 次测量；{written}")
        return 0

    drift: list[tuple[str, str, str]] = []
    for name, text in pages:
        path = args.out_dir / name
        current = path.read_bytes().decode("utf-8") if path.exists() else ""
        if current != text:
            drift.append((name, current, text))

    if not drift:
        print(f"{len(pages)} 个页面都与 data/ 一致：" + "、".join(n for n, _ in pages))
        return 0

    import difflib

    # The whole list goes first: this used to compare a single file, so a reader
    # who skims the tail of the output has to be told every page that is stale,
    # not just the last one diffed.
    sys.stderr.write(f"{len(drift)}/{len(pages)} 个页面与 data/ 不一致："
                     + "、".join(n for n, _, _ in drift) + "\n")
    for name, current, text in drift:
        diff = list(difflib.unified_diff(
            current.splitlines(), text.splitlines(),
            fromfile=f"{name}（现状）", tofile=f"{name}（由 data/ 重算）",
            lineterm="", n=2,
        ))
        if not diff:
            sys.stderr.write(f"\n{name} 的行尾格式有差异，请运行 python3 tools/build.py --write 重新生成。\n")
            continue
        head = diff[:200]
        sys.stderr.write("\n" + "\n".join(head) + "\n")
        if len(diff) > len(head):
            sys.stderr.write(f"...（另有 {len(diff) - len(head)} 行未显示）\n")
        sys.stderr.write(f"\n{name}：共 {len(diff)} 行差异。\n")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
