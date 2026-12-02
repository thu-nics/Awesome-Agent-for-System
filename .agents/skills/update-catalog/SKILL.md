---
name: update-catalog
description: Add or revise catalog entries and measurement data in Awesome-Agent-for-System, then regenerate the published pages and any affected figures. Use for maintaining this repository's literature, benchmark, and agent-landed PR listings.
---

# Update the Catalog and Pages

Maintain the structured data as the source of truth and regenerate the public catalog. Run all commands below from the repository root, three directories above this skill folder.

## Read the relevant sources

Read [CONTRIBUTING.md](../../../CONTRIBUTING.md), [data/taxonomy.json](../../../data/taxonomy.json), and the existing records relevant to the request. Inspect the working-tree diff before editing so unrelated changes remain intact.

| File | Role |
|---|---|
| `data/entries.jsonl` | One record per work, shared across all catalog views |
| `data/results.jsonl` | One record per measurement, linked to a work by `entry_id` |
| `data/taxonomy.json` | Allowed levels, tags, section names, ordering, and descriptions |
| `data/config.json` | Scatter-figure source hash, written by `tools/plot.py` |
| `tools/build.py` | Renderer for the four pages; also contains fixed introductory and explanatory prose |
| `tools/validate.py` | Schema and invariant checks over `data/` (vocabularies, ID uniqueness, view references, measurement invariants) |
| `tools/plot_overview.py` | Catalog overview figure renderer |
| `tools/plot.py` | Measurement scatter figure renderer |

Do not hand-edit the generated pages (`README.md`, `agent-methods.md`, `system-domains.md`, `benchmarks.md`) or images. The one-time migration tooling and its review artifacts are no longer in the working tree; routine catalog maintenance edits `data/` and regenerates the pages. The build does not fetch new papers or refresh metadata from the web.

## Update catalog records

1. Locate the work by stable identifiers, URLs, title, and aliases before adding a record. Verify new factual metadata against supplied evidence or primary sources such as the paper, official proceedings, or project repository. Preserve unknown values rather than inventing them.
   When a source workbook is supplied, consult matching rows there first and record sheet/cell references. Inspect both cell text and hyperlink targets: a cell can contain several URLs while its hyperlink points only to the first. Disambiguate shared workshop/program URLs by title. If the workbook has no usable source, points only to a generic homepage, or conflicts with the linked content, verify the work through primary web sources rather than copying the error.
2. Edit the existing record for an existing work. A preprint later accepted at a conference remains one work: update its publication metadata and preserve other appearances in `venue_occurrences`.
3. For a new work, use the complete entry example in `CONTRIBUTING.md` and comparable existing records. Store each object on one UTF-8 JSONL line, without a trailing comma, preserving non-ASCII text. Set new `_migrate` fields to `null`; record the actual contributor when known, without inventing attribution.
4. Preserve an existing `id` even when the title, venue, or available links change. For new IDs, use `tools/lib/ids.py::mint_id()` and its priority: arXiv, DOI, OpenReview, ACL, USENIX, GitHub repository root, then year/title slug. Workshop or competition container repositories must not identify individual works. Check uniqueness across the catalog.
5. Keep `year` as the displayed publication year and `date` as the earliest known appearance in `YYYY-MM` format, or `null`. They may differ. The coverage badge is derived from dates; there is no manually maintained update timestamp.

### Choose views and fields

A work can belong to several views using one record. Use `null` for an unused view; an empty object will not include an entry in that view.

| Display | Record fields |
|---|---|
| Shared metadata | `title`, `year`, `venue`, `venue_type`, `venue_occurrences`, `levels`, `links` |
| Organization | `institutions` (affiliations only; author names stay in `authors`) |
| Part I: Agent Methods | `part1.facets` |
| Part II: System Domains | `part2.section`, `part2.goals`, `part2.kind` |
| Part III: Benchmarks | `part3.section`, `part3.measures` |
| Agent-Landed PRs | `pr.merge_status: "merged"` verified against the upstream merge, `pr.url`, `pr.repo_display`, with goals in `part2.goals` and `part2.kind: "pr"` |

- The Org column renders only `institutions`. Keep author and speaker names in `authors` or `talks[].speakers`; never put them in `institutions`. `org_raw` is legacy migration metadata and is not rendered. When correcting a mixed raw cell, move verified affiliations into `institutions`, preserve identifiable people in `authors`, and clear `org_raw`. Use affiliations at the time of the work, not a person's current employer or a workshop sponsor. If no affiliation can be verified, leave `institutions` empty so Org displays an em dash.
- Use only `L1`–`L4` and the corresponding vocabularies in `taxonomy.json`. Keep `facets`, `goals`, and `measures` separate; choose up to three supported Part I facets rather than filling every possible tag.
- Match Part II and Part III section names exactly to their respective taxonomy sections. A misspelled section can silently hide a record from the pages; `tools/validate.py` catches it. For a PR, use the existing Agent-Landed PRs record structure, including a nonempty `pr` block.
- Link `kind` is `paper`, `blog`, or `code`. Use `tools/lib/ids.py::link_source()` for source classification when needed. The build does not automatically normalize these fields; `tools/validate.py` checks the vocabulary and recomputes `provenance` from `links`.
- Classify links by their actual destination, not just their workbook column or host. GitHub repositories are `code`; a verified paper or technical-report PDF hosted on GitHub can be `paper`, preferably using a verified direct PDF URL instead of a blob preview. Conference indexes, project homepages, and slides are not papers or code repositories. Check the target title as well as HTTP availability; a successful response can still be the wrong work. Access denials, bot checks, or timeouts alone do not prove a link is incorrect.
- Add a taxonomy category only when the requested work requires it. When adding a facet, inspect `FACET_COLORS` in `tools/plot.py` so its plotted color is handled deliberately.
- Table rows sort by descending year, then case-insensitive title, then ID. Do not rearrange JSONL records just to change display order.

## Update measurements when requested

Read the measurement section of `CONTRIBUTING.md` and comparable `results.jsonl` records. Inspect `tools/lib/points.py` when changing point selection or linking behavior.

- Link a measurement to the catalog's existing `id` through `entry_id`. Legacy unlinked measurements can exist; do not guess a match. For linked additions or edits, ensure the referenced entry exists.
- Preserve the reported value in `metric_raw`, the baseline in `baseline_raw`, and supporting evidence in links and notes. Store any derived speedup in `speedup` and explain it with `derivation`; never select the largest reported number merely to improve the figure.
- Supported derivations are `single`, `geomean`, `pct`, `ratio`, `none`, and `unparsed`. Record verified source operands for calculated ratios, geometric means, and percentage gains in `speedup_inputs`, as documented in the contribution guide. Use `null` speedup when no defensible speed figure exists. A new derivation requires a corresponding entry in `tools/build.py::DERIVATION_NOTES`.
- Scope is `Single Kernel`, `Multi Kernel`, `Single Instance`, or `Multi-Instance / Distributed`.
- Set `baseline_class` to `human_sota`, `non_sota`, or `unknown`, with evidence in `baseline_reason`. Follow the repository's baseline conventions in `CONTRIBUTING.md`; do not infer SOTA status from the speedup itself.
- Use `selection` values `selected`, `superseded`, or `excluded`, and explain the decision in `selection_reason`. At most one measurement per `(entry_id, scope)` may be selected. Retain historical measurements when superseding them.
- Keep result IDs unique. Their historical format is position-derived; follow the contribution guide when inserting into an existing group rather than copying an ID or renumbering unrelated records.
- Only selected records with positive numeric speedups become points. A selected record with no usable speedup does not create a point. Missing Part I classification may legitimately produce a gray point; do not invent facets to color it.

## Regenerate affected artifacts

Regenerate the four pages after data edits:

```bash
python3 tools/build.py --write
```

Redraw figures when their inputs affect the displayed content:

```bash
# Catalog counts, publication types, levels, facets, or taxonomy labels changed:
python3 tools/plot_overview.py

# Measurements, linked work classification, or scatter labels/colors changed:
python3 tools/plot.py
```

The page build uses only the Python standard library. Plotting requires `matplotlib`; use an available project environment, or install it in an appropriate environment if needed. `plot.py` also updates `figure_source_sha256` in `data/config.json`. Neither CI nor the build checks whether the images are stale, and that hash alone does not cover all figure inputs. Inspect regenerated images for clipping, missing labels, and unexpected points.

## Verify and deliver

```bash
python3 tools/validate.py
python3 tools/build.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
git diff --check
git diff --stat
git diff -- data/ README.md agent-methods.md system-domains.md benchmarks.md
```

`tools/validate.py` checks the data itself: vocabularies, ID uniqueness, view references, provenance, and the measurement invariants. `--check` proves that all four pages match the current data and performs limited render-time checks; neither one verifies sources. `tools/from_row.py` does not exist.

For changed records, confirm that affected entries appear in every intended view. Distinguish pre-existing data problems from issues introduced by the requested edit; avoid unrelated cleanup.

Leave the data edits, regenerated pages, affected images, and updated figure hash together as a reviewable change. Summarize which works or measurements changed, which artifacts were regenerated, and which checks passed. Report any unresolved evidence or rendering limitation. Commit, push, or open a PR only when the user requests that action.
