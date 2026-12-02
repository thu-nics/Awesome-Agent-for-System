#!/usr/bin/env python3
"""Validate the data itself, not the pages rendered from it.

`build.py --check` proves the four pages match `data/`. It cannot prove `data/`
is right: a level typed `L5`, a facet name misspelled in a single entry, an id
used twice — none of those stop the build, and the first two make a work
silently disappear from a subsection. This is the check that reads the data as
data: vocabularies, id uniqueness, view references, and the invariants the
README promises about the measurement layer.

Stdlib only, like the rest of the chain that CI runs:

    python3 tools/validate.py      # exit 1 on any error

Warnings are things the data permits but a maintainer should look at; they are
printed and do not change the exit code. Every error is reported, not just the
first — fixing them one at a time through repeated runs is the slow way.
"""

from __future__ import annotations

from datetime import date as calendar_date
import json
import math
import statistics
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build  # noqa: E402
from lib import ids, points  # noqa: E402

DATA = ROOT / "data"

# Every field an entry may carry. A field outside this set is almost always a
# typo (`part1` written `part_1`), and a typo'd view block fails silently: the
# entry renders as belonging to no subsection at all.
ENTRY_FIELDS = {
    "id", "title", "year", "date", "venue", "venue_type", "venue_occurrences",
    "institutions", "authors", "org_raw", "levels", "part1", "part2", "part3",
    "pr", "links", "provenance", "contributors", "talks", "raw_classification",
    "notes", "_migrate", "aliases",
}

LINK_KINDS = {"paper", "blog", "code"}
LINK_SOURCES = {
    "arxiv", "doi", "openreview", "acl", "usenix", "github",
    "primary", "publisher", "program", "acm", "nature", "aaai",
}
PROVENANCE = {"primary", "workshop-only", "no-link"}
VENUE_TYPES = {
    "journal", "conference", "workshop", "preprint", "tech_report",
    "thesis", "blog", "code", "competition", "other", "unknown",
}
BASELINE_CLASSES = {"human_sota", "non_sota", "unknown"}
SELECTIONS = {"selected", "superseded", "excluded"}
VIEWS = ("part1", "part2", "part3", "pr")

_DATE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def load_jsonl(path: Path) -> list[tuple[int, dict]]:
    """(line number, object) pairs — the line is what a maintainer can jump to."""
    rows: list[tuple[int, dict]] = []
    with path.open(encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append((lineno, json.loads(line)))
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{path.name}:{lineno}: 不是合法 JSON：{exc}") from exc
    return rows


def check_links(where: str, entry: dict, errors: list[str]) -> None:
    links = entry.get("links") or []
    if not isinstance(links, list):
        errors.append(f"{where}: `links` 不是列表")
        return
    for i, link in enumerate(links):
        if not isinstance(link, dict):
            errors.append(f"{where}: links[{i}] 不是对象")
            continue
        if link.get("kind") not in LINK_KINDS:
            errors.append(f"{where}: links[{i}].kind 非法：{link.get('kind')!r}")
        if link.get("source") not in LINK_SOURCES:
            errors.append(f"{where}: links[{i}].source 非法：{link.get('source')!r}")
        url = link.get("url")
        if not (isinstance(url, str) and url.startswith("http")):
            errors.append(f"{where}: links[{i}].url 不是 http(s) 链接：{url!r}")

    expected = ids.derive_provenance([l for l in links if isinstance(l, dict)])
    if entry.get("provenance") != expected:
        errors.append(
            f"{where}: `provenance` 是 {entry.get('provenance')!r}，"
            f"按 links 应为 {expected!r}"
        )


def check_part1(where: str, entry: dict, facets: set[str], errors: list[str]) -> None:
    p1 = entry.get("part1")
    if p1 is None:
        return
    if not isinstance(p1, dict):
        errors.append(f"{where}: `part1` 不是对象")
        return
    for key in sorted(set(p1) - {"facets"}):
        errors.append(f"{where}: part1 有未知字段 `{key}`")
    values = p1.get("facets")
    if not isinstance(values, list) or not values:
        # An empty list is not "no facets", it is "this entry is in Part I but
        # in none of its subsections" — it would render nowhere.
        errors.append(f"{where}: `part1.facets` 必须是非空列表")
        return
    bad = sorted(set(values) - facets)
    if bad:
        errors.append(f"{where}: `part1.facets` 有词表外的值：{bad}")


def check_part2(where: str, entry: dict, tax: dict,
                sections: set[str], goals: set[str], errors: list[str]) -> None:
    p2 = entry.get("part2")
    if p2 is None:
        return
    if not isinstance(p2, dict):
        errors.append(f"{where}: `part2` 不是对象")
        return
    for key in sorted(set(p2) - {"section", "goals", "kind"}):
        errors.append(f"{where}: part2 有未知字段 `{key}`")
    section = p2.get("section")
    if section not in sections:
        errors.append(
            f"{where}: `part2.section` 不是 taxonomy.json 里的 Part II 小节：{section!r}"
        )
    bad = sorted(set(p2.get("goals") or []) - goals)
    if bad:
        errors.append(f"{where}: `part2.goals` 有词表外的值：{bad}")
    kind = p2.get("kind")
    if kind not in {"work", "workshop", "pr"}:
        errors.append(f"{where}: `part2.kind` 非法：{kind!r}")
    pr_section = next(
        s["name"] for s in tax["parts"]["II"]["sections"] if s.get("kind") == "pr"
    )
    if kind == "pr" and section != pr_section:
        errors.append(
            f"{where}: kind 是 `pr`，但 section 是 {section!r}；"
            f"PR 行只会渲染到 {pr_section!r} 这一节"
        )
    if kind != "pr" and section == pr_section:
        errors.append(
            f"{where}: section 是 {pr_section!r}，但 kind 不是 `pr`——"
            "这一行不会出现在任何表里"
        )


def check_part3(where: str, entry: dict,
                sections: set[str], measures: set[str], errors: list[str]) -> None:
    p3 = entry.get("part3")
    if p3 is None:
        return
    if not isinstance(p3, dict):
        errors.append(f"{where}: `part3` 不是对象")
        return
    for key in sorted(set(p3) - {"section", "measures"}):
        errors.append(f"{where}: part3 有未知字段 `{key}`")
    section = p3.get("section")
    if section not in sections:
        errors.append(
            f"{where}: `part3.section` 不是 taxonomy.json 里的 Part III 小节：{section!r}"
        )
    bad = sorted(set(p3.get("measures") or []) - measures)
    if bad:
        errors.append(f"{where}: `part3.measures` 有词表外的值：{bad}")


def check_entries(tax: dict, rows: list[tuple[int, dict]],
                  errors: list[str], warnings: list[str]) -> None:
    vocab = tax["vocabularies"]
    facets = set(vocab["facets"])
    goals = set(vocab["goals"])
    measures = set(vocab["measures"])
    levels = {l["id"] for l in tax["levels"]}
    part2_sections = {s["name"] for s in tax["parts"]["II"]["sections"]}
    part3_sections = {s["name"] for s in tax["parts"]["III"]["sections"]}

    seen_id: dict[str, int] = {}
    seen_title: dict[str, int] = {}

    for lineno, e in rows:
        where = f"entries.jsonl:{lineno}"
        eid = e.get("id")
        if isinstance(eid, str) and eid:
            where += f" [{eid}]"
            if eid in seen_id:
                errors.append(f"{where}: id 与第 {seen_id[eid]} 行重复")
            else:
                seen_id[eid] = lineno
        else:
            errors.append(f"{where}: 缺少非空的 `id`")

        for field in sorted(set(e) - ENTRY_FIELDS):
            errors.append(f"{where}: 未知字段 `{field}`——是不是拼错了名字？")

        for field in ("title", "links", "levels", "provenance"):
            if field not in e:
                errors.append(f"{where}: 缺少字段 `{field}`")

        title = e.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{where}: `title` 为空")
        else:
            key = ids.normalize_title(title)
            if key in seen_title:
                warnings.append(
                    f"{where}: 标题与第 {seen_title[key]} 行重复：{title[:70]}"
                )
            else:
                seen_title[key] = lineno

        year = e.get("year")
        if year is not None and not (isinstance(year, int) and 1900 <= year <= 2100):
            errors.append(f"{where}: `year` 不是合理年份：{year!r}")

        date = e.get("date")
        if date is not None and not (isinstance(date, str) and _DATE.match(date)):
            errors.append(f"{where}: `date` 应为 `YYYY-MM` 或 null：{date!r}")

        venue_type = e.get("venue_type")
        if venue_type is not None and venue_type not in VENUE_TYPES:
            errors.append(f"{where}: `venue_type` 不在词表内：{venue_type!r}")

        bad_levels = sorted(set(e.get("levels") or []) - levels)
        if bad_levels:
            errors.append(f"{where}: `levels` 有词表外的值：{bad_levels}")

        check_links(where, e, errors)
        check_part1(where, e, facets, errors)
        check_part2(where, e, tax, part2_sections, goals, errors)
        check_part3(where, e, part3_sections, measures, errors)

        if not any(e.get(view) for view in VIEWS):
            errors.append(f"{where}: 不属于任何视图（part1/part2/part3/pr 全为空）")

        pr = e.get("pr")
        if pr is not None:
            if not isinstance(pr, dict):
                errors.append(f"{where}: `pr` 不是对象")
            elif not pr.get("url"):
                warnings.append(
                    f"{where}: Agent-Landed PR 没有 url，表里只会渲染成纯文本"
                )

        talks = e.get("talks")
        if talks is not None:
            if not isinstance(talks, list):
                errors.append(f"{where}: `talks` 不是列表")
            else:
                for i, talk in enumerate(talks):
                    if not isinstance(talk, dict) or not talk.get("title"):
                        errors.append(f"{where}: talks[{i}] 缺 `title`")


def calculated_speedup(method: str, inputs) -> float:
    """Recompute an audited ratio from source values in numerator-first order."""
    def number(value):
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("expected a finite number")
        return value

    def positive(value):
        value = number(value)
        if value <= 0:
            raise ValueError("speedup factors must be positive")
        return value

    def ratio(pair):
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("expected a numerator and denominator")
        return positive(pair[0]) / positive(pair[1])

    if method == "pct":
        return positive(1 + number(inputs) / 100)
    if method == "ratio":
        return ratio(inputs)
    if method == "geomean" and isinstance(inputs, list) and inputs:
        return statistics.geometric_mean(ratio(x) if isinstance(x, list) else positive(x)
                                         for x in inputs)
    raise ValueError(f"invalid inputs for {method!r}")


def check_results(rows: list[tuple[int, dict]], entry_rows: list[tuple[int, dict]],
                  errors: list[str]) -> None:
    entry_ids = {e.get("id") for _, e in entry_rows}
    seen_id: dict[str, int] = {}
    selected: dict[tuple[str, str], str] = {}

    for lineno, r in rows:
        where = f"results.jsonl:{lineno}"
        rid = r.get("id")
        if isinstance(rid, str) and rid:
            where += f" [{rid}]"
            if rid in seen_id:
                errors.append(f"{where}: id 与第 {seen_id[rid]} 行重复")
            else:
                seen_id[rid] = lineno
        else:
            errors.append(f"{where}: 缺少非空的 `id`")

        work_date = r.get("work_date")
        if work_date is not None and not (isinstance(work_date, str) and _DATE.fullmatch(work_date)):
            try:
                if calendar_date.fromisoformat(work_date).isoformat() != work_date:
                    raise ValueError
            except (TypeError, ValueError):
                errors.append(f"{where}: work_date must be YYYY-MM or YYYY-MM-DD")
        if "plot_group" in r and not (isinstance(r["plot_group"], str) and r["plot_group"].strip()):
            errors.append(f"{where}: plot_group must be a nonempty work name")

        entry_id = r.get("entry_id")
        if entry_id and entry_id not in entry_ids:
            errors.append(f"{where}: `entry_id` 指向不存在的条目：{entry_id!r}")

        scope = r.get("scope")
        if scope not in points.SCOPE_ORDER:
            errors.append(
                f"{where}: `scope` 不在 {points.SCOPE_ORDER} 之内：{scope!r}"
            )

        if r.get("baseline_class") not in BASELINE_CLASSES:
            errors.append(
                f"{where}: `baseline_class` 非法：{r.get('baseline_class')!r}"
            )
        if not r.get("baseline_reason"):
            errors.append(f"{where}: `baseline_class` 的判定依据 `baseline_reason` 为空")

        derivation = r.get("derivation")
        if derivation not in build.DERIVATION_NOTES:
            errors.append(
                f"{where}: `derivation` 非法：{derivation!r}；"
                f"已知的是 {sorted(build.DERIVATION_NOTES)}"
            )
        if (r.get("speedup") is None) != (derivation in ("none", "unparsed")):
            errors.append(
                f"{where}: `speedup` 应为 null 当且仅当 derivation 是 "
                f"none/unparsed；现在是 {r.get('speedup')!r} / {derivation!r}"
            )

        if "speedup_inputs" in r:
            try:
                expected = calculated_speedup(derivation, r["speedup_inputs"])
                if not math.isclose(r["speedup"], expected, rel_tol=0, abs_tol=0.000050001):
                    errors.append(f"{where}: speedup differs from source inputs ({expected:.6g})")
            except (ValueError, TypeError, ArithmeticError) as exc:
                errors.append(f"{where}: invalid speedup_inputs ({exc})")

        selection = r.get("selection")
        if selection not in SELECTIONS:
            errors.append(f"{where}: `selection` 非法：{selection!r}")
        if selection != "selected" and not r.get("selection_reason"):
            errors.append(f"{where}: `{selection}` 必须写明 `selection_reason`")

        if selection == "selected":
            # `entry_id` is empty for measurements whose work is not in the
            # catalog yet; `work_label` is then the only identity they have,
            # normalized the same way points.py matches it back to an entry.
            key = (entry_id or ids.normalize_title(r.get("work_label") or ""), scope)
            if key in selected:
                errors.append(
                    f"{where}: 同一作品同一 scope 已有 selected "
                    f"（{selected[key]}）"
                )
            else:
                selected[key] = where


def main() -> int:
    tax = json.loads((DATA / "taxonomy.json").read_text(encoding="utf-8"))
    entries = load_jsonl(DATA / "entries.jsonl")
    results = load_jsonl(DATA / "results.jsonl")

    errors: list[str] = []
    warnings: list[str] = []

    check_entries(tax, entries, errors, warnings)
    check_results(results, entries, errors)

    print(f"data/：{len(entries)} 条目、{len(results)} 次测量")
    for w in warnings:
        print(f"  警告  {w}")
    for e in errors:
        print(f"  错误  {e}")

    if errors:
        print(f"\n{len(errors)} 个错误。")
        return 1
    print(f"通过{f'（另有 {len(warnings)} 条警告）' if warnings else ''}。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
