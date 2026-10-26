# Awesome-Agent-for-System

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Entries](https://img.shields.io/badge/entries-326-blue)
![Coverage](https://img.shields.io/badge/covers-2022--10_to_2026--11-green)

> A curated list of papers, blogs, code and benchmarks on **LLM Agents for computer systems** — agents that optimize, generate, operate and evolve systems (kernels, compilers, OS, databases, networks, chips, LLM infra), and systems that are (re)designed to be agent-native.

![The four dimensions of this list](images/overview.png)

## Taxonomy

Every entry carries a **research level**, which distinguishes *what is being measured or optimized*:

| Level | Name | What it covers |
|---|---|---|
| `L1` | General Agent Capability | Agents optimized for general tasks |
| `L2` | System-Specialized Agent | Agents optimized for systems tasks |
| `L3` | Agent-Native Interface | Systems exposing agent-friendly interfaces |
| `L4` | Agent-Native Architecture | Systems (re)architected around agents |

L1/L2 measure the **agent**; L3/L4 measure the **system**.

**How to read the tables.**

- **Part I** ([agent-methods.md](agent-methods.md)) — subsection = an **agent facet**. A work is usually several at once, so it is listed under each of its facets and the rows do not add up to the number of works. The Tags column shows the other facets each row also carries.
- **Part II** ([system-domains.md](system-domains.md)) — subsection = the **system domain** being optimized; tags = the **optimization goals**. A special subsection lists **agent-landed PRs**: real pull requests merged into production OSS projects.
- **Part III** ([benchmarks.md](benchmarks.md)) — subsection = the **system domain** under test; tags = what the benchmark **measures**.

Cross-view entries appear once per view but carry a single stable `id`, so the same work is recognizable across all three pages.

---

## Contents

- [Taxonomy](#taxonomy)
- [What Agents Have Achieved So Far](#what-agents-have-achieved-so-far)
- [Part I: Agent Methods](agent-methods.md)
  - [Multi-Agent Systems](agent-methods.md#multi-agent-systems)
  - [RL & Training](agent-methods.md#rl--training)
  - [Search & Evolution](agent-methods.md#search--evolution)
  - [Context Engineering & Harness](agent-methods.md#context-engineering--harness)
  - [Memory, Skills & Knowledge](agent-methods.md#memory-skills--knowledge)
  - [Verification & Evaluation](agent-methods.md#verification--evaluation)
  - [Domain-Specific Agents](agent-methods.md#domain-specific-agents)
  - [General Agent Capability](agent-methods.md#general-agent-capability)
- [Part II: System Domains](system-domains.md)
  - [Agent-Landed PRs](system-domains.md#agent-landed-prs)
  - [Kernel & Operator Generation](system-domains.md#kernel--operator-generation)
  - [Compiler & Program Optimization](system-domains.md#compiler--program-optimization)
  - [OS & Runtime](system-domains.md#os--runtime)
  - [Database & Data Systems](system-domains.md#database--data-systems)
  - [Networking](system-domains.md#networking)
  - [Cloud & Cluster Operations](system-domains.md#cloud--cluster-operations)
  - [LLM Serving, Training & Agent Infra](system-domains.md#llm-serving-training--agent-infra)
  - [Hardware & Chip Design](system-domains.md#hardware--chip-design)
  - [HPC & Scientific Computing](system-domains.md#hpc--scientific-computing)
  - [Security & Testing](system-domains.md#security--testing)
  - [General Software Engineering](system-domains.md#general-software-engineering)
  - [Cross-Domain & General Systems](system-domains.md#cross-domain--general-systems)
- [Part III: Benchmarks](benchmarks.md)
  - [Kernel & Operator Generation](benchmarks.md#kernel--operator-generation)
  - [Database & Data Systems](benchmarks.md#database--data-systems)
  - [Networking](benchmarks.md#networking)
  - [Cloud & Cluster Operations](benchmarks.md#cloud--cluster-operations)
  - [LLM Serving, Training & Agent Infra](benchmarks.md#llm-serving-training--agent-infra)
  - [Hardware & Chip Design](benchmarks.md#hardware--chip-design)
  - [HPC & Scientific Computing](benchmarks.md#hpc--scientific-computing)
  - [General Software Engineering](benchmarks.md#general-software-engineering)
  - [Cross-Domain & General Systems](benchmarks.md#cross-domain--general-systems)

---

## What Agents Have Achieved So Far

![Speedups reported by agents on systems tasks, relative to human SOTA](images/efficiency-scatter.png)

Agents are already beating tuned human implementations on systems work. This figure maps where. Horizontal position is the **scope** a method works at, narrowest on the left; vertical position is its **speedup over human SOTA** on a log scale. The dashed line at `1.0×` is human SOTA itself, so a point above it beat the best human-written implementation it was compared against.

**The results thin out as the scope widens.** 25 of the 47 points target a single kernel — one operator, specifiable and verifiable in isolation — and only 5 reach a distributed system. Progress is densest exactly where the problem is smallest; the open question is no longer whether an agent can beat a human kernel, but how far up the stack that carries.

Faded points were measured against something other than a tuned human implementation — `torch.compile`, PyTorch eager, a compiler's defaults. Gray points are work the [Part I tags](agent-methods.md) do not reach: agent-landed pull requests, entries filed only under Part II or III, and work not yet in the catalog.

**Every value is the authors' own.** Reported on their hardware, at their shapes, against a baseline of their own choosing — never the largest of several numbers they gave. This is a map of what has been claimed, not a benchmark.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) — in short: add one line to [`data/entries.jsonl`](data/entries.jsonl), run `python3 tools/build.py --write`, and open a PR containing both the data change and the regenerated pages.

If you find this list useful, please consider giving it a ⭐.
