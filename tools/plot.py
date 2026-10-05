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

from lib import ids, points as pointslib  # noqa: E402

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

# A point's marker says one thing only: whether this measurement came from an
# agent-landed pull request rather than a paper/report. Two markers is as much
# as a scatter can carry without the legend becoming a lookup table.
MARKER_WORK = "o"
MARKER_PR = "s"

# How far a label box may reach into the left margin. The margin holds only the
# y-axis caption, so a label that runs under it is still readable; the right
# margin holds the legends, which must stay clear.
LEFT_SPILL_PT = 34.0
LABEL_PT_PER_CHAR = 0.62
LABEL_BOX_EM = 1.35

Y_TICKS = [0.5, 1, 2, 5, 10, 20, 50]

# Presentational only — these never change which point is plotted, just what the
# label next to it reads. Keyed by `work_label` so a data edit that changes the
# label shows up as a missing override rather than a silently wrong one.
LABEL_OVERRIDES = {
    # The Single Kernel band carries 25 points, so its labels are kept short —
    # a long label there costs another point its label entirely.
    "Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems": "PyTorch Inf. MAS",
    "[fsdp, perf] feat: defer gradient sync during accumulation": "verl: defer grad sync",
    "[Spec Decode][Perf] Replicate DSpark Markov head across TP ranks": "DSpark: TP replicate",
    "[perf] Assemble flat prompt top logprobs scheduler-side as numpy arrays": "vLLM: top-logprobs",
    "[moe training] Optimize FP8 MoE backward pass: fused colwise kernel + AMD tuning": "FP8 MoE backward",
    "[None][perf] Optimize Gemma4 serving: fused kernels, sync-free FlashInfer plans, CUDA graph padding prealloc": "Gemma4 serving",
    "Restore mp_start_method config and add mp_forkserver_preload config": "Airflow: mp start",
    "feat(rope): fused Triton kernel for apply_rotary_pos_emb via torchembed (3–5× faster)": "Triton: fused RoPE",
    "fix(mla): enable cute-dsl/auto on SM103 + cluster-aware cutlass split_kv": "MLA: SM103 cutlass",
    "[CoreML EP] Add Identity, Ceil, Tile builders + drop trivial-only partitions": "CoreML EP",
    "Efficient DeepSeek Sparse Attention Kernels": "DeepSeek Sparse Attn",
    "Batch Inference Load-Balancing with Persistent KV-Split Swizzle": "KV-Split Swizzle",
    "Optimizing MoE Inference on AWS Trainium：Winning Entry": "Trainium MoE",
    "Full-Agent Kernel Generation for FlashInfer @ MLSys 2026": "FlashInfer",
    "DeepSeek-V3 Fused MoE — a BitsEvolve Case Study": "BitsEvolve MoE",
    "Fused MoE for DeepSeek-V3 on B200；Joint Optimization of Top-K Indexer and Sparse Attention": "Fused MoE (B200)",
    "Custom CUDA Kernel Agent Skills": "CUDA Skills",
    "Developing GPU Kernels with Agentic Loops / Kernel Develop Agents（KDA）": "Kernel Dev Agent",
    "Harness Engineering for LLM-Driven GPU Kernel Generation": "Harness Engineering",
    "LLM runtime-mapper optimizer": "Runtime Mapper",
    "MoE Kernel Agent：Learn–Implement–Optimize": "MoE Kernel Agent",
    "Auto GPU Kernel：Autonomous Kernel Discovery for DSA": "Auto GPU Kernel",
    "Auto-kernel：Autoresearch-Style MoE Optimization": "Auto-kernel",
    "Sol Video Inference Engine（Sana/Sol-Engine）": "Sol Video Engine",
}


def stale_overrides(results: list[dict]) -> list[str]:
    """Override keys that no selected measurement uses any more.

    Keys are `work_label` strings, so renaming a row in the data silently turns
    its override into dead weight and the figure quietly falls back to the
    auto-shortened label. This makes that audible instead of invisible.
    """
    live = {r["work_label"] for r in results if r.get("selection") == "selected"}
    return sorted(k for k in LABEL_OVERRIDES if k not in live)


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


def short_label(row: dict) -> str:
    label = LABEL_OVERRIDES.get(row["work_label"])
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


def collect_points(results: list[dict], entries: list[dict], vocabulary: list[str]) -> tuple[list[dict], list[dict]]:
    """The shared selection rule, plus the plot-only short label."""
    points, dropped = pointslib.collect_points(results, entries, vocabulary)
    for p in points:
        p["label"] = short_label(p["row"])
    return points, dropped


def uncolored_facets(vocabulary: list[str]) -> list[str]:
    """Vocabulary facets with no entry in FACET_COLORS.

    The taxonomy is the authority on which facets exist; the palette is only a
    color assignment. Adding a facet to the taxonomy without giving it a color
    would silently render those points gray — this makes it loud instead.
    """
    return sorted(set(vocabulary) - set(FACET_COLORS))


def layout_x(points: list[dict]) -> None:
    """Give every point an x inside its scope band.

    The horizontal position carries no quantity — it exists so that two points
    with nearly the same speedup do not land on top of each other. Points are
    laid out in speedup order into slots that alternate between the two ends of
    the band, which puts consecutive-by-y points as far apart as the band allows.
    (The old script split each band by *operator similarity*, which looked like a
    quantity and was neither documented nor reproducible.)
    """
    half = 0.34
    for scope in SCOPE_ORDER:
        band = sorted([p for p in points if p["scope"] == scope], key=lambda p: (-p["y"], p["label"]))
        n = len(band)
        if not n:
            continue
        index = SCOPE_ORDER.index(scope)
        if n == 1:
            offsets = [0.0]
        else:
            step = (2 * half) / (n - 1)
            slots = [-half + i * step for i in range(n)]
            # Order the slots so that item i and item i+1 sit at opposite ends.
            ordered: list[float] = []
            lo, hi = 0, n - 1
            while lo <= hi:
                ordered.append(slots[lo])
                lo += 1
                if lo <= hi:
                    ordered.append(slots[hi])
                    hi -= 1
            offsets = ordered
        for point, off in zip(band, offsets):
            point["x"] = index + off


# --- labels ----------------------------------------------------------------


def place_labels(ax, points: list[dict], fontsize: float, fig_w: float, fig_h: float,
                 rect: list[float]) -> None:
    """Annotate every point, first-fit, in approximate display space.

    A scatter of 48 labeled points cannot put every label up-and-right without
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
    # Box metrics: DejaVu Sans averages a shade over 0.6 em per glyph and the
    # line box is ~1.35 em. Underestimating either lets two boxes be declared
    # disjoint when they visibly touch.
    taken: list[tuple[float, float, float, float]] = []
    ax_pt = (axes_w_pt, axes_h_pt)
    order = sorted(points, key=lambda p: (-p["y"], p["x"]))
    deferred: list[dict] = []

    def try_place(p: dict, candidates: list[tuple[int, int]], leader: bool) -> bool:
        px = (p["x"] - x0) * pt_per_x
        py = (math.log10(p["y"]) - math.log10(y0)) * pt_per_y
        w = len(p["label"]) * fontsize * LABEL_PT_PER_CHAR + 2
        h = fontsize * LABEL_BOX_EM
        for dx, dy in candidates:
            bx0 = px + dx if dx > 0 else px + dx - w
            bx1 = bx0 + w
            by0, by1 = py + dy, py + dy + h
            # Labels may spill into the left margin (there is nothing there but
            # the y-axis caption) but never past the right edge, where the
            # legends sit.
            if bx0 < -LEFT_SPILL_PT or bx1 > ax_pt[0] or by0 < 0 or by1 > ax_pt[1]:
                continue
            box = (bx0, by0, bx1, by1)
            if any(not (box[2] < t[0] or box[0] > t[2] or box[3] < t[1] or box[1] > t[3])
                   for t in taken):
                continue
            taken.append(box)
            arrowprops = None
            if leader:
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

    layout_x(points)

    fig_w, fig_h = 17.0, 11.5
    # The bottom margin has to clear the two-line "Multi-Instance / Distributed"
    # tick label *and* the axis caption *and* the five-line note below them.
    rect = [0.055, 0.215, 0.755, 0.935]
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    fig.subplots_adjust(left=rect[0], bottom=rect[1], right=rect[2], top=rect[3])

    ymin = min(p["y"] for p in points)
    ymax = max(p["y"] for p in points)
    ax.set_yscale("log")
    ax.set_ylim(max(0.25, ymin / 1.5), ymax * 1.6)
    ax.set_xlim(-0.5, len(SCOPE_ORDER) - 0.5)

    # Band shading and separators: the x axis is four discrete buckets, so it
    # should not read as a continuous quantity.
    for i in range(len(SCOPE_ORDER)):
        if i % 2 == 0:
            ax.axvspan(i - 0.5, i + 0.5, color="#f7f7f7", zorder=0)
    for i in range(len(SCOPE_ORDER) - 1):
        ax.axvline(i + 0.5, color="#dcdcdc", linewidth=1.0, zorder=1)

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
        len(SCOPE_ORDER) - 0.47, 1.0, "human SOTA (= 1×)",
        fontsize=12.5, color="#555555", va="center", ha="left", clip_on=False,
    )

    ax.yaxis.set_major_locator(FixedLocator(Y_TICKS))
    ax.set_yticklabels([f"{t:g}×" for t in Y_TICKS], fontsize=14)
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xticks(range(len(SCOPE_ORDER)))
    ax.set_xticklabels([SCOPE_LABEL[s] for s in SCOPE_ORDER], fontsize=16)
    ax.tick_params(axis="x", length=0, pad=8)
    ax.set_xlabel(
        "Scope of the optimization",
        fontsize=16, fontweight="bold", labelpad=10,
    )
    ax.set_ylabel("Reported speedup vs human SOTA (log scale)", fontsize=16, fontweight="bold")
    ax.set_title(
        "Agent for AI System: what it actually delivers, by scope",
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
               markeredgecolor="#333333", markeredgewidth=0.7, markersize=11, label="agent-landed PR"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#888888",
               markeredgecolor="#333333", markeredgewidth=0.7, markersize=11, alpha=NON_SOTA_ALPHA,
               label="baseline not human SOTA (faded)"),
    ]

    leg1 = ax.legend(handles=facet_handles, title="Part I facet tags", loc="upper left",
                     bbox_to_anchor=(1.015, 1.0), fontsize=11, title_fontsize=12,
                     frameon=True, borderpad=0.7, labelspacing=0.55)
    ax.add_artist(leg1)
    ax.legend(handles=marker_handles, title="Marker", loc="upper left",
              bbox_to_anchor=(1.015, 0.40), fontsize=11, title_fontsize=12,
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
        f"N = {n_sel} measurements selected out of {n_cand} candidates — {n_human} against a human-SOTA baseline, "
        f"{n_non} against a non-SOTA one" + (f", {n_unknown} unresolved" if n_unknown else "") + ".",
        f"{n_excl} further measurement{'s' if n_excl != 1 else ''} excluded as out of scope.",
        "Faded points are measured against torch.compile / PyTorch eager / compiler defaults — the multiple is real, "
        "the \"vs human SOTA\" reading is not; they share the same axis.",
        f"Color = the Part I facet tags of the entry a point belongs to. {n_gray} points are gray: {n_pr} agent-landed PRs, "
        f"{n_elsewhere} entries filed only under Part II/III, {n_draft} measurements whose entry is not in the catalog yet.",
        "Horizontal position inside a band is layout only, and all values are as reported by the authors on their own "
        "hardware and shapes — this is a pointer to the tables below, not an independent benchmark.",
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
    points, dropped = collect_points(results, entries, vocabulary)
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
    stale = stale_overrides(results)
    if stale:
        print(f"LABEL_OVERRIDES 有 {len(stale)} 个键在数据里不存在了（改过 work_label？）：")
        for k in stale:
            print(f"  {k}")
    if not args.no_hash:
        print(f"figure_source_sha256 ← {digest[:16]}…（results.jsonl {len(results)} 行）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
