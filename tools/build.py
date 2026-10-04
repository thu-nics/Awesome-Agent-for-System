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

EFFECT_HEADING = "效果总览：Agent for AI System 现在做到哪了"

# How each `derivation` value turns a `metric_raw` cell into the number on the
# y axis. The README lists only the values actually present in the data, with
# their counts — an earlier draft of this prose documented a `pct` branch that
# no row used while leaving `none` and `unparsed`, which 7 rows do use,
# undescribed. Anything missing here is a hard failure rather than a silently
# thinner sentence.
DERIVATION_NOTES = {
    "single": "单元格就是一个倍数",
    "geomean": "单元格给出多个倍数，取几何平均，例如 `3.2× / 2.1×`",
    "pct": "单元格是百分比增幅，按 `1 + p%` 换算",
    "none": "单元格没有速度指标，只给了正确性或行为描述，不提数",
    "unparsed": "单元格有数字，但形态不是可解析的倍数，不提数",
}


def render_derivations(results: list[dict]) -> str:
    counts: dict[str, int] = {}
    for r in results:
        key = str(r.get("derivation") or "")
        counts[key] = counts.get(key, 0) + 1
    missing = sorted(k for k in counts if k not in DERIVATION_NOTES)
    if missing:
        raise SystemExit(
            "data/results.jsonl 里出现了 build.py 没记录过的 derivation 值："
            f"{missing}。请在 DERIVATION_NOTES 里补上说明，否则 README 的口径说明会漏掉它。"
        )
    parts = [
        f"`{k}` {counts[k]} 条（{DERIVATION_NOTES[k]}）"
        for k in sorted(counts, key=lambda k: (-counts[k], k))
    ]
    return "；".join(parts)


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
    excluded = [r for r in results if r.get("selection") == "excluded"]
    candidates = len(results) - len(excluded)
    if not plotted:
        return (
            f"## {EFFECT_HEADING}\n\n"
            "尚无测量数据。填入 `data/results.jsonl` 后重跑 `tools/build.py --write`。"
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
    untraceable = sum(1 for p in plotted if p["linked"] == "none")
    unknown_clause = f"，{unknown} 个 baseline 身份待定" if unknown else ""
    derivations = render_derivations(results)

    return f"""## {EFFECT_HEADING}

![Agent 在各类系统优化任务上相对 human SOTA 的加速比]({FIGURE})

**这张图在说什么。** 横轴是作用的范围（{' → '.join(code(s) for s in scopes)}），纵轴是相对 **human SOTA** 的归一化加速比（对数刻度），`1.0×` 虚线即 human SOTA——**点落在线上方才算真的赢过人类最优实现**。

**口径说明**（读图前请先读这段）：

- 数据来自团队汇总表的测量列，已迁入 [`data/results.jsonl`](data/results.jsonl)。原值一律保留在 `metric_raw` 字段，未做四舍五入，也未做择优替换。
- 纵轴数值由 `metric_raw` 派生，派生方式记在每条测量的 `derivation` 字段。{len(results)} 次测量里：{derivations}。
- **baseline 是否算 human SOTA 由规则判定，依据逐条写在 `baseline_reason` 字段。** 核心规则：对照是生产项目当前的 `main`/`release` 分支，或明示为官方实现、专家手调、cuBLAS / vLLM / TensorRT-LLM 等成熟工程实现者，算 human SOTA；对照是 `torch.compile`、PyTorch eager / reference、编译器默认配置或单一前沿模型者，不算。**「human SOTA」在这里指「目前被公认的人类工程基线」，不是「人类历史最好成绩」。**
- 同一工作多次测量**不取最大值**：全部保留，每个作用范围（同一个 scope）里至多一条标 `selected` 参与出图，其余标 `superseded` 留档可查，选中理由写在 `selection_reason`。同一个工作在两个 scope 上各有一条 `selected` 是正常的——那是两组不同的实验。
- 非 human SOTA 的 baseline 点位画成半透明，**但仍与其余点共用同一根纵轴**——半透明表示「这个倍数不是相对人类最优实现的倍数」，不表示数据不可靠。
- **颜色是该条目在 Part I 的 facet 标签**（沿 `entry_id` 追到目录条目取得）。{gray_n} 个点画成灰色，表示这套 facet 词表盖不到它：{gray_pr} 个来自 Agent-Landed PRs 小节，{gray_else} 个所属条目只列在 Part II/III（目录给它们的是 `goals`/`measures`，不是 `facets`），{gray_draft} 个所对应的条目还没并入目录。灰色是「缺分类」，不是「缺数据」。
- 共 {len(plotted)} 个点（{humans} 个对照 human SOTA，{nonsota} 个对照非 SOTA{unknown_clause}），由 {candidates} 次测量中选出。其中 {len(plotted) - untraceable} 个能经 `entry_id` 追到下面 Part I / II / III 里的条目，另外 {untraceable} 个对应的条目还没并入目录。
- 另有 {len(excluded)} 次测量标 `selection: excluded`，**口径上不属于这张图**（例如工作是通用 agent、不对应系统优化任务），排除理由逐条写在 `selection_reason`。这类测量不画点，但条目本身仍留在下面的表格里。

**这张图不是什么。** 它是各家**自报最优值**的汇总，不是独立复现的横向评测：不同工作的硬件、shape、batch、度量口径各不相同，跨点比较只能看量级，不能看排名。"""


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
        f"<summary><b>{esc(entry['title'])}</b> — {len(talks)} 个报告</summary>",
        "",
    ]
    for t in talks:
        speakers = t.get("speakers") or []
        suffix = f" — {'; '.join(esc(s) for s in speakers)}" if speakers else ""
        lines.append(f"- {esc(t['title'])}{suffix}（{render_links(t.get('links') or [])}）")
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
