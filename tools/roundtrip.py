#!/usr/bin/env python3
"""迁移期一次性核对：由 data/ 重算出的页面与原 README 的差异**只能**来自有意变更。

为什么不逐行 diff：原 README 的表格顺序不是任何规则的产物，是历次追加的历史
（Part I 的 2026 段既不是码点序也不是 casefold 序），逐行 diff 会被重排淹没。

为什么不逐节比整行：同一作品跨 Part I/II/III 出现，合并后 `levels` 取并集、tag 按视图
分开存——这些**本来就该不同**，逐节比整行会把每一行都报成差异。

所以比四件事，每件都对应一类真实错误：

    A. 换了链接的条目   —— 可能是迁移写错，也可能是补链接/删假链接（有意）
    B. 整条消失的标题   —— 只应是 workshop 收拢的牺牲品
    C. 新增的标题       —— 只应是补录条目与收拢出的 workshop 行
    D. 小节归属变了     —— **不再是空的**：Part I 那 239 条从平表改成了 8 个
                           facet 小节，每一条的归属都会从 ('I','') 变成
                           ('I', <某个 facet>)。要看的是它有没有**变多**，
                           而不是它空不空。

`--original` 没有默认值，因为它必须是那份**冻结**的手写原稿，而任何写死的默认值
都会像 `README.md` 那样悄悄改变含义——它原本就是那份原稿，后来变成了生成物，
于是这个脚本有一段时间在拿生成物跟自己比。原稿永久留在 git 历史里：

    git show main:README.md > /tmp/orig-readme.md
    python3 tools/roundtrip.py --original /tmp/orig-readme.md

生成侧默认就是仓库里那四个页面（tools/build.py 的 PAGES）。

行号只在同一份文件里有意义，所以报告里一律带文件名前缀。这也意味着**两次运行之间
行号不可比**：比对的是每一类里都有哪些标题，不是它们在第几行。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build  # noqa: E402
from lib import tables  # noqa: E402

_MD_LINK = re.compile(r"\[([^\]]*)\]\(([^)]*)\)")

# filename -> canonical Part, from the one place that decides it.
PAGE_PART = {name: part for name, part in build.PAGES if part is not None}


def links_of(cell: str) -> frozenset[str]:
    return frozenset(u.strip() for _, u in _MD_LINK.findall(cell) if u.strip().startswith("http"))


def snapshot(paths: list[Path]) -> dict:
    """title -> {links, where, lines}, across every page given."""
    out: dict[str, dict] = {}
    for path in paths:
        text = path.read_text(encoding="utf-8")
        # A generated page knows its Part from its filename; the original
        # single-file README declares it in a `## Part I:` heading.
        part = PAGE_PART.get(path.name)
        rows = tables.parse_page(text, part) if part else tables.parse_readme(text)
        for row in rows:
            title = row.cells[1].strip()
            link_cell = row.cells[5] if row.is_pr_table else row.cells[6]
            rec = out.setdefault(title, {"links": set(), "where": set(), "lines": []})
            rec["links"] |= links_of(link_cell)
            rec["where"].add((row.part, row.section or ""))
            rec["lines"].append(f"{path.name}:{row.line}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--original", type=Path, required=True,
        help="冻结的手写原稿：git show main:README.md > /tmp/orig-readme.md",
    )
    ap.add_argument(
        "--generated", type=Path, nargs="+",
        default=[ROOT / name for name, _ in build.PAGES],
        help="由 tools/build.py 产出的页面（默认是仓库里那四个）",
    )
    args = ap.parse_args()

    a = snapshot([args.original])
    b = snapshot(args.generated)

    gone = sorted(a.keys() - b.keys())
    new = sorted(b.keys() - a.keys())
    moved = sorted(t for t in a.keys() & b.keys() if a[t]["where"] != b[t]["where"])
    relinked = sorted(
        t for t in a.keys() & b.keys() if a[t]["links"] != b[t]["links"]
    )

    print(f"原 README 标题 {len(a)} 个，重算 {len(b)} 个。")

    print(f"\n=== D. 小节/Part 归属变了（Part I 的 facet 拆分是已知的一类）— {len(moved)} ===")
    for t in moved:
        print(f"  {t[:76]}")
        print(f"      原 {sorted(a[t]['where'])}  →  新 {sorted(b[t]['where'])}")

    print(f"\n=== B. 整条消失 — {len(gone)} ===")
    for t in gone:
        print(f"  {'，'.join(a[t]['lines'])}  {t[:80]}")

    print(f"\n=== C. 新增 — {len(new)} ===")
    for t in new:
        print(f"  {'，'.join(b[t]['lines'])}  {t[:80]}")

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
