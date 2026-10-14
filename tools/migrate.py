#!/usr/bin/env python3
"""One-shot migration: README.md + the team's xlsx -> data/entries.jsonl.

The two sources are complementary and neither alone is sufficient:

  * README.md holds the *normalized* tag vocabularies. The xlsx holds free text
    (`优化对象` has 146 distinct values over 239 rows), so the controlled tags
    exist nowhere else.
  * the xlsx holds `更新人` (contributor attribution) and the raw classification
    columns, neither of which survived into the README.

They are 1:1 by title, so migrate joins them. Everything that cannot be decided
mechanically is written to migration-review/ for a human rather than guessed at.

Run:  python3 tools/migrate.py [--xlsx PATH] [--out DIR]
"""

from __future__ import annotations

import argparse
import collections
import datetime
import difflib
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib import ids, tables  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_XLSX = Path.home() / "Desktop/agent4system/调研/Survey汇总表 (1).xlsx"

# xlsx header names we consume, per sheet family.
XLSX_TOTAL_SHEETS = {
    "总表-Agent": "I",
    "总表-System": "II",
    "总表-Benchmark": "III",
}
XLSX_SCORE_SHEETS = {
    "score-单kernel": "Single Kernel",
    "score-多kernel": "Multi Kernel",
    "score-单实例runtime": "Single Instance",
    "score-多实例与分布式": "Multi-Instance / Distributed",
}
SCOPE_ORDER = list(XLSX_SCORE_SHEETS.values())

INSTITUTION_HINTS = (
    "university", "institute", "institution", "laborator", " lab", "academy",
    "college", "school", "center", "centre", "research", "inc", "corp", "ltd",
    "google", "meta", "nvidia", "microsoft", "amazon", "apple", "huawei",
    "alibaba", "tencent", "bytedance", "baidu", "intel", "amd", "ibm", "oracle",
    "samsung", "synopsys", "cadence", "qualcomm", "cisco", "broadcom", "arm",
    "sifive", "datadog", "huggingface", "anthropic", "openai", "deepmind",
    "cerebras", "groq", "inria", "eth", "epfl", "kaist", "nvidia research",
    "state key", "cas", "ict", "siat", "ai lab", "laboratory", "foundation",
    "consortium", "shenzhen", "beijing", "shanghai", "hangzhou", "guangzhou",
    "qi zhi", "chinchilla", "sky", "team", "sig", "group",
    "tech", "polytechnic", "universidad", "universität", "università",
    "école", "ecole", "tsinghua", "peking", "zhejiang", "fudan", "nanjing",
    "beihang", "harbin", "wuhan", "shanghai jiao", "jiao tong", "hong kong",
)

PERSON_SHAPE = re.compile(r"^[A-Z][a-zÀ-ɏ'’.-]*(?:\s+[A-Z][a-zÀ-ɏ'’.-]*){1,3}$")


# --------------------------------------------------------------------------
# records
# --------------------------------------------------------------------------


class Record:
    """One README row, before merging."""

    __slots__ = (
        "line", "part", "section", "is_pr", "title", "year", "date", "venue", "org",
        "levels", "tags", "links", "pr_url", "repo", "contributors",
        "raw_class", "id",
    )

    def __init__(self, **kw):
        for k in self.__slots__:
            setattr(self, k, kw.get(k))

    def as_dict(self):
        return {k: getattr(self, k) for k in self.__slots__}


def load_readme_records(path: Path) -> list[Record]:
    rows = tables.parse_readme(path.read_text(encoding="utf-8"))
    if not rows:
        raise SystemExit(
            f"{path} 里一行表格都没有。这个一次性迁移脚本要的是**手写原稿**："
            "`git show main:README.md > /tmp/orig-readme.md`。"
            "仓库里那份 README.md 现在是生成物，只剩标题、Taxonomy、目录、效果总览和页脚，"
            "三张表已经拆到 agent-methods.md / system-domains.md / benchmarks.md 里了。"
        )
    out: list[Record] = []
    for row in rows:
        year_s = row.get("Year")
        year = int(year_s) if re.fullmatch(r"\d{4}", year_s or "") else None
        if row.is_pr_table:
            title, pr_url = tables.parse_pr_cell(row.get("PR"))
            rec = Record(
                line=row.line, part=row.part, section=row.section, is_pr=True,
                title=title, year=year, venue=None, org=row.get("Org") or None,
                levels=tables.parse_levels(row.get("Level")),
                tags=tables.parse_tags(row.get("Goal")),
                links=[{"kind": "code", "url": pr_url}] if pr_url else [],
                pr_url=pr_url, repo=row.get("Repo"), contributors=[], raw_class={},
            )
        else:
            rec = Record(
                line=row.line, part=row.part, section=row.section, is_pr=False,
                title=row.get("Work"), year=year, venue=row.get("Venue"),
                org=row.get("Org") or None,
                levels=tables.parse_levels(row.get("Level")),
                tags=tables.parse_tags(row.get("Tags")),
                links=tables.parse_links(row.get("Links")),
                pr_url=None, repo=None, contributors=[], raw_class={},
            )
        keep, dropped = [], []
        for link in rec.links:
            link["source"] = ids.link_source(link["url"])
            link.setdefault("kind", ids.derive_kind(link["url"]))
            if link["url"] in LINK_DENYLIST or (rec.line, link["url"]) in LINE_LINK_DROPS:
                dropped.append(link["url"])
            else:
                keep.append(link)
        rec.links = keep
        for url in dropped:
            LINK_EDITS.append({"line": rec.line, "title": rec.title, "url": url,
                               "why": "config 全局黑名单" if url in LINK_DENYLIST else "overrides 逐行删除"})
        rec.id = ids.mint_id(rec.title, rec.year, rec.links)
        out.append(rec)
    return out


def month_of(value) -> str | None:
    """The `时间` cell as `YYYY-MM`, or None.

    Day precision is deliberately thrown away. The column holds real datetimes,
    but 318 of the 554 of them fall on the 1st of a month, i.e. whoever filled
    the sheet knew the month and typed a placeholder day — a badge that printed
    `2026-07-01` would be inventing a precision the source does not have. The
    rest of the column is not even a date: `2026年07月`, `2025.9`, and ranges
    like `2026-05-22 to 2026-05-23`, all of which resolve to a month.
    """
    if value is None:
        return None
    if isinstance(value, (datetime.datetime, datetime.date)):
        return f"{value.year:04d}-{value.month:02d}"
    m = re.search(r"(\d{4})\s*[-./年]\s*(\d{1,2})", str(value))
    if not m:
        return None
    year, month = int(m.group(1)), int(m.group(2))
    return f"{year:04d}-{month:02d}" if 1 <= month <= 12 else None


def load_xlsx_total(path: Path) -> dict[str, dict]:
    """normalized title -> {contributors, raw_class} from the three 总表 sheets."""
    try:
        import openpyxl
    except ImportError:  # pragma: no cover
        print("!! openpyxl 未安装，跳过 xlsx 关联（贡献者与原始分类将缺失）", file=sys.stderr)
        return {}

    wb = openpyxl.load_workbook(path, data_only=True)
    joined: dict[str, dict] = {}
    for sheet in XLSX_TOTAL_SHEETS:
        if sheet not in wb.sheetnames:
            continue
        rows = list(wb[sheet].iter_rows(values_only=True))
        if len(rows) < 2:
            continue
        header = [str(h).strip() if h is not None else "" for h in rows[1]]

        def col(*names: str) -> int | None:
            for i, h in enumerate(header):
                if h in names:
                    return i
            return None

        i_title = col("标题")
        i_time = col("时间")
        i_who = col("更新人")
        raw_cols = {
            k: col(k) for k in ("优化对象", "优化方法", "系统类型", "system类型", "优化目标")
        }
        if i_title is None:
            continue
        for row in rows[2:]:
            if not row or i_title >= len(row) or not row[i_title]:
                continue
            title = str(row[i_title]).strip()
            if title in ("标题",) or title.startswith("如果"):
                continue
            key = ids.normalize_title(title)
            if not key:
                continue
            entry = joined.setdefault(key, {"contributors": [], "raw_class": {}, "date": None})
            # Earliest wins, matching how `year` is resolved for a merged group:
            # a work listed in two sheets is one work, dated by first appearance.
            if i_time is not None and i_time < len(row):
                month = month_of(row[i_time])
                if month and (entry["date"] is None or month < entry["date"]):
                    entry["date"] = month
            if i_who is not None and i_who < len(row) and row[i_who]:
                who = str(row[i_who]).strip()
                if who and who not in entry["contributors"]:
                    entry["contributors"].append(who)
            for name, idx in raw_cols.items():
                if idx is not None and idx < len(row) and row[idx]:
                    val = str(row[idx]).strip()
                    if val and not entry["raw_class"].get(name):
                        entry["raw_class"][name] = val
    return joined


def attach_xlsx(records: list[Record], joined: dict[str, dict]) -> int:
    hit = 0
    for rec in records:
        info = joined.get(ids.normalize_title(rec.title))
        if info:
            rec.contributors = info["contributors"]
            rec.raw_class = info["raw_class"]
            rec.date = info.get("date")
            hit += 1
    return hit


# --------------------------------------------------------------------------
# org splitting
# --------------------------------------------------------------------------


def looks_like_person(token: str) -> bool:
    token = token.strip()
    if not token or len(token) > 60:
        return False
    if any(h in token.lower() for h in INSTITUTION_HINTS):
        return False
    return bool(PERSON_SHAPE.match(token))


def _trailing_person_name(text: str) -> str | None:
    words = text.split()
    for n in (3, 2):
        if len(words) > n:
            tail = " ".join(words[-n:])
            if looks_like_person(tail) and not any(h in tail.lower() for h in INSTITUTION_HINTS):
                return tail
    return None


def split_org(org: str | None) -> tuple[list[str], list[str], bool]:
    """-> (institutions, authors, confident). Never guesses when unsure."""
    if not org or org.strip() in ("—", "-", ""):
        return [], [], True
    org = org.strip()
    if "|" in org:
        return [p.strip() for p in org.split("|") if p.strip()], [], True
    if ";" in org or " / " in org:
        inst, auth = [], []
        for token in (t.strip() for t in re.split(r";|\s/\s", org)):
            if not token:
                continue
            (auth if looks_like_person(token) else inst).append(token)
        if inst or auth:
            return inst, auth, True
        return [], [], False

    # No delimiter. Most such cells are one institution ("NVIDIA", "UC Berkeley").
    hints = {h for h in INSTITUTION_HINTS if h in org.lower()}
    if len(hints) >= 2:
        # "Zhejiang University Microsoft Research Tsinghua University"
        return [], [], False
    if hints and _trailing_person_name(org):
        # "Northwestern University Doğaç Eldenk"
        return [], [], False
    if hints:
        return [org], [], True
    if looks_like_person(org):
        return [], [org], True
    if len(org) <= 40 and re.fullmatch(r"[\w&.'’-]+(?: [\w&.'’-]+)?", org):
        return [org], [], True      # acronym-style: NVIDIA, SJTU, UCB Sky, EURECOM
    return [], [], False


# --------------------------------------------------------------------------
# merging
# --------------------------------------------------------------------------


def merge_group(group: list[Record]) -> tuple[dict, list[dict]]:
    """Merge same-work records. Returns (entry_fields, conflict_records)."""
    conflicts: list[dict] = []

    levels = sorted({lv for r in group for lv in r.levels})
    links: list[dict] = []
    seen_urls: set[str] = set()
    for r in group:
        for link in r.links:
            if link["url"] not in seen_urls:
                seen_urls.add(link["url"])
                links.append(link)

    contributors: list[str] = []
    for r in group:
        for c in r.contributors:
            if c not in contributors:
                contributors.append(c)

    raw_class: dict[str, str] = {}
    for r in group:
        for k, v in r.raw_class.items():
            raw_class.setdefault(k, v)

    # --- venue / year -----------------------------------------------------
    claims: list[dict] = []
    for r in group:
        # "—" is the sheet's way of writing "no venue", not a second venue.
        if not r.venue or r.venue.strip() in ("—", "-"):
            continue
        vtype = classify_venue(r.venue)
        claims.append({
            "venue": r.venue, "type": vtype, "year": r.year,
            "line": r.line, "part": r.part,
            "rank": VENUE_RANK.get(vtype, 9),
        })
    distinct = {(c["venue"], c["type"]) for c in claims}
    venue_occurrences: list[dict] = []
    primary = None
    if claims:
        ranked = sorted(claims, key=lambda c: (c["rank"], c["year"] or 9999, c["venue"]))
        primary = ranked[0]
        seen: set[tuple] = set()
        for c in ranked[1:]:
            key = (c["venue"], c["type"])
            if key in seen or c["venue"] == primary["venue"]:
                continue
            seen.add(key)
            venue_occurrences.append({
                "venue": c["venue"], "venue_type": c["type"], "year": c["year"],
            })
    years = sorted({r.year for r in group if r.year})
    year = years[0] if years else None
    dates = sorted({r.date for r in group if r.date})
    date = dates[0] if dates else None

    if len(distinct) > 1:
        top_rank = min(c["rank"] for c in claims)
        # Count *distinct* top venues, not claims: one work listed twice as
        # "ICML" and once as "arXiv" is not a conflict, it is a duplicate row.
        top_venues = {c["venue"] for c in claims if c["rank"] == top_rank}
        same_rank_conferences = len(top_venues) > 1 and top_rank == 1
        same_venue_diff_year = (
            len({c["venue"] for c in claims}) == 1 and len({c["year"] for c in claims}) > 1
        )
        conflicts.append({
            "id": group[0].id,
            "title": group[0].title,
            "claims": claims,
            "resolved_to": primary,
            "status": "REVIEW: REQUIRED" if (same_rank_conferences or same_venue_diff_year) else "auto (dissolved as venue_occurrences)",
        })

    # --- views ------------------------------------------------------------
    part1 = None
    facets: list[str] = []
    for r in group:
        if r.part == "I":
            for t in r.tags:
                if t not in facets:
                    facets.append(t)
    if any(r.part == "I" for r in group):
        part1 = {"facets": facets}

    part2 = None
    if any(r.part == "II" for r in group):
        goals: list[str] = []
        for r in group:
            if r.part == "II":
                for t in r.tags:
                    if t not in goals:
                        goals.append(t)
        section = collections.Counter(
            r.section for r in group if r.part == "II" and r.section
        ).most_common(1)
        is_pr = any(r.is_pr for r in group)
        part2 = {
            "section": section[0][0] if section else None,
            "goals": goals,
            "kind": "pr" if is_pr else "work",
        }

    part3 = None
    if any(r.part == "III" for r in group):
        measures: list[str] = []
        for r in group:
            if r.part == "III":
                for t in r.tags:
                    if t not in measures:
                        measures.append(t)
        section = collections.Counter(
            r.section for r in group if r.part == "III" and r.section
        ).most_common(1)
        part3 = {"section": section[0][0] if section else None, "measures": measures}

    # --- org --------------------------------------------------------------
    org_raw = next((r.org for r in group if r.org and r.org not in ("—", "-")), None)
    institutions, authors, confident = split_org(org_raw)

    # Titles: longest wins, except that a "(… occurrence)" variant never does.
    title = _preferred_title([r.title for r in group])

    entry = {
        "id": group[0].id,
        "title": title,
        "year": year,
        "date": date,
        "venue": primary["venue"] if primary else None,
        "venue_type": primary["type"] if primary else None,
        "venue_occurrences": venue_occurrences or [],
        "institutions": institutions,
        "authors": authors,
        "org_raw": org_raw if not confident else None,
        "levels": levels,
        "part1": part1,
        "part2": part2,
        "part3": part3,
        "pr": None,
        "links": links,
        "provenance": ids.derive_provenance(links),
        "contributors": contributors,
        "talks": None,
        "raw_classification": raw_class or None,
        "notes": None,
        "_migrate": {
            "lines": sorted(r.line for r in group),
            "parts": sorted({r.part for r in group}),
        },
    }

    pr_rec = next((r for r in group if r.is_pr), None)
    if pr_rec:
        owner_repo = None
        m = re.search(r"github\.com/([^/]+)/([^/]+)/pull", pr_rec.pr_url or "")
        if m:
            owner_repo = f"{m.group(1)}/{m.group(2)}"
        entry["pr"] = {
            "title": pr_rec.title,
            "url": pr_rec.pr_url,
            "repo_display": pr_rec.repo,
            "repo_owner": owner_repo,
        }
        entry["title"] = pr_rec.title

    return entry, conflicts


# A row announcing the *same* paper's other venue ("… (DL4C @ ICLR 2025
# occurrence)"). Longest-wins would pick it, and then the entry's title
# advertises a workshop listing as if it were the paper.
_OCCURRENCE_SUFFIX = re.compile(
    r"\s*\((?:[^()]*\b(?:occurrence|workshop|poster|extended abstract|spotlight)\b[^()]*)\)\s*$",
    re.I,
)


def _preferred_title(titles: list[str]) -> str:
    plain = [t for t in titles if not _OCCURRENCE_SUFFIX.search(t)]
    return max(plain or list(titles), key=len)


def _lead_token(title: str) -> str:
    """The work's own name: the first word, e.g. "VibeServe" in "VibeServe: …"."""
    word = re.split(r"[\s:：(\[（]+", str(title).strip(), maxsplit=1)[0]
    return ids.normalize_title(word)


def _titles_are_variants(a: str, b: str) -> bool:
    """Could these two headings be the same work written at different lengths?

    "Glia" vs "Glia: A Human-Inspired AI…", "VibeServe (VibeSys)" vs "VibeServe:
    Can AI Agents Build…", "KernelBench: …" vs "KernelBench: … (DL4C occurrence)"
    are variants. "AutoOS: Make Your OS More Powerful…" vs "EFFI-LEARNER:
    Enhancing Efficiency of Generated Code…" are not, even when they quote the
    same arXiv link — that is a bad link in the source, not a duplicate row.

    Only ever asked of two rows that already minted the same id, so the bar can
    be low: quoting one arXiv id under two unrelated names is rare, and the
    leading token is exactly what survives renaming and subtitle edits.
    """
    na, nb = ids.normalize_title(a), ids.normalize_title(b)
    if na == nb:
        return True
    if not na or not nb:
        return False
    if frozenset((na, nb)) in SAME_WORK_PAIRS:
        return True
    short, long = sorted((na, nb), key=len)
    if len(short) >= 4 and long.startswith(short):
        return True
    ta, tb = _lead_token(a), _lead_token(b)
    return len(ta) >= 4 and ta == tb


def group_records(records: list[Record]) -> tuple[list[list[Record]], list[dict], list[dict], list[dict]]:
    """Cluster records that are the same work.

    Two records are the same work if they carry the same normalized title *or*
    mint the same id. Both are needed: the id catches a work listed once by
    arXiv and once by its publisher under slightly different titles, and the
    title catches a work whose two listings cite different first-hand links
    (HintPilot via ACL Findings and via arXiv, same repo).

    An id collision is only trusted when the two titles are *variants* of one
    another. Two rows that quote the same ARXIV/PR link under unrelated titles
    are a data error in the source, not one work: merging them produces an
    entry whose title and links describe different papers (AutoOS + EFFI-LEARNER
    after L274 was copy-pasted from L680). Those are left apart and reported.

    Fuzzy matches are *candidates only* — they are never merged here.
    """
    ordered = sorted(records, key=lambda r: r.line)
    # Union-find keyed by list position. Keying on `id(r)` would work but makes
    # the *root* depend on memory addresses, and the root decides component
    # order and each component's representative — so two runs over identical
    # input would emit different review reports.
    index = {id(r): i for i, r in enumerate(ordered)}
    parent = list(range(len(ordered)))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    by_title: dict[str, Record] = {}
    by_id: dict[str, Record] = {}
    id_clashes: list[dict] = []
    for rec in ordered:
        key = ids.normalize_title(rec.title)
        if key:
            if key in by_title:
                union(index[id(rec)], index[id(by_title[key])])
            else:
                by_title[key] = rec
        if rec.id in by_id:
            other = by_id[rec.id]
            if _titles_are_variants(rec.title, other.title):
                union(index[id(rec)], index[id(other)])
            else:
                id_clashes.append({
                    "id": rec.id,
                    "a": {"title": other.title, "line": other.line},
                    "b": {"title": rec.title, "line": rec.line},
                })
        else:
            by_id[rec.id] = rec

    buckets: dict[int, list[Record]] = collections.defaultdict(list)
    for i, rec in enumerate(ordered):
        buckets[find(i)].append(rec)
    components = [sorted(v, key=lambda r: r.line) for _, v in sorted(buckets.items())]

    # Re-mint each component's id from the union of its links, so the winner is
    # the most formal source among all copies rather than whichever row came
    # first. Deterministic, and it keeps the id stable if a later copy is added.
    remint_report: list[dict] = []
    taken: set[str] = set()
    for comp in components:
        links, seen = [], set()
        for rec in comp:
            for link in rec.links:
                if link["url"] not in seen:
                    seen.add(link["url"])
                    links.append(link)
        title = _preferred_title([r.title for r in comp])
        years = [r.year for r in comp if r.year]
        new_id = ids.mint_id(title, min(years) if years else None, links)
        if new_id in taken:
            # Two components legitimately claiming one id (the id-clash above).
            # Falling back to the slug keeps both addressable; the anchor is
            # uglier but nothing is silently dropped.
            new_id = f"slug:{min(years) if years else '0000'}-{ids.slug_title(title)}"
        taken.add(new_id)
        old_ids = sorted({r.id for r in comp})
        if len(old_ids) > 1 or new_id not in old_ids:
            remint_report.append({
                "id": new_id, "title": title, "from": old_ids,
                "lines": sorted(r.line for r in comp),
                "novel": new_id not in old_ids,
            })
        for rec in comp:
            rec.id = new_id

    # --- fuzzy candidates (never merged) ----------------------------------
    reps = {comp[0].id: comp for comp in components}
    keys = sorted(reps)
    norm = {k: ids.normalize_title(reps[k][0].title) for k in keys}
    fuzzy: list[dict] = []
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            na, nb = norm[a], norm[b]
            if not na or not nb:
                continue
            # Containment only counts when the shorter side is long enough to
            # be a name: "skills" ⊂ "Custom CUDA Kernel Agent Skills" is a
            # substring, not a match, and it drowns the review list.
            contained = min(len(na), len(nb)) >= 12 and (na in nb or nb in na)
            ratio = 1.0 if contained else difflib.SequenceMatcher(
                None, na[:60], nb[:60]
            ).ratio()
            if ratio >= 0.90:
                fuzzy.append({
                    "a": a, "b": b,
                    "title_a": reps[a][0].title, "title_b": reps[b][0].title,
                    "ratio": round(ratio, 3), "reason": "title similarity",
                })
    repo_of: dict[str, list[str]] = collections.defaultdict(list)
    for comp in components:
        for rec in comp:
            for link in rec.links:
                m = re.search(r"github\.com/([^/]+/[^/?#\s]+)", link["url"])
                if not m:
                    continue
                repo = re.sub(r"\.git$", "", m.group(1)).lower()
                # A contest/workshop repo is cited by dozens of unrelated
                # entries; sharing it says nothing about them being one work.
                if repo in ids.CONTAINER_REPOS:
                    continue
                if comp[0].id not in repo_of[repo]:
                    repo_of[repo].append(comp[0].id)
    for repo, idlist in sorted(repo_of.items()):
        uniq = sorted(idlist)
        if len(uniq) < 2:
            continue
        for i, a in enumerate(uniq):
            for b in uniq[i + 1:]:
                if not any(f["a"] == a and f["b"] == b for f in fuzzy):
                    fuzzy.append({
                        "a": a, "b": b,
                        "title_a": reps[a][0].title, "title_b": reps[b][0].title,
                        "ratio": None, "reason": f"shared repo {repo}",
                    })

    return components, fuzzy, remint_report, id_clashes


# --------------------------------------------------------------------------
# venue classification
# --------------------------------------------------------------------------

VENUE_RULES: list[tuple[re.Pattern, str]] = []
VENUE_RANK: dict[str, int] = {}
DEFAULT_VENUE_TYPE = "other"
UNMAPPED_VENUES: set[str] = set()

# Links that must never make it into the data: `alphaxiv.org/pdf/2606.parallel-
# kernel-bench` is not a resolvable paper (no such arXiv id), it is a
# placeholder someone pasted. `config.json` holds the list, `overrides.json`
# holds one-off per-line drops for rows whose *own* cell cites the wrong work.
LINK_DENYLIST: set[str] = set()
LINE_LINK_DROPS: set[tuple[int, str]] = set()
LINK_EDITS: list[dict] = []

# Pairs of titles a human has judged to be one work despite the guard in
# `_titles_are_variants` refusing them. Populated from `data/overrides.json`.
SAME_WORK_PAIRS: set[frozenset[str]] = set()


def apply_overrides(entries: list[dict], results: list[dict]) -> tuple[list[str], set[str]]:
    """Last step of migration: apply the hand-adjudicated corrections.

    Everything automatic runs first and writes its opinion; this only overrides,
    and every override it applies is echoed into the review report so a reader
    can see exactly where a machine's answer was replaced by a person's.
    """
    path = ROOT / "data/overrides.json"
    if not path.exists():
        return [], set()
    spec = json.loads(path.read_text(encoding="utf-8"))
    applied: list[str] = []

    by_id = {e["id"]: e for e in entries}
    for entry_id, patch in spec.get("entries", {}).items():
        entry = by_id.get(entry_id)
        if entry is None:
            applied.append(f"!! 未命中：entries[{entry_id}] 在目录里不存在")
            continue
        note = patch.get("note")
        for key, value in patch.items():
            if key in ("note", "_comment"):
                continue
            if key == "part2_section":
                # Re-filing an entry into another Part II section. Written as
                # its own key because `part2` is a whole block and replacing it
                # wholesale would drop the goals.
                if entry.get("part2"):
                    entry["part2"]["section"] = value
                continue
            if key == "part3_section":
                if entry.get("part3"):
                    entry["part3"]["section"] = value
                continue
            entry[key] = value
        if note:
            entry["notes"] = f"[人工裁定] {note}"
        applied.append(
            f"entries[{entry_id}] ← {', '.join(k for k in patch if not k.startswith('_'))}"
        )

    # Measurements have no stable id of their own, so they are keyed by
    # (work_label, scope) — the pair the sheet itself uses to mean one row.
    by_key = {(r["work_label"], r["scope"]): r for r in results}
    for key, patch in spec.get("baselines", {}).items():
        label, _, scope = key.rpartition(" ‖ ")
        row = by_key.get((label, scope))
        if row is None:
            applied.append(f"!! 未命中：baselines[{key}] 在测量层里不存在")
            continue
        # `baseline_raw` is patchable too: when the sheet's own text is the
        # wrong thing to compare against, the honest fix is to record what the
        # work actually measured against, not to relabel the sheet's words.
        if "baseline_raw" in patch:
            row["baseline_raw"] = patch["baseline_raw"]
        row["baseline_class"] = patch["baseline_class"]
        row["baseline_reason"] = f"[人工裁定] {patch.get('reason', '')}"
        applied.append(f"baselines[{key}] → {patch['baseline_class']}")

    for key, patch in spec.get("results", {}).items():
        label, _, scope = key.rpartition(" ‖ ")
        row = by_key.get((label, scope))
        if row is None:
            applied.append(f"!! 未命中：results[{key}] 在测量层里不存在")
            continue
        for field, value in patch.items():
            row[field] = value
        applied.append(f"results[{key}] ← {', '.join(patch)}")
    return applied, set(spec.get("entries", {}))


def load_config() -> None:
    global VENUE_RULES, VENUE_RANK, DEFAULT_VENUE_TYPE
    cfg = json.loads((ROOT / "data/config.json").read_text(encoding="utf-8"))
    VENUE_RULES = [(re.compile(r["pattern"]), r["type"]) for r in cfg["venue_rules"]]
    VENUE_RANK = cfg["venue_type_rank"]
    DEFAULT_VENUE_TYPE = cfg["default_venue_type"]
    LINK_DENYLIST.clear()
    LINK_DENYLIST.update(cfg.get("link_denylist") or [])

    # Per-line link drops live with the other hand adjudications: the source
    # README has rows whose Links cell cites a *different* work than the row's
    # own title (AutoOS L274 carries EFFI-LEARNER's whole Org and Links block,
    # evidently copy-pasted from L680). Dropping the stray links is the only
    # repair that keeps both works separable.
    LINE_LINK_DROPS.clear()
    SAME_WORK_PAIRS.clear()
    path = ROOT / "data/overrides.json"
    if path.exists():
        ov = json.loads(path.read_text(encoding="utf-8"))
        for line_s, urls in (ov.get("record_drop_links") or {}).items():
            for url in urls:
                LINE_LINK_DROPS.add((int(line_s), url))
        for pair in ov.get("same_work") or []:
            SAME_WORK_PAIRS.add(frozenset(ids.normalize_title(t) for t in pair["titles"]))


def classify_venue(venue: str | None) -> str:
    if not venue:
        return "unknown"
    for pattern, vtype in VENUE_RULES:
        if pattern.search(venue):
            return vtype
    UNMAPPED_VENUES.add(venue)
    return DEFAULT_VENUE_TYPE


# --------------------------------------------------------------------------
# workshop rollup
# --------------------------------------------------------------------------


ROLLUP_MIN = 3

# An event we can name without guessing: "NVIDIA GTC 2026" is one event, but a
# bare "SIGCOMM" spans the 2024 and 2025 eBPF workshops and a bare "MLSys"
# spans years, so those stay as individual rows.
EVENT_YEAR = re.compile(r"\b(19|20)\d{2}\b")
EVENT_NAMED = re.compile(
    r"Summer School|Winter School|Bootcamp|Meetup|Tutorial|Workshop|Symposium", re.I
)
PLACEHOLDER_VENUES = {"Blog", "Tech Report", "Thesis", "Code", "—", ""}

# A member whose title names the event itself ("7th Cloud Intelligence / AIOps
# Workshop") rather than a talk given at it.
EVENT_SELF_TITLE = re.compile(
    r"\bWorkshop\b|\bTutorial\b|\bSymposium\b|\bMeetup\b|Summer School|Bootcamp|"
    r"Hackathon|\bContest\b|\bCompetition\b",
    re.I,
)


_GENERIC_SEGMENTS = {
    "program", "papers", "paper", "index", "workshops", "schedule", "sessions",
    "events", "call-for-papers", "activities", "on-demand", "virtual", "en-us",
}


def _url_phrase(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower().removeprefix("www.")
    segments = [
        s for s in parsed.path.split("/")
        if s and not re.search(r"\.(html?|php|pdf)$", s, re.I)
    ]
    segments = [s for s in segments if s.lower() not in _GENERIC_SEGMENTS]
    stem = segments[-1] if segments else host.split(".")[0]
    words = [w for w in re.split(r"[-_.]+", stem) if w]
    if not any(w.isalpha() for w in words):
        return ""          # "/virtual/2025/workshop/109537" names nothing
    return " ".join(w if len(w) <= 2 else w.capitalize() for w in words)


def _row_title(venue: str, members: list[dict], program: str | None = None) -> str:
    """Name the row after the event it is, not after whichever talk came first.

    A group scraped off a program page otherwise inherits a bare conference name
    ("ASPLOS"), which collides with every other workshop at the same conference
    and tells the reader nothing.
    """
    named = sorted(
        (m["title"] for m in members if EVENT_SELF_TITLE.search(m["title"])),
        key=lambda t: (len(t), t.casefold()),
    )
    if named:
        return named[0]
    if program:
        phrase = _url_phrase(program)
        words = phrase.split()
        if words and venue and words[0].casefold() == venue.split()[0].casefold():
            # "asplos-26-arch-2-workshop" @ ASPLOS -> "ASPLOS 26 Arch 2 Workshop"
            words[0] = venue.split()[0]
            return " ".join(words)
        if phrase:
            return f"{venue} — {phrase}" if venue else phrase
    return venue


def _rollup_candidate(e: dict) -> bool:
    """A row that is *a talk at an event* rather than a work of its own.

    Part III is excluded on purpose: its rows are artifacts a reader looks up by
    name (ArchEval, Fail2Bench, the FlashInfer contest), and burying one inside
    an event row would make it unfindable. Part I rows are included — a talk
    cross-listed into Part I is still just a talk, and its facet tags are unioned
    onto the event row so no facet silently disappears from Part I.
    """
    if e["provenance"] != "workshop-only":
        return False
    if e["part3"] is not None:
        return False
    if e.get("pr"):
        return False
    return True


def _event_key(e: dict) -> str | None:
    """The named event this talk belongs to, or None if we cannot name one."""
    venue = (e["venue"] or "").strip()
    if venue in PLACEHOLDER_VENUES:
        return None
    if EVENT_YEAR.search(venue) or EVENT_NAMED.search(venue):
        return venue
    return None


def _program_groups(pool: list[dict]) -> list[list[dict]]:
    """Connected components over shared program URLs (union-find).

    An entry with two program links joins both clusters, so a talk that cites
    the workshop page *and* the umbrella conference page does not end up counted
    as a duplicate row outside the workshop it belongs to.
    """
    parent = {id(e): id(e) for e in pool}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    owner: dict[str, int] = {}
    for e in pool:
        for link in e["links"]:
            if link["source"] != "program":
                continue
            if link["url"] in owner:
                union(id(e), owner[link["url"]])
            else:
                owner[link["url"]] = id(e)

    buckets: dict[int, list[dict]] = collections.defaultdict(list)
    for e in pool:
        buckets[find(id(e))].append(e)
    return list(buckets.values())


def rollup_workshops(entries: list[dict]) -> tuple[list[dict], list[dict]]:
    """Collapse Part II talks that share an event into one row each."""
    pool = [e for e in entries if _rollup_candidate(e)]
    keep = [e for e in entries if not _rollup_candidate(e)]

    groups: list[tuple[str, str | None, list[dict]]] = []  # (venue, program url, members)
    leftover: list[dict] = []
    for members in _program_groups(pool):
        if len(members) >= ROLLUP_MIN:
            # The row links to the event's own index page, not to whichever
            # member's PDF happens to sort first: several talks share a program
            # URL and the slides of one of them would otherwise become the
            # workshop's link.
            program_urls = sorted({
                l["url"] for e in members for l in e["links"] if l["source"] == "program"
            })
            index_like = [u for u in program_urls if not u.lower().endswith(".pdf")]
            program = (index_like or program_urls)[0]
            venue = collections.Counter(
                m["venue"] for m in members if m["venue"]
            ).most_common(1)
            groups.append((venue[0][0] if venue else program, program, members))
        else:
            leftover.extend(members)

    # Talks of one named event whose pages are all distinct (GTC sessions, etc.)
    by_event: dict[str, list[dict]] = collections.defaultdict(list)
    for e in leftover:
        key = _event_key(e)
        if key:
            by_event[key].append(e)
        else:
            keep.append(e)
    for venue, members in by_event.items():
        if len(members) >= ROLLUP_MIN:
            groups.append((venue, None, members))
        else:
            keep.extend(members)

    rolled: list[dict] = []
    report: list[dict] = []
    for venue, program, members in groups:
        members = sorted(members, key=lambda e: e["title"])
        goals: list[str] = []
        facets: list[str] = []
        levels: set[str] = set()
        for m in members:
            if m.get("part1"):
                facets.extend(t for t in m["part1"]["facets"] if t not in facets)
            if m.get("part2"):
                goals.extend(t for t in m["part2"]["goals"] if t not in goals)
            levels.update(m["levels"])
        section = collections.Counter(
            m["part2"]["section"] for m in members
            if m.get("part2") and m["part2"].get("section")
        ).most_common(1)
        links = (
            [{"kind": "blog", "url": program, "source": "program"}]
            if program
            else sorted({l["url"]: dict(l) for m in members for l in m["links"]}.values(),
                        key=lambda l: l["url"])
        )
        year = min((m["year"] for m in members if m["year"]), default=None)
        date = min((m["date"] for m in members if m.get("date")), default=None)
        title = _row_title(venue, members, program)
        entry = {
            "id": f"workshop:{year or '0000'}-{ids.slug_title(title)}",
            "title": title,
            "year": year,
            "date": date,
            "venue": venue,
            "venue_type": classify_venue(venue),
            "venue_occurrences": [],
            "institutions": [],
            "authors": [],
            "org_raw": None,
            "levels": sorted(levels),
            "part1": {"facets": facets} if facets else None,
            "part2": {
                "section": section[0][0] if section else None,
                "goals": goals,
                "kind": "workshop",
            },
            "part3": None,
            "pr": None,
            "links": links,
            "provenance": "workshop-only",
            "contributors": sorted({c for m in members for c in m["contributors"]}),
            "talks": [{"title": m["title"], "links": m["links"]} for m in members],
            "raw_classification": None,
            "notes": (
                f"Rolled up {len(members)} talks of one event"
                + (" sharing a single program page." if program else ".")
            ),
            "_migrate": {
                "lines": sorted(l for m in members for l in m["_migrate"]["lines"]),
                "rolled_up": [m["id"] for m in members],
            },
        }
        rolled.append(entry)
        report.append({
            "venue": venue, "program": program or "（各自独立页面）",
            "count": len(members), "members": [m["title"] for m in members],
        })
    return keep + rolled, sorted(report, key=lambda r: (-r["count"], r["venue"]))


# --------------------------------------------------------------------------
# results layer
# --------------------------------------------------------------------------


def parse_speedup(metric_raw: str) -> tuple[float | None, str]:
    """-> (value, derivation). Mirrors the original script but records *how*."""
    import math

    s = str(metric_raw).strip()
    if not s or s in ("—", "-"):
        return None, "none"
    if any(x in s for x in ("无速度", "无加速", "无实测", "!!!")):
        return None, "none"
    pairs = re.findall(r"([\d.]+)\s*[×xX]|[×xX]\s*([\d.]+)", s)
    nums = [float(a or b) for a, b in pairs]
    nums = [n for n in nums if n > 0]
    if nums:
        if len(nums) == 1:
            return nums[0], "single"
        return math.exp(sum(math.log(n) for n in nums) / len(nums)), "geomean"
    pct = re.search(r"\+(\d+\.?\d*)%", s)
    if pct:
        return 1.0 + float(pct.group(1)) / 100.0, "pct"
    plain = re.fullmatch(r"([\d.]+)", s)
    if plain:
        val = float(plain.group(1))
        if 0.01 < val < 100:
            return val, "single"
    return None, "unparsed"


# Vocabulary inherited from the team's original plotting script, so the rebuilt
# figure reads the same rows the old one did, plus the phrasings the score sheet
# actually uses ("厂商专家手调", "Expert-engineered", "main 的 ...").
BASELINE_HUMAN_HINTS = (
    "sota", "human", "hand-written", "handwritten", "flashinfer", "cublas",
    "libc++", "人工", "human-designed", "production-grade", "官方", "engineer",
    "工程师", "duckdb", "vllm", "sglang",
    "expert-written", "expert-engineered", "expert-tuned", "hand-tuned",
    "expert kernel", "厂商", "专家手调", "闭源", "主流推理服务商", "成熟",
)
BASELINE_NON_SOTA_HINTS = (
    "torch.compile", "torchinductor", "pytorch eager", "eager", "非 sota",
    "不是 human sota", "非sota", "simplepytorch", "reference pytorch",
    "kernelbench default", "cuda graph", "编译器",
    "pytorch baseline", "超参搜索", "单一前沿模型",
    "torch compile", "同上行",
    "非 human sota", "非human sota", "次优",
    "简单pytorch", "simple pytorch", "pytorch reference",
    "reference implementation", "参考实现",
)

# A production project's current branch/release is hand-optimized by its
# maintainers and is what everyone actually compares against, so it counts as a
# human-SOTA reference. "Human SOTA" here means "the accepted human-engineered
# baseline", not "the best result any human has ever achieved" — a distinction
# the earlier pass got wrong by treating `main` as merely "the previous version".
_PROJECT_BASELINE_RE = re.compile(
    r"\b(main|master|upstream|release|nightly)\b|旧栈|新栈|前一版|上一版|回归前",
    re.I,
)
# The sheet's own author sometimes writes that the baseline's SOTA status is
# *unresolved* ("团队宣称与 SOTA 对比，但没说具体是哪个"). Reading that as
# human SOTA is how a claim becomes a fact, so it stays unknown and gets reviewed.
BASELINE_UNCERTAIN_HINTS = (
    "不等同于", "不确定", "未给出具体", "没说具体", "身份不明",
)
# Deliberately no "a number appears in the cell" fallback: the old script's
# `re.search(r"\d+", baseline)` rule classified almost every row as human SOTA,
# which is what made the figure's faded non-SOTA points meaningless.


def classify_baseline(baseline: str, note: str = "") -> tuple[str, str]:
    text = f"{baseline or ''} {note or ''}".lower()
    base = str(baseline or "").lower()
    if not text.strip():
        return "unknown", "baseline 与说明均为空"

    # The baseline cell names the opponent; the note explains the experiment.
    # So when the cell itself names a project branch, that settles the identity
    # question on its own — even if the note happens to mention `torch.compile`
    # or `eager` about how the numbers were produced rather than about what the
    # numbers were measured against.
    head = _PROJECT_BASELINE_RE.search(base)
    if head:
        return "human_sota", (
            f"baseline 即生产项目的当前分支/版本（命中「{head.group(0)}」），"
            "含维护者的手工性能优化，算 human SOTA"
        )

    for h in BASELINE_NON_SOTA_HINTS:
        if h in text:
            where = "baseline" if h in str(baseline or "").lower() else "说明"
            return "non_sota", f"{where}命中非 SOTA 关键词「{h}」"
    for h in BASELINE_UNCERTAIN_HINTS:
        if h in text:
            return "unknown", f"命中存疑表述「{h}」，baseline 的 SOTA 身份未确定"
    # Fallback for rows whose cell merely says 「同上行」 and names the branch
    # only in the note.
    m = _PROJECT_BASELINE_RE.search(text)
    if m:
        return "human_sota", (
            f"说明指认对照为生产项目的当前分支/版本（命中「{m.group(0)}」），"
            "含维护者的手工性能优化，算 human SOTA"
        )
    for h in BASELINE_HUMAN_HINTS:
        if h in text:
            where = "baseline" if h in str(baseline or "").lower() else "说明"
            return "human_sota", f"{where}命中 human SOTA 关键词「{h}」"
    return "unknown", "关键词未命中，需人工判定"


def year_from_cell(value) -> int | None:
    """The 时间 column is sometimes a date, sometimes a serial, sometimes text."""
    if value is None:
        return None
    if hasattr(value, "year"):
        return value.year
    text = str(value)
    m = re.search(r"\b(19|20)\d{2}\b", text)
    if m:
        return int(m.group(0))
    try:
        serial = float(text)
    except ValueError:
        return None
    if 20000 < serial < 60000:          # Excel epoch 1899-12-30
        import datetime
        return (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(serial))).year
    return None


SCOPE_TO_SECTION = {
    "Single Kernel": "Kernel & Operator Generation",
    "Multi Kernel": "Kernel & Operator Generation",
    "Single Instance": "LLM Serving, Training & Agent Infra",
    "Multi-Instance / Distributed": "LLM Serving, Training & Agent Infra",
}


def draft_missing_entries(results: list[dict], entries: list[dict]) -> list[dict]:
    """Draft catalog rows for works the score sheets measure but the list omits.

    Everything here is copied from the score sheet's own columns — nothing is
    looked up or invented. `levels`/`goals` are deliberately left empty rather
    than guessed: a wrong level is worse than a blank one, and this file is a
    review input, not a data file.
    """
    # Match on the entry id, not on `entry_id` being falsy: the pop below has
    # already stripped `title_key` by the time this runs.
    by_label: dict[str, list[dict]] = collections.defaultdict(list)
    for r in results:
        if r["selection"] == "selected" and not r.get("entry_id"):
            by_label[ids.normalize_title(r["work_label"])].append(r)

    drafts: list[dict] = []
    for key, group in sorted(by_label.items()):
        best = max(group, key=lambda r: len(r["work_label"]))
        title = best["work_label"]
        links, seen = [], set()
        for r in group:
            for link in r["links"]:
                if link["url"] not in seen:
                    seen.add(link["url"])
                    links.append(link)
        venue = max((r["venue_raw"] for r in group), key=len, default=None) or None
        years = [2000 + int(m.group(1)) for l in links
                 if (m := re.search(r"arxiv\.org/(?:abs|pdf)/(\d{2})\d{2}\.", l["url"]))]
        if not years and venue:
            m = re.search(r"\b(19|20)(\d{2})\b", venue)
            if m:
                years = [int(m.group(1) + m.group(2))]
        year = years[0] if years else next(
            (r["sheet_year"] for r in group if r.get("sheet_year")), None)
        has_paper = any(l["kind"] == "paper" and l["source"] == "arxiv" for l in links)
        if has_paper and (not venue or venue in ("Paper", "Blog", "Code")):
            # The sheet writes "Paper" to mean "this row has a paper"; with an
            # arXiv link present the venue is simply arXiv.
            venue = "arXiv"
        org = max((r["org_raw"] for r in group), key=len, default="") or ""
        institutions, authors, confident = split_org(org)
        drafts.append({
            "id": ids.mint_id(title, year, links),
            "title": title,
            "year": year,
            "date": None,
            "venue": venue,
            "venue_type": classify_venue(venue),
            "venue_occurrences": [],
            "institutions": institutions,
            "authors": authors,
            "org_raw": org if not confident else None,
            "levels": [],
            "part1": None,
            "part2": {
                "section": SCOPE_TO_SECTION.get(best["scope"]),
                "goals": [],
                "kind": "work",
            },
            "part3": None,
            "pr": None,
            "links": links,
            "provenance": ids.derive_provenance(links),
            "contributors": [],
            "talks": None,
            "raw_classification": None,
            "notes": (
                "由 score-* 表补入：该工作被测量但目录里没有条目。"
                "levels / goals / part1.facets 待人工填写后再并入 data/entries.jsonl。"
            ),
            "_draft": {
                "scopes": sorted({r["scope"] for r in group}),
                "measurements": [r["metric_raw"] for r in group],
            },
        })
    return drafts


def link_results(rows: list[dict], entries: list[dict]) -> None:
    """Attach each measurement to its catalog entry, or leave it orphaned.

    The score sheets label a work by a short name ("VibeServe") while the catalog
    carries the full paper title, so exact equality only catches part of them.
    Longer candidates are tried in order of decreasing confidence and a tier is
    accepted only when exactly one entry matches — an ambiguous label is left for
    a human rather than attached to the wrong work.
    """
    # An entry answers to its title and to every alias. An alias that *is* the
    # title collapses to the same key, so dedupe on (key, id) — otherwise the
    # matcher counts one entry twice and reports "候选过多" for its own name.
    index: list[tuple[str, str]] = []
    seen_keys: set[tuple[str, str]] = set()
    for e in entries:
        # The sheet calls a work by its short name; a merged entry may be titled
        # after only one of its two names (KernelAgent + KernelFalcon -> one
        # entry, and the score sheet has a row under each name).
        for name in [e["title"]] + list(e.get("aliases") or []):
            key = ids.normalize_title(name)
            if (key, e["id"]) in seen_keys:
                continue
            seen_keys.add((key, e["id"]))
            index.append((key, e["id"]))
    for r in rows:
        label = ids.normalize_title(r["work_label"])
        hit = None
        if label:
            tiers = (
                [(n, i) for n, i in index if n == label],
                [(n, i) for n, i in index if len(label) >= 6 and n.startswith(label)],
                [(n, i) for n, i in index if len(label) >= 8 and label in n],
            )
            for tier in tiers:
                if len(tier) == 1:
                    hit = tier[0][1]
                    break
                if len(tier) > 1:
                    r["entry_id"] = None
                    r["link_note"] = f"候选过多（{len(tier)} 条），需人工指定"
                    break
        r["entry_id"] = hit
        if hit is None and "link_note" not in r:
            r["link_note"] = "目录中无匹配条目，需补条目"


def load_results(path: Path) -> tuple[list[dict], list[dict]]:
    try:
        import openpyxl
    except ImportError:  # pragma: no cover
        print("!! openpyxl 未安装，跳过测量层", file=sys.stderr)
        return [], []
    wb = openpyxl.load_workbook(path, data_only=True)
    rows: list[dict] = []
    for sheet, scope in XLSX_SCORE_SHEETS.items():
        if sheet not in wb.sheetnames:
            continue
        all_rows = list(wb[sheet].iter_rows(values_only=True))
        if len(all_rows) < 2:
            continue
        header = [str(h).strip() if h is not None else "" for h in all_rows[1]]

        def col(name: str) -> int | None:
            return header.index(name) if name in header else None

        i_title, i_score = col("标题"), col("分数")
        i_base, i_comp, i_note = col("baseline"), col("修改的组件"), col("说明")
        i_src, i_org = col("来源（会议、博客等）"), col("机构")
        i_time = col("时间")
        i_paper, i_blog, i_code = col("paper链接"), col("blog链接"), col("code链接")
        if i_title is None:
            continue
        previous_class: tuple[str, str] | None = None
        for raw in all_rows[2:]:
            if not raw or i_title >= len(raw) or not raw[i_title]:
                continue
            title = str(raw[i_title]).strip()
            if title == "标题" or title.startswith("如果"):
                continue

            def cell(idx: int | None) -> str:
                if idx is None or idx >= len(raw) or raw[idx] is None:
                    return ""
                return str(raw[idx]).strip()

            metric_raw = cell(i_score)
            speedup, derivation = parse_speedup(metric_raw)
            baseline_raw = cell(i_base)
            if baseline_raw.startswith("同上") and previous_class:
                baseline_class, why = previous_class
                why = f"沿用上一行判定（{why}）"
            else:
                baseline_class, why = classify_baseline(baseline_raw, cell(i_note))
                previous_class = (baseline_class, why)
            links = []
            for kind, idx in (("paper", i_paper), ("blog", i_blog), ("code", i_code)):
                url = cell(idx)
                if url.startswith("http"):
                    links.append({
                        "kind": kind, "url": url, "source": ids.link_source(url),
                    })
            rows.append({
                "scope": scope,
                "work_label": title,
                "title_key": ids.normalize_title(title),
                "metric_raw": metric_raw,
                "speedup": round(speedup, 4) if speedup is not None else None,
                "derivation": derivation,
                "baseline_raw": baseline_raw,
                "baseline_class": baseline_class,
                "baseline_reason": why,
                "component_raw": cell(i_comp),
                "source_note": cell(i_note),
                "sheet_year": year_from_cell(
                    raw[i_time] if i_time is not None and i_time < len(raw) else None),
                "venue_raw": cell(i_src),
                "org_raw": cell(i_org),
                "links": links,
            })

    # Selection: never "take the max". Prefer the human-SOTA baseline, then a
    # parseable metric, then the first occurrence; everything else is kept as
    # `superseded` so the choice stays auditable.
    by_work: dict[str, list[dict]] = collections.defaultdict(list)
    for r in rows:
        by_work[(r["title_key"], r["scope"])].append(r)
    for group in by_work.values():
        def rank(r: dict) -> tuple:
            return (
                0 if r["baseline_class"] == "human_sota" else 1,
                0 if r["speedup"] is not None else 1,
                r["work_label"],
            )
        ordered = sorted(group, key=rank)
        for i, r in enumerate(ordered):
            if i == 0 and r["speedup"] is not None:
                r["selection"] = "selected"
                r["selection_reason"] = (
                    "baseline 判定为 human SOTA" if r["baseline_class"] == "human_sota"
                    else f"无可判定为 human SOTA 的候选，退回 baseline_class={r['baseline_class']}"
                )
            else:
                r["selection"] = "superseded"
                r["selection_reason"] = f"同工作同 scope 已有更优候选（{ordered[0]['work_label']}）"
    return rows, []


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--xlsx", type=Path, default=DEFAULT_XLSX)
    ap.add_argument("--readme", type=Path, default=ROOT / "README.md",
                    help="手写原稿，不是仓库里那份生成物：git show main:README.md > /tmp/orig.md")
    ap.add_argument("--out", type=Path, default=ROOT)
    args = ap.parse_args()

    load_config()
    records = load_readme_records(args.readme)
    print(f"README 行: {len(records)}")

    joined = load_xlsx_total(args.xlsx) if args.xlsx.exists() else {}
    hit = attach_xlsx(records, joined) if joined else 0
    print(f"xlsx 关联: {hit}/{len(records)} 行拿到贡献者/原始分类")

    groups, fuzzy, remint, id_clashes = group_records(records)
    print(f"合并后作品数: {len(groups)}（原始 {len(records)} 行）")
    for r in remint:
        if r["novel"]:
            print(f"  !! 重新铸造出非成员 id: {r['id']} ← {r['from']} 行 {r['lines']}")
    if id_clashes:
        print(f"  !! 同一 id 被不同标题引用（未合并）: {len(id_clashes)} 处 → migration-review/id-conflicts.md")
    if LINK_EDITS:
        print(f"  删除链接: {len(LINK_EDITS)} 条 → migration-review/link-edits.md")

    entries: list[dict] = []
    conflicts: list[dict] = []
    merged_report: list[dict] = []
    for group in groups:
        entry, conf = merge_group(group)
        entries.append(entry)
        conflicts.extend(conf)
        if len(group) > 1:
            merged_report.append({
                "id": entry["id"], "title": entry["title"],
                "lines": sorted(r.line for r in group),
                "parts": sorted({r.part for r in group}),
                "variants": sorted({r.title for r in group}),
            })

    entries, rollup_report = rollup_workshops(entries)

    # The measurement layer is loaded here, before anything is written, because
    # the hand-adjudicated overrides (data/overrides.json) can touch entries and
    # measurements alike and must land before either file is serialized.
    results, _ = load_results(args.xlsx) if args.xlsx.exists() else ([], [])
    override_log, overridden_ids = apply_overrides(entries, results)
    for line in override_log:
        print(f"  人工裁定: {line}")

    entries.sort(key=lambda e: (-(e["year"] or 0), e["title"].casefold(), e["id"]))

    out = args.out
    (out / "data").mkdir(parents=True, exist_ok=True)
    (out / "migration-review").mkdir(parents=True, exist_ok=True)

    with (out / "data/entries.jsonl").open("w", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"写入 data/entries.jsonl: {len(entries)} 条")

    # --- review reports ---------------------------------------------------
    rev = out / "migration-review"

    lines = ["# 元数据冲突（需人工裁定）", ""]
    lines.append(f"共 {len(conflicts)} 组同一作品在不同视图下元数据不一致。")
    lines.append("")
    for c in conflicts:
        lines.append(f"## {c['title']}")
        lines.append("")
        if c.get("id") in overridden_ids:
            lines.append("- 处理：**已由 `data/overrides.json` 人工裁定**（见下方条目 note）")
        else:
            lines.append(f"- 处理：**{c['status']}**")
        if c["resolved_to"]:
            lines.append(f"- 建议主 venue：`{c['resolved_to']['venue']}`（{c['resolved_to']['type']}，rank {c['resolved_to']['rank']}）")
        lines.append("")
        lines.append("| 来源行 | Part | 声明 venue | 类型 | 年份 |")
        lines.append("|---|---|---|---|---|")
        for claim in c["claims"]:
            lines.append(f"| L{claim['line']} | {claim['part']} | {claim['venue']} | {claim['type']} | {claim['year']} |")
        lines.append("")
    (rev / "conflicts.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# 合并组（请抽查是否有假合并）", "",
             f"共 {len(merged_report)} 组由多行合并为一条。", "",
             "## id 被重新铸造的组", "",
             "这些组的成员原本铸造出了不同的 id（同一工作被两种一手来源各登了一次）。",
             "合并后取其中最正式的一个，请确认没有把两篇不同论文并到一起。", ""]
    for r in remint:
        flag = "**新 id，非任何成员原有** " if r["novel"] else ""
        lines.append(f"- {flag}**{r['title']}**")
        lines.append(f"    - 行 {r['lines']}，原 id：{'、'.join(f'`{i}`' for i in r['from'])}")
        lines.append(f"    - 采用：`{r['id']}`")
    lines += ["", "## 全部合并组", ""]
    for m in merged_report:
        lines.append(f"- **{m['title']}** (`{m['id']}`) ← 行 {m['lines']}，来自 Part {m['parts']}")
        for v in m["variants"]:
            lines.append(f"    - 变体标题：{v}")
    (rev / "merges.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# 同一 id 被不同标题引用（**未合并**）", "",
             f"共 {len(id_clashes)} 处。", "",
             "两行引用了同一个 arXiv / PR 链接，但标题讲的不是同一个工作。**这几乎总是原表的链接抄错了**：",
             "正确的修法是删掉错行的链接（写进 `data/overrides.json` 的 `record_drop_links`），",
             "而不是把两篇论文并成一条。合并会让条目的标题和链接各说各话。", ""]
    for c in id_clashes:
        lines.append(f"## `{c['id']}`")
        lines.append(f"- L{c['a']['line']}：{c['a']['title']}")
        lines.append(f"- L{c['b']['line']}：{c['b']['title']}")
        lines.append("")
    (rev / "id-conflicts.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# 被删除的链接", "",
             f"共 {len(LINK_EDITS)} 条。理由要么写在 `data/config.json` 的 `link_denylist`（全局），",
             "要么写在 `data/overrides.json` 的 `record_drop_links`（逐行）。", "",
             "| 来源行 | 条目 | 删除的 URL | 依据 |", "|---|---|---|---|"]
    for e in LINK_EDITS:
        lines.append(f"| L{e['line']} | {e['title'][:52]} | {e['url']} | {e['why']} |")
    (rev / "link-edits.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# 模糊匹配候选（**不会自动合并**，需人工确认）", "",
             f"共 {len(fuzzy)} 对候选。", "",
             "| A | B | 相似度 | 依据 |", "|---|---|---|---|"]
    for f in fuzzy:
        lines.append(f"| {f['title_a']} (`{f['a']}`) | {f['title_b']} (`{f['b']}`) | {f['ratio']} | {f['reason']} |")
    (rev / "fuzzy-candidates.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# Org 列无法自动拆分（需人工）", "",
             "以下条目的 Org 单元格没有可靠分隔符，未做拆分，原值保留在 `org_raw`。", ""]
    n = 0
    for e in entries:
        if e["org_raw"]:
            n += 1
            lines.append(f"- `{e['id']}` — {e['title'][:80]}")
            lines.append(f"    - 原值：`{e['org_raw']}`")
    lines.insert(3, f"共 {n} 条。")
    (rev / "org-split.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# workshop 收拢", "",
             f"共 {len(rollup_report)} 个 workshop 被收拢。", ""]
    for r in rollup_report:
        lines.append(f"## {r['venue']}（{r['count']} 个报告）")
        lines.append(f"- 节目页：{r['program']}")
        for m in r["members"]:
            lines.append(f"    - {m}")
        lines.append("")
    (rev / "workshop-rollup.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# 链接问题", "", "## 可疑 arXiv ID", ""]
    ARXIV = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{2})(\d{2})\.(\d{4,5})")
    bad = []
    for e in entries:
        for l in e["links"]:
            m = ARXIV.search(l["url"])
            if m and int(m.group(2)) > 12:
                bad.append((e["id"], l["url"]))
    lines += [f"- `{i}` {u}" for i, u in bad] or ["（无）"]
    lines += ["", "## 无任何链接的条目", ""]
    nolink = [e for e in entries if not e["links"]]
    lines += [f"- `{e['id']}` {e['title'][:80]}" for e in nolink] or ["（无）"]
    lines += ["", "## 未命中 venue 规则的取值", ""]
    lines += [f"- `{v}`" for v in sorted(UNMAPPED_VENUES)] or ["（无）"]
    (rev / "bad-links.md").write_text("\n".join(lines), encoding="utf-8")

    # --- results ----------------------------------------------------------
    if results:
        # Sort before minting ids so the ids are stable across runs; the id is
        # derived from the position, so an unsorted list would renumber itself
        # the moment the xlsx rows move.
        results.sort(key=lambda r: (r["scope"], r["work_label"].casefold(), r["metric_raw"]))
        selected = [r for r in results if r["selection"] == "selected"]
        for i, r in enumerate(results):
            r["id"] = f"result:{r['title_key'][:40]}-{i}"
        link_results(results, entries)
        for r in results:
            r.pop("title_key", None)

        with (out / "data/results.jsonl").open("w", encoding="utf-8") as fh:
            for r in results:
                fh.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
        print(f"写入 data/results.jsonl: {len(results)} 条测量")

        drafts = draft_missing_entries(results, entries)
        if drafts:
            with (rev / "missing-entries.jsonl").open("w", encoding="utf-8") as fh:
                for d in drafts:
                    fh.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
            print(f"起草待补条目: {len(drafts)} → migration-review/missing-entries.jsonl")

        orphans = sorted({r["work_label"] for r in selected if not r["entry_id"]})
        unparsed = [r for r in results if r["speedup"] is None]
        unknown_base = [r for r in results if r["baseline_class"] == "unknown"]
        lines = [
            "# 测量层评审", "",
            f"共 {len(results)} 次测量，其中 {len(selected)} 条为 `selected`。", "",
            "## 需要人工判断的三类", "",
            f"1. `selected` 但目录里没有对应条目：{len(orphans)} 个作品，需补条目或改标签。",
            f"2. 提不出加速比的测量：{len(unparsed)} 条（指标形态不是可解析的倍数，见下）。",
            f"3. baseline 无法按关键词判定是否 human SOTA：{len(unknown_base)} 条——"
            "这一条直接影响图上半透明点位的解释，必须人工过。", "",
            "## selected 但目录里没有条目的作品（需补条目）", "",
        ]
        lines += [f"- {t}" for t in orphans] or ["（无）"]
        lines += ["", "## baseline 判定为 unknown 的测量", "",
                  "| 作品 | scope | baseline 原文 | 指标 |", "|---|---|---|---|"]
        for r in unknown_base:
            lines.append(f"| {r['work_label'][:40]} | {r['scope']} | {r['baseline_raw'][:44]} | {r['metric_raw'][:36]} |")
        lines += ["", "## 未被选中的候选（保留可查，不参与出图）", ""]
        for r in results:
            if r["selection"] == "superseded":
                lines.append(f"- {r['work_label'][:60]} [{r['scope']}] {r['metric_raw']} — {r['selection_reason']}")
        (rev / "results-review.md").write_text("\n".join(lines), encoding="utf-8")

    print("\n未命中 venue 规则:", sorted(UNMAPPED_VENUES) or "无")
    print("模糊候选:", len(fuzzy), "→ migration-review/fuzzy-candidates.md")
    print("冲突:", len(conflicts), "→ migration-review/conflicts.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
