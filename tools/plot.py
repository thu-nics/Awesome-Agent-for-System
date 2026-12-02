#!/usr/bin/env python3
"""Render images/efficiency-scatter.png from data/results.jsonl.

The figure is a projection of the measurement layer, not a hand-tuned drawing.
Every point is one row of `data/results.jsonl`:

    which points appear  ← `selection == "selected"`
    y                    ← that row's `speedup`
    faded or solid       ← that row's `baseline_class`
    color                ← the Part I facet tags of `entry_id`'s entry

Nothing on this figure is guessed. The old hand-run script picked its numbers
with three heuristics that this one deliberately does not have: it de-duplicated
a work's several measurements by *taking the maximum*, it decided whether a
baseline counted as human SOTA by testing the cell for a digit, and it attached
method labels with a 0.55-similarity fuzzy match. Each of those is now a field a
human wrote down once: `selection` + `selection_reason`, `baseline_class` +
`baseline_reason`, and the controlled facet vocabulary.

matplotlib is deliberately NOT a CI dependency. CI checks the data; a human runs
this script when the data changes. `figure_source_sha256` in data/config.json
records which revision of results.jsonl the checked-in PNG was drawn from, so a
"you changed the numbers and forgot to redraw" check has something to compare —
that check is not written yet, so for now the field is only a record.

    python3 tools/plot.py                 # 出图并回写 figure_source_sha256
    python3 tools/plot.py --no-hash       # 只出图
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from lib import points as pointslib  # noqa: E402

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FixedLocator  # noqa: E402

DATA = ROOT / "data"
OUT = ROOT / "images/efficiency-scatter.png"

# Scope bands, left to right — the order comes from tools/lib/points.py so the
# README prose lists them in the same order the figure draws them.
SCOPE_ORDER = pointslib.SCOPE_ORDER
SCOPE_LABEL = {
    "Single Kernel": "Single Kernel",
    "Multi Kernel": "Multi Kernel",
    "Single Instance": "Single Instance",
    "Multi-Instance / Distributed": "Multi-Instance /\nDistributed",
}

# Facet palette. Keys are data/taxonomy.json's `vocabularies.facets`; anything a
# point's entry does not carry falls to NO_FACET, which is a real category on
# this figure ("the catalog does not file this entry in Part I"), not a
# placeholder for a value we failed to look up.
FACET_COLORS = {
    "Multi-Agent Systems": "#D62728",
    "RL & Training": "#1F77B4",
    "Search & Evolution": "#FF7F0E",
    "Context Engineering & Harness": "#2CA02C",
    "Memory, Skills & Knowledge": "#9467BD",
    "Verification & Evaluation": "#17BECF",
    "Domain-Specific Agents": "#BCBD22",
    "General Agent Capability": "#8C564B",
}
# English, not the README's Chinese, because the figure font is DejaVu Sans and a
# CJK string here renders as tofu boxes in the legend.
NO_FACET = "no Part I facet tag"
NO_FACET_COLOR = "#C4C4C4"

HUMAN_SOTA_ALPHA = 1.0
NON_SOTA_ALPHA = 0.42

# A point's marker says one thing only: whether this measurement came from a
# pull request rather than a paper/report. Two markers is as much
# as a scatter can carry without the legend becoming a lookup table.
MARKER_WORK = "o"
MARKER_PR = "s"

LABEL_PT_PER_CHAR = 0.62
LABEL_BOX_EM = 1.35

Y_TICKS = [0.5, 1, 2, 5, 10, 20, 50]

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


# --- point assembly --------------------------------------------------------


def uncolored_facets(vocabulary: list[str]) -> list[str]:
    """Vocabulary facets with no entry in FACET_COLORS.

    The taxonomy is the authority on which facets exist; the palette is only a
    color assignment. Adding a facet to the taxonomy without giving it a color
    would silently render those points gray — this makes it loud instead.
    """
    return sorted(set(vocabulary) - set(FACET_COLORS))


def layout_x(points: list[dict]) -> tuple[list[tuple[float, float]], list[tuple[float, str]]]:
    """Return scope boundaries and month ticks on the four independent ordinal axes."""
    bounds = []
    ticks = []
    left = 0.0
    for scope in SCOPE_ORDER:
        groups = pointslib.chronological_groups(points, scope)
        count = sum(map(len, groups))
        width = 7 + 0.7 * count  # Give the most populated scope more label room.
        right = left + width
        bounds.append((left, right))
        slots = []
        position = 0.0
        for group in groups:
            for i, point in enumerate(group):
                position += 0.75 if i else 1.0
                slots.append((position, point, (group[0]["date"] or "Undated")[:7]))

        dates = {}
        inset = max(1.4, 0.09 * width)
        for slot, point, month in slots:
            fraction = (slot - 1) / (position - 1) if count > 1 else 0.5
            point["x"] = left + inset + (width - 2 * inset) * fraction
            point["bounds"] = (left, right)
            dates.setdefault(month, []).append(point["x"])
        ticks.extend((sum(xs) / len(xs), month) for month, xs in dates.items())
        left = right
    return bounds, ticks


def month_ticks(bounds, candidates, axes_width_pt):
    """Keep endpoint months and any intermediate month with room for its label."""
    ticks = []
    min_gap = 45 * bounds[-1][1] / axes_width_pt
    for left, right in bounds:
        band = [(x, month) for x, month in candidates if left < x < right]
        if len(band) <= 1:
            ticks.extend(band)
            continue
        ticks.append(band[0])
        for x, month in band[1:-1]:
            if x - ticks[-1][0] >= min_gap and band[-1][0] - x >= min_gap:
                ticks.append((x, month))
        ticks.append(band[-1])
    return ticks


# --- labels ----------------------------------------------------------------


def place_labels(ax, points: list[dict], fontsize: float, fig_w: float, fig_h: float,
                 rect: list[float]) -> None:
    """Annotate every point, first-fit, in approximate display space.

    A dense scatter of labeled points cannot put every label up-and-right without
    a pile-up, and matplotlib has no de-overlap of its own. So: convert each
    candidate offset to points, keep a list of taken rectangles, and give each
    point the first candidate that fits. Deterministic — the candidate list and
    the point order are both fixed.

    Points that exhaust the near ring get a second pass on a far ring with a
    thin leader line back to the marker, so nothing is left unlabeled on a
    figure whose whole point is that every dot is traceable.
    """
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    axes_w_pt = fig_w * 72 * (rect[2] - rect[0])
    axes_h_pt = fig_h * 72 * (rect[3] - rect[1])
    pt_per_x = axes_w_pt / (x1 - x0)
    pt_per_y = axes_h_pt / (math.log10(y1) - math.log10(y0))

    near = [
        (6, 4), (6, -12), (-6, 4), (-6, -12),
        (6, 13), (6, -21), (-6, 13), (-6, -21),
        (6, 22), (6, -30), (-6, 22), (-6, -30),
    ]
    far = [
        (10, 31), (10, -39), (-10, 31), (-10, -39),
        (10, 40), (10, -48), (-10, 40), (-10, -48),
    ]
    farther = [
        (12, 49), (12, -57), (-12, 49), (-12, -57),
        (12, 58), (12, -66), (-12, 58), (-12, -66),
    ]
    farther.extend((dx, dy) for distance in (28, 48, 68)
                   for dy in (8, -8, 25, -25, 45, -45, 65, -65, 85, -85)
                   for dx in (distance, -distance))
    # Box metrics: DejaVu Sans averages a shade over 0.6 em per glyph and the
    # line box is ~1.35 em. Underestimating either lets two boxes be declared
    # disjoint when they visibly touch.
    taken: list[tuple[float, float, float, float]] = []
    order = sorted(points, key=lambda p: (-p["y"], p["x"]))
    deferred: list[dict] = []

    def try_place(p: dict, candidates: list[tuple[int, int]], leader: bool) -> bool:
        px = (p["x"] - x0) * pt_per_x
        py = (math.log10(p["y"]) - math.log10(y0)) * pt_per_y
        w = len(p["label"]) * fontsize * LABEL_PT_PER_CHAR + 2
        h = fontsize * LABEL_BOX_EM
        left, right = ((v - x0) * pt_per_x for v in p["bounds"])
        for dx, dy in candidates:
            bx0 = px + dx if dx > 0 else px + dx - w
            bx1 = bx0 + w
            by0 = py + dy if dy > 0 else py + dy - h
            by1 = by0 + h
            if bx0 < left or bx1 > right or by0 < 0 or by1 > axes_h_pt:
                continue
            box = (bx0, by0, bx1, by1)
            if any(not (box[2] < t[0] or box[0] > t[2] or box[3] < t[1] or box[1] > t[3])
                   for t in taken):
                continue
            taken.append(box)
            arrowprops = None
            if leader or abs(dy) > 13:
                # Anchor the line at the marker-facing edge of the label box.
                arrowprops = {
                    "arrowstyle": "-", "color": "#9a9a9a", "linewidth": 0.7,
                    "shrinkA": 0, "shrinkB": 5,
                }
            ax.annotate(
                p["label"], (p["x"], p["y"]),
                textcoords="offset points", xytext=(dx, dy),
                ha="left" if dx > 0 else "right", va="bottom" if dy > 0 else "top",
                fontsize=fontsize, color="#222222", zorder=5, arrowprops=arrowprops,
                bbox={"boxstyle": "square,pad=0.02", "fc": "white", "ec": "none", "alpha": 0.8},
            )
            return True
        return False

    # Every marker box is reserved before any label is placed. Reserving them
    # lazily as the loop reaches each point lets an early label land on a dot
    # that has not been visited yet.
    for p in order:
        px = (p["x"] - x0) * pt_per_x
        py = (math.log10(p["y"]) - math.log10(y0)) * pt_per_y
        taken.append((px - 8, py - 8, px + 8, py + 8))

    for p in order:
        if not try_place(p, near, leader=False):
            deferred.append(p)

    for p in deferred:
        if not try_place(p, far, leader=True):
            if not try_place(p, farther, leader=True):
                p["unlabeled"] = True


# --- drawing ---------------------------------------------------------------


def draw(points: list[dict], results: list[dict], out: Path) -> dict:
    plt.rcParams["font.family"] = "DejaVu Sans"
    plt.rcParams["axes.unicode_minus"] = False

    bounds, candidates = layout_x(points)

    fig_w, fig_h = 19.5, 11.5
    # The bottom margin has to clear the two-line "Multi-Instance / Distributed"
    # tick label *and* the axis caption *and* the five-line note below them.
    rect = [0.062, 0.205, 0.795, 0.935]
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    fig.subplots_adjust(left=rect[0], bottom=rect[1], right=rect[2], top=rect[3])

    ymin = min(p["y"] for p in points)
    ymax = max(p["y"] for p in points)
    ax.set_yscale("log")
    ax.set_ylim(max(0.25, ymin / 1.5), ymax * 1.6)
    ax.set_xlim(bounds[0][0], bounds[-1][1])

    # Band shading and separators: the x axis is four discrete buckets, so it
    # should not read as a continuous quantity.
    for i, (left, right) in enumerate(bounds):
        if i % 2 == 0:
            ax.axvspan(left, right, color="#f7f7f7", zorder=0)
        if i:
            ax.axvline(left, color="#c8c8c8", linewidth=1.0, zorder=1)

    # Jitter-free: two points never occupy the same (x, y) because the slot
    # layout gives each its own x within the band.
    for p in points:
        size = 150 if p["facet"] != NO_FACET else 120
        ax.scatter(
            p["x"], p["y"],
            marker=MARKER_PR if p["is_pr"] else MARKER_WORK,
            s=size,
            c=FACET_COLORS.get(p["facet"], NO_FACET_COLOR),
            edgecolors="#333333",
            linewidths=0.7,
            alpha=HUMAN_SOTA_ALPHA if p["row"]["baseline_class"] == "human_sota" else NON_SOTA_ALPHA,
            zorder=3,
        )

    ax.axhline(1.0, color="#666666", linestyle="--", linewidth=1.6, zorder=2)
    # The caption goes just outside the right edge rather than along the line:
    # every in-axes position at y≈1.0 is inside a band, and the bands at y=1 are
    # the busiest rows on the figure.
    ax.text(
        1.008, 1.0, "baseline (= 1×)", transform=ax.get_yaxis_transform(),
        fontsize=12.5, color="#555555", va="center", ha="left", clip_on=False,
    )

    ax.yaxis.set_major_locator(FixedLocator(Y_TICKS))
    ax.set_yticklabels([f"{t:g}×" for t in Y_TICKS], fontsize=14)
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ticks = month_ticks(bounds, candidates, fig_w * 72 * (rect[2] - rect[0]))
    ax.set_xticks([x for x, _ in ticks])
    ax.set_xticklabels([month for _, month in ticks], fontsize=9, color="#555555")
    ax.tick_params(axis="x", length=3, pad=5)
    for scope, (left, right) in zip(SCOPE_ORDER, bounds):
        ax.text((left + right) / 2, -0.060, SCOPE_LABEL[scope], transform=ax.get_xaxis_transform(),
                ha="center", va="top", fontsize=14, fontweight="bold")
    ax.set_ylabel("Speedup over stated baseline (log scale)", fontsize=16, fontweight="bold")
    ax.set_title(
        "Reported speedups by optimization scope",
        fontsize=19, fontweight="bold", pad=16,
    )
    ax.grid(True, which="major", axis="y", color="#d9d9d9", alpha=0.7, zorder=1)
    ax.grid(False, axis="x")
    ax.set_axisbelow(True)

    place_labels(ax, points, fontsize=9.0, fig_w=fig_w, fig_h=fig_h, rect=rect)

    # Legend lives outside the axes: eight facets plus two markers would cover a
    # fifth of the plot area, and the dense middle band is exactly where it
    # would land.
    counts: dict[str, int] = {}
    for p in points:
        counts[p["facet"]] = counts.get(p["facet"], 0) + 1
    # Most-populated facet first; ties by name so the legend order is a function
    # of the data and not of dictionary insertion order.
    facet_order = sorted(counts, key=lambda f: (-counts[f], f))
    facet_handles = []
    for f in facet_order:
        color = NO_FACET_COLOR if f == NO_FACET else FACET_COLORS[f]
        facet_handles.append(
            Line2D([0], [0], marker="o", color="w", markerfacecolor=color,
                   markeredgecolor="#333333", markeredgewidth=0.7, markersize=11,
                   label=f"{f}  ({counts[f]})")
        )
    n_gray = counts.get(NO_FACET, 0)
    marker_handles = [
        Line2D([0], [0], marker=MARKER_WORK, color="w", markerfacecolor="#888888",
               markeredgecolor="#333333", markeredgewidth=0.7, markersize=11, label="paper / report / system"),
        Line2D([0], [0], marker=MARKER_PR, color="w", markerfacecolor="#888888",
               markeredgecolor="#333333", markeredgewidth=0.7, markersize=11, label="GitHub pull request"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#888888",
               markeredgecolor="#333333", markeredgewidth=0.7, markersize=11, alpha=NON_SOTA_ALPHA,
               label="other baseline (faded)"),
    ]

    leg1 = ax.legend(handles=facet_handles, title="Part I facet tags", loc="upper left",
                     bbox_to_anchor=(1.015, 1.0), fontsize=11, title_fontsize=12,
                     frameon=True, borderpad=0.7, labelspacing=0.55)
    ax.add_artist(leg1)
    ax.legend(handles=marker_handles, title="Marker", loc="upper left",
              bbox_to_anchor=(1.015, 0.62), fontsize=11, title_fontsize=12,
              frameon=True, borderpad=0.7, labelspacing=0.55)

    n_sel = len(points)
    n_human = sum(1 for p in points if p["row"]["baseline_class"] == "human_sota")
    n_non = sum(1 for p in points if p["row"]["baseline_class"] == "non_sota")
    n_unknown = n_sel - n_human - n_non
    n_cand = sum(1 for r in results if r.get("selection") != "excluded")
    n_excl = sum(1 for r in results if r.get("selection") == "excluded")
    gray = pointslib.gray_breakdown(points)
    n_pr, n_draft, n_elsewhere = gray["pr"], gray["draft"], gray["elsewhere"]

    # Hand-wrapped, not one long string: fig.text does not wrap, so an
    # over-long line runs off the canvas instead of over to the next line.
    note = "\n".join([
        "Works run from earlier to later within each scope. Spacing shows date order. Variants of the same work sit together.",
        f"{n_sel} plotted measurements from {n_cand} candidate records. {n_excl} records excluded.",
        f"Solid: {n_human} comparisons with expert implementations or production software. "
        f"Faded: {n_non} other baselines" + (f" and {n_unknown} unclassified" if n_unknown else "") + ".",
        "Each point uses its own baseline. The README lists the measured workload, statistic and primary source.",
        f"Gray: {n_gray} points without a Part I facet ({n_pr} pull requests, "
        f"{n_elsewhere} works in other catalog sections, {n_draft} without a matching entry).",
    ])
    fig.text(0.055, 0.008, note, ha="left", va="bottom", fontsize=9.5, color="#555555", linespacing=1.55)

    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return {"n_selected": n_sel, "n_human": n_human, "n_non": n_non, "n_pr": n_pr,
            "n_gray": n_gray, "unlabeled": [p["label"] for p in points if p.get("unlabeled")]}


# --- hash backfill ---------------------------------------------------------


def results_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_hash(config_path: Path, digest: str) -> None:
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    cfg["figure_source_sha256"] = digest
    config_path.write_text(
        json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", type=Path, default=DATA)
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--no-hash", action="store_true",
                    help="只出图，不把 results.jsonl 的哈希回写进 config.json")
    args = ap.parse_args()

    entries = load_jsonl(args.data / "entries.jsonl")
    results_path = args.data / "results.jsonl"
    results = load_jsonl(results_path)
    tax = json.loads((args.data / "taxonomy.json").read_text(encoding="utf-8"))
    vocabulary = tax["vocabularies"]["facets"]
    for facet in uncolored_facets(vocabulary):
        print(f"!! facet「{facet}」在 taxonomy.json 里有、FACET_COLORS 里没有，相关点会画成灰色")
    points, dropped = pointslib.collect_points(results, entries, vocabulary)
    if not points:
        raise SystemExit("没有任何 selection: selected 且带 speedup 的测量，无法出图。")

    stats = draw(points, results, args.out)
    digest = results_sha256(results_path)
    if not args.no_hash:
        write_hash(args.data / "config.json", digest)

    print(f"写入 {args.out.relative_to(ROOT)}：{stats['n_selected']} 点"
          f"（human SOTA {stats['n_human']}、非 SOTA {stats['n_non']}；"
          f"facet 着色 {stats['n_selected'] - stats['n_gray']}、灰 {stats['n_gray']}）")
    if dropped:
        print(f"跳过 {len(dropped)} 条 selected 但无可用 speedup 的测量："
              + ", ".join(r["id"] for r in dropped))
    if stats["unlabeled"]:
        print(f"{len(stats['unlabeled'])} 个标签连加长引线也放不下，未画：{', '.join(stats['unlabeled'])}")
    if not args.no_hash:
        print(f"figure_source_sha256 ← {digest[:16]}…（results.jsonl {len(results)} 行）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
