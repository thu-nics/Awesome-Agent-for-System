#!/usr/bin/env python3
"""迁移期一次性核对：由 data/ 重算出的 README 与原 README 的差异**只能**来自有意变更。

为什么不逐行 diff：原 README 的表格顺序不是任何规则的产物，是历次追加的历史
（Part I 的 2026 段既不是码点序也不是 casefold 序），逐行 diff 会被重排淹没。

为什么不逐节比整行：同一作品跨 Part I/II/III 出现，合并后 `levels` 取并集、tag 按视图
分开存——这些**本来就该不同**，逐节比整行会把每一行都报成差异。

所以比三件事，每件都对应一类真实错误：

    A. 换了链接的条目   —— 可能是迁移写错，也可能是补链接/删假链接（有意）
    B. 整条消失的标题   —— 只应是 workshop 收拢的牺牲品
    C. 新增的标题       —— 只应是补录条目与收拢出的 workshop 行
    D. 小节归属变了     —— 不得出现

    python3 tools/roundtrip.py [--original README.md] [--generated /tmp/gen.md]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from lib import tables  # noqa: E402

_MD_LINK = re.compile(r"\[([^\]]*)\]\(([^)]*)\)")


def links_of(cell: str) -> frozenset[str]:
    return frozenset(u.strip() for _, u in _MD_LINK.findall(cell) if u.strip().startswith("http"))


def snapshot(path: Path) -> dict:
    """title -> {links, sections}, across the whole document."""
    text = path.read_text(encoding="utf-8")
    out: dict[str, dict] = {}
    for row in tables.parse_readme(text):
        title = row.cells[1].strip()
        link_cell = row.cells[5] if row.is_pr_table else row.cells[6]
        rec = out.setdefault(title, {"links": set(), "where": set(), "lines": []})
        rec["links"] |= links_of(link_cell)
        rec["where"].add((row.part, row.section or ""))
        rec["lines"].append(row.line)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--original", type=Path, default=ROOT / "README.md")
    ap.add_argument(
        "--generated", type=Path,
        default=ROOT / "migration-review/README.generated.md",
        help="由 tools/build.py 产出的候选 README（迁移评审期内不覆盖 README.md）",
    )
    args = ap.parse_args()

    a = snapshot(args.original)
    b = snapshot(args.generated)

    gone = sorted(a.keys() - b.keys())
    new = sorted(b.keys() - a.keys())
    moved = sorted(t for t in a.keys() & b.keys() if a[t]["where"] != b[t]["where"])
    relinked = sorted(
        t for t in a.keys() & b.keys() if a[t]["links"] != b[t]["links"]
    )

    print(f"原 README 标题 {len(a)} 个，重算 {len(b)} 个。")

    print(f"\n=== D. 小节/Part 归属变了（应为空）— {len(moved)} ===")
    for t in moved:
        print(f"  {t[:76]}")
        print(f"      原 {sorted(a[t]['where'])}  →  新 {sorted(b[t]['where'])}")

    print(f"\n=== B. 整条消失 — {len(gone)} ===")
    for t in gone:
        print(f"  L{a[t]['lines']}  {t[:80]}")

    print(f"\n=== C. 新增 — {len(new)} ===")
    for t in new:
        print(f"  L{b[t]['lines']}  {t[:80]}")

    print(f"\n=== A. 链接集合不同 — {len(relinked)} ===")
    for t in relinked:
        lost = sorted(a[t]["links"] - b[t]["links"])
        got = sorted(b[t]["links"] - a[t]["links"])
        print(f"  {t[:70]}")
        for u in lost:
            print(f"      - {u}")
        for u in got:
            print(f"      + {u}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
