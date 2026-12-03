# Contributing

Thanks for helping! The short version, for everyone:

> **Don't edit the generated pages** — `README.md`, `agent-methods.md`,
> `system-domains.md`, `benchmarks.md`. All four are built from the data under
> `data/`. Edit the data, run `python3 tools/build.py --write`, and open a PR
> that contains both the data change and the regenerated pages. CI
> (`.github/workflows/ci.yml`) rejects a PR whose pages disagree with the data.

The rest of this file is in Chinese, because the people who have to follow it
are the team that maintains the list.

---

## 这个仓库怎么组织

以前 README 是手改的，同一批作品在 Part I / II / III 各抄一遍，于是开始自相矛盾（同一篇论文两处写不同的会议、同一张表里两行重复）。现在改成**单一数据源**：

| 文件 | 是什么 | 一行 = |
|---|---|---|
| `data/entries.jsonl` | **真源**：目录 | 一个**作品** |
| `data/results.jsonl` | 真源：测量层（效果图的数据） | 一次**测量** |
| `data/taxonomy.json` | 受控词表：L1–L4、三套 tag、各小节顺序与简介 | — |
| `data/config.json` | 效果图对应的 `results.jsonl` 哈希（`tools/plot.py` 写） | — |
| `README.md` | **生成物，不要手改**：标题、Taxonomy、目录、效果总览、页脚 | — |
| `agent-methods.md` | **生成物，不要手改**：Part I，按 facet 分小节 | — |
| `system-domains.md` | **生成物，不要手改**：Part II，按系统领域分小节 | — |
| `benchmarks.md` | **生成物，不要手改**：Part III，按系统领域分小节 | — |
| `images/overview.png` | 生成物，`tools/plot_overview.py` 画的（README 顶部、仓库简介下方） | — |
| `images/efficiency-scatter.png` | 生成物，`tools/plot.py` 画的 | — |

四个生成页面里的三张表都由 `data/entries.jsonl` 渲染，**一个作品在三个视图里是同一个 `id`**，所以不会再出现两处写法不一致。

三个 Part 各自成一个文件，README 只剩标题、Taxonomy、目录、效果总览和页脚，目录里每一节都直接跳进对应文件的锚点。拆开还有个附带好处：**GitHub 的重名锚点计数是按文件算的，不是按仓库**。Part II 和 Part III 有 8 个同名小节，从前挤在同一个 README 里时 Part III 那 8 个必须带 `-1` 后缀（`#kernel--operator-generation-1`），拆开后两边都是干净的首见锚点。改了小节名重新生成即可，不要手工去凑锚点。

## 加一个作品

1. **找到它的一手链接。** arXiv 页、DOI、OpenReview、ACL Anthology、会议官方页、或 GitHub 仓库根目录。只有 workshop 节目页 / 机构博客的，也要加，但 `provenance` 会标成 `workshop-only`。

2. **定 `id`。** 按下面的优先级取第一个能命中的，**一旦定了就不要再改**（`id` 是三个视图和外部 `#anchor` 链接的锚点，改标题不能连带改 `id`）：

   | 优先级 | 形态 | 例 |
   |---|---|---|
   | 1 | `arxiv:<id>`（去掉 `abs/`、`pdf/`、`.pdf`、结尾 `vN`） | `arxiv:2502.10517` |
   | 2 | `doi:<doi>`（小写） | `doi:10.1145/3672197.3673434` |
   | 3 | `openreview:<forum id>` | `openreview:4BxM63tTgc` |
   | 4 | `acl:<anthology id>` | `acl:2026.findings-acl.1945` |
   | 5 | `usenix:<conf>/<presentation>` | `usenix:atc25/zhang` |
   | 6 | `gh:<owner>/<repo>`（**只认仓库根链接**，指向 `tree/`、`blob/`、`pull/`、`issues/` 的都不算） | `gh:meta-pytorch/KernelAgent` |
   | 7 | `slug:<year>-<归一化标题>`（以上都没有时兜底） | `slug:2026-some-workshop` |

   注意：`flashinfer-ai/mlsys26-contest`、`dl4c.github.io`、`llm4eda.org`、`harvard-edge.github.io` 这类**容器仓库**承载了一整个比赛/workshop，不能拿来铸 id，否则互不相关的报告会撞成一条。

   > 现在还没有「粘一行 Excel 就得到合法 JSONL」的小工具（见文末「还没做好的部分」），所以这一步是手工的。规则就写在 `tools/lib/ids.py` 的 `mint_id()` 里，拿不准时可以直接调用它：

   ```bash
   python3 -c "import sys; sys.path.insert(0,'tools'); from lib import ids; \
     print(ids.mint_id('标题', 2026, [{'kind':'paper','url':'https://arxiv.org/abs/2601.12345','source':'arxiv'}]))"
   ```

3. **加一行 JSONL。** 一行就是一个 JSON 对象，没有逗号收尾，`ensure_ascii` 关掉（中文原样写）。最少要有这些字段：

   ```json
   {"id": "arxiv:2601.12345", "title": "…", "year": 2026, "date": "2026-01", "venue": "ASPLOS", "venue_type": "conference",
    "venue_occurrences": [], "institutions": ["…"], "authors": [], "org_raw": null,
    "levels": ["L2"], "part1": null, "part2": {"section": "Kernel & Operator Generation", "goals": ["Runtime Efficiency"], "kind": "work"},
    "part3": null, "pr": null, "links": [{"kind": "paper", "url": "https://arxiv.org/abs/2601.12345", "source": "arxiv"}],
    "provenance": "primary", "contributors": ["你的名字"], "talks": null, "raw_classification": null, "notes": null, "_migrate": null}
   ```

   - **视图归属 = 哪个块非空**：有 `part1` 就进 Part I，有 `part2` 就进 Part II，有 `part3` 就进 Part III，已核实上游合入且 `pr.merge_status` 为 `merged` 才进「Agent-Landed PRs」。上游 PR 关闭后仍可能未合入，请按 GitHub 的 `merged_at` 核实合入状态。跨视图就同时填多个块，**但只写一行**。
   - `date`：`YYYY-MM`，**只到月**，不知道就写 `null`。不要写日。汇总表那列虽然是 datetime，但 554 行里有 318 行落在当月 1 号——填表人只记得月份，日子是占位符；剩下的是 `2026年07月`、`2025.9`、`2026-05-22 to 2026-05-23` 这类根本不带日的文本。README 顶部的 `covers` 徽章由这个字段推出来（取最早和最新各一条），写日就是在编造精度。
   - `year` 与 `date` 不必一致到月份：`year` 是该作品**由哪个视图显示**的年份，`date` 是它**第一次出现**的时间。跨年合并（同一作品去年是 arXiv、今年中了会）时前者取正式会议年、后者取最早那次。
   - `levels`：`L1`/`L2`/`L3`/`L4` 的子集，多层就写多层，例如 `["L2","L3"]`。
   - `institutions`：只填工作所属机构，不混入作者或报告人姓名。README 的 Org 列只渲染这个字段；作者信息保存在 `authors`，报告人可保存在 `talks[].speakers`。机构应以该工作发表时的一手来源为准，不用作者现任单位或 workshop 赞助商代替。无法核实就填 `[]`，显示为 `—`。`org_raw` 是迁移遗留字段，不再用于展示；整理旧记录时把机构和姓名分别归位，再将它设为 `null`。
   - 整场活动的汇总条目（如大会、论坛、竞赛或 workshop 议程）将 `authors` 和 `institutions` 都留为 `[]`。在 `links` 中附上该届活动的官网、议程或官方回顾。如果只有大会总议程，链接到列出该活动的页面。分场讲者可记录在 `talks[].speakers`。单独收录的论文、报告或参赛作品保留作品链接，并按署名填写作者和机构。由多家机构共同讲授的 tutorial 可保留讲者署名，机构先留空。
   - 一手来源明确署名为独立研究者时，在 `authors` 中保留姓名。作者均为独立研究者时，`institutions` 留为 `[]`。有其他合著者时，按署名填写其机构。按上述约定留空的字段不计入缺失清单。
   - `links`：`kind` 只有 `paper`/`blog`/`code` 三种；`source` 是链接类型（`arxiv`/`doi`/`openreview`/`acl`/`usenix`/`github`/`primary`/`program`/`publisher`），`tools/lib/ids.py` 的 `link_source()` 按 URL 判，拿不准就照抄同类条目的写法。
   - `venue_occurrences`：同一个作品在别处也出现过（会议之外的 workshop、预印本）时填在这里，例如 `[{"venue": "ICLR 2025 DL4C", "venue_type": "workshop", "year": 2025}]`。README 的 Venue 列会渲染成 `ICLR (also ICLR 2025 DL4C)`。**不要为它再开第二行。**
   - 三套 tag 分开放，**不要混**：`part1.facets`（Part I 用）、`part2.goals`（Part II 用）、`part3.measures`（Part III 用）。取值只能从 `data/taxonomy.json` 的 `vocabularies` 里挑，语义不同但字面撞车的（Part II 的 `Evaluation` vs Part I 的 `Verification & Evaluation`）不是同一个东西。
   - **Part I 按 facet 分成小节，所以带 N 个 facet 的作品会被列 N 次**（最多 3 次）。这不是又回到「同一批作品抄几遍」的老问题：它是**同一行数据渲染出来的投影**，改了行里那一处，三个小节一起变。手抄的问题是「同一件作品有两个可以各自编辑的副本」，这里只有一个。同理，Part I 的**行数不等于作品数**。
   - `contributors`：谁录的。这是唯一的历史归属记录，写完就交给 git blame 了。
   - `_migrate` 是迁移期的临时字段，新条目写 `null`。

4. **重新生成并检查：**

   ```bash
   python3 tools/build.py --write    # 重写那四个生成页面
   python3 tools/build.py --check    # 只校验，任一页面不一致就非零退出并指名是哪个
   ```

## 加一次测量（效果图的数据）

`data/results.jsonl` 一行 = **一次测量**，同一个作品可以有多次（不同 scope、不同 baseline），全部保留，靠 `selection` 标记取哪条。

- `scope` 取 `Single Kernel` / `Multi Kernel` / `Single Instance` / `Multi-Instance / Distributed`。
- `metric_raw` **原样抄**汇总表单元格，不四舍五入、不择优。派生出来的数值放 `speedup`，派生方式记在 `derivation`：
  - `single`：单元格就是一个倍数；
  - `geomean`：单元格给了多个倍数，取几何平均（如 `3.2× / 2.1×`）；
  - `ratio`：同条件的两个耗时、吞吐量或基于同一参考的汇总成绩相除，分子在前。
  - `pct`：百分比增幅，按 `1 + p%` 换算；
  - `none`：没有速度指标，只给了正确性/行为描述，**不提数**；
  - `unparsed`：有数字但形态不是可解析的倍数。

  > `tools/build.py` 的 `DERIVATION_NOTES` 登记支持的 `derivation`，生成 README 时会检查全部测量记录；出现表里没有的新值时会直接报错退出。所以新增一种派生方式，必须同时去 `DERIVATION_NOTES` 补一句说明。

- 核过一手来源后，用 `verified_metric` 记录与历史单元格不同的原文报数，保留 `metric_raw` 供追溯。在 `source_note` 说明测量对象、硬件、统计口径和必要的限制，把直接支撑该数值的链接放在 `links` 首位。每个点的 `plot_label` 同时用于图和 README 核查表。
- 散点图在各分区内按作品日期排序。在测量记录填 `work_date`（YYYY-MM-DD 或 YYYY-MM），缺省时沿用目录的 `date`。论文取预印本 v1 或发表日期，PR 取开单日，竞赛结果取公开活动日。若日期来自另一来源，在 `work_date_source` 记录链接；无可靠月份的作品排在末尾。同一作品默认用目录 ID 归组；同一分区内跨目录条目的同一作品变体可共用 `plot_group`。
- `speedup_inputs` 让校验器复算派生值（保留四位小数）。`ratio` 填 `[分子, 分母]`，`pct` 填原始百分数，`geomean` 填各组倍数或成对的 `[分子, 分母]`。作者直接给的汇总数用 `single`，在来源说明中写清其统计方式。
- `baseline_class` 三选一：`human_sota` / `non_sota` / `unknown`，**判定依据必须写在 `baseline_reason` 里**。核心口径：对照是生产项目当前的 `main`/`release` 分支，或官方实现、专家手调、cuBLAS/vLLM/TensorRT-LLM 这类成熟工程实现 → `human_sota`；对照是 `torch.compile`、PyTorch eager/reference、编译器默认配置、或单个前沿模型 → `non_sota`。
- `selection` 三选一：`selected`（画点）/ `superseded`（同一作品同一 scope 已有更优候选，留在文件里可查）/ `excluded`（口径上不属于这张图，例如通用 agent 而非系统优化任务）。**不变式：同一个 `(entry_id, scope)` 至多一个 `selected`。** 同一个作品在不同 scope 各有一次测量是合法的，那是两个点。
- `id` 是**位置派生**的（`result:<work_label 归一化前 40 字>-<序号>`，先排序再编号）。给已有作品插一条新测量会让同组后面几条的序号挪位，**所以要么重跑整个 results 生成流程，要么手工改 `id` 并保证全文件唯一**。
- 改了 `results.jsonl` 必须重画图：

  ```bash
  pip install matplotlib      # 唯一的绘图依赖，不进 CI
  python3 tools/plot.py       # 出图并回写 data/config.json 的 figure_source_sha256
  ```

  图需要中文字体之外的东西吗？不需要——图的图例和标签一律英文，因为字型 DejaVu Sans 没有中文字形，中文会渲染成豆腐块（见 `tools/plot.py` 里的注释）。

## 提交前

```bash
python3 tools/validate.py         # data/ 本身合不合法？词表、id 唯一、视图引用、测量层不变式
python3 tools/build.py --check    # 四个页面与 data/ 一致？（都不需要任何第三方依赖）
python3 -m unittest discover -s tools -p 'test_*.py'  # Org 列渲染回归检查
```

CI 跑这三条。`tools/plot.py` 依赖 matplotlib，**故意不进 CI**——数据变了由人手工重画。

两张图都是手工重画的，改完数据记得各跑一次：

```bash
python3 tools/plot_overview.py    # → images/overview.png（README 顶部总览图）
python3 tools/plot.py             # → images/efficiency-scatter.png（效果总览）
```

`build.py` 只吐这两张图的 `<img>` 引用，所以构建链保持零依赖。但反过来说，**没有任何东西会提醒你图过期了**：`overview.png` 连哈希记录都没有（`figure_source_sha256` 只管效果图，而且那也只是记录、没有比对）。改了 `taxonomy.json` 的分支名或 `entries.jsonl` 的计数，图里的数字不会自己变。

## 还没做好的部分

以下都还没有，别照着想当然地用：

- **没有 schema 文件。** `tools/validate.py` 里的规则就是 schema，改词表要记得同时看它一眼。
- **`tools/from_row.py` 不存在。** 「粘一行 Excel → 合法 JSONL」的小工具没写，手工录入的 `id` 得自己按上表推。
- **没有 PR 模板**。
- 图的哈希目前只是**记录**：`figure_source_sha256` 会写进 `data/config.json`，但没有东西去比对它。
- 效果图中，灰点表示该工作在目录里尚无对应的 Agent Methods 标签。图例括号内是各类的测量点数。

## 关于迁移期

`data/` 是从一份 xlsx 汇总表加手写 README 一次性迁移来的。迁移已经结束，相关工具与复核产物（`tools/migrate.py`、`tools/roundtrip.py`、`data/overrides.json`、`migration-review/`）已从仓库删除；需要查细节时它们在 git 历史里。从现在起 `data/entries.jsonl` 与 `data/results.jsonl` 就是真源，按上面「加一个作品 / 加一次测量」维护即可。

那次迁移的核验结论留在这里，免得以后有人以为没验过：拆分后三个 Part 页面合计 700 个数据行，与拆分前的单文件 README 逐行同序、每个单元格完全一致；`roundtrip.py` 报告的四类差异在改动前后逐条相同。
