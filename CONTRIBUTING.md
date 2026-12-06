# Contributing

Give your agent a link to the work and tell it what to add or correct. A paper, an official event program, a project repository, or an upstream pull request gives the agent a place to verify the facts. For a performance result, point to the table, figure, or benchmark comment that supports the number.

> Read CONTRIBUTING.md, check whether this work is already in the catalog, and verify my change against the source. Update the relevant record, regenerate the affected pages or figures, run the checks, and open a pull request with the evidence.

Run the commands below from the repository root. Agents can also follow the [catalog maintenance skill](.agents/skills/update-catalog/SKILL.md).

## Where to make a change

| Change | Source to edit |
| --- | --- |
| Add or correct a work, its authors, affiliations, or classification | [data/entries.jsonl](data/entries.jsonl), one record per work |
| Add or correct a performance measurement | [data/results.jsonl](data/results.jsonl), one record per measurement |
| Change a research level, tag, section name, order, or description | [data/taxonomy.json](data/taxonomy.json) |
| Change the README introduction, contribution invitation, or other fixed page text | [tools/build.py](tools/build.py) |

The build generates `README.md`, `agent-methods.md`, `system-domains.md`, and `benchmarks.md` from those sources. One work can appear in several sections or pages under the same ID. Editing its record updates every occurrence on the next build.

## Add or correct a work

1. Search the catalog by stable ID, title, aliases, and URLs. If a preprint was renamed or accepted at a conference, update its existing record. Put additional appearances in `venue_occurrences`, for example `[{"venue": "ICLR 2025 DL4C", "venue_type": "workshop", "year": 2025}]`.
2. Open the primary source and check that it identifies this particular work. Use the published paper or official proceedings for publication metadata. For a talk, use its slides, recording, or program entry. For a code contribution, link the repository or upstream PR.
3. Preserve the ID of an existing entry. For a new entry, use `mint_id(title, year, links)` in [tools/lib/ids.py](tools/lib/ids.py). It looks for an arXiv ID, DOI, OpenReview forum ID, ACL Anthology ID, USENIX presentation, or GitHub repository root, in that order. The fallback is `slug:<year>-<normalized-title>`. A shared workshop or competition repository can host several works, so use a work-specific link or the slug for each one.
4. Write one UTF-8 JSON object per line in `data/entries.jsonl`. The example below is a template for a code release, expanded for readability. Replace the placeholders with verified information and put the finished object on a single line.

```json
{
  "id": "gh:OWNER/REPO",
  "title": "PROJECT TITLE",
  "year": 2026, "date": null, "venue": null, "venue_type": "code",
  "venue_occurrences": [], "institutions": [], "authors": [], "org_raw": null,
  "levels": ["L2"], "part1": null,
  "part2": {"section": "Kernel & Operator Generation", "goals": ["Runtime Efficiency"], "kind": "work"},
  "part3": null, "pr": null,
  "links": [{"kind": "code", "url": "https://github.com/OWNER/REPO", "source": "github"}],
  "provenance": "primary", "contributors": [], "talks": null,
  "raw_classification": null, "notes": null, "_migrate": null
}
```

### Dates, authors, and affiliations

- `year` is the displayed publication year. `date` is the earliest verified public appearance, recorded as `YYYY-MM` or `null` if the month is unknown. A preprint and its eventual publication can fall in different years. The README coverage badge uses `date`.
- Copy the author list in byline order. For a published paper, use the published byline and the affiliations printed with it. Record people in `authors` and their affiliations at the time of the work in `institutions`. The Org column renders only `institutions`. An unverified affiliation stays empty and displays as an em dash.
- Keep independent researchers in `authors`. Leave `institutions` empty if all authors are independent. For a mixed team, include the affiliations that the other authors list.
- For a whole conference, forum, competition, or workshop program, leave both lists empty and link the official page, schedule, or recap for that edition. A parent conference schedule is useful when it lists the event. Individual talks can record speakers in `talks[].speakers`. A separately listed paper, talk, or competition submission uses its own link and byline. A tutorial taught jointly by several institutions can list its speakers and leave the institution list empty.
- `contributors` records who added the entry. Preserve existing credit and add known contributors. When correcting a migrated `org_raw` value, move verified names and affiliations into their respective fields and clear `org_raw`. New entries use `null` for `_migrate`.

### Views and links

Choose one or more research levels from `L1` through `L4`. Use the exact section names and tag values for each view in [data/taxonomy.json](data/taxonomy.json). Set unused view blocks to `null`.

| View | Fields and display |
| --- | --- |
| Part I · Agent Methods | Set `part1.facets`. Choose up to three facets supported by the work. It appears once under each selected facet. |
| Part II · System Domains | Set `part2.section`, `part2.goals`, and `part2.kind` (`work`, `workshop`, or `pr`). |
| Part III · Benchmarks | Set `part3.section` and `part3.measures` for the system under test and the properties measured. |
| Agent-Landed PRs in Part II | Use the `Agent-Landed PRs` section and `kind: "pr"`. Link the upstream PR in `pr.url`, name the project in `pr.repo_display`, and cite evidence of agent involvement. Set `pr.merge_status` to `merged` once GitHub shows a merge timestamp in `merged_at`. A closed PR can have an empty merge timestamp. |

Use `paper`, `blog`, or `code` for each link's `kind`. Check what the destination contains. A paper PDF hosted on GitHub can be a `paper`, and an event program can be a `blog` link with source `program`. Use `link_source(url)` to classify the source and `derive_provenance(links)` to calculate `primary`, `workshop-only`, or `no-link`. Both helpers are in [tools/lib/ids.py](tools/lib/ids.py).

## Add or correct a measurement

Link the record in `data/results.jsonl` to the work's `entry_id`. A work can have several measurements with different baselines or scopes. Give each measurement a unique `id`. Existing result IDs use `result:<normalized-work-label>-<index>`, with the label truncated to 40 characters. Check the existing suffixes when adding another measurement to a group.

- **Evidence.** Preserve the original report in `metric_raw` and the comparator in `baseline_raw`. When the primary source corrects an imported value, record it in `verified_metric` and keep the historical value. Put the link supporting the number first in `links`. In `source_note`, identify the hardware, workload, comparison, and aggregation so a reader can trace the plotted value back to its source.
- **Scope and selection.** Use `Single Kernel`, `Multi Kernel`, `Single Instance`, or `Multi-Instance / Distributed`. At most one measurement per work and scope can be `selected`. Keep earlier candidates as `superseded` and out-of-scope results as `excluded`. Explain the choice in `selection_reason`. Only selected records with a positive numeric speedup appear in the scatter plot.
- **Baseline.** Use `human_sota` for comparisons against expert implementations or mature production software, such as cuBLAS, vLLM, or the project's production branch. Use `non_sota` for comparators such as eager execution, default compiler settings, or a single frontier model. Use `unknown` when the evidence is insufficient. Explain the classification in `baseline_reason`.
- **Plot placement.** Use `plot_label` for the label shared by the scatter plot and its README table. `work_date` accepts `YYYY-MM-DD` or `YYYY-MM` and defaults to the catalog date. Use the first public preprint or publication date, PR opening date, or public competition date as appropriate. Cite a separate date source in `work_date_source` when needed. Within each scope, works appear chronologically, with undated works last. Variants under separate catalog IDs can share a `plot_group` to keep their points together. A gray point means the work has no assigned Part I facet.

### Calculate the speedup

| `derivation` | What to record |
| --- | --- |
| `single` | Use the speedup reported directly by the authors. Describe any reported aggregation in `source_note`. |
| `ratio` | Divide comparable values for the same workload. Record `[numerator, denominator]` in `speedup_inputs`, such as baseline time divided by optimized time. |
| `pct` | For a percentage increase in performance, record the percentage in `speedup_inputs`. A 15% throughput increase gives `1.15`×. For a reduction in runtime, divide the baseline time by the new time. |
| `geomean` | Record the individual speedup factors or numerator/denominator pairs in `speedup_inputs` and use their geometric mean. |
| `none` | Use `speedup: null` for a result such as correctness with no speed measurement. |
| `unparsed` | Use `speedup: null` when the reported numbers cannot support a speedup calculation. |

The validator can recompute derived values from `speedup_inputs` to four decimal places. A new derivation also needs an explanation in `DERIVATION_NOTES` in [tools/build.py](tools/build.py).

## Regenerate, check, and open the PR

Regenerate the Markdown after editing catalog data or page text.

```bash
python3 tools/build.py --write
```

Regenerate a figure when its inputs change. Both plot scripts use Matplotlib (`python3 -m pip install matplotlib` in your Python environment). The page build and CI checks use the standard library.

| When to redraw | Command | Output |
| --- | --- | --- |
| Work counts, publication types, system domains, research levels, or facets shown in the overview changed | `python3 tools/plot_overview.py` | `images/overview.png` |
| Measurement data or plotted work dates, groups, labels, or facets changed | `python3 tools/plot.py` | `images/efficiency-scatter.png` and the results-file hash in `data/config.json` |

Inspect any regenerated image. CI checks data and Markdown consistency. Figure freshness requires a separate check because the recorded hash covers only `results.jsonl`.

Run the same checks as CI.

```bash
python3 tools/validate.py
python3 tools/build.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
```

Review the diff and confirm that each changed work appears in the intended sections. Open a pull request with the source edits and their regenerated output. In the PR description, link the evidence for each factual change, explain any derived measurement, and list the checks you ran.
