# Awesome-Agent-for-System

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Entries](https://img.shields.io/badge/entries-319-blue)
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

- **Part I** — subsection = an **agent facet**. A work is usually several at once, so it is listed under each of its facets and the rows do not add up to the number of works. The Tags column shows the other facets each row also carries.
- **Part II** — subsection = the **system domain** being optimized; tags = the **optimization goals**. A special subsection lists **agent-landed PRs**: real pull requests merged into production OSS projects.
- **Part III** — subsection = the **system domain** under test; tags = what the benchmark **measures**.

Cross-view entries appear once per view but carry a single stable `id`, so the same work is recognizable across Part I, II and III.

---

## Contents

- [What Agents Have Achieved So Far](#what-agents-have-achieved-so-far)
- [Part I: Agent Methods](#part-i-agent-methods)
  - [Multi-Agent Systems](#multi-agent-systems)
  - [RL & Training](#rl--training)
  - [Search & Evolution](#search--evolution)
  - [Context Engineering & Harness](#context-engineering--harness)
  - [Memory, Skills & Knowledge](#memory-skills--knowledge)
  - [Verification & Evaluation](#verification--evaluation)
  - [Domain-Specific Agents](#domain-specific-agents)
  - [General Agent Capability](#general-agent-capability)
- [Part II: System Domains](#part-ii-system-domains)
  - [Agent-Landed PRs](#agent-landed-prs)
  - [Kernel & Operator Generation](#kernel--operator-generation)
  - [Compiler & Program Optimization](#compiler--program-optimization)
  - [OS & Runtime](#os--runtime)
  - [Database & Data Systems](#database--data-systems)
  - [Networking](#networking)
  - [Cloud & Cluster Operations](#cloud--cluster-operations)
  - [LLM Serving, Training & Agent Infra](#llm-serving-training--agent-infra)
  - [Hardware & Chip Design](#hardware--chip-design)
  - [HPC & Scientific Computing](#hpc--scientific-computing)
  - [Security & Testing](#security--testing)
  - [General Software Engineering](#general-software-engineering)
  - [Cross-Domain & General Systems](#cross-domain--general-systems)
- [Part III: Benchmarks](#part-iii-benchmarks)
  - [Kernel & Operator Generation](#kernel--operator-generation-1)
  - [Database & Data Systems](#database--data-systems-1)
  - [Cloud & Cluster Operations](#cloud--cluster-operations-1)
  - [LLM Serving, Training & Agent Infra](#llm-serving-training--agent-infra-1)
  - [Hardware & Chip Design](#hardware--chip-design-1)
  - [HPC & Scientific Computing](#hpc--scientific-computing-1)
  - [General Software Engineering](#general-software-engineering-1)
  - [Cross-Domain & General Systems](#cross-domain--general-systems-1)

---

## What Agents Have Achieved So Far

![Speedups reported by agents on systems tasks, relative to human SOTA](images/efficiency-scatter.png)

Agents are already beating tuned human implementations on systems work. This figure maps where. Horizontal position is the **scope** a method works at, narrowest on the left; vertical position is its **speedup over human SOTA** on a log scale. The dashed line at `1.0×` is human SOTA itself, so a point above it beat the best human-written implementation it was compared against.

**The results thin out as the scope widens.** 25 of the 48 points target a single kernel — one operator, specifiable and verifiable in isolation — and only 5 reach a distributed system. Progress is densest exactly where the problem is smallest; the open question is no longer whether an agent can beat a human kernel, but how far up the stack that carries.

Faded points were measured against something other than a tuned human implementation — `torch.compile`, PyTorch eager, a compiler's defaults. Gray points are work the Part I tags do not reach: agent-landed pull requests, entries filed only under Part II or III, and work not yet cataloged below.

**Every value is the authors' own.** Reported on their hardware, at their shapes, against a baseline of their own choosing — never the largest of several numbers they gave. This is a map of what has been claimed, not a benchmark.

---

## Part I: Agent Methods

*What is optimized: the agent itself — its search & selection strategy, context, memory, skills, multi-agent coordination, and training. Subsections are the facets; a work usually carries several, so it appears under each of them.*

**179 works, 386 rows.**

### Multi-Agent Systems

*34 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` `Search & Evolution` `General Agent Capability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` `General Agent Capability` `Context Engineering & Harness` `Memory, Skills & Knowledge` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | ASPLOS 26 Arch 2 Workshop | ASPLOS | — | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `Search & Evolution` | [blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/) |
| 2026 | ConfigSwarm: A Multi-Agent Framework on Versioned Kernel Configuration Graphs | WCCI 2026 | ISCAS / Hangzhou Institute for Advanced Study, UCAS / UCAS | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` | [paper](http://linklings.s3.amazonaws.com/organizations/WCCI/wcci2026/submissions/stype114/AJBqL-ijcnn_pap4520s2.pdf) |
| 2026 | DrivingAgent: Design and Scheduling Agents for Autonomous Driving Systems | arXiv | Peking University / University of California, Merced | `L2` `L3` | `Domain-Specific Agents` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2606.12236) |
| 2026 | First International Workshop on Agentic and Decentralized Coordination for Softwarized Networks | ADeCoS 2026 | — | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` | [blog](https://adecos-netsoft.com/) |
| 2026 | Full-Agent Kernel Generation for FlashInfer @ MLSys 2026 | MLSys | Baidu Inc. LLM-CUDA LoongFlow | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/LLM-CUDA_FullAgent.pdf) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | GREAT (gen-AI Red-Team Evaluation of Microelectronics Assurance and Trust) | DAC | — | `L2` | `Domain-Specific Agents` `Multi-Agent Systems` `Verification & Evaluation` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=WKSHP104&sess=sess198) |
| 2026 | H-MAS: Hierarchical Multi-Agent Scheduling for Multi-Tenant LLM Serving | ACL (Findings) | Beijing Normal University / Inspur / Southeast University / Qilu University of Technology | `L2` `L3` `L4` | `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://aclanthology.org/2026.findings-acl.1946/) |
| 2026 | Harness Engineering for LLM-Driven GPU Kernel Generation | MLSys | Baidu Inc. LLM-CUDA Yue Shui Chenyu Ma Hangfei Xu Shengzhao Wen Yanpeng Wang | `L2` | `Context Engineering & Harness` `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://www.arxiv.org/abs/2607.17979) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | KForge: A Multi-Agent System for Cross-Platform Kernel Synthesis | ICML 2026 DL4C | Taras Sereda; Burak Bartan; Ankita Nayak; Tom St. John; Natalie Serrino; Zain Asgar | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2606.02963) · [blog](https://dl4c.github.io/papers/) |
| 2026 | MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization | MindSpore AKG Meetup Beijing | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` | [blog](https://www.mindspore.cn/news/zh/2026-4-30) |
| 2026 | MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation | ICML 2026 Workshop on Compositional Learning | — | `L2` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` | [blog](https://openreview.net/forum?id=8EKm6SPwq7) |
| 2026 | Multi-agent coordination | Blog | Anthropic | `L1` | `Multi-Agent Systems` `Context Engineering & Harness` | [blog](https://claude.com/blog/multi-agent-coordination-patterns) |
| 2026 | Multi-Agent Debate Strategies: Survey, Taxonomy, and Challenges | arXiv | UPC | `L1` | `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2607.26212) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` `Memory, Skills & Knowledge` `Multi-Agent Systems` `RL & Training` `Verification & Evaluation` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | Optimizing MoE Inference on AWS Trainium：Winning Entry | MLSys | + AI Infra | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Context Engineering & Harness` | [paper](https://github.com/thustorage/NKI-MOE) · [blog](https://www.tsinghua.edu.cn/info/1175/126444.htm) |
| 2026 | PROMPTS: PeRformance Optimization via Multi-Agent Planning for LLM Training and Serving | MLSys | UMD Google Google DeepMind | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://research.google/pubs/prompts-performance-optimization-via-multi-agent-planning-for-llm-training-and-serving/) |
| 2026 | Sol Video Inference Engine（Sana/Sol-Engine） | arXiv | NVIDIA Research | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2606.23743) · [blog](https://nvlabs.github.io/Sana/Sol-Engine/) · [code](https://github.com/NVlabs/Sana/tree/sol-engine) |
| 2026 | Systems in the Age of AI / openEuler AgentOS: Practices of Intelligent Fault Diagnosis and Tuning | EuroSys | openEuler Summit | `L2` `L4` | `Multi-Agent Systems` `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://2026.eurosys.org/workshops.html) · [code](https://sir-lab.github.io/Ecosystem/conference-activities/eurosys2026/tutorial/) |
| 2026 | Towards Execution-Grounded Automated AI Research | arXiv | Stanford University | `L2` `L3` | `Multi-Agent Systems` `Search & Evolution` | [paper](https://arxiv.org/abs/2601.14525) · [code](https://github.com/NoviScl/Automated-AI-Researcher) |
| 2026 | Workshop on Multi-Agent Learning and Its Opportunities in the Era of Generative AI (MALGAI) | ICLR | — | `L1` | `Multi-Agent Systems` `RL & Training` | [blog](https://iclr.cc/virtual/2026/workshop/10000784) · [code](https://iclr26-mal-gai.github.io/) |
| 2025 | A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems | arXiv | + / MBZUAI / / / UCL | `L1` | `Search & Evolution` `Memory, Skills & Knowledge` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2508.07407) |
| 2025 | A Survey of Frontiers in LLM Reasoning: Inference Scaling, Learning to Reason, and Agentic Systems | arXiv | Salesforce AI Research + | `L1` | `RL & Training` `Search & Evolution` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2504.09037) |
| 2025 | A Taxonomy of Hierarchical Multi-Agent Systems: Design Patterns, Coordination Mechanisms, and Industrial Applications | arXiv | Independent Researcher | `L1` `L4` | `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2508.12683) |
| 2025 | Astra: A Multi-Agent System for GPU Kernel Performance Optimization | NeurIPS | Anjiang Wei et al. | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://neurips.cc/virtual/2025/131699) |
| 2025 | Glia: A Human-Inspired AI for Automated Systems Design and Optimization | arXiv | MIT CSAIL | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.27176) |
| 2025 | KernelFalcon | Blog | Meta / PyTorch | `L1` `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` `Multi-Agent Systems` `Memory, Skills & Knowledge` | [blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [code](https://github.com/meta-pytorch/KernelAgent) · [blog](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) |
| 2025 | Language Modeling by Language Models | NeurIPS | Dartmouth College / Allen Institute for AI | `L2` `L3` | `Multi-Agent Systems` `Search & Evolution` | [paper](https://arxiv.org/abs/2506.20249) · [code](https://github.com/allenai/genesys) |
| 2025 | Multi-Agent Research | Blog | Anthropic | `L1` | `Multi-Agent Systems` `Context Engineering & Harness` | [blog](https://www.anthropic.com/engineering/multi-agent-research-system) |
| 2025 | NeurIPS 2025 ML for Systems | NeurIPS 2025 ML for Systems | — | `L1` `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `General Agent Capability` `Search & Evolution` | [blog](https://neurips.cc/virtual/2025/workshop/109537) |
| 2025 | NVIDIA GTC 2025 | NVIDIA GTC 2025 | — | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-S72294/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-dlit72350/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-exs74250/) |
| 2025 | Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems | MLSys | Northwestern University Lawrence Berkeley National Laboratory | `L2` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.16964) · [code](https://github.com/pike-project/pike) |
| 2024 | Machine Learning for Systems | NeurIPS | — | `L2` | `Multi-Agent Systems` `RL & Training` `Domain-Specific Agents` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |

### RL & Training

*22 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Agent 自进化的运营系统 | Blog | — | `L1` `L3` | `RL & Training` `Search & Evolution` | [blog](https://tech.meituan.com/) |
| 2026 | CUDA Agent | arXiv | ByteDance Seed / Tsinghua AIR | `L2` | `RL & Training` `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2602.24286) · [blog](https://cuda-agent.github.io/) · [code](https://github.com/BytedTsinghua-SIA/CUDA-Agent) |
| 2026 | DRTriton | arXiv | Texas A&M University / Oracle | `L2` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/pdf/2603.21465) |
| 2026 | Lifelong Agents: Learning, Aligning, Evolving | ICLR | — | `L1` | `RL & Training` `General Agent Capability` | [blog](https://iclr.cc/virtual/2026/workshop/10000805) · [code](https://lifelongagent.github.io/iclr26.html) |
| 2026 | NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation | ICML 2026 DL4C | Junjie Tang; Jun Huan; Hao Zhou; Yuhao Zhang; Lin Wang | `L2` | `Domain-Specific Agents` `RL & Training` | [paper](https://arxiv.org/abs/2607.04395) · [blog](https://dl4c.github.io/papers/) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` `Memory, Skills & Knowledge` `Multi-Agent Systems` `RL & Training` `Verification & Evaluation` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | SWE-1.7 | Blog | Cognition | `L1` `L2` | `RL & Training` `Domain-Specific Agents` | [blog](https://cognition.com/blog/swe-1-7) |
| 2026 | Towards Long-Horizon Agents: A Survey | OpenReview | RUC-NLPIR | `L1` | `Memory, Skills & Knowledge` `Search & Evolution` `RL & Training` | [paper](https://openreview.net/pdf?id=HyhfhlbWGh) |
| 2026 | TREX: Automating LLM Fine-tuning via Agent-Driven Tree-based Exploration | arXiv | Shanghai AI Laboratory / Fudan University | `L2` `L3` | `Search & Evolution` `RL & Training` | [paper](https://arxiv.org/abs/2604.14116) · [code](https://github.com/trex-project) |
| 2026 | TritonRL: Training LLMs to Think and Code Triton Without Cheating | ICML 2026 DL4C | Jiin Woo; Shaowei Zhu; Allen Nie; Zhen Jia; Yida Wang; Youngsuk Park | `L2` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.17891) · [blog](https://dl4c.github.io/papers/) |
| 2026 | TuneAgent: Agentic Operating System Kernel Tuning with Reinforcement Learning | KDD | ISCAS / UCAS / NTU | `L1` `L2` `L3` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2508.12551) · [code](https://github.com/LHY-24/TuneAgent) |
| 2026 | Workshop on Multi-Agent Learning and Its Opportunities in the Era of Generative AI (MALGAI) | ICLR | — | `L1` | `Multi-Agent Systems` `RL & Training` | [blog](https://iclr.cc/virtual/2026/workshop/10000784) · [code](https://iclr26-mal-gai.github.io/) |
| 2026 | 自进化智能体技能 RL 新范式 | Blog | — | `L1` | `RL & Training` `Memory, Skills & Knowledge` | [blog](https://view.inews.qq.com/u/8QIf3nxf6IMcuTff5Ac=) |
| 2025 | A Survey of Frontiers in LLM Reasoning: Inference Scaling, Learning to Reason, and Agentic Systems | arXiv | Salesforce AI Research + | `L1` | `RL & Training` `Search & Evolution` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2504.09037) |
| 2025 | Compiler-R1: Towards Agentic Compiler Auto-tuning with Reinforcement Learning | NeurIPS | Hangzhou Institute for Advanced Study, UCAS / ISCAS / UCAS / NTU | `L1` `L2` `L3` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2506.15701) · [code](https://github.com/Panhaolin2001/Compiler-R1) |
| 2025 | Programmatic Representations for Agent Learning | ICML | — | `L1` | `RL & Training` | [blog](https://icml.cc/virtual/2025/workshop/39950) |
| 2025 | Self-Improving Foundation Models Without Human Supervision | ICLR | — | `L1` | `RL & Training` `Search & Evolution` | [blog](https://iclr.cc/virtual/2025/workshop/23971) |
| 2025 | Sustainable Control of Geo-Distributed Datacenters by Distilling Numerical Experts into Adaptive LLM Agents | NeurIPS 2025 ML for Systems | Antonio Guillen-Perez; Ashwin Ramesh Babu; Sahand Ghorbanpour; Avisek Naug; Vineet Gundecha; Sifat Abdullah; Ricardo Luna Gutierrez; Soumyendu Sarkar | `L2` | `Domain-Specific Agents` `RL & Training` | [paper](https://openreview.net/forum?id=yvikkn0OD3) · [blog](https://neurips.cc/virtual/2025/129088) |
| 2025 | The Landscape of Agentic Reinforcement Learning for LLMs: A Survey | arXiv | AI | `L1` | `RL & Training` | [paper](https://arxiv.org/abs/2509.02547) |
| 2024 | Machine Learning for Systems | NeurIPS | — | `L2` | `Multi-Agent Systems` `RL & Training` `Domain-Specific Agents` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |
| 2023 | AlphaDev | Nature | Google DeepMind | `L2` | `RL & Training` `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.nature.com/articles/s41586-023-06004-9) · [blog](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) · [code](https://github.com/google-deepmind/alphadev) |
| 2022 | AlphaTensor | Nature | Google DeepMind | `L2` | `RL & Training` `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.nature.com/articles/s41586-022-05172-4) · [blog](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor/) · [code](https://github.com/google-deepmind/alphatensor) |

### Search & Evolution

*63 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 5th Deep Learning for Code Workshop (DL4C) | ICML | DL4C Workshop | `L1` `L2` | `Domain-Specific Agents` `Search & Evolution` | [blog](https://icml.cc/virtual/2026/workshop/54074) · [code](https://dl4c.github.io/papers/) |
| 2026 | AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization | MLSys 2026 (also ISCA 2026 Architecture 2.0 Workshop) | Stanford University Amazon Web Services University of Toronto | `L2` | `Search & Evolution` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.15915) · [code](https://github.com/zhang677/AccelOpt) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Agent 自进化的运营系统 | Blog | — | `L1` `L3` | `RL & Training` `Search & Evolution` | [blog](https://tech.meituan.com/) |
| 2026 | Agentic CPU-GPU Scheduling for Heterogeneous AI Workloads | arXiv | Brown University | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2607.22242) |
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` `Search & Evolution` `General Agent Capability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | AI-Driven Accelerator Programming with LLMLift and Autocomp | ASPLOS | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Verification & Evaluation` `Search & Evolution` `Domain-Specific Agents` | [blog](https://www.asplos-conference.org/asplos2026/workshops-and-tutorials.html) · [code](https://github.com/ucb-bar/autocomp) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` `General Agent Capability` `Context Engineering & Harness` `Memory, Skills & Knowledge` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | ARGUS: Agentic GPU Optimization Guided by Data-Flow Invariants | arXiv | CausalFlow / HKUST / Tsinghua University / Stanford University / UCAS / UC Riverside | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2604.18616) |
| 2026 | ASPLOS 26 Arch 2 Workshop | ASPLOS | — | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `Search & Evolution` | [blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/) |
| 2026 | Auto GPU Kernel：Autonomous Kernel Discovery for DSA | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_FullAgent.pdf) · [code](https://github.com/Dogacel/auto-gpu-kernel) |
| 2026 | Auto-kernel：Autoresearch-Style MoE Optimization | MLSys | — | `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Insider-MoE-Full-Agent.pdf) · [code](https://github.com/MayankSuthar1/mlsys_2026_contest) |
| 2026 | AutoPass: Evidence-Guided LLM Agents for Compiler Performance Tuning | arXiv | Shaanxi Normal University / Northwest University / University of Leeds | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2606.20373) |
| 2026 | DeepSeek-V3 Fused MoE — a BitsEvolve Case Study | MLSys | Datadog KernelEvolve Qasim Khan Jai Menon | `L2` | `Search & Evolution` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/KernelEvolve_MoE_AgentAssisted.pdf) · [blog](https://www.datadoghq.com/blog/engineering/self-optimizing-system/) · [code](https://github.com/QasimKhan5d/fused-moe) |
| 2026 | ECCO: Evidence-Driven Causal Reasoning for Compiler Optimization | arXiv | ISCAS / UCAS / Hangzhou Institute for Advanced Study, UCAS | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2602.00087) · [code](https://github.com/Hanglianghong/ECCO-Evidence-Driven-Causal-Reasoning-for-Compiler-Optimization) |
| 2026 | EvoX | Tech Report | UCB Sky | `L1` | `Search & Evolution` | [blog](https://skydiscover-ai.github.io/blog-evox.html) |
| 2026 | Hands-On with CHIA at MICRO 2026 | MICRO | UC Berkeley CHIA team | `L2` `L3` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://chialoops.ai/blog/chia-micro-2026-tutorial/) · [blog](https://microarch.org/micro59/submit/workshops.php) |
| 2026 | IteRate: Autonomous AI Synthesis of In-Kernel eBPF Wi-Fi Rate Control Algorithms | arXiv | MIT CSAIL | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2605.02542) |
| 2026 | Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization | ICML 2026 DL4C | — | `L2` | `Search & Evolution` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.28342) · [blog](https://dl4c.github.io/papers/) |
| 2026 | LiteCoOp: Lightweight Multi-LLM Shared-Tree Reasoning for Model-Serving Compiler Optimizations | arXiv | UC San Diego ACT Lab | `L2` `L3` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2602.01935) · [code](https://github.com/he-actlab/LiteCoOp) |
| 2026 | Magellan: Autonomous Discovery of Novel Compiler Optimization Heuristics with AlphaEvolve | arXiv | Google / Google DeepMind / Cornell University | `L2` `L3` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2601.21096) |
| 2026 | Metal-Sci: A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon | ICML 2026 DL4C | — | `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2605.09708) · [blog](https://dl4c.github.io/papers/) |
| 2026 | MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization | MindSpore AKG Meetup Beijing | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` | [blog](https://www.mindspore.cn/news/zh/2026-4-30) |
| 2026 | MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation | ICML 2026 Workshop on Compositional Learning | — | `L2` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` | [blog](https://openreview.net/forum?id=8EKm6SPwq7) |
| 2026 | MoE Kernel Agent：Learn–Implement–Optimize | MLSys | GEMM People Jierui Xu Yanchuan Tang Kai Luo | `L2` | `Search & Evolution` `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/GEMM_People-MoE-Full-Agent.pdf) · [code](https://github.com/Jerry2423/MoE-Kernel-Agent) |
| 2026 | On Time, Within Budget: Constraint-Driven Online Resource Allocation for Agentic Workflows | arXiv | Beijing Institute of Technology / Xiaohongshu | `L2` `L3` | `Search & Evolution` `General Agent Capability` | [paper](https://arxiv.org/abs/2605.06110) · [code](https://github.com/WangXinglin/MCPP) |
| 2026 | QiMeng-PerceptOS: Semantic-Aware Kernel Optimization for OS-Intensive Workloads via Hardware-Software Alignment | OpenReview | ICT CAS / UCAS / Hangzhou Institute for Advanced Study, UCAS / ISCAS | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=aKN6UpjSnc) · [code](https://github.com/xuewuyinhe/QiMeng-PerceptOS) |
| 2026 | Recursive SI | Blog | — | `L1` | `Search & Evolution` | [blog](https://www.zhihu.com/question/2038213427714158915/answer/2038326713206174581) |
| 2026 | RSI / Auto-Research | Blog | — | `L1` | `Search & Evolution` | — |
| 2026 | Sol Video Inference Engine（Sana/Sol-Engine） | arXiv | NVIDIA Research | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2606.23743) · [blog](https://nvlabs.github.io/Sana/Sol-Engine/) · [code](https://github.com/NVlabs/Sana/tree/sol-engine) |
| 2026 | Timely Machine: Awareness of Time Makes Test-Time Scaling Agentic | ACL | Shanghai AI Laboratory / Fudan University / CUHK / Tongji University | `L2` `L3` | `Search & Evolution` `General Agent Capability` | [paper](https://aclanthology.org/2026.acl-long.211/) |
| 2026 | Towards Execution-Grounded Automated AI Research | arXiv | Stanford University | `L2` `L3` | `Multi-Agent Systems` `Search & Evolution` | [paper](https://arxiv.org/abs/2601.14525) · [code](https://github.com/NoviScl/Automated-AI-Researcher) |
| 2026 | Towards Long-Horizon Agents: A Survey | OpenReview | RUC-NLPIR | `L1` | `Memory, Skills & Knowledge` `Search & Evolution` `RL & Training` | [paper](https://openreview.net/pdf?id=HyhfhlbWGh) |
| 2026 | Towards Verified and AI-Driven Accelerator Programming | SSFT 2026 | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Verification & Evaluation` `Search & Evolution` `Domain-Specific Agents` | [blog](https://ssft-sri.github.io/schedule.html) · [code](https://ssft-sri.github.io/materials/ssft26-lifting.pdf) |
| 2026 | TREX: Automating LLM Fine-tuning via Agent-Driven Tree-based Exploration | arXiv | Shanghai AI Laboratory / Fudan University | `L2` `L3` | `Search & Evolution` `RL & Training` | [paper](https://arxiv.org/abs/2604.14116) · [code](https://github.com/trex-project) |
| 2026 | When AI builds itself | Blog | Anthropic | `L1` | `Search & Evolution` | [blog](https://www.anthropic.com/institute/recursive-self-improvement) |
| 2025 | A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems | arXiv | + / MBZUAI / / / UCL | `L1` | `Search & Evolution` `Memory, Skills & Knowledge` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2508.07407) |
| 2025 | A Survey of Frontiers in LLM Reasoning: Inference Scaling, Learning to Reason, and Agentic Systems | arXiv | Salesforce AI Research + | `L1` | `RL & Training` `Search & Evolution` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2504.09037) |
| 2025 | Adaptive Self-improvement Agentic System for ML Library Development | ICLR 2025 DL4C | — | `L1` `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2502.02534) · [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | AgentEvolver | Blog | — | `L1` | `Search & Evolution` `Memory, Skills & Knowledge` | [blog](https://zhuanlan.zhihu.com/p/1974061809985150997) · [code](https://github.com/AgentEvolver) |
| 2025 | Agentic Auto-Scheduling: An Experimental Study of LLM-Guided Loop Optimization | arXiv | New York University Abu Dhabi | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2511.00592) |
| 2025 | AgentTTS: Large Language Model Agent for Test-time Compute-optimal Scaling Strategy in Complex Tasks | NeurIPS | Pennsylvania State University / Amazon | `L2` `L3` | `Search & Evolution` `General Agent Capability` | [paper](https://arxiv.org/abs/2508.00890) · [code](https://github.com/FairyFali/AgentTTS) |
| 2025 | AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery | arXiv | Google DeepMind | `L1` `L2` `L4` | `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2506.13131) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) · [code](https://github.com/google-deepmind/alphaevolve_results) |
| 2025 | ASAP: an Agentic Solution to Auto-optimize Performance of Large-Scale LLM Training | NeurIPS 2025 ML for Systems | Yuran Ding; Xinwei Chen; Xiaofan Zhang; Zongwei Zhou | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=n0JqgyQhtR) · [blog](https://neurips.cc/virtual/2025/129091) |
| 2025 | Autocomp: LLM-Driven Code Optimization for Tensor Accelerators | NeurIPS 2025 ML for Systems | UC Berkeley | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=9AkW2jw3HA) · [blog](https://neurips.cc/virtual/2025/129120) |
| 2025 | Darwin Gödel Machine | arXiv | Sakana AI | `L1` `L2` | `Search & Evolution` | [paper](https://arxiv.org/abs/2505.22954) · [blog](https://sakana.ai/dgm/) · [code](https://github.com/jennyzzt/dgm) |
| 2025 | Glia: A Human-Inspired AI for Automated Systems Design and Optimization | arXiv | MIT CSAIL | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.27176) |
| 2025 | GPU Kernel Scientist: An LLM-Driven Framework for Iterative Kernel Optimization | ICML | Martin Andrews; Sam Witteveen | `L2` | `Search & Evolution` `Domain-Specific Agents` | [blog](https://icml.cc/virtual/2025/51836) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces | ICML | Anjiang Wei; Allen Nie; Thiago Teixeira; Rohan Yadav; Wonchan Lee; Ke Wang; Alex Aiken | `L2` `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=DFplmbCyR4) · [blog](https://icml.cc/virtual/2025/49872) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces (DL4C @ NeurIPS 2025 occurrence) | NeurIPS 2025 DL4C | Anjiang Wei et al. | `L2` `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2410.15625) · [blog](https://dl4c.github.io/papers/) |
| 2025 | Language Modeling by Language Models | NeurIPS | Dartmouth College / Allen Institute for AI | `L2` `L3` | `Multi-Agent Systems` `Search & Evolution` | [paper](https://arxiv.org/abs/2506.20249) · [code](https://github.com/allenai/genesys) |
| 2025 | Let the Barbarians In: How AI Can Accelerate Systems Performance Research | arXiv | University of California, Berkeley | `L2` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2512.14806) |
| 2025 | LLM-Box: An Agentic Framework for Guided Black-Box Optimization in Mapping LLMs onto Specialized Hardware Accelerators | NeurIPS 2025 ML for Systems | Sujay Pandit; Akanksha Jain; Rami Cohen; Zhijie Deng; Sagar Karandikar; Sagi Perel; Anand Raghunathan; Parthasarathy Ranganathan | `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://openreview.net/forum?id=W2htGuo9de) · [blog](https://neurips.cc/virtual/2025/129104) |
| 2025 | NeurIPS 2025 ML for Systems | NeurIPS 2025 ML for Systems | — | `L1` `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `General Agent Capability` `Search & Evolution` | [blog](https://neurips.cc/virtual/2025/workshop/109537) |
| 2025 | Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems | MLSys | Northwestern University Lawrence Berkeley National Laboratory | `L2` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.16964) · [code](https://github.com/pike-project/pike) |
| 2025 | Self-Improving Foundation Models Without Human Supervision | ICLR | — | `L1` | `RL & Training` `Search & Evolution` | [blog](https://iclr.cc/virtual/2025/workshop/23971) |
| 2025 | SuperCoder: Assembly Program Superoptimization with Large Language Models | arXiv | Stanford University / UIUC / CMU / Nanjing University | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2505.11480) · [code](https://anonymous.4open.science/r/SuperCoder/) |
| 2025 | SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization | NeurIPS (also NeurIPS 2025 ML for Systems) | Arya Tschand; Kesavan Ramakrishnan; Muhammad Awad; Ryan Swann; Jeffrey Ma; Keith Lowery; Ganesh Dasika; Vijay Janapa Reddi | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=a5aJi9OAr0) · [blog](https://neurips.cc/virtual/2025/129101) · [paper](https://arxiv.org/pdf/2508.20258) |
| 2025 | Vulcan: Instance-specialized, Verifiable Systems Heuristics Through LLM-driven Search | arXiv | University of Texas at Austin | `L2` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2512.25065) |
| 2024 | A Match Made in Silicon: The Co-Evolution of Systems and AI (NeurIPS 2024 Keynote) | NeurIPS | Lidong Zhou (Microsoft Research) | `L2` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.microsoft.com/en-us/research/podcast/neurips-2024-the-co-evolution-of-ai-and-systems-with-lidong-zhou/) · [blog](https://neurips.cc/virtual/2024/invited-talk/101132) |
| 2024 | AutoOS: Make Your OS More Powerful by Exploiting Large Language Models | ICML (also arXiv) | ICT CAS / UCAS / ISCAS | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2303.03378) · [code](https://github.com/QiMeng-IPRC/AutoOS) |
| 2024 | The AI Scientist | arXiv | Sakana AI | `L1` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2408.06292) · [blog](https://sakana.ai/ai-scientist/) · [code](https://github.com/SakanaAI/AI-Scientist) |
| 2023 | AlphaDev | Nature | Google DeepMind | `L2` | `RL & Training` `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.nature.com/articles/s41586-023-06004-9) · [blog](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) · [code](https://github.com/google-deepmind/alphadev) |
| 2022 | AlphaTensor | Nature | Google DeepMind | `L2` | `RL & Training` `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.nature.com/articles/s41586-022-05172-4) · [blog](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor/) · [code](https://github.com/google-deepmind/alphatensor) |

### Context Engineering & Harness

*47 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 1st International Workshop on AI-Driven Cyber-Resilience for Autonomous Cyber-Physical Systems (AICR-ACS) | ACSOS 2026 | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://2026.acsos.org/track/acsos-2026-workshops) · [code](https://aicr-acs.github.io/) |
| 2026 | 7th Cloud Intelligence / AIOps Workshop | ASPLOS | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Verification & Evaluation` `Context Engineering & Harness` | [blog](https://cloudintelligenceworkshop.org/program.html) |
| 2026 | Academy Tutorial IPDPS 2026 (Building Scalable Agentic Systems for Science) | IPDPS | Alok Kamatar; Kyle Chard | `L2` `L3` | `Context Engineering & Harness` | [blog](https://academy-agents.org/blog/2026-05-26-ipdps-tutorial.html) · [code](https://github.com/academy-agents/academy-tutorial) |
| 2026 | Academy Tutorial ISC 2026 (Building Scalable Agentic Systems for Science) | ISC | Alok Kamatar; Kyle Chard | `L2` `L3` | `Context Engineering & Harness` | [blog](https://academy-agents.org/blog/2026-06-22-isc-tutorial.html) · [code](https://github.com/academy-agents/academy-tutorial) |
| 2026 | Agentic Code Optimization via Compiler-LLM Cooperation | arXiv | AWS AI / Georgia Tech | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2604.04238) |
| 2026 | Agentic Harness for Real-World Compilers | arXiv | SUSTech / ETH Zurich / Chinese University of Hong Kong | `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.20075) · [code](https://github.com/dtcxzyw/llvm-autofix) |
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` `Search & Evolution` `General Agent Capability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` `General Agent Capability` `Context Engineering & Harness` `Memory, Skills & Knowledge` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Batch Inference Load-Balancing with Persistent KV-Split Swizzle | MLSys | — | `L2` | `Context Engineering & Harness` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Cong-DSA-Agent-Assisted.pdf) · [code](https://github.com/luongthecong123/learn-cutedsl/tree/main/fused_kernel) |
| 2026 | Cisco Live EMEA 2026 | Cisco Live EMEA 2026 | — | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-1437.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-3822.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/CISCOU-1368.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/DEVNET-3481.pdf) |
| 2026 | Cloud Engineer's AI Toolkit: Agents & GKE | Google Cloud Developer Workshops | Google Cloud developer advocates | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://cloud.google.com/blog/topics/developers-practitioners/cloud-engineers-ai-toolkit-sign-up-now-for-a-developer-workshop-near-you) |
| 2026 | CUDA Agent | arXiv | ByteDance Seed / Tsinghua AIR | `L2` | `RL & Training` `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2602.24286) · [blog](https://cuda-agent.github.io/) · [code](https://github.com/BytedTsinghua-SIA/CUDA-Agent) |
| 2026 | Custom CUDA Kernel Agent Skills | Blog | HuggingFace | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://huggingface.co/blog/custom-cuda-kernels-agent-skills) · [code](https://github.com/huggingface/kernels) |
| 2026 | Developing GPU Kernels with Agentic Loops / Kernel Develop Agents（KDA） | MLSys | MIT HAN Lab HAN Lab Kernel Mafia Dongyun Zou Zhekai Zhang Shang Yang Hao Kang | `L2` | `Context Engineering & Harness` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/HANLabKernelMafia_FullAgent.pdf) · [code](https://github.com/mit-han-lab/mlsys2026-flashinfer-contest) |
| 2026 | Efficient DeepSeek Sparse Attention Kernels | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_AgentAssisted.pdf) · [code](https://github.com/Dogacel/DeepSeek-Sparse-Attention-Kernels) |
| 2026 | From Vibe Coding to Silicon: Engineering Agentic Systems for Hardware Design | DAC | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=TUT102&sess=sess193) |
| 2026 | Fused MoE for DeepSeek-V3 on B200；Joint Optimization of Top-K Indexer and Sparse Attention | MLSys | Team Wombat George Karpenkov Yury Kirpichev Mikhail Usvyatsev | `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/TeamWombat_MoE_AgentAssisted.pdf) · [blog](https://www.linkedin.com/posts/ykirpichev_mlsys2026-flashinfer-nvidia-activity-7464713161401597952-JL5i) · [code](https://github.com/cheshire/flashinfer-challenge) |
| 2026 | Harness Engineering | Blog | OpenAI | `L1` `L3` | `Context Engineering & Harness` | [blog](https://lilianweng.github.io/posts/2026-07-04-harness/) · [blog](https://openai.com/index/harness-engineering/) |
| 2026 | Harness Engineering for LLM-Driven GPU Kernel Generation | MLSys | Baidu Inc. LLM-CUDA Yue Shui Chenyu Ma Hangfei Xu Shengzhao Wen Yanpeng Wang | `L2` | `Context Engineering & Harness` `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://www.arxiv.org/abs/2607.17979) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | HintPilot: LLM-based Compiler Hint Synthesis for Code Optimization | ACL (Findings) (also arXiv) | Zhejiang University / Purdue University | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2604.15041) · [code](https://github.com/ZJU-PL/hintpilot) · [paper](https://aclanthology.org/2026.findings-acl.1251/) |
| 2026 | Inference Performance Tuning with AI Agents | AMD Advancing AI 2026 | Zijun Wei — AMD | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Verification & Evaluation` | [blog](https://www.amd.com/en/corporate/events/advancing-ai/sessions-catalog/inference-performance-tuning-with-ai-agents.html) |
| 2026 | KADC 2026 | KADC 2026 | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Memory, Skills & Knowledge` `Context Engineering & Harness` `General Agent Capability` | [blog](https://www.mindspore.cn/news/zh/2026-5-26) · [blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html) |
| 2026 | MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization | MindSpore AKG Meetup Beijing | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` | [blog](https://www.mindspore.cn/news/zh/2026-4-30) |
| 2026 | MoE Kernel Agent：Learn–Implement–Optimize | MLSys | GEMM People Jierui Xu Yanchuan Tang Kai Luo | `L2` | `Search & Evolution` `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/GEMM_People-MoE-Full-Agent.pdf) · [code](https://github.com/Jerry2423/MoE-Kernel-Agent) |
| 2026 | Multi-agent coordination | Blog | Anthropic | `L1` | `Multi-Agent Systems` `Context Engineering & Harness` | [blog](https://claude.com/blog/multi-agent-coordination-patterns) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` `Memory, Skills & Knowledge` `Multi-Agent Systems` `RL & Training` `Verification & Evaluation` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | Optimizing MoE Inference on AWS Trainium：Winning Entry | MLSys | + AI Infra | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Context Engineering & Harness` | [paper](https://github.com/thustorage/NKI-MOE) · [blog](https://www.tsinghua.edu.cn/info/1175/126444.htm) |
| 2026 | PAgE: Principles of Agentic Engineering | PLDI | — | `L2` `L3` | `Context Engineering & Harness` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.01896) · [blog](https://pldi26.sigplan.org/home/page-2026) |
| 2026 | skills | Blog | Anthropic | `L2` `L3` | `Memory, Skills & Knowledge` `Context Engineering & Harness` | [blog](https://claude.com/blog/building-agents-with-skills-equipping-agents-for-specialized-work) |
| 2026 | VibeServe: Can AI Agents Build Bespoke LLM Serving Systems? | ICML 2026 DL4C (also arXiv) | Keisuke Kamahori; Shihang Li; Simon Peter; Baris Kasikci | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2605.06068) · [blog](https://dl4c.github.io/papers/) · [code](https://github.com/vibe-serve) · [paper](https://arxiv.org/pdf/2605.06068) · [blog](https://syfi.cs.washington.edu/blog/2026-05-12-introducing-vibeserve/) · [code](https://github.com/uw-syfi/vibesys) |
| 2026 | Workshop on Systems for Data-centric Agents with Human-in-the-loop (DASHSys) | VLDB | — | `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://vldb.org/2026/workshops.html) · [code](https://dashsys-workshop-vldb.github.io/) |
| 2025 | ACM SIGCOMM 2025 Workshop on eBPF and Kernel Extensions (eBPF 25) | SIGCOMM | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://dblp.org/db/conf/ebpf/ebpf2025.html) · [blog](https://conferences.sigcomm.org/sigcomm/2025/workshop/) |
| 2025 | An Expert in Residence: LLM Agents for Always-On Operating System Tuning | NeurIPS 2025 ML for Systems (also arXiv) | Columbia University / IBM Research | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://openreview.net/forum?id=7dhlgPp8ni) · [blog](https://neurips.cc/virtual/2025/129122) · [paper](https://arxiv.org/abs/2506.02153) |
| 2025 | Building Scalable Agentic Systems for Science: Concepts, Architectures, and Hands-On with Academy | SC | Alok Kamatar (Academy team); Kyle Chard | `L2` `L3` | `Context Engineering & Harness` | [paper](https://academy-agents.org/) · [blog](https://sc25.conference-program.com/?post_type=page&p=14&id=tut136&sess=sess265) |
| 2025 | Claude Code | Blog | Anthropic | `L1` | `Context Engineering & Harness` `Domain-Specific Agents` | [blog](https://claude.com/blog/building-agents-with-the-claude-agent-sdk) |
| 2025 | CompilerGPT: Leveraging Large Language Models for Analyzing and Acting on Compiler Optimization Reports | arXiv | Lawrence Livermore National Laboratory | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2506.06227) · [code](https://github.com/LLNL/CompilerGPT) |
| 2025 | How to Build Agents to Generate Kernels for Faster LLMs (and Other Models!) | NeurIPS | Sina Rafati; Hao Li; Efthimios T. Gianitsos; Sharon Zhou | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Verification & Evaluation` | [blog](https://neurips.cc/virtual/2025/128792) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces | ICML | Anjiang Wei; Allen Nie; Thiago Teixeira; Rohan Yadav; Wonchan Lee; Ke Wang; Alex Aiken | `L2` `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=DFplmbCyR4) · [blog](https://icml.cc/virtual/2025/49872) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces (DL4C @ NeurIPS 2025 occurrence) | NeurIPS 2025 DL4C | Anjiang Wei et al. | `L2` `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2410.15625) · [blog](https://dl4c.github.io/papers/) |
| 2025 | InfraGym: Empowering LLM Agents for Real-World Computer System Optimization | NeurIPS 2025 ML for Systems | MLSysOps | `L3` | `Domain-Specific Agents` `Verification & Evaluation` `Context Engineering & Harness` | [paper](https://openreview.net/forum?id=4BxM63tTgc) · [blog](https://neurips.cc/virtual/2025/129126) |
| 2025 | KernelFalcon | Blog | Meta / PyTorch | `L1` `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` `Multi-Agent Systems` `Memory, Skills & Knowledge` | [blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [code](https://github.com/meta-pytorch/KernelAgent) · [blog](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) |
| 2025 | Multi-Agent Research | Blog | Anthropic | `L1` | `Multi-Agent Systems` `Context Engineering & Harness` | [blog](https://www.anthropic.com/engineering/multi-agent-research-system) |
| 2025 | NVIDIA GTC 2025 | NVIDIA GTC 2025 | — | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-S72294/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-dlit72350/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-exs74250/) |
| 2025 | Towards Agentic OS: An LLM Agent Framework for Linux Schedulers | NeurIPS 2025 ML for Systems (also arXiv) | UC Santa Cruz / University of Connecticut / ShanghaiTech University | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://neurips.cc/virtual/2025/workshop/109537) · [paper](https://arxiv.org/abs/2509.01245) · [code](https://github.com/eunomia-bpf/schedcp) |
| 2024 | ACM SIGCOMM 2024 Workshop on eBPF and Kernel Extensions (eBPF 24) | SIGCOMM | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://dblp.org/db/conf/ebpf/ebpf2024.html) · [blog](https://conferences.sigcomm.org/sigcomm/2024/workshop/) |
| 2024 | GREAT: Gen-AI Research in Electronic Design, Automation, and Test | DAC | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://61dac.conference-program.com/?post_type=page&p=11&id=WKSHP103&sess=sess209) |
| 2024 | WarpDrive: An Agentic Workflow for Ninja GPU Transformations | NeurIPS | Sana Damani; Siva Kumar Sastry Hari; Mark Stephenson; Christos Kozyrakis | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |

### Memory, Skills & Knowledge

*24 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 3rd International Workshop on Data Management Opportunities in Bringing Agents with Graph Data (Agents+Graphs) | VLDB | — | `L2` `L3` | `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://vldb.org/2026/workshops.html) · [code](https://seucoin.github.io/workshop/ag2026/) |
| 2026 | AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization | MLSys 2026 (also ISCA 2026 Architecture 2.0 Workshop) | Stanford University Amazon Web Services University of Toronto | `L2` | `Search & Evolution` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.15915) · [code](https://github.com/zhang677/AccelOpt) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` `General Agent Capability` `Context Engineering & Harness` `Memory, Skills & Knowledge` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Custom CUDA Kernel Agent Skills | Blog | HuggingFace | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://huggingface.co/blog/custom-cuda-kernels-agent-skills) · [code](https://github.com/huggingface/kernels) |
| 2026 | DeepSeek-V3 Fused MoE — a BitsEvolve Case Study | MLSys | Datadog KernelEvolve Qasim Khan Jai Menon | `L2` | `Search & Evolution` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/KernelEvolve_MoE_AgentAssisted.pdf) · [blog](https://www.datadoghq.com/blog/engineering/self-optimizing-system/) · [code](https://github.com/QasimKhan5d/fused-moe) |
| 2026 | Developing GPU Kernels with Agentic Loops / Kernel Develop Agents（KDA） | MLSys | MIT HAN Lab HAN Lab Kernel Mafia Dongyun Zou Zhekai Zhang Shang Yang Hao Kang | `L2` | `Context Engineering & Harness` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/HANLabKernelMafia_FullAgent.pdf) · [code](https://github.com/mit-han-lab/mlsys2026-flashinfer-contest) |
| 2026 | Full-Agent Kernel Generation for FlashInfer @ MLSys 2026 | MLSys | Baidu Inc. LLM-CUDA LoongFlow | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/LLM-CUDA_FullAgent.pdf) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | KADC 2026 | KADC 2026 | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Memory, Skills & Knowledge` `Context Engineering & Harness` `General Agent Capability` | [blog](https://www.mindspore.cn/news/zh/2026-5-26) · [blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` `Memory, Skills & Knowledge` `Multi-Agent Systems` `RL & Training` `Verification & Evaluation` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | Optimizing MoE Inference on AWS Trainium：Winning Entry | MLSys | + AI Infra | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Context Engineering & Harness` | [paper](https://github.com/thustorage/NKI-MOE) · [blog](https://www.tsinghua.edu.cn/info/1175/126444.htm) |
| 2026 | PROMPTS: PeRformance Optimization via Multi-Agent Planning for LLM Training and Serving | MLSys | UMD Google Google DeepMind | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://research.google/pubs/prompts-performance-optimization-via-multi-agent-planning-for-llm-training-and-serving/) |
| 2026 | Rethinking Memory Mechanisms of Foundation Agents in the Second Half: A Survey | arXiv | UIC | `L1` | `Memory, Skills & Knowledge` | [paper](https://arxiv.org/abs/2602.06052) |
| 2026 | skills | Blog | Anthropic | `L2` `L3` | `Memory, Skills & Knowledge` `Context Engineering & Harness` | [blog](https://claude.com/blog/building-agents-with-skills-equipping-agents-for-specialized-work) |
| 2026 | Systems in the Age of AI / openEuler AgentOS: Practices of Intelligent Fault Diagnosis and Tuning | EuroSys | openEuler Summit | `L2` `L4` | `Multi-Agent Systems` `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://2026.eurosys.org/workshops.html) · [code](https://sir-lab.github.io/Ecosystem/conference-activities/eurosys2026/tutorial/) |
| 2026 | Towards Long-Horizon Agents: A Survey | OpenReview | RUC-NLPIR | `L1` | `Memory, Skills & Knowledge` `Search & Evolution` `RL & Training` | [paper](https://openreview.net/pdf?id=HyhfhlbWGh) |
| 2026 | TuxBot: Semantic-Aware Online OS Tuning with Large Language Models | arXiv | Columbia University / IBM Research | `L2` `L3` | `Domain-Specific Agents` `Memory, Skills & Knowledge` | [paper](https://arxiv.org/abs/2605.15026) · [code](https://github.com/Columbia-DAP-Lab/TuxBot) |
| 2026 | 自进化智能体技能 RL 新范式 | Blog | — | `L1` | `RL & Training` `Memory, Skills & Knowledge` | [blog](https://view.inews.qq.com/u/8QIf3nxf6IMcuTff5Ac=) |
| 2025 | A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems | arXiv | + / MBZUAI / / / UCL | `L1` | `Search & Evolution` `Memory, Skills & Knowledge` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2508.07407) |
| 2025 | AgentEvolver | Blog | — | `L1` | `Search & Evolution` `Memory, Skills & Knowledge` | [blog](https://zhuanlan.zhihu.com/p/1974061809985150997) · [code](https://github.com/AgentEvolver) |
| 2025 | AwareCompiler: Agentic Context-Aware Compiler Optimization via a Synergistic Knowledge-Data Driven Framework | arXiv | UCAS / ISCAS / Hangzhou Institute for Advanced Study, UCAS / NTU | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.11759) · [code](https://github.com/LHY-24/AwareCompiler) |
| 2025 | Deep Research | Blog | Openai | `L1` | `Memory, Skills & Knowledge` `Verification & Evaluation` | [blog](https://openai.com/zh-Hans-CN/index/introducing-deep-research/) |
| 2025 | KernelFalcon | Blog | Meta / PyTorch | `L1` `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` `Multi-Agent Systems` `Memory, Skills & Knowledge` | [blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [code](https://github.com/meta-pytorch/KernelAgent) · [blog](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) |
| 2025 | LOOPRAG: Enhancing Loop Transformation Optimization with Retrieval-Augmented Large Language Models | arXiv | Zhejiang University / Zhejiang Institute of Administration / Beijing Shenzhou Aerospace Software | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2512.15766) |
| 2025 | Your Kubernetes Playbook at Your Fingertips: Advanced Troubleshooting With MCP; RAG; and K8sgpt | KubeCon + CloudNativeCon NA 2025 | k8sgpt | `L2` `L3` | `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://kccncna2025.sched.com/event/27FZ8/) |

### Verification & Evaluation

*40 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 7th Cloud Intelligence / AIOps Workshop | ASPLOS | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Verification & Evaluation` `Context Engineering & Harness` | [blog](https://cloudintelligenceworkshop.org/program.html) |
| 2026 | Agentic Harness for Real-World Compilers | arXiv | SUSTech / ETH Zurich / Chinese University of Hong Kong | `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.20075) · [code](https://github.com/dtcxzyw/llvm-autofix) |
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` `Search & Evolution` `General Agent Capability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | AI-Driven Accelerator Programming with LLMLift and Autocomp | ASPLOS | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Verification & Evaluation` `Search & Evolution` `Domain-Specific Agents` | [blog](https://www.asplos-conference.org/asplos2026/workshops-and-tutorials.html) · [code](https://github.com/ucb-bar/autocomp) |
| 2026 | Archer: Towards Agentic Review for Compiler Optimizations | arXiv | Chinese University of Hong Kong | `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2607.01808) · [code](https://github.com/cuhk-s3/Archer) |
| 2026 | Auto GPU Kernel：Autonomous Kernel Discovery for DSA | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_FullAgent.pdf) · [code](https://github.com/Dogacel/auto-gpu-kernel) |
| 2026 | Can Coding Agents Implement Missed Compiler Optimizations? Evaluating LLM Agents on LLVM Peephole Optimizations | arXiv | University of Waterloo | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2607.02684) |
| 2026 | Developing AI Agents for IT Automation Tasks with ITBench | AAAI 2026 Tutorial and Lab Forum | IBM Research ITBench team | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://aaai.org/conference/aaai/aaai-26/tutorial-and-lab-forum/) · [code](https://github.com/itbench-hub/ITBench-Tutorials) |
| 2026 | Efficient DeepSeek Sparse Attention Kernels | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_AgentAssisted.pdf) · [code](https://github.com/Dogacel/DeepSeek-Sparse-Attention-Kernels) |
| 2026 | Evidence-Driven LLM Agent for C-to-Synthesizable-C Conversion and Verification | arXiv | Shenzhen Belon Technology | `L1` `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2606.28409) |
| 2026 | Fused MoE for DeepSeek-V3 on B200；Joint Optimization of Top-K Indexer and Sparse Attention | MLSys | Team Wombat George Karpenkov Yury Kirpichev Mikhail Usvyatsev | `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/TeamWombat_MoE_AgentAssisted.pdf) · [blog](https://www.linkedin.com/posts/ykirpichev_mlsys2026-flashinfer-nvidia-activity-7464713161401597952-JL5i) · [code](https://github.com/cheshire/flashinfer-challenge) |
| 2026 | GREAT (gen-AI Red-Team Evaluation of Microelectronics Assurance and Trust) | DAC | — | `L2` | `Domain-Specific Agents` `Multi-Agent Systems` `Verification & Evaluation` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=WKSHP104&sess=sess198) |
| 2026 | Inference Performance Tuning with AI Agents | AMD Advancing AI 2026 | Zijun Wei — AMD | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Verification & Evaluation` | [blog](https://www.amd.com/en/corporate/events/advancing-ai/sessions-catalog/inference-performance-tuning-with-ai-agents.html) |
| 2026 | kAgent: An execution-guided crash resolution agent for the Linux kernel | ICML 2026 DL4C | Alex Mathai; Chenxi Huang; Suwei Ma; Jihwan Kim; Hailie Mitchell; Aleksandr Nogikh; Petros Maniatis; Franjo Ivančić; Junfeng Yang; Baishakhi Ray | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2504.20412) · [blog](https://dl4c.github.io/papers/) |
| 2026 | KBootRepair: Automated LLM Guided Repair of Linux Kernel Boot Failures | Thesis | University of Central Florida | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://stars.library.ucf.edu/hut2024/502/) |
| 2026 | Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization | ICML 2026 DL4C | — | `L2` | `Search & Evolution` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.28342) · [blog](https://dl4c.github.io/papers/) |
| 2026 | MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization | MindSpore AKG Meetup Beijing | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` | [blog](https://www.mindspore.cn/news/zh/2026-4-30) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` `Memory, Skills & Knowledge` `Multi-Agent Systems` `RL & Training` `Verification & Evaluation` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | PAgE: Principles of Agentic Engineering | PLDI | — | `L2` `L3` | `Context Engineering & Harness` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.01896) · [blog](https://pldi26.sigplan.org/home/page-2026) |
| 2026 | Secure and Private System Design for Generative & Agentic AI | DAC | SPGAI Workshop | `L3` `L4` | `Verification & Evaluation` `Domain-Specific Agents` | [blog](https://www.qlou.org/SPGAI/) |
| 2026 | The Next Frontier for AI-Generated Kernels: Correctness | PAgE 2026 | Microsoft Research | `L1` `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://doi.org/10.1145/3819802.3820580) · [code](https://github.com/FStarLang/kuiper) |
| 2026 | Towards Verified and AI-Driven Accelerator Programming | SSFT 2026 | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Verification & Evaluation` `Search & Evolution` `Domain-Specific Agents` | [blog](https://ssft-sri.github.io/schedule.html) · [code](https://ssft-sri.github.io/materials/ssft26-lifting.pdf) |
| 2026 | Understanding Agent-Based Patching of Compiler Missed Optimizations | arXiv | Chinese University of Hong Kong | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2607.02370) · [code](https://github.com/cuhk-s3/understanding-generalization) |
| 2025 | Agentic AI vs ML-based Autotuning: A Comparative Study for Loop Reordering Optimization (LoopGen-AI) | SC 2025 Frontiers in Generative AI for HPC | — | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://doi.org/10.1145/3731599.3767401) · [blog](https://sc25.conference-program.com/?post_type=page&p=14&id=ws_fgai109&sess=sess209) |
| 2025 | Agentic Operator Generation for ML ASICs | MLSys | Meta | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2512.10977) |
| 2025 | ALLSTaR: Automated LLM-Driven Scheduler Generation and Testing for Intent-Based RAN | arXiv | Northeastern University Institute for the Wireless Internet of Things | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2505.18389) |
| 2025 | AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery | arXiv | Google DeepMind | `L1` `L2` `L4` | `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2506.13131) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) · [code](https://github.com/google-deepmind/alphaevolve_results) |
| 2025 | An open platform for AI-driven systems research on cloud system management (ITBench Tutorial) | SOSP | IBM Research ITBench team | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://sigops.org/s/conferences/sosp/2025/workshops.html) · [code](https://github.com/itbench-hub/ITBench) |
| 2025 | Astra: A Multi-Agent System for GPU Kernel Performance Optimization | NeurIPS | Anjiang Wei et al. | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://neurips.cc/virtual/2025/131699) |
| 2025 | Deep Research | Blog | Openai | `L1` | `Memory, Skills & Knowledge` `Verification & Evaluation` | [blog](https://openai.com/zh-Hans-CN/index/introducing-deep-research/) |
| 2025 | Evaluating the Efficacy of LLM-Based Reasoning for Multiobjective HPC Job Scheduling | arXiv | University of Tennessee, Knoxville / ORNL / Argonne National Laboratory / USC | `L2` `L4` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2506.02025) |
| 2025 | Glia: A Human-Inspired AI for Automated Systems Design and Optimization | arXiv | MIT CSAIL | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.27176) |
| 2025 | How to Build Agents to Generate Kernels for Faster LLMs (and Other Models!) | NeurIPS | Sina Rafati; Hao Li; Efthimios T. Gianitsos; Sharon Zhou | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Verification & Evaluation` | [blog](https://neurips.cc/virtual/2025/128792) |
| 2025 | InfraGym: Empowering LLM Agents for Real-World Computer System Optimization | NeurIPS 2025 ML for Systems | MLSysOps | `L3` | `Domain-Specific Agents` `Verification & Evaluation` `Context Engineering & Harness` | [paper](https://openreview.net/forum?id=4BxM63tTgc) · [blog](https://neurips.cc/virtual/2025/129126) |
| 2025 | KernelFalcon | Blog | Meta / PyTorch | `L1` `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` `Multi-Agent Systems` `Memory, Skills & Knowledge` | [blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [code](https://github.com/meta-pytorch/KernelAgent) · [blog](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) |
| 2025 | LPO: Discovering Missed Peephole Optimizations with Large Language Models | arXiv | University of Waterloo / Monash University | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2508.16125) · [code](https://github.com/uw-pluverse/lpo-artifact) |
| 2025 | ProofWright: Towards Agentic Formal Verification of CUDA | arXiv | Georgia Tech / NVIDIA Research / Stanford University | `L1` `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.12294) |
| 2025 | SimpleBPF: Offloading the Tedious Task of Writing eBPF Programs | SIGCOMM 2025 eBPF Workshop | — | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://doi.org/10.1145/3748355.3748369) · [blog](https://dblp.org/db/conf/ebpf/ebpf2025.html) |
| 2024 | KGent: Kernel Extensions Large Language Model Agent | HotNets (also SIGCOMM 2024 eBPF Workshop) | Yusheng Zheng et al. | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://doi.org/10.1145/3672197.3673434) · [blog](https://dblp.org/db/conf/ebpf/ebpf2024.html) · [code](https://github.com/eunomia-bpf/KEN) |
| 2024 | LLM-Vectorizer: LLM-based Verified Loop Vectorizer | arXiv | Microsoft Research / University of Toronto | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2406.04693) |

### Domain-Specific Agents

*142 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 1st International Workshop on AI-Driven Cyber-Resilience for Autonomous Cyber-Physical Systems (AICR-ACS) | ACSOS 2026 | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://2026.acsos.org/track/acsos-2026-workshops) · [code](https://aicr-acs.github.io/) |
| 2026 | 3rd International Workshop on Data Management Opportunities in Bringing Agents with Graph Data (Agents+Graphs) | VLDB | — | `L2` `L3` | `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://vldb.org/2026/workshops.html) · [code](https://seucoin.github.io/workshop/ag2026/) |
| 2026 | 5th Deep Learning for Code Workshop (DL4C) | ICML | DL4C Workshop | `L1` `L2` | `Domain-Specific Agents` `Search & Evolution` | [blog](https://icml.cc/virtual/2026/workshop/54074) · [code](https://dl4c.github.io/papers/) |
| 2026 | 7th Cloud Intelligence / AIOps Workshop | ASPLOS | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Verification & Evaluation` `Context Engineering & Harness` | [blog](https://cloudintelligenceworkshop.org/program.html) |
| 2026 | AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization | MLSys 2026 (also ISCA 2026 Architecture 2.0 Workshop) | Stanford University Amazon Web Services University of Toronto | `L2` | `Search & Evolution` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.15915) · [code](https://github.com/zhang677/AccelOpt) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Agentic Code Optimization via Compiler-LLM Cooperation | arXiv | AWS AI / Georgia Tech | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2604.04238) |
| 2026 | Agentic CPU-GPU Scheduling for Heterogeneous AI Workloads | arXiv | Brown University | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2607.22242) |
| 2026 | Agentic Harness for Real-World Compilers | arXiv | SUSTech / ETH Zurich / Chinese University of Hong Kong | `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.20075) · [code](https://github.com/dtcxzyw/llvm-autofix) |
| 2026 | Agentic Kernel Performance Tuning with AMD ROCm | AMD Advancing AI 2026 | AMD | `L2` | `Domain-Specific Agents` | [blog](https://www.amd.com/en/corporate/events/advancing-ai/sessions-catalog/agentic-kernel-performance-tuning-with-amd-rocm.html) |
| 2026 | AgenticAI4HPC'26: The First International Workshop on Agentic AI for HPC | SC | — | `L2` | `Domain-Specific Agents` | [paper](https://sc26.supercomputing.org/program/workshops/) · [blog](https://sc26.supercomputing.org/2026/04/a-gold-standard-sc26-welcomes-50-workshops-to-chicago/) |
| 2026 | AgenticOps in Practice: Turn Intent into Action with Agentic Workflows | Cisco Live US 2026 | Cisco | `L2` | `Domain-Specific Agents` | [blog](https://blogs.cisco.com/networking/cisco-live-2026-las-vegas-explore-ai-and-automation-across-the-network) |
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` `Search & Evolution` `General Agent Capability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | AI-Driven Accelerator Programming with LLMLift and Autocomp | ASPLOS | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Verification & Evaluation` `Search & Evolution` `Domain-Specific Agents` | [blog](https://www.asplos-conference.org/asplos2026/workshops-and-tutorials.html) · [code](https://github.com/ucb-bar/autocomp) |
| 2026 | Archer: Towards Agentic Review for Compiler Optimizations | arXiv | Chinese University of Hong Kong | `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2607.01808) · [code](https://github.com/cuhk-s3/Archer) |
| 2026 | Architecture 2.0: Workshop and Tutorial on Agentic AI for Computing System Design | IISWC 2026 | — | `L2` `L3` `L4` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://iiswc.org/iiswc2026/program.html) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` `General Agent Capability` `Context Engineering & Harness` `Memory, Skills & Knowledge` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Architecture 2.0: Workshop on AI for Computing Systems Design | ASPLOS | — | `L2` `L3` `L4` | `Domain-Specific Agents` | [blog](https://www.asplos-conference.org/asplos2026/workshops-and-tutorials.html) |
| 2026 | ARGUS: Agentic GPU Optimization Guided by Data-Flow Invariants | arXiv | CausalFlow / HKUST / Tsinghua University / Stanford University / UCAS / UC Riverside | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2604.18616) |
| 2026 | ASPLOS 26 Arch 2 Workshop | ASPLOS | — | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `Search & Evolution` | [blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/) |
| 2026 | Auto GPU Kernel：Autonomous Kernel Discovery for DSA | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_FullAgent.pdf) · [code](https://github.com/Dogacel/auto-gpu-kernel) |
| 2026 | Auto-kernel：Autoresearch-Style MoE Optimization | MLSys | — | `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Insider-MoE-Full-Agent.pdf) · [code](https://github.com/MayankSuthar1/mlsys_2026_contest) |
| 2026 | AutoPass: Evidence-Guided LLM Agents for Compiler Performance Tuning | arXiv | Shaanxi Normal University / Northwest University / University of Leeds | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2606.20373) |
| 2026 | Batch Inference Load-Balancing with Persistent KV-Split Swizzle | MLSys | — | `L2` | `Context Engineering & Harness` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Cong-DSA-Agent-Assisted.pdf) · [code](https://github.com/luongthecong123/learn-cutedsl/tree/main/fused_kernel) |
| 2026 | Bi-Directional Synergy: A Tutorial on Hardware Design for Agentic AI and Agentic AI for Hardware Design | ASP-DAC | Chaojian Li (HKUST) / Zhongzhi Yu (NVIDIA Research) / Zhiyao Xie (HKUST) | `L2` `L4` | `Domain-Specific Agents` | [paper](https://www.aspdac.com/aspdac2026/archive/pdf/T4.pdf) · [blog](https://www.aspdac.com/aspdac2026/tutorial/) |
| 2026 | Can Coding Agents Implement Missed Compiler Optimizations? Evaluating LLM Agents on LLVM Peephole Optimizations | arXiv | University of Waterloo | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2607.02684) |
| 2026 | Cisco Live EMEA 2026 | Cisco Live EMEA 2026 | — | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-1437.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-3822.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/CISCOU-1368.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/DEVNET-3481.pdf) |
| 2026 | Cloud Engineer's AI Toolkit: Agents & GKE | Google Cloud Developer Workshops | Google Cloud developer advocates | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://cloud.google.com/blog/topics/developers-practitioners/cloud-engineers-ai-toolkit-sign-up-now-for-a-developer-workshop-near-you) |
| 2026 | ConfigSwarm: A Multi-Agent Framework on Versioned Kernel Configuration Graphs | WCCI 2026 | ISCAS / Hangzhou Institute for Advanced Study, UCAS / UCAS | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` | [paper](http://linklings.s3.amazonaws.com/organizations/WCCI/wcci2026/submissions/stype114/AJBqL-ijcnn_pap4520s2.pdf) |
| 2026 | CUDA Agent | arXiv | ByteDance Seed / Tsinghua AIR | `L2` | `RL & Training` `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2602.24286) · [blog](https://cuda-agent.github.io/) · [code](https://github.com/BytedTsinghua-SIA/CUDA-Agent) |
| 2026 | Custom CUDA Kernel Agent Skills | Blog | HuggingFace | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://huggingface.co/blog/custom-cuda-kernels-agent-skills) · [code](https://github.com/huggingface/kernels) |
| 2026 | DeepSeek-V3 Fused MoE — a BitsEvolve Case Study | MLSys | Datadog KernelEvolve Qasim Khan Jai Menon | `L2` | `Search & Evolution` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/KernelEvolve_MoE_AgentAssisted.pdf) · [blog](https://www.datadoghq.com/blog/engineering/self-optimizing-system/) · [code](https://github.com/QasimKhan5d/fused-moe) |
| 2026 | Developing AI Agents for IT Automation Tasks with ITBench | AAAI 2026 Tutorial and Lab Forum | IBM Research ITBench team | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://aaai.org/conference/aaai/aaai-26/tutorial-and-lab-forum/) · [code](https://github.com/itbench-hub/ITBench-Tutorials) |
| 2026 | Developing GPU Kernels with Agentic Loops / Kernel Develop Agents（KDA） | MLSys | MIT HAN Lab HAN Lab Kernel Mafia Dongyun Zou Zhekai Zhang Shang Yang Hao Kang | `L2` | `Context Engineering & Harness` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/HANLabKernelMafia_FullAgent.pdf) · [code](https://github.com/mit-han-lab/mlsys2026-flashinfer-contest) |
| 2026 | DrivingAgent: Design and Scheduling Agents for Autonomous Driving Systems | arXiv | Peking University / University of California, Merced | `L2` `L3` | `Domain-Specific Agents` `Multi-Agent Systems` | [paper](https://arxiv.org/abs/2606.12236) |
| 2026 | DRTriton | arXiv | Texas A&M University / Oracle | `L2` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/pdf/2603.21465) |
| 2026 | ECCO: Evidence-Driven Causal Reasoning for Compiler Optimization | arXiv | ISCAS / UCAS / Hangzhou Institute for Advanced Study, UCAS | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2602.00087) · [code](https://github.com/Hanglianghong/ECCO-Evidence-Driven-Causal-Reasoning-for-Compiler-Optimization) |
| 2026 | Efficient DeepSeek Sparse Attention Kernels | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_AgentAssisted.pdf) · [code](https://github.com/Dogacel/DeepSeek-Sparse-Attention-Kernels) |
| 2026 | Evidence-Driven LLM Agent for C-to-Synthesizable-C Conversion and Verification | arXiv | Shenzhen Belon Technology | `L1` `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2606.28409) |
| 2026 | First International Workshop on Agentic and Decentralized Coordination for Softwarized Networks | ADeCoS 2026 | — | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` | [blog](https://adecos-netsoft.com/) |
| 2026 | From Prompt to Provisioning: Mastering Natural Language Network Automation | Cisco Live US 2026 | Cisco | `L2` `L3` | `Domain-Specific Agents` | [blog](https://blogs.cisco.com/networking/cisco-live-2026-las-vegas-explore-ai-and-automation-across-the-network) |
| 2026 | From Vibe Coding to Silicon: Engineering Agentic Systems for Hardware Design | DAC | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=TUT102&sess=sess193) |
| 2026 | Full-Agent Kernel Generation for FlashInfer @ MLSys 2026 | MLSys | Baidu Inc. LLM-CUDA LoongFlow | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/LLM-CUDA_FullAgent.pdf) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | Fused MoE for DeepSeek-V3 on B200；Joint Optimization of Top-K Indexer and Sparse Attention | MLSys | Team Wombat George Karpenkov Yury Kirpichev Mikhail Usvyatsev | `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/TeamWombat_MoE_AgentAssisted.pdf) · [blog](https://www.linkedin.com/posts/ykirpichev_mlsys2026-flashinfer-nvidia-activity-7464713161401597952-JL5i) · [code](https://github.com/cheshire/flashinfer-challenge) |
| 2026 | GREAT (gen-AI Red-Team Evaluation of Microelectronics Assurance and Trust) | DAC | — | `L2` | `Domain-Specific Agents` `Multi-Agent Systems` `Verification & Evaluation` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=WKSHP104&sess=sess198) |
| 2026 | H-MAS: Hierarchical Multi-Agent Scheduling for Multi-Tenant LLM Serving | ACL (Findings) | Beijing Normal University / Inspur / Southeast University / Qilu University of Technology | `L2` `L3` `L4` | `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://aclanthology.org/2026.findings-acl.1946/) |
| 2026 | Hands-On with CHIA at MICRO 2026 | MICRO | UC Berkeley CHIA team | `L2` `L3` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://chialoops.ai/blog/chia-micro-2026-tutorial/) · [blog](https://microarch.org/micro59/submit/workshops.php) |
| 2026 | Harness Engineering for LLM-Driven GPU Kernel Generation | MLSys | Baidu Inc. LLM-CUDA Yue Shui Chenyu Ma Hangfei Xu Shengzhao Wen Yanpeng Wang | `L2` | `Context Engineering & Harness` `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://www.arxiv.org/abs/2607.17979) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | HintPilot: LLM-based Compiler Hint Synthesis for Code Optimization | ACL (Findings) (also arXiv) | Zhejiang University / Purdue University | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2604.15041) · [code](https://github.com/ZJU-PL/hintpilot) · [paper](https://aclanthology.org/2026.findings-acl.1251/) |
| 2026 | Inference Performance Tuning with AI Agents | AMD Advancing AI 2026 | Zijun Wei — AMD | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Verification & Evaluation` | [blog](https://www.amd.com/en/corporate/events/advancing-ai/sessions-catalog/inference-performance-tuning-with-ai-agents.html) |
| 2026 | Intelligent Chip Design with Agentic AI EDA | ASP-DAC | James Gu (Cadence) | `L2` | `Domain-Specific Agents` | [blog](https://www.aspdac.com/aspdac2026/program/program-abstract.html) |
| 2026 | IteRate: Autonomous AI Synthesis of In-Kernel eBPF Wi-Fi Rate Control Algorithms | arXiv | MIT CSAIL | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2605.02542) |
| 2026 | KADC 2026 | KADC 2026 | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Memory, Skills & Knowledge` `Context Engineering & Harness` `General Agent Capability` | [blog](https://www.mindspore.cn/news/zh/2026-5-26) · [blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html) |
| 2026 | kAgent: An execution-guided crash resolution agent for the Linux kernel | ICML 2026 DL4C | Alex Mathai; Chenxi Huang; Suwei Ma; Jihwan Kim; Hailie Mitchell; Aleksandr Nogikh; Petros Maniatis; Franjo Ivančić; Junfeng Yang; Baishakhi Ray | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2504.20412) · [blog](https://dl4c.github.io/papers/) |
| 2026 | KBootRepair: Automated LLM Guided Repair of Linux Kernel Boot Failures | Thesis | University of Central Florida | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://stars.library.ucf.edu/hut2024/502/) |
| 2026 | Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization | ICML 2026 DL4C | — | `L2` | `Search & Evolution` `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2603.28342) · [blog](https://dl4c.github.io/papers/) |
| 2026 | KForge: A Multi-Agent System for Cross-Platform Kernel Synthesis | ICML 2026 DL4C | Taras Sereda; Burak Bartan; Ankita Nayak; Tom St. John; Natalie Serrino; Zain Asgar | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2606.02963) · [blog](https://dl4c.github.io/papers/) |
| 2026 | LiteCoOp: Lightweight Multi-LLM Shared-Tree Reasoning for Model-Serving Compiler Optimizations | arXiv | UC San Diego ACT Lab | `L2` `L3` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2602.01935) · [code](https://github.com/he-actlab/LiteCoOp) |
| 2026 | Magellan: Autonomous Discovery of Novel Compiler Optimization Heuristics with AlphaEvolve | arXiv | Google / Google DeepMind / Cornell University | `L2` `L3` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2601.21096) |
| 2026 | Metal-Sci: A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon | ICML 2026 DL4C | — | `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2605.09708) · [blog](https://dl4c.github.io/papers/) |
| 2026 | MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization | MindSpore AKG Meetup Beijing | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` | [blog](https://www.mindspore.cn/news/zh/2026-4-30) |
| 2026 | MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation | ICML 2026 Workshop on Compositional Learning | — | `L2` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` | [blog](https://openreview.net/forum?id=8EKm6SPwq7) |
| 2026 | MoE Kernel Agent：Learn–Implement–Optimize | MLSys | GEMM People Jierui Xu Yanchuan Tang Kai Luo | `L2` | `Search & Evolution` `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/GEMM_People-MoE-Full-Agent.pdf) · [code](https://github.com/Jerry2423/MoE-Kernel-Agent) |
| 2026 | NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation | ICML 2026 DL4C | Junjie Tang; Jun Huan; Hao Zhou; Yuhao Zhang; Lin Wang | `L2` | `Domain-Specific Agents` `RL & Training` | [paper](https://arxiv.org/abs/2607.04395) · [blog](https://dl4c.github.io/papers/) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` `Memory, Skills & Knowledge` `Multi-Agent Systems` `RL & Training` `Verification & Evaluation` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | PROMPTS: PeRformance Optimization via Multi-Agent Planning for LLM Training and Serving | MLSys | UMD Google Google DeepMind | `L2` | `Multi-Agent Systems` `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://research.google/pubs/prompts-performance-optimization-via-multi-agent-planning-for-llm-training-and-serving/) |
| 2026 | QiMeng-PerceptOS: Semantic-Aware Kernel Optimization for OS-Intensive Workloads via Hardware-Software Alignment | OpenReview | ICT CAS / UCAS / Hangzhou Institute for Advanced Study, UCAS / ISCAS | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=aKN6UpjSnc) · [code](https://github.com/xuewuyinhe/QiMeng-PerceptOS) |
| 2026 | Secure and Private System Design for Generative & Agentic AI | DAC | SPGAI Workshop | `L3` `L4` | `Verification & Evaluation` `Domain-Specific Agents` | [blog](https://www.qlou.org/SPGAI/) |
| 2026 | Sol Video Inference Engine（Sana/Sol-Engine） | arXiv | NVIDIA Research | `L2` `L3` | `Multi-Agent Systems` `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2606.23743) · [blog](https://nvlabs.github.io/Sana/Sol-Engine/) · [code](https://github.com/NVlabs/Sana/tree/sol-engine) |
| 2026 | SWE-1.7 | Blog | Cognition | `L1` `L2` | `RL & Training` `Domain-Specific Agents` | [blog](https://cognition.com/blog/swe-1-7) |
| 2026 | Systems in the Age of AI / openEuler AgentOS: Practices of Intelligent Fault Diagnosis and Tuning | EuroSys | openEuler Summit | `L2` `L4` | `Multi-Agent Systems` `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://2026.eurosys.org/workshops.html) · [code](https://sir-lab.github.io/Ecosystem/conference-activities/eurosys2026/tutorial/) |
| 2026 | The 3rd Workshop on Networks for AI Computing | SIGCOMM | Danyang Zhuo and committee; Alan Liu; Maria Apostolaki | `L2` | `Domain-Specific Agents` | [blog](https://conferences.sigcomm.org/sigcomm/2026/naic/) |
| 2026 | The Next Frontier for AI-Generated Kernels: Correctness | PAgE 2026 | Microsoft Research | `L1` `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://doi.org/10.1145/3819802.3820580) · [code](https://github.com/FStarLang/kuiper) |
| 2026 | The Next Horizon of Systems: From MLSys to System Intelligence (MLSys 2026 Keynote) | MLSys | Lidong Zhou (Microsoft Research) | `L2` `L4` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://mlsys.org/virtual/2026/invited-talk/3665) |
| 2026 | Toward Autonomous Chip Design: From Foundation Models to Agentic EDA | ASP-DAC | HKUST | `L2` | `Domain-Specific Agents` | [blog](https://www.aspdac.com/aspdac2026/program/program-abstract.html) |
| 2026 | Towards Verified and AI-Driven Accelerator Programming | SSFT 2026 | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Verification & Evaluation` `Search & Evolution` `Domain-Specific Agents` | [blog](https://ssft-sri.github.io/schedule.html) · [code](https://ssft-sri.github.io/materials/ssft26-lifting.pdf) |
| 2026 | TritonRL: Training LLMs to Think and Code Triton Without Cheating | ICML 2026 DL4C | Jiin Woo; Shaowei Zhu; Allen Nie; Zhen Jia; Yida Wang; Youngsuk Park | `L2` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.17891) · [blog](https://dl4c.github.io/papers/) |
| 2026 | TuneAgent: Agentic Operating System Kernel Tuning with Reinforcement Learning | KDD | ISCAS / UCAS / NTU | `L1` `L2` `L3` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2508.12551) · [code](https://github.com/LHY-24/TuneAgent) |
| 2026 | TuxBot: Semantic-Aware Online OS Tuning with Large Language Models | arXiv | Columbia University / IBM Research | `L2` `L3` | `Domain-Specific Agents` `Memory, Skills & Knowledge` | [paper](https://arxiv.org/abs/2605.15026) · [code](https://github.com/Columbia-DAP-Lab/TuxBot) |
| 2026 | Understanding Agent-Based Patching of Compiler Missed Optimizations | arXiv | Chinese University of Hong Kong | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2607.02370) · [code](https://github.com/cuhk-s3/understanding-generalization) |
| 2026 | VibeServe: Can AI Agents Build Bespoke LLM Serving Systems? | ICML 2026 DL4C (also arXiv) | Keisuke Kamahori; Shihang Li; Simon Peter; Baris Kasikci | `L2` `L4` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2605.06068) · [blog](https://dl4c.github.io/papers/) · [code](https://github.com/vibe-serve) · [paper](https://arxiv.org/pdf/2605.06068) · [blog](https://syfi.cs.washington.edu/blog/2026-05-12-introducing-vibeserve/) · [code](https://github.com/uw-syfi/vibesys) |
| 2026 | Workshop on Systems for Data-centric Agents with Human-in-the-loop (DASHSys) | VLDB | — | `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://vldb.org/2026/workshops.html) · [code](https://dashsys-workshop-vldb.github.io/) |
| 2025 | 3rd Deep Learning for Code Workshop (DL4C) | ICLR | — | `L1` `L2` | `Domain-Specific Agents` | [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | ACM SIGCOMM 2025 Workshop on eBPF and Kernel Extensions (eBPF 25) | SIGCOMM | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://dblp.org/db/conf/ebpf/ebpf2025.html) · [blog](https://conferences.sigcomm.org/sigcomm/2025/workshop/) |
| 2025 | Adaptive Self-improvement Agentic System for ML Library Development | ICLR 2025 DL4C | — | `L1` `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2502.02534) · [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | Agentic AI vs ML-based Autotuning: A Comparative Study for Loop Reordering Optimization (LoopGen-AI) | SC 2025 Frontiers in Generative AI for HPC | — | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://doi.org/10.1145/3731599.3767401) · [blog](https://sc25.conference-program.com/?post_type=page&p=14&id=ws_fgai109&sess=sess209) |
| 2025 | Agentic Auto-Scheduling: An Experimental Study of LLM-Guided Loop Optimization | arXiv | New York University Abu Dhabi | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2511.00592) |
| 2025 | Agentic Operator Generation for ML ASICs | MLSys | Meta | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2512.10977) |
| 2025 | ALLSTaR: Automated LLM-Driven Scheduler Generation and Testing for Intent-Based RAN | arXiv | Northeastern University Institute for the Wireless Internet of Things | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2505.18389) |
| 2025 | AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery | arXiv | Google DeepMind | `L1` `L2` `L4` | `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2506.13131) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) · [code](https://github.com/google-deepmind/alphaevolve_results) |
| 2025 | An Expert in Residence: LLM Agents for Always-On Operating System Tuning | NeurIPS 2025 ML for Systems (also arXiv) | Columbia University / IBM Research | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://openreview.net/forum?id=7dhlgPp8ni) · [blog](https://neurips.cc/virtual/2025/129122) · [paper](https://arxiv.org/abs/2506.02153) |
| 2025 | An open platform for AI-driven systems research on cloud system management (ITBench Tutorial) | SOSP | IBM Research ITBench team | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://sigops.org/s/conferences/sosp/2025/workshops.html) · [code](https://github.com/itbench-hub/ITBench) |
| 2025 | ASAP: an Agentic Solution to Auto-optimize Performance of Large-Scale LLM Training | NeurIPS 2025 ML for Systems | Yuran Ding; Xinwei Chen; Xiaofan Zhang; Zongwei Zhou | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=n0JqgyQhtR) · [blog](https://neurips.cc/virtual/2025/129091) |
| 2025 | Astra: A Multi-Agent System for GPU Kernel Performance Optimization | NeurIPS | Anjiang Wei et al. | `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `Verification & Evaluation` | [blog](https://neurips.cc/virtual/2025/131699) |
| 2025 | Autocomp: LLM-Driven Code Optimization for Tensor Accelerators | NeurIPS 2025 ML for Systems | UC Berkeley | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=9AkW2jw3HA) · [blog](https://neurips.cc/virtual/2025/129120) |
| 2025 | AwareCompiler: Agentic Context-Aware Compiler Optimization via a Synergistic Knowledge-Data Driven Framework | arXiv | UCAS / ISCAS / Hangzhou Institute for Advanced Study, UCAS / NTU | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.11759) · [code](https://github.com/LHY-24/AwareCompiler) |
| 2025 | Beyond ChatOps: Agentic AI in Kubernetes—What Works; What Breaks; and What is Next | KubeCon + CloudNativeCon NA 2025 | — | `L2` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://kccncna2025.sched.com/event/27Ff5/) |
| 2025 | Claude Code | Blog | Anthropic | `L1` | `Context Engineering & Harness` `Domain-Specific Agents` | [blog](https://claude.com/blog/building-agents-with-the-claude-agent-sdk) |
| 2025 | Compiler-R1: Towards Agentic Compiler Auto-tuning with Reinforcement Learning | NeurIPS | Hangzhou Institute for Advanced Study, UCAS / ISCAS / UCAS / NTU | `L1` `L2` `L3` | `RL & Training` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2506.15701) · [code](https://github.com/Panhaolin2001/Compiler-R1) |
| 2025 | CompilerGPT: Leveraging Large Language Models for Analyzing and Acting on Compiler Optimization Reports | arXiv | Lawrence Livermore National Laboratory | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://arxiv.org/abs/2506.06227) · [code](https://github.com/LLNL/CompilerGPT) |
| 2025 | CS249r: Architecture 2.0 - Agentic AI for Computer Systems Design | Harvard CS249r | — | `L1` `L2` | `Domain-Specific Agents` | [blog](https://harvard-edge.github.io/cs249r_fall2025/) · [code](https://harvard-edge.github.io/cs249r_fall2025/course/schedule) |
| 2025 | Deep Learning for Code in the Agentic Era (4th DL4C) | NeurIPS | — | `L1` `L2` | `Domain-Specific Agents` | [blog](https://neurips.cc/virtual/2025/workshop/109562) · [code](https://dl4c.github.io/papers/) |
| 2025 | Evaluating the Efficacy of LLM-Based Reasoning for Multiobjective HPC Job Scheduling | arXiv | University of Tennessee, Knoxville / ORNL / Argonne National Laboratory / USC | `L2` `L4` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2506.02025) |
| 2025 | Extreme PyTorch: Inside the Most Demanding ML Workloads—and the Open Challenges in Building AI Agents to Democratize Them | MLSys | Soumith Chintala | `L2` | `Domain-Specific Agents` | [blog](https://mlsys.org/virtual/2025/invited-talk/2886) |
| 2025 | Frontiers in Generative AI for HPC Science and Engineering | SC | — | `L2` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://sc25.conference-program.com/) |
| 2025 | Glia: A Human-Inspired AI for Automated Systems Design and Optimization | arXiv | MIT CSAIL | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2510.27176) |
| 2025 | GPU Kernel Scientist: An LLM-Driven Framework for Iterative Kernel Optimization | ICML | Martin Andrews; Sam Witteveen | `L2` | `Search & Evolution` `Domain-Specific Agents` | [blog](https://icml.cc/virtual/2025/51836) |
| 2025 | Hot Chips 2025 Tutorial 2: AI Kernel Programming | Hot Chips 2025 | Hot Chips | `L2` | `Domain-Specific Agents` | [blog](https://hc2025.hotchips.org/program/) |
| 2025 | How to Build Agents to Generate Kernels for Faster LLMs (and Other Models!) | NeurIPS | Sina Rafati; Hao Li; Efthimios T. Gianitsos; Sharon Zhou | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` `Verification & Evaluation` | [blog](https://neurips.cc/virtual/2025/128792) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces | ICML | Anjiang Wei; Allen Nie; Thiago Teixeira; Rohan Yadav; Wonchan Lee; Ke Wang; Alex Aiken | `L2` `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=DFplmbCyR4) · [blog](https://icml.cc/virtual/2025/49872) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces (DL4C @ NeurIPS 2025 occurrence) | NeurIPS 2025 DL4C | Anjiang Wei et al. | `L2` `L3` | `Context Engineering & Harness` `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2410.15625) · [blog](https://dl4c.github.io/papers/) |
| 2025 | InfraGym: Empowering LLM Agents for Real-World Computer System Optimization | NeurIPS 2025 ML for Systems | MLSysOps | `L3` | `Domain-Specific Agents` `Verification & Evaluation` `Context Engineering & Harness` | [paper](https://openreview.net/forum?id=4BxM63tTgc) · [blog](https://neurips.cc/virtual/2025/129126) |
| 2025 | KernelFalcon | Blog | Meta / PyTorch | `L1` `L2` | `Context Engineering & Harness` `Domain-Specific Agents` `Verification & Evaluation` `Multi-Agent Systems` `Memory, Skills & Knowledge` | [blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [code](https://github.com/meta-pytorch/KernelAgent) · [blog](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) |
| 2025 | Let the Barbarians In: How AI Can Accelerate Systems Performance Research | arXiv | University of California, Berkeley | `L2` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2512.14806) |
| 2025 | LLM-Box: An Agentic Framework for Guided Black-Box Optimization in Mapping LLMs onto Specialized Hardware Accelerators | NeurIPS 2025 ML for Systems | Sujay Pandit; Akanksha Jain; Rami Cohen; Zhijie Deng; Sagar Karandikar; Sagi Perel; Anand Raghunathan; Parthasarathy Ranganathan | `L2` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://openreview.net/forum?id=W2htGuo9de) · [blog](https://neurips.cc/virtual/2025/129104) |
| 2025 | LOOPRAG: Enhancing Loop Transformation Optimization with Retrieval-Augmented Large Language Models | arXiv | Zhejiang University / Zhejiang Institute of Administration / Beijing Shenzhou Aerospace Software | `L2` `L3` | `Memory, Skills & Knowledge` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2512.15766) |
| 2025 | LPO: Discovering Missed Peephole Optimizations with Large Language Models | arXiv | University of Waterloo / Monash University | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2508.16125) · [code](https://github.com/uw-pluverse/lpo-artifact) |
| 2025 | Move beyond reactive: Transform cloud ops with AWS DevOps Agent (COP362) | AWS re:Invent 2025 | AWS | `L2` | `Domain-Specific Agents` | [blog](https://www.youtube.com/watch?v=JajBEYle67I) |
| 2025 | NeurIPS 2025 ML for Systems | NeurIPS 2025 ML for Systems | — | `L1` `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `General Agent Capability` `Search & Evolution` | [blog](https://neurips.cc/virtual/2025/workshop/109537) |
| 2025 | NVIDIA GTC 2025 | NVIDIA GTC 2025 | — | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` `Multi-Agent Systems` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-S72294/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-dlit72350/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-exs74250/) |
| 2025 | Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems | MLSys | Northwestern University Lawrence Berkeley National Laboratory | `L2` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.16964) · [code](https://github.com/pike-project/pike) |
| 2025 | ProofWright: Towards Agentic Formal Verification of CUDA | arXiv | Georgia Tech / NVIDIA Research / Stanford University | `L1` `L2` `L3` | `Verification & Evaluation` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2511.12294) |
| 2025 | SimpleBPF: Offloading the Tedious Task of Writing eBPF Programs | SIGCOMM 2025 eBPF Workshop | — | `L2` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://doi.org/10.1145/3748355.3748369) · [blog](https://dblp.org/db/conf/ebpf/ebpf2025.html) |
| 2025 | SuperCoder: Assembly Program Superoptimization with Large Language Models | arXiv | Stanford University / UIUC / CMU / Nanjing University | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2505.11480) · [code](https://anonymous.4open.science/r/SuperCoder/) |
| 2025 | Sustainable Control of Geo-Distributed Datacenters by Distilling Numerical Experts into Adaptive LLM Agents | NeurIPS 2025 ML for Systems | Antonio Guillen-Perez; Ashwin Ramesh Babu; Sahand Ghorbanpour; Avisek Naug; Vineet Gundecha; Sifat Abdullah; Ricardo Luna Gutierrez; Soumyendu Sarkar | `L2` | `Domain-Specific Agents` `RL & Training` | [paper](https://openreview.net/forum?id=yvikkn0OD3) · [blog](https://neurips.cc/virtual/2025/129088) |
| 2025 | SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization | NeurIPS (also NeurIPS 2025 ML for Systems) | Arya Tschand; Kesavan Ramakrishnan; Muhammad Awad; Ryan Swann; Jeffrey Ma; Keith Lowery; Ganesh Dasika; Vijay Janapa Reddi | `L2` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://openreview.net/forum?id=a5aJi9OAr0) · [blog](https://neurips.cc/virtual/2025/129101) · [paper](https://arxiv.org/pdf/2508.20258) |
| 2025 | Towards Agentic OS: An LLM Agent Framework for Linux Schedulers | NeurIPS 2025 ML for Systems (also arXiv) | UC Santa Cruz / University of Connecticut / ShanghaiTech University | `L2` `L3` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://neurips.cc/virtual/2025/workshop/109537) · [paper](https://arxiv.org/abs/2509.01245) · [code](https://github.com/eunomia-bpf/schedcp) |
| 2025 | Unlocking Performance: Harnessing LLMs To Streamline GPU Kernel Development in PyTorch | PyTorch Conference 2025 | Sahan Paliskara — Meta/PyTorch | `L2` | `Domain-Specific Agents` | [blog](https://pytorchconference.sched.com/list/descriptions) |
| 2025 | Vulcan: Instance-specialized, Verifiable Systems Heuristics Through LLM-driven Search | arXiv | University of Texas at Austin | `L2` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2512.25065) |
| 2025 | Your Kubernetes Playbook at Your Fingertips: Advanced Troubleshooting With MCP; RAG; and K8sgpt | KubeCon + CloudNativeCon NA 2025 | k8sgpt | `L2` `L3` | `Domain-Specific Agents` `Memory, Skills & Knowledge` | [blog](https://kccncna2025.sched.com/event/27FZ8/) |
| 2024 | A Match Made in Silicon: The Co-Evolution of Systems and AI (NeurIPS 2024 Keynote) | NeurIPS | Lidong Zhou (Microsoft Research) | `L2` `L4` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.microsoft.com/en-us/research/podcast/neurips-2024-the-co-evolution-of-ai-and-systems-with-lidong-zhou/) · [blog](https://neurips.cc/virtual/2024/invited-talk/101132) |
| 2024 | A New Era of AI-Driven Electronic Design Automation on Accelerated Computing | NVIDIA GTC 2024 | Paul Cunningham — Cadence | `L2` | `Domain-Specific Agents` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc24-s62846/) |
| 2024 | ACM SIGCOMM 2024 Workshop on eBPF and Kernel Extensions (eBPF 24) | SIGCOMM | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [paper](https://dblp.org/db/conf/ebpf/ebpf2024.html) · [blog](https://conferences.sigcomm.org/sigcomm/2024/workshop/) |
| 2024 | AutoOS: Make Your OS More Powerful by Exploiting Large Language Models | ICML (also arXiv) | ICT CAS / UCAS / ISCAS | `L2` `L3` | `Domain-Specific Agents` `Search & Evolution` | [paper](https://arxiv.org/abs/2303.03378) · [code](https://github.com/QiMeng-IPRC/AutoOS) |
| 2024 | GREAT: Gen-AI Research in Electronic Design, Automation, and Test | DAC | — | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://61dac.conference-program.com/?post_type=page&p=11&id=WKSHP103&sess=sess209) |
| 2024 | KGent: Kernel Extensions Large Language Model Agent | HotNets (also SIGCOMM 2024 eBPF Workshop) | Yusheng Zheng et al. | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://doi.org/10.1145/3672197.3673434) · [blog](https://dblp.org/db/conf/ebpf/ebpf2024.html) · [code](https://github.com/eunomia-bpf/KEN) |
| 2024 | LLM-Vectorizer: LLM-based Verified Loop Vectorizer | arXiv | Microsoft Research / University of Toronto | `L2` `L3` | `Domain-Specific Agents` `Verification & Evaluation` | [paper](https://arxiv.org/abs/2406.04693) |
| 2024 | Machine Learning for Systems | NeurIPS | — | `L2` | `Multi-Agent Systems` `RL & Training` `Domain-Specific Agents` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |
| 2024 | Navigating Generative AI Challenges and Harnessing Potential: Insights from NVIDIA's Enterprise Deployments | NVIDIA GTC 2024 | Rama Akkiraju — NVIDIA; Ashwin Jha | `L2` | `Domain-Specific Agents` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc24-s61414/) |
| 2024 | The AI Scientist | arXiv | Sakana AI | `L1` | `Search & Evolution` `Domain-Specific Agents` | [paper](https://arxiv.org/abs/2408.06292) · [blog](https://sakana.ai/ai-scientist/) · [code](https://github.com/SakanaAI/AI-Scientist) |
| 2024 | WarpDrive: An Agentic Workflow for Ninja GPU Transformations | NeurIPS | Sana Damani; Siva Kumar Sastry Hari; Mark Stephenson; Christos Kozyrakis | `L2` | `Domain-Specific Agents` `Context Engineering & Harness` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |
| 2023 | AlphaDev | Nature | Google DeepMind | `L2` | `RL & Training` `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.nature.com/articles/s41586-023-06004-9) · [blog](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) · [code](https://github.com/google-deepmind/alphadev) |
| 2022 | AlphaTensor | Nature | Google DeepMind | `L2` | `RL & Training` `Search & Evolution` `Domain-Specific Agents` | [paper](https://www.nature.com/articles/s41586-022-05172-4) · [blog](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor/) · [code](https://github.com/google-deepmind/alphatensor) |

### General Agent Capability

*14 works*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Context Engineering & Harness` `Verification & Evaluation` `Domain-Specific Agents` `Search & Evolution` `General Agent Capability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | Architecture 2.0: Workshop and Tutorial on Agentic AI for Computing System Design | IISWC 2026 | — | `L2` `L3` `L4` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://iiswc.org/iiswc2026/program.html) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Multi-Agent Systems` `Search & Evolution` `Domain-Specific Agents` `General Agent Capability` `Context Engineering & Harness` `Memory, Skills & Knowledge` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | KADC 2026 | KADC 2026 | — | `L2` `L3` `L4` | `Domain-Specific Agents` `Memory, Skills & Knowledge` `Context Engineering & Harness` `General Agent Capability` | [blog](https://www.mindspore.cn/news/zh/2026-5-26) · [blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html) |
| 2026 | Lifelong Agents: Learning, Aligning, Evolving | ICLR | — | `L1` | `RL & Training` `General Agent Capability` | [blog](https://iclr.cc/virtual/2026/workshop/10000805) · [code](https://lifelongagent.github.io/iclr26.html) |
| 2026 | On Time, Within Budget: Constraint-Driven Online Resource Allocation for Agentic Workflows | arXiv | Beijing Institute of Technology / Xiaohongshu | `L2` `L3` | `Search & Evolution` `General Agent Capability` | [paper](https://arxiv.org/abs/2605.06110) · [code](https://github.com/WangXinglin/MCPP) |
| 2026 | The Next Horizon of Systems: From MLSys to System Intelligence (MLSys 2026 Keynote) | MLSys | Lidong Zhou (Microsoft Research) | `L2` `L4` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://mlsys.org/virtual/2026/invited-talk/3665) |
| 2026 | Timely Machine: Awareness of Time Makes Test-Time Scaling Agentic | ACL | Shanghai AI Laboratory / Fudan University / CUHK / Tongji University | `L2` `L3` | `Search & Evolution` `General Agent Capability` | [paper](https://aclanthology.org/2026.acl-long.211/) |
| 2026 | Token涌现，万物生长：无问芯穹AI基础设施论坛 | WAIC 2026 | Infinigence-AI | `L4` | `General Agent Capability` | [blog](https://www.infinigence-ai.com/2026waic/6.html) |
| 2025 | AgentTTS: Large Language Model Agent for Test-time Compute-optimal Scaling Strategy in Complex Tasks | NeurIPS | Pennsylvania State University / Amazon | `L2` `L3` | `Search & Evolution` `General Agent Capability` | [paper](https://arxiv.org/abs/2508.00890) · [code](https://github.com/FairyFali/AgentTTS) |
| 2025 | Beyond ChatOps: Agentic AI in Kubernetes—What Works; What Breaks; and What is Next | KubeCon + CloudNativeCon NA 2025 | — | `L2` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://kccncna2025.sched.com/event/27Ff5/) |
| 2025 | ES-FoMo III: 3rd Workshop on Efficient Systems for Foundation Models | ICML | — | `L4` | `General Agent Capability` | [blog](https://icml.cc/virtual/2025/workshop/39969) |
| 2025 | Frontiers in Generative AI for HPC Science and Engineering | SC | — | `L2` | `Domain-Specific Agents` `General Agent Capability` | [blog](https://sc25.conference-program.com/) |
| 2025 | NeurIPS 2025 ML for Systems | NeurIPS 2025 ML for Systems | — | `L1` `L2` | `Multi-Agent Systems` `Domain-Specific Agents` `General Agent Capability` `Search & Evolution` | [blog](https://neurips.cc/virtual/2025/workshop/109537) |

## Part II: System Domains

*What is optimized: a concrete system — kernels, compilers, OS, databases, networks, clusters, chips — with an agent in the loop.*

### Agent-Landed PRs

*Real pull requests landed by agents in production OSS projects — arguably the strongest evidence of agent capability.*

| Year | PR | Repo | Org | Level | Goal |
|---|---|---|---|---|---|
| 2026 | [[CoreML EP] Add Identity, Ceil, Tile builders + drop trivial-only partitions](https://github.com/microsoft/onnxruntime/pull/28293) | ONNX Runtime | microsoft | `L2` | `Runtime Efficiency` |
| 2026 | [[fsdp, perf] feat: defer gradient sync during accumulation](https://github.com/verl-project/verl/pull/7095) | verl | verl-project | `L2` `L3` | `Runtime Efficiency` |
| 2026 | [[Kubernetes] Detect a volume that will not bind while waiting for pods](https://github.com/skypilot-org/skypilot/pull/10440) | SkyPilot | skypilot-org | `L2` | `Correctness & Reliability` |
| 2026 | [[moe training] Optimize FP8 MoE backward pass: fused colwise kernel + AMD tuning](https://github.com/pytorch/torchao/pull/4069) | TorchAO | pytorch | `L2` | `Runtime Efficiency` |
| 2026 | [[None][perf] Optimize Gemma4 serving: fused kernels, sync-free FlashInfer plans, CUDA graph padding prealloc](https://github.com/NVIDIA/TensorRT-LLM/pull/16033) | TensorRT-LLM | NVIDIA | `L2` | `Runtime Efficiency` |
| 2026 | [[NVIDIA] Fix PTX codegen segfaults on consumer Blackwell (sm_120)](https://github.com/triton-lang/triton/pull/9734) | Triton | triton-lang | `L2` | `Correctness & Reliability` |
| 2026 | [[perf] Assemble flat prompt top logprobs scheduler-side as numpy arrays](https://github.com/sgl-project/sglang/pull/32223) | SGLang | sgl-project | `L2` | `Runtime Efficiency` |
| 2026 | [[Spec Decode][Perf] Replicate DSpark Markov head across TP ranks](https://github.com/vllm-project/vllm/pull/49731) | vLLM | vllm-project | `L2` | `Runtime Efficiency` |
| 2026 | [feat(rope): fused Triton kernel for apply_rotary_pos_emb via torchembed (3–5× faster)](https://github.com/huggingface/transformers/pull/47278) | Transformers | huggingface | `L2` | `Runtime Efficiency` |
| 2026 | [Fix RecursionError in strands, semantic_kernel, and haystack autologgers with shared tracer provider](https://github.com/mlflow/mlflow/pull/20809) | MLflow | mlflow | `L2` | `Correctness & Reliability` |
| 2026 | [fix(mla): enable cute-dsl/auto on SM103 + cluster-aware cutlass split_kv](https://github.com/flashinfer-ai/flashinfer/pull/3888) | FlashInfer | flashinfer-ai | `L2` | — |
| 2026 | [fix(vllm): unblock InstrumentedScheduler decode benchmark in disagg + at batch>1](https://github.com/ai-dynamo/dynamo/pull/9360) | NVIDIA Dynamo | ai-dynamo | `L2` | `Correctness & Reliability` |
| 2026 | fix: update inference stack versions and enable Grove for dynamo workloads | NVIDIA AI Cluster Runtime | NVIDIA | `L2` | — |
| 2026 | [Remove O(DP-world-size) overhead from distributed optimizer init and dp_zero checkpoint paths](https://github.com/NVIDIA/megatron-lm/pull/5255) | Megatron-LM | NVIDIA | `L2` | — |
| 2026 | [Restore mp_start_method config and add mp_forkserver_preload config](https://github.com/apache/airflow/pull/68875) | Apache Airflow | apache | `L2` | `Runtime Efficiency` |

### Kernel & Operator Generation

*GPU/NPU kernels, operator generation, kernel DSLs*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization | MLSys 2026 (also ISCA 2026 Architecture 2.0 Workshop) | Stanford University Amazon Web Services University of Toronto | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2511.15915) · [code](https://github.com/zhang677/AccelOpt) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Agentic Kernel Performance Tuning with AMD ROCm | AMD Advancing AI 2026 | AMD | `L2` | `Runtime Efficiency` | [blog](https://www.amd.com/en/corporate/events/advancing-ai/sessions-catalog/agentic-kernel-performance-tuning-with-amd-rocm.html) |
| 2026 | AgenticCANN | arXiv | CityU HK | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2607.26661) |
| 2026 | AI-Driven Accelerator Programming with LLMLift and Autocomp | ASPLOS | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Correctness & Reliability` `Runtime Efficiency` | [blog](https://www.asplos-conference.org/asplos2026/workshops-and-tutorials.html) · [code](https://github.com/ucb-bar/autocomp) |
| 2026 | ARGUS: Agentic GPU Optimization Guided by Data-Flow Invariants | arXiv | CausalFlow / HKUST / Tsinghua University / Stanford University / UCAS / UC Riverside | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2604.18616) |
| 2026 | AscendKernelGen: LLM-Driven Kernel Generation for NPUs | ACL (Findings) | Pengcheng Laboratory / Huawei / Sun Yat-sen University / Peking University | `L2` | `Correctness & Reliability` `Runtime Efficiency` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.findings-acl.1533/) · [code](https://github.com/weich97/NPUKernelBench) |
| 2026 | Auto GPU Kernel：Autonomous Kernel Discovery for DSA | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_FullAgent.pdf) · [code](https://github.com/Dogacel/auto-gpu-kernel) |
| 2026 | Auto-kernel：Autoresearch-Style MoE Optimization | MLSys | — | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Insider-MoE-Full-Agent.pdf) · [code](https://github.com/MayankSuthar1/mlsys_2026_contest) |
| 2026 | Batch Inference Load-Balancing with Persistent KV-Split Swizzle | MLSys | — | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Cong-DSA-Agent-Assisted.pdf) · [code](https://github.com/luongthecong123/learn-cutedsl/tree/main/fused_kernel) |
| 2026 | CuBridge: An LLM-Based Framework for Understanding and Reconstructing High-Performance Attention Kernels | ACL (Long) | Shanghai Jiao Tong University / Shanghai Qi Zhi Institute / National University of Singapore | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.acl-long.500/) |
| 2026 | CUDA Agent | arXiv | ByteDance Seed / Tsinghua AIR | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2602.24286) · [blog](https://cuda-agent.github.io/) · [code](https://github.com/BytedTsinghua-SIA/CUDA-Agent) |
| 2026 | cuPilot: A Strategy-Coordinated Multi-agent Framework for CUDA Kernel Evolution | DAC | Southeast University Tsinghua University Tsing Micro National Center of Technology Innovation for EDA | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2512.16465) · [code](https://github.com/champloo2878/cuPilot-Kernels) |
| 2026 | Custom CUDA Kernel Agent Skills | Blog | HuggingFace | `L2` `L3` | `Runtime Efficiency` `Agent-Friendliness` | [blog](https://huggingface.co/blog/custom-cuda-kernels-agent-skills) · [code](https://github.com/huggingface/kernels) |
| 2026 | DeepSeek-V3 Fused MoE — a BitsEvolve Case Study | MLSys | Datadog KernelEvolve Qasim Khan Jai Menon | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/KernelEvolve_MoE_AgentAssisted.pdf) · [blog](https://www.datadoghq.com/blog/engineering/self-optimizing-system/) · [code](https://github.com/QasimKhan5d/fused-moe) |
| 2026 | Developing GPU Kernels with Agentic Loops / Kernel Develop Agents（KDA） | MLSys | MIT HAN Lab HAN Lab Kernel Mafia Dongyun Zou Zhekai Zhang Shang Yang Hao Kang | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/HANLabKernelMafia_FullAgent.pdf) · [code](https://github.com/mit-han-lab/mlsys2026-flashinfer-contest) |
| 2026 | Efficient DeepSeek Sparse Attention Kernels | MLSys | Northwestern University Doğaç Eldenk | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/Dogacel_DSA_AgentAssisted.pdf) · [code](https://github.com/Dogacel/DeepSeek-Sparse-Attention-Kernels) |
| 2026 | EGG: An Expert-Guided Agent Framework for Kernel Generation | ICML | Beihang University Shanghai Jiao Tong University Tsinghua University Approaching.AI | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://openreview.net/forum?id=8nti23Zqkt) |
| 2026 | FlashInfer AI Kernel Generation Contest | MLSys | MLSys | `L2` `L3` | `Runtime Efficiency` `Evaluation` | [paper](https://mlsys.org/Conferences/2026) · [blog](https://mlsys26.flashinfer.ai/) |
| 2026 | FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems | MLSys | University of Washington Carnegie Mellon University NVIDIA UC Berkeley Independent Researcher | `L3` `L4` | `Runtime Efficiency` `Correctness & Reliability` `Evaluation` | [paper](https://arxiv.org/abs/2601.00227) · [blog](https://bench.flashinfer.ai/) · [code](https://github.com/flashinfer-ai/flashinfer-bench) |
| 2026 | Full-Agent Kernel Generation for FlashInfer @ MLSys 2026 | MLSys | Baidu Inc. LLM-CUDA LoongFlow | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/LLM-CUDA_FullAgent.pdf) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | Fused MoE for DeepSeek-V3 on B200；Joint Optimization of Top-K Indexer and Sparse Attention | MLSys | Team Wombat George Karpenkov Yury Kirpichev Mikhail Usvyatsev | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/TeamWombat_MoE_AgentAssisted.pdf) · [blog](https://www.linkedin.com/posts/ykirpichev_mlsys2026-flashinfer-nvidia-activity-7464713161401597952-JL5i) · [code](https://github.com/cheshire/flashinfer-challenge) |
| 2026 | Harness Engineering for LLM-Driven GPU Kernel Generation | MLSys | Baidu Inc. LLM-CUDA Yue Shui Chenyu Ma Hangfei Xu Shengzhao Wen Yanpeng Wang | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [paper](https://www.arxiv.org/abs/2607.17979) · [blog](https://syhya.github.io/posts/2026-05-18-flashinfer-contest/) · [code](https://github.com/syhya/mlsys26-flashinfer-contest) |
| 2026 | Inference Performance Tuning with AI Agents | AMD Advancing AI 2026 | Zijun Wei — AMD | `L2` | `Runtime Efficiency` | [blog](https://www.amd.com/en/corporate/events/advancing-ai/sessions-catalog/inference-performance-tuning-with-ai-agents.html) |
| 2026 | Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization | ICML 2026 DL4C | — | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2603.28342) · [blog](https://dl4c.github.io/papers/) |
| 2026 | KForge: A Multi-Agent System for Cross-Platform Kernel Synthesis | ICML 2026 DL4C | Taras Sereda; Burak Bartan; Ankita Nayak; Tom St. John; Natalie Serrino; Zain Asgar | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2606.02963) · [blog](https://dl4c.github.io/papers/) |
| 2026 | LLM-Generated CUDA Kernels: Are We There Yet? | NVIDIA GTC 2026 | Mark Gabel — NVIDIA / Mark Saroufim — Meta/GPU Mode | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` `Evaluation` | [paper](https://research.nvidia.com/benchmarks/sol-execbench/blog/introducing-sol-execbench) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81653/) |
| 2026 | MakoraGenerate | Tech Report | UCB Sky | `L2` | `Runtime Efficiency` | [blog](https://ucbskyadrs.github.io/blog/makora/) |
| 2026 | MAX on Blackwell + Mojo Kernel Porting | Blog | Modular | `L3` | `Agent-Friendliness` | [blog](https://www.modular.com/blog/modular-at-nvidia-gtc-2026-max-on-blackwell-mojo-kernel-porting-and-deepseek-v3-on-b200) |
| 2026 | Metal-Sci: A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon | ICML 2026 DL4C | — | `L2` | `Evaluation` `Runtime Efficiency` | [paper](https://arxiv.org/abs/2605.09708) · [blog](https://dl4c.github.io/papers/) |
| 2026 | MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization | MindSpore AKG Meetup Beijing | — | `L2` | `Runtime Efficiency` `Agent-Friendliness` | [blog](https://www.mindspore.cn/news/zh/2026-4-30) |
| 2026 | MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation | ICML 2026 Workshop on Compositional Learning | — | `L2` | `Runtime Efficiency` | [blog](https://openreview.net/forum?id=8EKm6SPwq7) |
| 2026 | MoE Kernel Agent：Learn–Implement–Optimize | MLSys | GEMM People Jierui Xu Yanchuan Tang Kai Luo | `L2` | `Runtime Efficiency` | [paper](https://github.com/flashinfer-ai/mlsys26-contest/blob/main/writeups/GEMM_People-MoE-Full-Agent.pdf) · [code](https://github.com/Jerry2423/MoE-Kernel-Agent) |
| 2026 | NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation | ICML 2026 DL4C | Junjie Tang; Jun Huan; Hao Zhou; Yuhao Zhang; Lin Wang | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2607.04395) · [blog](https://dl4c.github.io/papers/) |
| 2026 | Optimizing MoE Inference on AWS Trainium：Winning Entry | MLSys | + AI Infra | `L2` | `Runtime Efficiency` | [paper](https://github.com/thustorage/NKI-MOE) · [blog](https://www.tsinghua.edu.cn/info/1175/126444.htm) |
| 2026 | ParallelKernelBench: Can LLMs Write Fast Multi-GPU Kernels? | ICML 2026 DL4C | Willy Chan; Nathan Paek; Simon Guo; Simran Arora; Daniel Y. Fu | `L2` `L3` | `Evaluation` `Runtime Efficiency` | [blog](https://dl4c.github.io/papers/) · [code](https://github.com/togethercomputer/ParallelKernelBench) |
| 2026 | StitchCUDA: An Automated Multi-Agents End-to-End GPU Programing Framework with Rubric-based Agentic Reinforcement Learning | ICML | University of Minnesota Twin Cities APEX Lab | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://openreview.net/forum?id=Id4iwq3dnF) · [code](https://github.com/UMN-APEX-Lab/StitchCUDA) |
| 2026 | The Next Frontier for AI-Generated Kernels: Correctness | PAgE 2026 | Microsoft Research | `L1` `L2` `L3` | `Correctness & Reliability` | [paper](https://doi.org/10.1145/3819802.3820580) · [code](https://github.com/FStarLang/kuiper) |
| 2026 | Towards Automated Kernel Generation in the Era of LLMs | arXiv | BAAI Yang Yu | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2601.15727) |
| 2026 | Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis | ICML | Shanghai Jiao Tong University Shanghai AI Laboratory MemTensor | `L2` | `Correctness & Reliability` `Runtime Efficiency` | [paper](https://openreview.net/forum?id=ajHTru25Kd) |
| 2026 | Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation | ICML | Tsinghua University Department of Computer Science and Technology BNRist | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [paper](https://openreview.net/forum?id=s70zO5Lvvj) · [code](https://github.com/yuxuan-z19/cudanalyst) |
| 2026 | Towards Verified and AI-Driven Accelerator Programming | SSFT 2026 | Charles Hong; Sahil Bhatia; Alvin Cheung; Sophia Shao | `L2` `L3` | `Correctness & Reliability` `Runtime Efficiency` | [blog](https://ssft-sri.github.io/schedule.html) · [code](https://ssft-sri.github.io/materials/ssft26-lifting.pdf) |
| 2026 | TritonRL: Training LLMs to Think and Code Triton Without Cheating | ICML 2026 DL4C | Jiin Woo; Shaowei Zhu; Allen Nie; Zhen Jia; Yida Wang; Youngsuk Park | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2510.17891) · [blog](https://dl4c.github.io/papers/) |
| 2026 | When AI Starts Writing Systems Code | MLSys | Meta | `L2` | `Correctness & Reliability` `Runtime Efficiency` | [paper](https://www.coreauto.com/blog/when-ai-starts-writing-systems-code) · [blog](https://mlsys.org/Conferences/2026) |
| 2026 | 基于AI/Agent的NPU算子自动生成赛 | CCF Open Source Innovation Competition | CCF | `L2` `L3` | `Runtime Efficiency` `Evaluation` | [blog](https://www.mindspore.cn/activities/zh/2026-3-26) |
| 2025 | Adaptive Self-improvement Agentic System for ML Library Development | ICLR 2025 DL4C | — | `L1` `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2502.02534) · [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | Astra: A Multi-Agent System for GPU Kernel Performance Optimization | NeurIPS | Anjiang Wei et al. | `L2` | `Runtime Efficiency` | [blog](https://neurips.cc/virtual/2025/131699) |
| 2025 | Autocomp: LLM-Driven Code Optimization for Tensor Accelerators | NeurIPS 2025 ML for Systems | UC Berkeley | `L2` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=9AkW2jw3HA) · [blog](https://neurips.cc/virtual/2025/129120) |
| 2025 | CUTLASS / CuTe DSL（Agent 编程面） | Code | NVIDIA | — | `Runtime Efficiency` `Agent-Friendliness` | [code](https://github.com/NVIDIA/cutlass) |
| 2025 | GPU Kernel Scientist: An LLM-Driven Framework for Iterative Kernel Optimization | ICML | Martin Andrews; Sam Witteveen | `L2` | `Runtime Efficiency` | [blog](https://icml.cc/virtual/2025/51836) |
| 2025 | Hot Chips 2025 Tutorial 2: AI Kernel Programming | Hot Chips 2025 | Hot Chips | `L2` | `Runtime Efficiency` | [blog](https://hc2025.hotchips.org/program/) |
| 2025 | How to Build Agents to Generate Kernels for Faster LLMs (and Other Models!) | NeurIPS | Sina Rafati; Hao Li; Efthimios T. Gianitsos; Sharon Zhou | `L2` | `Runtime Efficiency` | [blog](https://neurips.cc/virtual/2025/128792) |
| 2025 | KernelBand: Steering LLM-based Kernel Optimization via Hardware-Aware Multi-Armed Bandits | ICML | HKUST SFU UT Dallas | `L2` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=d8e2jBfMpE) · [code](https://github.com/TongmingLAIC/KernelBand) |
| 2025 | KernelBench: Can LLMs Write Efficient GPU Kernels? | ICLR (also ICLR 2025 DL4C) | Stanford University; Anne Ouyang; Simon Guo; Simran Arora; Alex Zhang; William Hu; Christopher Ré | `L2` `L3` | `Evaluation` `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2502.10517) · [blog](https://iclr.cc/virtual/2025/10000476) · [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | KernelBot: The World's First Competitive GPU Programming Platform | PyTorch Conference 2025 | Mark Saroufim — Meta/GPU Mode | `L2` `L3` | `Runtime Efficiency` `Evaluation` | [blog](https://pytorchconference.sched.com/venues) |
| 2025 | KernelFalcon | Blog | Meta / PyTorch | `L1` `L2` | `Runtime Efficiency` | [blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [code](https://github.com/meta-pytorch/KernelAgent) · [blog](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) |
| 2025 | ProofWright: Towards Agentic Formal Verification of CUDA | arXiv | Georgia Tech / NVIDIA Research / Stanford University | `L1` `L2` `L3` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2511.12294) |
| 2025 | PyTorch Native Agentic Stack（Helion 等） | Blog | Meta / PyTorch | — | `Agent-Friendliness` | [blog](https://ai.meta.com/blog/introducing-pytorch-native-agentic-stack/) · [code](https://github.com/pytorch/helion) |
| 2025 | QiMeng-Attention: SOTA Attention Operator is generated by SOTA Attention Algorithm | ACL (Findings) | State Key Laboratory of Processors, Institute of Computing Technology, Chinese Academy of Sciences / Intelligent Software Research Center, Institute of Software, Chinese Academy of Sciences / University of Chinese Academy of Sciences | `L2` `L3` | `Runtime Efficiency` `Engineering Efficiency` `Task Effectiveness` | [paper](https://aclanthology.org/2025.findings-acl.446/) · [code](https://github.com/chris-chow/QiMeng-Attention) |
| 2025 | QiMeng-GEMM: Automatically Generating High-Performance Matrix Multiplication Code by Exploiting Large Language Models | AAAI | CAS ICT | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [paper](https://ojs.aaai.org/index.php/AAAI/article/view/34461) · [code](https://github.com/QiMeng-Team/QiMeng-GEMM) |
| 2025 | QiMeng-Kernel: Macro-Thinking Micro-Coding Paradigm for LLM-Based High-Performance GPU Kernel Generation | AAAI | CAS ICT | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://ojs.aaai.org/index.php/AAAI/article/view/40155) |
| 2025 | STARK: Strategic Team of Agents for Refining Kernels | ICLR | Meta Ranking AI Research / Duke University | `L2` | `Runtime Efficiency` `Correctness & Reliability` `Engineering Efficiency` | [paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/229608737599da1f292d4cf5a18c99f0-Abstract-Conference.html) |
| 2025 | SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization | NeurIPS (also NeurIPS 2025 ML for Systems) | Arya Tschand; Kesavan Ramakrishnan; Muhammad Awad; Ryan Swann; Jeffrey Ma; Keith Lowery; Ganesh Dasika; Vijay Janapa Reddi | `L2` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=a5aJi9OAr0) · [blog](https://neurips.cc/virtual/2025/129101) · [paper](https://arxiv.org/pdf/2508.20258) |
| 2025 | Unlocking Performance: Harnessing LLMs To Streamline GPU Kernel Development in PyTorch | PyTorch Conference 2025 | Sahan Paliskara — Meta/PyTorch | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [blog](https://pytorchconference.sched.com/list/descriptions) |
| 2024 | WarpDrive: An Agentic Workflow for Ninja GPU Transformations | NeurIPS | Sana Damani; Siva Kumar Sastry Hari; Mark Stephenson; Christos Kozyrakis | `L2` | `Runtime Efficiency` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |

<details>
<summary><b>MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization</b> — 4 talks</summary>

- CANN 社区及 CANNBot 介绍 ([blog](https://www.mindspore.cn/news/zh/2026-4-30))
- MindSpore AKG Meetup: intelligent operator generation and multi-agent optimization ([blog](https://www.mindspore.cn/news/zh/2026-4-30))
- 基于 Agent 的算子自动生成简介与 AKG Agent ([blog](https://www.mindspore.cn/news/zh/2026-4-30))
- 基于多智能体协同优化的高性能算子自动生成系统 ([blog](https://www.mindspore.cn/news/zh/2026-4-30))

</details>

### Compiler & Program Optimization

*Compilers, code optimization, program synthesis*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Agentic Code Optimization via Compiler-LLM Cooperation | arXiv | AWS AI / Georgia Tech | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2604.04238) |
| 2026 | Agentic Harness for Real-World Compilers | arXiv | SUSTech / ETH Zurich / Chinese University of Hong Kong | `L3` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2603.20075) · [code](https://github.com/dtcxzyw/llvm-autofix) |
| 2026 | Archer: Towards Agentic Review for Compiler Optimizations | arXiv | Chinese University of Hong Kong | `L2` `L3` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2607.01808) · [code](https://github.com/cuhk-s3/Archer) |
| 2026 | AutoPass: Evidence-Guided LLM Agents for Compiler Performance Tuning | arXiv | Shaanxi Normal University / Northwest University / University of Leeds | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2606.20373) |
| 2026 | Can Coding Agents Implement Missed Compiler Optimizations? Evaluating LLM Agents on LLVM Peephole Optimizations | arXiv | University of Waterloo | `L2` `L3` | `Correctness & Reliability` `Runtime Efficiency` `Evaluation` | [paper](https://arxiv.org/abs/2607.02684) |
| 2026 | DiffBench Meets DiffAgent: End-to-End LLM-Driven Diffusion Acceleration Code Generation | AAAI | Advanced Micro Devices Peking University Tsinghua University | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://ojs.aaai.org/index.php/AAAI/article/view/39395) |
| 2026 | ECCO: Evidence-Driven Causal Reasoning for Compiler Optimization | arXiv | ISCAS / UCAS / Hangzhou Institute for Advanced Study, UCAS | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2602.00087) · [code](https://github.com/Hanglianghong/ECCO-Evidence-Driven-Causal-Reasoning-for-Compiler-Optimization) |
| 2026 | HintPilot: LLM-based Compiler Hint Synthesis for Code Optimization | ACL (Findings) (also arXiv) | Zhejiang University / Purdue University | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2604.15041) · [code](https://github.com/ZJU-PL/hintpilot) · [paper](https://aclanthology.org/2026.findings-acl.1251/) |
| 2026 | LEGO: An LLM-Enabled Hierarchical Optimizer for Tensor Computation Graphs with Structure-Aware Search and Compositional Synthesis | ICML | UNSW Sydney University of Leeds | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [paper](https://openreview.net/forum?id=kYqJ5gGjHE) · [code](https://github.com/mmt-at/LEGO) |
| 2026 | Lifting Optimized Binaries to Canonical Compiler IR via Structure-Aware Retrieval and Iterative Verification | ACL (Long) | School of Artificial Intelligence and Computer Science, Shaanxi Normal University / College of Computer Science, Northwest University / School of Computing, University of Leeds | `L2` | `Correctness & Reliability` `Task Effectiveness` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.acl-long.527/) |
| 2026 | LiteCoOp: Lightweight Multi-LLM Shared-Tree Reasoning for Model-Serving Compiler Optimizations | arXiv | UC San Diego ACT Lab | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2602.01935) · [code](https://github.com/he-actlab/LiteCoOp) |
| 2026 | Magellan: Autonomous Discovery of Novel Compiler Optimization Heuristics with AlphaEvolve | arXiv | Google / Google DeepMind / Cornell University | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2601.21096) |
| 2026 | TIRx | Blog | Apache TVM / MLC | `L3` | `Agent-Friendliness` | [blog](https://tvm.apache.org/2026/06/22/tirx) |
| 2026 | Understanding Agent-Based Patching of Compiler Missed Optimizations | arXiv | Chinese University of Hong Kong | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2607.02370) · [code](https://github.com/cuhk-s3/understanding-generalization) |
| 2025 | Adaptive Self-improvement LLM Agentic System for ML Library Development | ICML | Stanford University Pervasive Parallelism Lab | `L2` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://proceedings.mlr.press/v267/zhang25at.html) · [code](https://github.com/zhang677/PCL-lite) |
| 2025 | Agentic Auto-Scheduling: An Experimental Study of LLM-Guided Loop Optimization | arXiv | New York University Abu Dhabi | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2511.00592) |
| 2025 | AwareCompiler: Agentic Context-Aware Compiler Optimization via a Synergistic Knowledge-Data Driven Framework | arXiv | UCAS / ISCAS / Hangzhou Institute for Advanced Study, UCAS / NTU | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2510.11759) · [code](https://github.com/LHY-24/AwareCompiler) |
| 2025 | Compiler-R1: Towards Agentic Compiler Auto-tuning with Reinforcement Learning | NeurIPS | Hangzhou Institute for Advanced Study, UCAS / ISCAS / UCAS / NTU | `L1` `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2506.15701) · [code](https://github.com/Panhaolin2001/Compiler-R1) |
| 2025 | CompilerGPT: Leveraging Large Language Models for Analyzing and Acting on Compiler Optimization Reports | arXiv | Lawrence Livermore National Laboratory | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2506.06227) · [code](https://github.com/LLNL/CompilerGPT) |
| 2025 | LLM Program Optimization via Retrieval Augmented Search | ACL (Findings) | University of Pennsylvania | `L1` | `Runtime Efficiency` `Correctness & Reliability` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.findings-acl.2092/) · [code](https://github.com/sagnikanupam/llmprogramoptimization) |
| 2025 | LOOPRAG: Enhancing Loop Transformation Optimization with Retrieval-Augmented Large Language Models | arXiv | Zhejiang University / Zhejiang Institute of Administration / Beijing Shenzhou Aerospace Software | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2512.15766) |
| 2025 | LPO: Discovering Missed Peephole Optimizations with Large Language Models | arXiv | University of Waterloo / Monash University | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2508.16125) · [code](https://github.com/uw-pluverse/lpo-artifact) |
| 2025 | QiMeng-Xpiler: Transcompiling Tensor Programs for Deep Learning Systems with a Neural-Symbolic Approach | OSDI | ICT, CAS USTC Cambricon ISCAS UCAS | `L2` | `Correctness & Reliability` `Runtime Efficiency` `Engineering Efficiency` | [paper](https://www.usenix.org/conference/osdi25/presentation/dong) · [code](https://github.com/kcxain/QiMeng-Xpiler) |
| 2025 | SuperCoder: Assembly Program Superoptimization with Large Language Models | arXiv | Stanford University / UIUC / CMU / Nanjing University | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2505.11480) · [code](https://anonymous.4open.science/r/SuperCoder/) |
| 2024 | LLM-Vectorizer: LLM-based Verified Loop Vectorizer | arXiv | Microsoft Research / University of Toronto | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2406.04693) |
| 2023 | AlphaDev | Nature | Google DeepMind | `L2` | `Runtime Efficiency` | [paper](https://www.nature.com/articles/s41586-023-06004-9) · [blog](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) · [code](https://github.com/google-deepmind/alphadev) |
| 2023 | Learning Performance-Improving Code Edits | ICLR | University of Pennsylvania / Carnegie Mellon University / Google / Google DeepMind | `L1` | `Runtime Efficiency` `Correctness & Reliability` `Engineering Efficiency` | [paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/ce65173b994cf7c925c71b482ee14a8d-Abstract-Conference.html) · [code](https://github.com/madaan/pie-perf) |

### OS & Runtime

*Linux, schedulers, eBPF, file systems, storage*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Bridging Kernel Drivers and Virtual Device Models with LLM-Powered Automation | ACL System Demonstrations | Xidian University | `L1` | `Correctness & Reliability` `Safety & Security` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.acl-demo.24/) · [code](https://github.com/Xidian-ICTT-YB/DevGen) |
| 2026 | ConfigSwarm: A Multi-Agent Framework on Versioned Kernel Configuration Graphs | WCCI 2026 | ISCAS / Hangzhou Institute for Advanced Study, UCAS / UCAS | `L2` `L3` | `Engineering Efficiency` `Correctness & Reliability` | [paper](http://linklings.s3.amazonaws.com/organizations/WCCI/wcci2026/submissions/stype114/AJBqL-ijcnn_pap4520s2.pdf) |
| 2026 | DrivingAgent: Design and Scheduling Agents for Autonomous Driving Systems | arXiv | Peking University / University of California, Merced | `L2` `L3` | `Runtime Efficiency` `Safety & Security` | [paper](https://arxiv.org/abs/2606.12236) |
| 2026 | KADC 2026 | KADC 2026 | — | `L2` `L3` `L4` | `Correctness & Reliability` `Engineering Efficiency` `Runtime Efficiency` `Agent-Friendliness` | [blog](https://www.mindspore.cn/news/zh/2026-5-26) · [blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html) |
| 2026 | kAgent: An execution-guided crash resolution agent for the Linux kernel | ICML 2026 DL4C | Alex Mathai; Chenxi Huang; Suwei Ma; Jihwan Kim; Hailie Mitchell; Aleksandr Nogikh; Petros Maniatis; Franjo Ivančić; Junfeng Yang; Baishakhi Ray | `L2` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2504.20412) · [blog](https://dl4c.github.io/papers/) |
| 2026 | KBootRepair: Automated LLM Guided Repair of Linux Kernel Boot Failures | Thesis | University of Central Florida | `L2` `L3` | `Correctness & Reliability` | [paper](https://stars.library.ucf.edu/hut2024/502/) |
| 2026 | QiMeng-PerceptOS: Semantic-Aware Kernel Optimization for OS-Intensive Workloads via Hardware-Software Alignment | OpenReview | ICT CAS / UCAS / Hangzhou Institute for Advanced Study, UCAS / ISCAS | `L2` `L3` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=aKN6UpjSnc) · [code](https://github.com/xuewuyinhe/QiMeng-PerceptOS) |
| 2026 | Sharpen the Spec, Cut the Code: A Case for Generative File System with SYSSPEC | FAST | SJTU | `L4` | `Agent-Friendliness` `Engineering Efficiency` `Correctness & Reliability` | [paper](https://www.usenix.org/conference/fast26/presentation/liu-qingyuan) · [blog](https://llmnativeos.github.io/specfs/) · [code](https://github.com/LLMNativeOS/specfs-ae) |
| 2026 | SMARTTalk: Teaching SMART Logs to Talk to LLMs | OSDI | Florida International University Argonne National Laboratory | `L2` `L3` | `Correctness & Reliability` `Agent-Friendliness` | [paper](https://www.usenix.org/conference/osdi26/presentation/akewar) |
| 2026 | Systems in the Age of AI / openEuler AgentOS: Practices of Intelligent Fault Diagnosis and Tuning | EuroSys | openEuler Summit | `L2` `L4` | `Correctness & Reliability` `Runtime Efficiency` `Agent-Friendliness` | [blog](https://2026.eurosys.org/workshops.html) · [code](https://sir-lab.github.io/Ecosystem/conference-activities/eurosys2026/tutorial/) |
| 2026 | Taming System Complexity: Demystifying Software Engineering Agents in Diagnosing Linux Kernel Faults | ACL (Long) | Fudan University / Nanyang Technological University | `L2` | `Correctness & Reliability` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.acl-long.862/) · [code](https://github.com/FudanSELab/LinuxFLBench) |
| 2026 | TuneAgent: Agentic Operating System Kernel Tuning with Reinforcement Learning | KDD | ISCAS / UCAS / NTU | `L1` `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2508.12551) · [code](https://github.com/LHY-24/TuneAgent) |
| 2026 | TuxBot: Semantic-Aware Online OS Tuning with Large Language Models | arXiv | Columbia University / IBM Research | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2605.15026) · [code](https://github.com/Columbia-DAP-Lab/TuxBot) |
| 2025 | ACM SIGCOMM 2025 Workshop on eBPF and Kernel Extensions (eBPF 25) | SIGCOMM | — | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://dblp.org/db/conf/ebpf/ebpf2025.html) · [blog](https://conferences.sigcomm.org/sigcomm/2025/workshop/) |
| 2025 | An Expert in Residence: LLM Agents for Always-On Operating System Tuning | NeurIPS 2025 ML for Systems (also arXiv) | Columbia University / IBM Research | `L2` `L3` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://openreview.net/forum?id=7dhlgPp8ni) · [blog](https://neurips.cc/virtual/2025/129122) · [paper](https://arxiv.org/abs/2506.02153) |
| 2025 | From Imperative to Declarative: Towards LLM-friendly OS Interfaces for Boosted Computer-Use Agents | EuroSys | ISCAS UCAS SJTU | `L3` | `Agent-Friendliness` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2510.04607) · [blog](https://os-for-agent.github.io/) · [code](https://github.com/dmi-interface/DMI) |
| 2025 | SimpleBPF: Offloading the Tedious Task of Writing eBPF Programs | SIGCOMM 2025 eBPF Workshop | — | `L2` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://doi.org/10.1145/3748355.3748369) · [blog](https://dblp.org/db/conf/ebpf/ebpf2025.html) |
| 2025 | STELLAR: Storage Tuning Engine Leveraging LLM Autonomous Reasoning for High Performance Parallel File Systems | SC | University of Delaware Argonne National Laboratory | `L2` | `Runtime Efficiency` `Agent-Friendliness` | [paper](https://doi.org/10.1145/3712285.3759887) · [code](https://zenodo.org/records/15882572) |
| 2025 | Towards Agentic OS: An LLM Agent Framework for Linux Schedulers | NeurIPS 2025 ML for Systems (also arXiv) | UC Santa Cruz / University of Connecticut / ShanghaiTech University | `L2` `L3` | `Runtime Efficiency` | [blog](https://neurips.cc/virtual/2025/workshop/109537) · [paper](https://arxiv.org/abs/2509.01245) · [code](https://github.com/eunomia-bpf/schedcp) |
| 2024 | ACM SIGCOMM 2024 Workshop on eBPF and Kernel Extensions (eBPF 24) | SIGCOMM | — | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://dblp.org/db/conf/ebpf/ebpf2024.html) · [blog](https://conferences.sigcomm.org/sigcomm/2024/workshop/) |
| 2024 | AutoOS: Make Your OS More Powerful by Exploiting Large Language Models | ICML (also arXiv) | ICT CAS / UCAS / ISCAS | `L2` `L3` | `Runtime Efficiency` `Task Effectiveness` | [paper](https://arxiv.org/abs/2303.03378) · [code](https://github.com/QiMeng-IPRC/AutoOS) |
| 2024 | Integrating Artificial Intelligence into Operating Systems: A Survey on Techniques, Applications, and Future Directions | arXiv | Yifan Zhang Xinkui Zhao | `L2` | `Engineering Efficiency` `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2407.14567) |
| 2024 | KGent: Kernel Extensions Large Language Model Agent | HotNets (also SIGCOMM 2024 eBPF Workshop) | Yusheng Zheng et al. | `L2` `L3` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://doi.org/10.1145/3672197.3673434) · [blog](https://dblp.org/db/conf/ebpf/ebpf2024.html) · [code](https://github.com/eunomia-bpf/KEN) |

<details>
<summary><b>KADC 2026</b> — 3 talks</summary>

- AI时代，银河麒麟服务器操作系统的探索实践 ([blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html))
- AKG 图算融合组件，使能昇腾大模型图模式加速 ([blog](https://www.mindspore.cn/news/zh/2026-5-26))
- 根技术探索，引领科技前沿——Agentic AI负载下智能底座重塑 ([blog](https://www.openeuler.org/zh/news/20260525-KADC%202026/20260526-KADC%202026.html))

</details>

### Database & Data Systems

*Databases, data warehouses, graph/data systems*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 3rd International Workshop on Data Management Opportunities in Bringing Agents with Graph Data (Agents+Graphs) | VLDB | — | `L2` `L3` | `Agent-Friendliness` `Runtime Efficiency` | [blog](https://vldb.org/2026/workshops.html) · [code](https://seucoin.github.io/workshop/ag2026/) |
| 2026 | Bespoke OLAP | Tech Report | UCB Sky | `L2` `L4` | `Runtime Efficiency` | [blog](https://ucbskyadrs.github.io/blog/bespoke-olap/) |
| 2026 | LLM + Database Tuning Advisor | arXiv | Microsoft | `L2` | `Runtime Efficiency` | [paper](https://arxiv.org/html/2603.09181v1) |
| 2026 | Workshop on Systems for Data-centric Agents with Human-in-the-loop (DASHSys) | VLDB | — | `L3` | `Agent-Friendliness` | [blog](https://vldb.org/2026/workshops.html) · [code](https://dashsys-workshop-vldb.github.io/) |
| 2025 | A Survey of Data Agents: Emerging Paradigm or Overstated Hype? | arXiv | Yizhang Zhu Yuyu Luo; Nan Tang | `L1` `L2` | `Engineering Efficiency` | [paper](https://arxiv.org/abs/2510.23587) |
| 2025 | A Survey of LLM × DATA | arXiv | AI | `L2` `L3` | `Engineering Efficiency` `Runtime Efficiency` | [paper](https://arxiv.org/abs/2505.18458) |
| 2025 | LLM/Agent-as-Data-Analyst: A Survey | arXiv | + / / MIT CSAIL / AI Lab | `L2` `L3` | `Engineering Efficiency` | [paper](https://arxiv.org/abs/2509.23988) |
| 2025 | Toward Real-World Table Agents: Capabilities, Workflows, and Design Principles for LLM-based Table Intelligence | arXiv | — | `L2` `L3` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2507.10281) |

### Networking

*Network management, diagnosis, 5G/6G, SDN, optical*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Agentic AI for 5G/6G Networks: A Tutorial and Survey | arXiv | EURECOM | `L2` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2607.16066) |
| 2026 | AgenticOps in Practice: Turn Intent into Action with Agentic Workflows | Cisco Live US 2026 | Cisco | `L2` | `Engineering Efficiency` | [blog](https://blogs.cisco.com/networking/cisco-live-2026-las-vegas-explore-ai-and-automation-across-the-network) |
| 2026 | Cisco Live EMEA 2026 | Cisco Live EMEA 2026 | — | `L2` `L3` | `Engineering Efficiency` `Agent-Friendliness` `Correctness & Reliability` | [paper](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-1437.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-3822.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/CISCOU-1368.pdf) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/DEVNET-3481.pdf) |
| 2026 | EYWA: Automating Model Based Testing using LLMs | NSDI | UCLA Microsoft Research | `L2` | `Correctness & Reliability` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2312.06875) · [code](https://github.com/microsoft/Model_Based_Testing_Using_LLMs) |
| 2026 | First International Workshop on Agentic and Decentralized Coordination for Softwarized Networks | ADeCoS 2026 | — | `L2` `L3` | `Engineering Efficiency` `Task Effectiveness` | [blog](https://adecos-netsoft.com/) |
| 2026 | From Prompt to Provisioning: Mastering Natural Language Network Automation | Cisco Live US 2026 | Cisco | `L2` `L3` | `Engineering Efficiency` | [blog](https://blogs.cisco.com/networking/cisco-live-2026-las-vegas-explore-ai-and-automation-across-the-network) |
| 2026 | IteRate: Autonomous AI Synthesis of In-Kernel eBPF Wi-Fi Rate Control Algorithms | arXiv | MIT CSAIL | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2605.02542) |
| 2026 | The 3rd Workshop on Networks for AI Computing | SIGCOMM | Danyang Zhuo and committee; Alan Liu; Maria Apostolaki | `L2` | `Correctness & Reliability` `Runtime Efficiency` | [blog](https://conferences.sigcomm.org/sigcomm/2026/naic/) |
| 2025 | AI Reasoning for Wireless Communications and Networking: A Survey and Perspectives | arXiv | — | `L1` `L2` | `Engineering Efficiency` `Runtime Efficiency` | [paper](https://arxiv.org/abs/2509.09193) |
| 2025 | ALLSTaR: Automated LLM-Driven Scheduler Generation and Testing for Intent-Based RAN | arXiv | Northeastern University Institute for the Wireless Internet of Things | `L2` `L3` | `Runtime Efficiency` `Task Effectiveness` | [paper](https://arxiv.org/abs/2505.18389) |
| 2025 | Intent-Driven Network Management with Multi-Agent LLMs: The Confucius Framework | SIGCOMM | Meta Johns Hopkins University Harvard University Stony Brook University | `L2` `L3` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://doi.org/10.1145/3718958.3750537) |
| 2025 | NetKeeper: Enhancing Network Resilience with Autonomous Network Configuration Update on Traffic Patterns and Anomalies | ATC | Beijing University of Posts and Telecommunications Huawei | `L2` | `Correctness & Reliability` `Runtime Efficiency` | [paper](https://www.usenix.org/conference/atc25/presentation/wan) |
| 2024 | NetAssistant: Dialogue Based Network Diagnosis in Data Center Networks | NSDI | ByteDance | `L2` | `Engineering Efficiency` `Correctness & Reliability` | [paper](https://www.usenix.org/conference/nsdi24/presentation/wang-haopei) |

<details>
<summary><b>Cisco Live EMEA 2026</b> — 6 talks</summary>

- AI Client Insights: Unifying Cisco Catalyst Center and Meraki with Agentic AI ([paper](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/DEVNET-3481.pdf))
- AI Your Way: Building AIOps Agents ([blog](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide))
- Agentic AI Your Way: Build Your Network Automation MCP Servers ([blog](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide))
- GenAI Your Way: Reimagine Network Troubleshooting ([paper](https://blogs.cisco.com/developer/cisco-live-emea-2026-developer-guide) · [blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-3822.pdf))
- Get Your Time Back: Using Agentic AI Ops in Your Network ([blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKOPS-1437.pdf))
- No-Code Network Automation: Instantly Respond to Network Events with Cisco Agentic Workflows ([blog](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/CISCOU-1368.pdf))

</details>

<details>
<summary><b>First International Workshop on Agentic and Decentralized Coordination for Softwarized Networks</b> — 6 talks</summary>

- A GenAI-Driven Multi-Agent Framework for Explainable Intent-Based Slice Recommendation ([blog](https://adecos-netsoft.com/))
- Agentic AI for Networks: Architectures, Challenges, and Research Frontiers ([blog](https://adecos-netsoft.com/))
- Edgent: Towards an Agentic AI Framework for eBPF-based Service Deployment and Orchestration at the Edge ([blog](https://adecos-netsoft.com/))
- First International Workshop on Agentic and Decentralized Coordination for Softwarized Networks ([blog](https://adecos-netsoft.com/))
- IntentNEF: LLM-Driven Natural Language Automation of 5G Network Exposure ([blog](https://adecos-netsoft.com/))
- LLM-Assisted Design and Analytics of Next-Generation Optical Transport Networks ([blog](https://adecos-netsoft.com/))

</details>

### Cloud & Cluster Operations

*Cloud ops, Kubernetes, cluster scheduling, AIOps*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 7th Cloud Intelligence / AIOps Workshop | ASPLOS | — | `L2` `L3` `L4` | `Correctness & Reliability` `Engineering Efficiency` `Agent-Friendliness` | [blog](https://cloudintelligenceworkshop.org/program.html) |
| 2026 | Agentic CPU-GPU Scheduling for Heterogeneous AI Workloads | arXiv | Brown University | `L2` `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2607.22242) |
| 2026 | Cloud Engineer's AI Toolkit: Agents & GKE | Google Cloud Developer Workshops | Google Cloud developer advocates | `L2` `L3` | `Engineering Efficiency` | [blog](https://cloud.google.com/blog/topics/developers-practitioners/cloud-engineers-ai-toolkit-sign-up-now-for-a-developer-workshop-near-you) |
| 2026 | Developing AI Agents for IT Automation Tasks with ITBench | AAAI 2026 Tutorial and Lab Forum | IBM Research ITBench team | `L2` `L3` | `Evaluation` `Correctness & Reliability` | [blog](https://aaai.org/conference/aaai/aaai-26/tutorial-and-lab-forum/) · [code](https://github.com/itbench-hub/ITBench-Tutorials) |
| 2026 | LLM4Log: A Systematic Review of Large Language Model-based Log Analysis | arXiv | Concordia University, Zeyang Ma Tse-Hsun Chen | `L2` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2604.16359) |
| 2026 | Murakkab: Resource-Efficient Agentic Workflow Orchestration in Cloud Platforms | OSDI | MIT Microsoft Azure Research | `L3` `L4` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2508.18298) |
| 2026 | Why Do AI Agents Systematically Fail at Cloud Root Cause Analysis? | ASPLOS | Taeyoon Kim; Woohyeok Park; Hoyeong Yun; Kyungyong Lee | `L2` | `Evaluation` `Correctness & Reliability` | [blog](https://cloudintelligenceworkshop.org/program.html) |
| 2025 | AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery | arXiv | Google DeepMind | `L1` `L2` `L4` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2506.13131) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) · [code](https://github.com/google-deepmind/alphaevolve_results) |
| 2025 | An open platform for AI-driven systems research on cloud system management (ITBench Tutorial) | SOSP | IBM Research ITBench team | `L2` `L3` | `Evaluation` `Correctness & Reliability` | [blog](https://sigops.org/s/conferences/sosp/2025/workshops.html) · [code](https://github.com/itbench-hub/ITBench) |
| 2025 | Beyond ChatOps: Agentic AI in Kubernetes—What Works; What Breaks; and What is Next | KubeCon + CloudNativeCon NA 2025 | — | `L2` | `Engineering Efficiency` | [blog](https://kccncna2025.sched.com/event/27Ff5/) |
| 2025 | Let the Barbarians In: How AI Can Accelerate Systems Performance Research | arXiv | University of California, Berkeley | `L2` `L4` | `Runtime Efficiency` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2512.14806) |
| 2025 | Move beyond reactive: Transform cloud ops with AWS DevOps Agent (COP362) | AWS re:Invent 2025 | AWS | `L2` | `Correctness & Reliability` `Engineering Efficiency` | [blog](https://www.youtube.com/watch?v=JajBEYle67I) |
| 2025 | NVIDIA GTC 2025 | NVIDIA GTC 2025 | — | `L2` `L3` | `Agent-Friendliness` `Engineering Efficiency` `Runtime Efficiency` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-S72294/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-dlit72350/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-exs74250/) |
| 2025 | Sustainable Control of Geo-Distributed Datacenters by Distilling Numerical Experts into Adaptive LLM Agents | NeurIPS 2025 ML for Systems | Antonio Guillen-Perez; Ashwin Ramesh Babu; Sahand Ghorbanpour; Avisek Naug; Vineet Gundecha; Sifat Abdullah; Ricardo Luna Gutierrez; Soumyendu Sarkar | `L2` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=yvikkn0OD3) · [blog](https://neurips.cc/virtual/2025/129088) |
| 2025 | Vulcan: Instance-specialized, Verifiable Systems Heuristics Through LLM-driven Search | arXiv | University of Texas at Austin | `L2` `L4` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2512.25065) |
| 2025 | Your Kubernetes Playbook at Your Fingertips: Advanced Troubleshooting With MCP; RAG; and K8sgpt | KubeCon + CloudNativeCon NA 2025 | k8sgpt | `L2` `L3` | `Correctness & Reliability` `Agent-Friendliness` | [blog](https://kccncna2025.sched.com/event/27FZ8/) |
| 2024 | Navigating Generative AI Challenges and Harnessing Potential: Insights from NVIDIA's Enterprise Deployments | NVIDIA GTC 2024 | Rama Akkiraju — NVIDIA; Ashwin Jha | `L2` | `Engineering Efficiency` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc24-s61414/) |

<details>
<summary><b>7th Cloud Intelligence / AIOps Workshop</b> — 6 talks</summary>

- 7th Cloud Intelligence / AIOps Workshop ([blog](https://cloudintelligenceworkshop.org/program.html))
- Cloud and AIOps: A Match Made in Heaven ([blog](https://cloudintelligenceworkshop.org/program.html))
- DAGR: Agentic RCA for Internet-Scale Services ([paper](https://cloudintelligenceworkshop.org/papers/aiops26-Sinha.pdf) · [blog](https://cloudintelligenceworkshop.org/program.html))
- Putting the AI in AIOps: From Artificial Intelligence to Actionable Insights ([blog](https://cloudintelligenceworkshop.org/program.html))
- The Future of Cloud Operations: Building Agent-Operable Infrastructure for Actionable AIOps ([blog](https://cloudintelligenceworkshop.org/program.html))
- Towards AI-Centric Cloud Platforms: Infusing AI into Azure Management and Operations ([blog](https://cloudintelligenceworkshop.org/program.html))

</details>

<details>
<summary><b>NVIDIA GTC 2025</b> — 3 talks</summary>

- Agentic Cloud: Using Agents to Build Tomorrow’s Cloud ([blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-exs74250/))
- Automate 5G Network Configurations With NVIDIA AI LLM Agents and Kinetica Accelerated Database ([blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-dlit72350/))
- Multi-Modality and Multi-AI Agents for Hardware Design ([blog](https://www.nvidia.com/en-us/on-demand/session/gtc25-S72294/))

</details>

### LLM Serving, Training & Agent Infra

*Inference serving, distributed training, ML platforms, agent runtimes*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Agentix: An Efficient Serving Engine for LLM Agents as General Programs | NSDI | UC Berkeley Google DeepMind Shanghai Jiao Tong University | `L4` | `Runtime Efficiency` | [paper](https://www.usenix.org/conference/nsdi26/presentation/luo) |
| 2026 | AVA: Towards Agentic Video Analytics with Vision Language Models | NSDI | Zhejiang University Microsoft Research Tsinghua University | `L1` | `Task Effectiveness` | [paper](https://arxiv.org/abs/2505.00254) · [code](https://github.com/I-ESC/Project-Ava) |
| 2026 | Cortex: Achieving Low-Latency, Cost-Efficient Remote Data Access For LLM via Semantic-Aware Knowledge Caching | NSDI | National University of Singapore USTC University of Toronto Sea AI Lab | `L4` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://www.usenix.org/conference/nsdi26/presentation/ruan-cortex) |
| 2026 | DroidSpeak: KV Cache Sharing Across Fine-tuned Model Variants | NSDI | University of Chicago Microsoft | `L4` | `Runtime Efficiency` | [paper](https://www.usenix.org/conference/nsdi26/presentation/liu-yuhan) |
| 2026 | H-MAS: Hierarchical Multi-Agent Scheduling for Multi-Tenant LLM Serving | ACL (Findings) | Beijing Normal University / Inspur / Southeast University / Qilu University of Technology | `L2` `L3` `L4` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://aclanthology.org/2026.findings-acl.1946/) |
| 2026 | Harness Engineering | Blog | OpenAI | `L1` `L3` | `Agent-Friendliness` `Engineering Efficiency` | [blog](https://lilianweng.github.io/posts/2026-07-04-harness/) · [blog](https://openai.com/index/harness-engineering/) |
| 2026 | JITServe: SLO-aware LLM Serving with Imprecise Request Information | NSDI | UIUC Google Cisco Research | `L4` | `Runtime Efficiency` | [paper](https://www.usenix.org/conference/nsdi26/presentation/zhang-wei) · [code](https://github.com/UIUC-MLSys/JITServe) |
| 2026 | Lithos Engine | Blog | LithosAI (CMU) | `L4` | `Runtime Efficiency` | [blog](https://www.lithosai.com/blog/need-for-speed-in-agentic-inference) |
| 2026 | Motus | Blog | LithosAI (CMU) | `L3` `L4` | `Runtime Efficiency` `Agent-Friendliness` | [blog](https://docs.motus.lithosai.com/) · [code](https://github.com/lithos-ai/motus) |
| 2026 | On Time, Within Budget: Constraint-Driven Online Resource Allocation for Agentic Workflows | arXiv | Beijing Institute of Technology / Xiaohongshu | `L2` `L3` | `Runtime Efficiency` `Task Effectiveness` | [paper](https://arxiv.org/abs/2605.06110) · [code](https://github.com/WangXinglin/MCPP) |
| 2026 | pith-train | Blog | MLC; Tianqi Chen | `L3` `L4` | `Runtime Efficiency` `Agent-Friendliness` | [blog](https://blog.mlc.ai/2026/06/01/pithtrain-compact-agent-native-moe-training-system) · [code](https://github.com/mlc-ai/pith-train) |
| 2026 | ROLLART: Disaggregated Multi-Task Agentic RL Training at Scale | OSDI | HKUST Alibaba Group Tongyi Lab | `L4` | `Runtime Efficiency` | [paper](https://www.usenix.org/conference/osdi26/presentation/gao) · [code](https://github.com/alibaba/ROLL) |
| 2026 | Sol Video Inference Engine（Sana/Sol-Engine） | arXiv | NVIDIA Research | `L2` `L3` | `Runtime Efficiency` `Agent-Friendliness` | [paper](https://arxiv.org/abs/2606.23743) · [blog](https://nvlabs.github.io/Sana/Sol-Engine/) · [code](https://github.com/NVlabs/Sana/tree/sol-engine) |
| 2026 | SwarmX | arXiv | Tencent + U. Edinburgh | `L4` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://arxiv.org/pdf/2606.21401) |
| 2026 | TensorRT LLM AutoDeploy | Blog | NVIDIA | — | `Runtime Efficiency` | [blog](https://developer.nvidia.cn/blog/automating-inference-optimizations-with-nvidia-tensorrt-llm-autodeploy) · [code](https://github.com/NVIDIA/TensorRT-LLM/tree/main/examples/auto_deploy) |
| 2026 | Timely Machine: Awareness of Time Makes Test-Time Scaling Agentic | ACL | Shanghai AI Laboratory / Fudan University / CUHK / Tongji University | `L2` `L3` | `Task Effectiveness` `Runtime Efficiency` | [paper](https://aclanthology.org/2026.acl-long.211/) |
| 2026 | Token涌现，万物生长：无问芯穹AI基础设施论坛 | WAIC 2026 | Infinigence-AI | `L4` | `Agent-Friendliness` | [blog](https://www.infinigence-ai.com/2026waic/6.html) |
| 2026 | Towards Execution-Grounded Automated AI Research | arXiv | Stanford University | `L2` `L3` | `Engineering Efficiency` | [paper](https://arxiv.org/abs/2601.14525) · [code](https://github.com/NoviScl/Automated-AI-Researcher) |
| 2026 | TREX: Automating LLM Fine-tuning via Agent-Driven Tree-based Exploration | arXiv | Shanghai AI Laboratory / Fudan University | `L2` `L3` | `Task Effectiveness` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2604.14116) · [code](https://github.com/trex-project) |
| 2026 | VibeServe: Can AI Agents Build Bespoke LLM Serving Systems? | ICML 2026 DL4C (also arXiv) | Keisuke Kamahori; Shihang Li; Simon Peter; Baris Kasikci | `L2` `L4` | `Runtime Efficiency` `Agent-Friendliness` `Evaluation` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2605.06068) · [blog](https://dl4c.github.io/papers/) · [code](https://github.com/vibe-serve) · [paper](https://arxiv.org/pdf/2605.06068) · [blog](https://syfi.cs.washington.edu/blog/2026-05-12-introducing-vibeserve/) · [code](https://github.com/uw-syfi/vibesys) |
| 2026 | 循环工程 Loop Stack | Tech Report | — | `L3` `L4` | `Agent-Friendliness` `Engineering Efficiency` | [blog](https://zhuanlan.zhihu.com/p/2049168086079747996) |
| 2025 | Agent Lightning | Blog | Microsoft Research | `L1` | `Runtime Efficiency` `Task Effectiveness` | [blog](https://www.microsoft.com/en-us/research/project/agent-lightning/) · [code](https://github.com/microsoft/agent-lightning) |
| 2025 | AgentTTS: Large Language Model Agent for Test-time Compute-optimal Scaling Strategy in Complex Tasks | NeurIPS | Pennsylvania State University / Amazon | `L2` `L3` | `Task Effectiveness` `Runtime Efficiency` | [paper](https://arxiv.org/abs/2508.00890) · [code](https://github.com/FairyFali/AgentTTS) |
| 2025 | An AI stack: from scaling AI workloads to evaluating LLMs | MLSys | Ion Stoica — UC Berkeley | `L2` | `Runtime Efficiency` | [blog](https://mlsys.org/virtual/2025/day/5/13) |
| 2025 | ASAP: an Agentic Solution to Auto-optimize Performance of Large-Scale LLM Training | NeurIPS 2025 ML for Systems | Yuran Ding; Xinwei Chen; Xiaofan Zhang; Zongwei Zhou | `L2` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=n0JqgyQhtR) · [blog](https://neurips.cc/virtual/2025/129091) |
| 2025 | ES-FoMo III: 3rd Workshop on Efficient Systems for Foundation Models | ICML | — | `L4` | `Runtime Efficiency` | [blog](https://icml.cc/virtual/2025/workshop/39969) |
| 2025 | Extreme PyTorch: Inside the Most Demanding ML Workloads—and the Open Challenges in Building AI Agents to Democratize Them | MLSys | Soumith Chintala | `L2` | `Runtime Efficiency` `Agent-Friendliness` | [blog](https://mlsys.org/virtual/2025/invited-talk/2886) |
| 2025 | Glia: A Human-Inspired AI for Automated Systems Design and Optimization | arXiv | MIT CSAIL | `L2` `L3` `L4` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2510.27176) |
| 2025 | Language Modeling by Language Models | NeurIPS | Dartmouth College / Allen Institute for AI | `L2` `L3` | `Task Effectiveness` | [paper](https://arxiv.org/abs/2506.20249) · [code](https://github.com/allenai/genesys) |
| 2025 | SkyRL | GitHub | UCB Sky | `L1` | `Task Effectiveness` | [code](https://github.com/NovaSky-AI/SkyRL) |
| 2025 | The OpenHands Software Agent SDK: A Composable and Extensible Foundation for Production Agents | MLSys | OpenHands affiliation | `L3` | `Agent-Friendliness` `Correctness & Reliability` | [paper](https://arxiv.org/abs/2511.03690) · [blog](https://docs.openhands.dev/sdk) · [code](https://github.com/OpenHands/software-agent-sdk) |
| 2024 | A Match Made in Silicon: The Co-Evolution of Systems and AI (NeurIPS 2024 Keynote) | NeurIPS | Lidong Zhou (Microsoft Research) | `L2` `L4` | `Runtime Efficiency` | [paper](https://www.microsoft.com/en-us/research/podcast/neurips-2024-the-co-evolution-of-ai-and-systems-with-lidong-zhou/) · [blog](https://neurips.cc/virtual/2024/invited-talk/101132) |
| 2024 | Parrot: Efficient Serving of LLM-based Applications with Semantic Variable | OSDI | Shanghai Jiao Tong University Microsoft Research | `L3` `L4` | `Runtime Efficiency` `Agent-Friendliness` | [paper](https://www.usenix.org/conference/osdi24/presentation/lin-chaofan) · [code](https://github.com/microsoft/ParrotServe) |

### Hardware & Chip Design

*EDA, RTL, architecture, accelerators, HW/SW co-design*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | ArchEval: Measuring AI Agents as Computer Architects | ISCA | Chenyu Wang et al. (Harvard and collaborators) | `L2` `L3` | `Evaluation` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Architecture 2.0: Workshop and Tutorial on Agentic AI for Computing System Design | IISWC 2026 | — | `L2` `L3` `L4` | `Agent-Friendliness` `Engineering Efficiency` | [blog](https://iiswc.org/iiswc2026/program.html) |
| 2026 | ASPLOS 26 Arch 2 Workshop | ASPLOS | — | `L2` | `Engineering Efficiency` `Correctness & Reliability` `Evaluation` `Runtime Efficiency` | [blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/) |
| 2026 | Benchmarking Agentic HLS Design Tasks With HLS-Eval | ISCA 2026 Architecture 2.0 | — | `L2` `L3` | `Correctness & Reliability` `Evaluation` | [paper](https://arxiv.org/abs/2504.12268) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Bi-Directional Synergy: A Tutorial on Hardware Design for Agentic AI and Agentic AI for Hardware Design | ASP-DAC | Chaojian Li (HKUST) / Zhongzhi Yu (NVIDIA Research) / Zhiyao Xie (HKUST) | `L2` `L4` | `Runtime Efficiency` `Agent-Friendliness` | [paper](https://www.aspdac.com/aspdac2026/archive/pdf/T4.pdf) · [blog](https://www.aspdac.com/aspdac2026/tutorial/) |
| 2026 | Evidence-Driven LLM Agent for C-to-Synthesizable-C Conversion and Verification | arXiv | Shenzhen Belon Technology | `L1` `L2` `L3` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2606.28409) |
| 2026 | Fail2Bench: Turning RTL Agent Failures into a Self-Curating Benchmark | ISCA 2026 Architecture 2.0 | — | `L2` `L3` | `Evaluation` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | From Vibe Coding to Silicon: Engineering Agentic Systems for Hardware Design | DAC | — | `L2` | `Engineering Efficiency` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=TUT102&sess=sess193) |
| 2026 | GREAT (gen-AI Red-Team Evaluation of Microelectronics Assurance and Trust) | DAC | — | `L2` | `Safety & Security` `Evaluation` | [blog](https://63dac.conference-program.com/?post_type=page&p=16&id=WKSHP104&sess=sess198) |
| 2026 | Hands-On with CHIA at MICRO 2026 | MICRO | UC Berkeley CHIA team | `L2` `L3` `L4` | `Agent-Friendliness` `Engineering Efficiency` | [paper](https://chialoops.ai/blog/chia-micro-2026-tutorial/) · [blog](https://microarch.org/micro59/submit/workshops.php) |
| 2026 | ICLAD-DAC 2026 GenAI Chip Hackathon | DAC | ICLAD | `L2` `L3` | `Evaluation` | [blog](https://iclad.ai/hackathon) |
| 2026 | Intelligent Chip Design with Agentic AI EDA | ASP-DAC | James Gu (Cadence) | `L2` | `Engineering Efficiency` | [blog](https://www.aspdac.com/aspdac2026/program/program-abstract.html) |
| 2026 | Large Language Models for Secure Hardware Design: A Survey | arXiv | NYU Tandon | `L2` | `Safety & Security` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2605.10807) |
| 2026 | NVIDIA GTC 2026 | NVIDIA GTC 2026 | — | `L2` `L4` | `Runtime Efficiency` `Engineering Efficiency` `Agent-Friendliness` `Correctness & Reliability` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/) · [blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/) |
| 2026 | QuArch and ArchEval: Datasets and Characterization of AI Agents as Computer Architects | IISWC 2026 | Chenyu Wang et al. (Harvard and collaborators) | `L2` `L3` | `Evaluation` | [paper](https://arxiv.org/abs/2607.03601) · [blog](https://iiswc.org/iiswc2026/program.html) |
| 2026 | Secure and Private System Design for Generative & Agentic AI | DAC | SPGAI Workshop | `L3` `L4` | `Safety & Security` `Agent-Friendliness` | [blog](https://www.qlou.org/SPGAI/) |
| 2026 | Toward Autonomous Chip Design: From Foundation Models to Agentic EDA | ASP-DAC | HKUST | `L2` | `Engineering Efficiency` `Agent-Friendliness` | [blog](https://www.aspdac.com/aspdac2026/program/program-abstract.html) |
| 2025 | LLM-Box: An Agentic Framework for Guided Black-Box Optimization in Mapping LLMs onto Specialized Hardware Accelerators | NeurIPS 2025 ML for Systems | Sujay Pandit; Akanksha Jain; Rami Cohen; Zhijie Deng; Sagar Karandikar; Sagi Perel; Anand Raghunathan; Parthasarathy Ranganathan | `L2` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=W2htGuo9de) · [blog](https://neurips.cc/virtual/2025/129104) |
| 2025 | The Dawn of Agentic EDA: A Survey of Autonomous Digital Chip Design | arXiv | — | `L2` `L4` | `Engineering Efficiency` `Correctness & Reliability` `Safety & Security` | [paper](https://arxiv.org/abs/2512.23189) |
| 2024 | A New Era of AI-Driven Electronic Design Automation on Accelerated Computing | NVIDIA GTC 2024 | Paul Cunningham — Cadence | `L2` | `Runtime Efficiency` `Engineering Efficiency` | [blog](https://www.nvidia.com/en-us/on-demand/session/gtc24-s62846/) |
| 2024 | GREAT: Gen-AI Research in Electronic Design, Automation, and Test | DAC | — | `L2` | `Engineering Efficiency` `Correctness & Reliability` | [blog](https://61dac.conference-program.com/?post_type=page&p=11&id=WKSHP103&sess=sess209) |

<details>
<summary><b>ASPLOS 26 Arch 2 Workshop</b> — 6 talks</summary>

- A Multi-Agent-Assisted SoC Generation Methodology Leveraging Open-Source Hardware ([blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/))
- AC Loop: An LLM-Based End-to-End Auto Calibration Framework ([blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/))
- ArchAgent: Towards Agentic Architecture Discovery ([blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/))
- Cloning the Unshareable: Agentic AI for Synthesizing Open, Production-Faithful Datacenter Benchmarks ([blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/))
- EggMind: LLM-Driven Two-Dimensional Intelligence for Scalable Equality Saturation ([blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/))
- LLM-Augmented FPGA Timing Closure: Toward Intelligent Static Timing Analysis Agents ([blog](https://harvard-edge.github.io/asplos-26-arch-2-workshop/))

</details>

<details>
<summary><b>NVIDIA GTC 2026</b> — 8 talks</summary>

- AI Coding for the GPU: Build a Coding Agent to Help GPU Developers Write Speed-of-Light Code ([blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81831/))
- Accelerating Industrial Engineering: From Product Design to Manufacturing in the AI Supercomputing Era ([blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s82017))
- Advancing to AI's Next Frontier: Insights From Jeff Dean and Bill Dally ([blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s82167/))
- Agentic AI Using Open Source Models: Finetuning, Deployment and Chip Design Case Studies ([blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81702/))
- Autonomous AI Factories: A Technical Preview of Agent-Native Production ([blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81584/))
- Learn How New AI Coding Agents and Tools Unlock GPU Performance for Everyone ([blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81590/))
- MLOps 201: Master Operational Excellence With Agentic AI ([blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81657/))
- Transforming Semiconductor Manufacturing with Agentic AI from Design and Engineering to Production ([blog](https://www.nvidia.com/gtc/session-catalog/sessions/gtc26-s81834/))

</details>

### HPC & Scientific Computing

*HPC facilities, workflows, numerical computing*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Academy Tutorial IPDPS 2026 (Building Scalable Agentic Systems for Science) | IPDPS | Alok Kamatar; Kyle Chard | `L2` `L3` | `Engineering Efficiency` | [blog](https://academy-agents.org/blog/2026-05-26-ipdps-tutorial.html) · [code](https://github.com/academy-agents/academy-tutorial) |
| 2026 | Academy Tutorial ISC 2026 (Building Scalable Agentic Systems for Science) | ISC | Alok Kamatar; Kyle Chard | `L2` `L3` | `Engineering Efficiency` | [blog](https://academy-agents.org/blog/2026-06-22-isc-tutorial.html) · [code](https://github.com/academy-agents/academy-tutorial) |
| 2026 | AgenticAI4HPC'26: The First International Workshop on Agentic AI for HPC | SC | — | `L2` | `Runtime Efficiency` | [paper](https://sc26.supercomputing.org/program/workshops/) · [blog](https://sc26.supercomputing.org/2026/04/a-gold-standard-sc26-welcomes-50-workshops-to-chicago/) |
| 2026 | HPC Coding Agent (MCP+OpenEvolve) | Blog | AMD (ROCm) | `L2` `L3` | `Runtime Efficiency` | [blog](https://rocm.blogs.amd.com/artificial-intelligence/hpc-agent-openevolve/README.html) |
| 2026 | ParaCodex: A Profiling-Guided Autonomous Coding Agent for Reliable Parallel Code Generation and Translation | ACL (Long) | Technion - Israel Institute of Technology / Argonne National Laboratory / CodeMetal / Stanford University | `L2` | `Runtime Efficiency` `Correctness & Reliability` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.acl-long.732/) · [code](https://github.com/Scientific-Computing-Lab/ParaCodex) |
| 2025 | Agentic AI vs ML-based Autotuning: A Comparative Study for Loop Reordering Optimization (LoopGen-AI) | SC 2025 Frontiers in Generative AI for HPC | — | `L2` | `Runtime Efficiency` | [paper](https://doi.org/10.1145/3731599.3767401) · [blog](https://sc25.conference-program.com/?post_type=page&p=14&id=ws_fgai109&sess=sess209) |
| 2025 | Building Scalable Agentic Systems for Science: Concepts, Architectures, and Hands-On with Academy | SC | Alok Kamatar (Academy team); Kyle Chard | `L2` `L3` | `Engineering Efficiency` | [paper](https://academy-agents.org/) · [blog](https://sc25.conference-program.com/?post_type=page&p=14&id=tut136&sess=sess265) |
| 2025 | Evaluating the Efficacy of LLM-Based Reasoning for Multiobjective HPC Job Scheduling | arXiv | University of Tennessee, Knoxville / ORNL / Argonne National Laboratory / USC | `L2` `L4` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2506.02025) |
| 2025 | Frontiers in Generative AI for HPC Science and Engineering | SC | — | `L2` | `Runtime Efficiency` | [blog](https://sc25.conference-program.com/) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces | ICML | Anjiang Wei; Allen Nie; Thiago Teixeira; Rohan Yadav; Wonchan Lee; Ke Wang; Alex Aiken | `L2` `L3` | `Runtime Efficiency` | [paper](https://openreview.net/forum?id=DFplmbCyR4) · [blog](https://icml.cc/virtual/2025/49872) |
| 2025 | Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces (DL4C @ NeurIPS 2025 occurrence) | NeurIPS 2025 DL4C | Anjiang Wei et al. | `L2` `L3` | `Runtime Efficiency` `Agent-Friendliness` | [paper](https://arxiv.org/abs/2410.15625) · [blog](https://dl4c.github.io/papers/) |
| 2022 | AlphaTensor | Nature | Google DeepMind | `L2` | `Runtime Efficiency` | [paper](https://www.nature.com/articles/s41586-022-05172-4) · [blog](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor/) · [code](https://github.com/google-deepmind/alphatensor) |

### Security & Testing

*Security, vulnerability discovery, testing, verification*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 1st International Workshop on AI-Driven Cyber-Resilience for Autonomous Cyber-Physical Systems (AICR-ACS) | ACSOS 2026 | — | `L2` | `Safety & Security` | [blog](https://2026.acsos.org/track/acsos-2026-workshops) · [code](https://aicr-acs.github.io/) |
| 2026 | A Survey of Agentic AI and Cybersecurity | arXiv | Tennessee Tech University + | `L2` | `Safety & Security` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2601.05293) |
| 2026 | A Survey of LLM-Driven Penetration Testing: Taxonomy, Co-Evolution, and Open Challenges | arXiv | — | `L2` | `Safety & Security` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2607.02605) |
| 2026 | Beyond Superficial Tests: Adversarial Refinement for Reliable Property-Based Testing | ACL (Findings) | State Key Laboratory of Complex and Critical Software Environment, Beihang University / Hangzhou Innovation Institute of Beihang University | `L1` | `Correctness & Reliability` `Safety & Security` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.findings-acl.683/) · [code](https://github.com/T90REAL/PROBE) |

### General Software Engineering

*General SE, repository-level code, program repair*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | 5th Deep Learning for Code Workshop (DL4C) | ICML | DL4C Workshop | `L1` `L2` | `Engineering Efficiency` | [blog](https://icml.cc/virtual/2026/workshop/54074) · [code](https://dl4c.github.io/papers/) |
| 2026 | CodeMEM: AST-Guided Adaptive Memory for Repository-Level Iterative Code Generation | ACL (Findings) | State Key Laboratory of Complex and Critical Software Environment, Beihang University / School of Computer Science and Engineering, Beihang University / School of Computing and Data Science, The University of Hong Kong | `L1` | `Task Effectiveness` `Engineering Efficiency` `Correctness & Reliability` | [paper](https://aclanthology.org/2026.findings-acl.834/) |
| 2026 | ECO: An AI-Driven Code Efficiency Optimizer for Warehouse Scale Computers (Operational Systems) | OSDI | Google DeepMind Google | `L2` | `Runtime Efficiency` `Correctness & Reliability` | [paper](https://www.usenix.org/conference/osdi26/presentation/lin-hannah) |
| 2026 | Explainable Quantum Program Repair with Verifiable Proof Traces | ACL (Findings) | School of Software Technology, Zhejiang University / State Key Laboratory of Cyberspace Security Defense, Institute of Information Engineering, Chinese Academy of Sciences / Singapore Management University / Beijing Institute of Technology | `L1` `L3` | `Correctness & Reliability` `Task Effectiveness` `Safety & Security` | [paper](https://aclanthology.org/2026.findings-acl.1549/) |
| 2026 | MdEval: Massively Multilingual Code Debugging | ACL (Findings) | College of Computer Science and Engineering, Beihang University / M-A-P | `L1` | `Correctness & Reliability` `Evaluation` | [paper](https://aclanthology.org/2026.findings-acl.1041/) |
| 2026 | QiMeng-PRepair: Precise Code Repair via Edit-Aware Reward Optimization | ACL (Long) | State Key Laboratory of Processors, Institute of Computing Technology, Chinese Academy of Sciences / University of Chinese Academy of Sciences / Institute of Microelectronics, Chinese Academy of Sciences | `L1` | `Correctness & Reliability` `Engineering Efficiency` `Task Effectiveness` | [paper](https://aclanthology.org/2026.acl-long.1343/) |
| 2026 | Reason-Code: Reliable Code Generation via Test-Driven Monte Carlo Tree Search | ACL (Industry) | Sun Yat-sen University / Independent Researcher | `L1` | `Correctness & Reliability` `Runtime Efficiency` `Engineering Efficiency` | [paper](https://aclanthology.org/2026.acl-industry.30/) |
| 2025 | 3rd Deep Learning for Code Workshop (DL4C) | ICLR | — | `L1` `L2` | `Engineering Efficiency` | [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | Deep Learning for Code in the Agentic Era (4th DL4C) | NeurIPS | — | `L1` `L2` | `Engineering Efficiency` | [blog](https://neurips.cc/virtual/2025/workshop/109562) · [code](https://dl4c.github.io/papers/) |
| 2025 | Revisit Self-Debugging with Self-Generated Tests for Code Generation | ACL (Long) | Key Laboratory of High Confidence Software Technology, Peking University / School of Computer Science, Peking University / Beijing Institute of Technology / Meituan | `L1` | `Correctness & Reliability` `Task Effectiveness` | [paper](https://aclanthology.org/2025.acl-long.881/) |
| 2025 | SynFix: Dependency-Aware Program Repair via RelationGraph Analysis | ACL (Findings) | University of Luxembourg / Center for SDGC, Stanford University / Jilin University / King Fahd University of Petroleum and Minerals | `L1` | `Correctness & Reliability` `Engineering Efficiency` `Task Effectiveness` | [paper](https://aclanthology.org/2025.findings-acl.252/) · [code](https://github.com/Daniel4SE/SynFixCode) |
| 2024 | Debug like a Human: A Large Language Model Debugger via Verifying Runtime Execution Step by Step | ACL (Findings) | University of California, San Diego | `L1` | `Correctness & Reliability` `Engineering Efficiency` `Task Effectiveness` | [paper](https://aclanthology.org/2024.findings-acl.49/) · [code](https://github.com/FloridSleeves/LLMDebugger) |
| 2024 | EFFI-LEARNER: Enhancing Efficiency of Generated Code via Self-Optimization | arXiv | HKU / University of Edinburgh / BUPT / UCD / Shanghai AI Laboratory / University of Cambridge / King's College London | `L3` | `Runtime Efficiency` | [paper](https://arxiv.org/abs/2405.15189) · [code](https://github.com/huangd1999/EffiLearner) |
| 2024 | Iterative Refinement of Project-Level Code Context for Precise Code Generation with Compiler Feedback | ACL (Findings) | Huazhong University of Science and Technology / University of Leeds / Chongqing University / Shanghai Jiao Tong University / University of New South Wales | `L1` | `Correctness & Reliability` `Task Effectiveness` `Engineering Efficiency` | [paper](https://aclanthology.org/2024.findings-acl.138/) · [code](https://github.com/CGCL-codes/naturalcc/tree/main/examples/CodeGenTools/CoCoGen) |
| 2024 | RePair: Automated Program Repair with Process-based Feedback | ACL (Findings) | State Key Laboratory of Cognitive Intelligence, University of Science and Technology of China / Institute of Artificial Intelligence, Comprehensive National Science Center / School of Computer Science and Artificial Intelligence, Hefei Normal University | `L1` | `Correctness & Reliability` `Task Effectiveness` `Engineering Efficiency` | [paper](https://aclanthology.org/2024.findings-acl.973/) · [code](https://github.com/TnTWoW/RePair) |
| 2024 | StepCoder: Improving Code Generation with Reinforcement Learning from Compiler Feedback | ACL (Long) | Fudan University / Huazhong University of Science and Technology / KTH Royal Institute of Technology / Shanghai Collaborative Innovation Center of Intelligent Visual Computing | `L1` | `Correctness & Reliability` `Task Effectiveness` | [paper](https://aclanthology.org/2024.acl-long.251/) · [code](https://github.com/Ablustrund/APPS_Plus) |

### Cross-Domain & General Systems

*Cross-domain, generic, and vision-level systems work*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Agent Native（让世界适应 Agent） | Blog | — | `L3` `L4` | `Agent-Friendliness` | [blog](https://zhuanlan.zhihu.com/p/2044384810550965030) |
| 2026 | AI Systems Summer School 2026: Agentic AI for AI Infra | Agentic4Systems Summer School | — | `L2` `L3` `L4` | `Runtime Efficiency` `Agent-Friendliness` `Engineering Efficiency` `Correctness & Reliability` | [blog](https://www.llm4eda.org/en/) |
| 2026 | Architecture 2.0: Workshop on Agentic AI for Computing Systems Design | ISCA | — | `L2` `L3` `L4` | `Runtime Efficiency` `Engineering Efficiency` `Agent-Friendliness` `Correctness & Reliability` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Architecture 2.0: Workshop on AI for Computing Systems Design | ASPLOS | — | `L2` `L3` `L4` | `Runtime Efficiency` `Agent-Friendliness` | [blog](https://www.asplos-conference.org/asplos2026/workshops-and-tutorials.html) |
| 2026 | Lifelong Agents: Learning, Aligning, Evolving | ICLR | — | `L1` | `Task Effectiveness` | [blog](https://iclr.cc/virtual/2026/workshop/10000805) · [code](https://lifelongagent.github.io/iclr26.html) |
| 2026 | PAgE: Principles of Agentic Engineering | PLDI | — | `L2` `L3` | `Correctness & Reliability` | [paper](https://arxiv.org/abs/2603.01896) · [blog](https://pldi26.sigplan.org/home/page-2026) |
| 2026 | The Next Horizon of Systems: From MLSys to System Intelligence (MLSys 2026 Keynote) | MLSys | Lidong Zhou (Microsoft Research) | `L2` `L4` | `Agent-Friendliness` | [blog](https://mlsys.org/virtual/2026/invited-talk/3665) |
| 2026 | The Optimizer Is the Agent: Reasoning-Driven Search across Prompts, Programs, and ML Workflows | COLM | The University of Texas at Austin Snowflake | `L2` | `Task Effectiveness` `Engineering Efficiency` | [paper](https://arxiv.org/abs/2608.06714) |
| 2026 | Workshop on Multi-Agent Learning and Its Opportunities in the Era of Generative AI (MALGAI) | ICLR | — | `L1` | `Task Effectiveness` | [blog](https://iclr.cc/virtual/2026/workshop/10000784) · [code](https://iclr26-mal-gai.github.io/) |
| 2025 | CS249r: Architecture 2.0 - Agentic AI for Computer Systems Design | Harvard CS249r | — | `L1` `L2` | `Engineering Efficiency` `Correctness & Reliability` | [blog](https://harvard-edge.github.io/cs249r_fall2025/) · [code](https://harvard-edge.github.io/cs249r_fall2025/course/schedule) |
| 2025 | InfraGym: Empowering LLM Agents for Real-World Computer System Optimization | NeurIPS 2025 ML for Systems | MLSysOps | `L3` | `Agent-Friendliness` `Evaluation` | [paper](https://openreview.net/forum?id=4BxM63tTgc) · [blog](https://neurips.cc/virtual/2025/129126) |
| 2025 | NeurIPS 2025 ML for Systems | NeurIPS 2025 ML for Systems | — | `L1` `L2` | `Engineering Efficiency` `Agent-Friendliness` | [blog](https://neurips.cc/virtual/2025/workshop/109537) |
| 2025 | Programmatic Representations for Agent Learning | ICML | — | `L1` | `Agent-Friendliness` | [blog](https://icml.cc/virtual/2025/workshop/39950) |
| 2025 | Self-Improving Foundation Models Without Human Supervision | ICLR | — | `L1` | `Task Effectiveness` | [blog](https://iclr.cc/virtual/2025/workshop/23971) |
| 2024 | Machine Learning for Systems | NeurIPS | — | `L2` | `Runtime Efficiency` | [blog](https://neurips.cc/virtual/2024/workshop/84699) |

<details>
<summary><b>AI Systems Summer School 2026: Agentic AI for AI Infra</b> — 8 talks</summary>

- AI Systems Summer School 2026: Agentic AI for AI Infra ([blog](https://www.llm4eda.org/en/))
- Agent-Driven Integrated Circuit Design and EDA Tool Development ([blog](https://www.llm4eda.org/en/))
- Agentic AI for AMD FPGA Design Loop and Student Competition ([blog](https://www.llm4eda.org/en/))
- Agentic4Chip: Automated Chip Design ([blog](https://www.llm4eda.org/en/))
- Agentic4EDA: Intelligent Optimization for Logic Synthesis ([blog](https://www.llm4eda.org/en/))
- Agentic4Infra: A Paradigm for AI Infrastructure ([blog](https://www.llm4eda.org/en/))
- Agentic4Kernel: Key Techniques for High-Performance Operator Generation ([blog](https://www.llm4eda.org/en/))
- Agentic4Verification: Formally Verifiable Agentic RTL Design ([blog](https://www.llm4eda.org/en/))

</details>

<details>
<summary><b>Architecture 2.0: Workshop on Agentic AI for Computing Systems Design</b> — 11 talks</summary>

- AgenticDSE: A Multi-Agent Design Space Exploration Framework with Multi-Phase Bayesian Optimization for Chiplet Accelerators ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Architecture & Systems in the Era of Agentic Co-Design ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Architecture 2.0: Workshop on Agentic AI for Computing Systems Design ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Argus: Agentic, Reference-Calibrated, Tree-Guided, System-Level Bottleneck Localization ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- CHIA: An Open-Source Framework for Principled, Agentic AI-Driven Hardware/Software Co-Design Research ([paper](https://chialoops.ai/) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Compiler 2.0: Languages and Compilers in the Era of Machine Learning ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Design Space Exploration in the Age of AI Architects ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Dr. RTL: Autonomous Agentic RTL Optimization through Tool-Grounded Self-Improvement ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- From Skills to Tracelets: Dependency-Guided Transfer for LLM Kernel Agents ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- MAESTRO: A Multi-Agent EDA Orchestrator for Autonomous FPGA Design Closure ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))
- Towards Agentic Offline Profiling for Speculative Load Micro-Op Fusion ([blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/))

</details>

<details>
<summary><b>NeurIPS 2025 ML for Systems</b> — 3 talks</summary>

- Automated Multi-Agent Workflows for RTL Design ([blog](https://neurips.cc/virtual/2025/workshop/109537))
- How AI is Disrupting Systems Research ([blog](https://neurips.cc/virtual/2025/workshop/109537))
- Self-improving AI and the Future of Computing Systems ([blog](https://neurips.cc/virtual/2025/workshop/109537))

</details>

---

## Part III: Benchmarks

*Benchmarks evaluating agent capability on systems tasks (L1/L2) and system agentability (L3/L4).*

### Kernel & Operator Generation

*GPU/NPU kernels, operator generation, kernel DSLs*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization | MLSys 2026 (also ISCA 2026 Architecture 2.0 Workshop) | Stanford University Amazon Web Services University of Toronto | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/abs/2511.15915) · [code](https://github.com/zhang677/AccelOpt) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | CommBench: Can LLMs Write Correct and Efficient GPU Communication Code? | arXiv | UC Davis | `L2` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2608.04450) |
| 2026 | CUDABench: Benchmarking LLMs for Text-to-CUDA Generation | arXiv | SJTU | `L2` | `Code Generation` `Correctness` | [paper](https://arxiv.org/pdf/2603.02236) · [code](https://github.com/CUDA-Bench/CUDABench) |
| 2026 | CUDAHercules: Benchmarking Hardware-Aware Expert-level CUDA Optimization for LLMs | arXiv | University of Minnesota | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2605.08467) |
| 2026 | FlashInfer AI Kernel Generation Contest | MLSys | MLSys | `L2` `L3` | `Code Generation` `Efficiency & Performance` | [paper](https://mlsys.org/Conferences/2026) · [blog](https://mlsys26.flashinfer.ai/) |
| 2026 | FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems | MLSys | University of Washington Carnegie Mellon University NVIDIA UC Berkeley Independent Researcher | `L3` `L4` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/abs/2601.00227) · [blog](https://bench.flashinfer.ai/) · [code](https://github.com/flashinfer-ai/flashinfer-bench) |
| 2026 | LLM-Generated CUDA Kernels: Are We There Yet? | NVIDIA GTC 2026 | Mark Gabel — NVIDIA / Mark Saroufim — Meta/GPU Mode | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://research.nvidia.com/benchmarks/sol-execbench/blog/introducing-sol-execbench) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81653/) |
| 2026 | ParallelKernelBench: Can LLMs Write Fast Multi-GPU Kernels? | ICML 2026 DL4C | Willy Chan; Nathan Paek; Simon Guo; Simran Arora; Daniel Y. Fu | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [blog](https://dl4c.github.io/papers/) · [code](https://github.com/togethercomputer/ParallelKernelBench) |
| 2026 | When AI Starts Writing Systems Code | MLSys | Meta | `L2` | `Code Generation` `Correctness` | [paper](https://www.coreauto.com/blog/when-ai-starts-writing-systems-code) · [blog](https://mlsys.org/Conferences/2026) |
| 2026 | 基于AI/Agent的NPU算子自动生成赛 | CCF Open Source Innovation Competition | CCF | `L2` `L3` | `Code Generation` `Correctness` `Efficiency & Performance` | [blog](https://www.mindspore.cn/activities/zh/2026-3-26) |
| 2025 | compute-eval | GitHub | Nvidia | `L2` | `Code Generation` `Correctness` | [code](https://github.com/NVIDIA/compute-eval) |
| 2025 | KernelBench: Can LLMs Write Efficient GPU Kernels? | ICLR (also ICLR 2025 DL4C) | Stanford University; Anne Ouyang; Simon Guo; Simran Arora; Alex Zhang; William Hu; Christopher Ré | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/abs/2502.10517) · [blog](https://iclr.cc/virtual/2025/10000476) · [blog](https://iclr.cc/virtual/2025/workshop/23976) |
| 2025 | KernelBot: The World's First Competitive GPU Programming Platform | PyTorch Conference 2025 | Mark Saroufim — Meta/GPU Mode | `L2` `L3` | `Efficiency & Performance` `Code Generation` | [blog](https://pytorchconference.sched.com/venues) |
| 2025 | MultiKernelBench: A Multi-Platform Benchmark for Kernel Generation | arXiv | Nanjing University | `L2` | `Code Generation` `Correctness` `Efficiency & Performance` | [paper](https://arxiv.org/pdf/2507.17773) · [code](https://github.com/wzzll123/MultiKernelBench) |
| 2025 | SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization | NeurIPS (also NeurIPS 2025 ML for Systems) | Arya Tschand; Kesavan Ramakrishnan; Muhammad Awad; Ryan Swann; Jeffrey Ma; Keith Lowery; Ganesh Dasika; Vijay Janapa Reddi | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://openreview.net/forum?id=a5aJi9OAr0) · [blog](https://neurips.cc/virtual/2025/129101) · [paper](https://arxiv.org/pdf/2508.20258) |
| 2025 | Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization | arXiv | Sakana AI | `L2` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2509.14279) · [code](https://github.com/SakanaAI/robust-kbench) |
| 2025 | TRITONBENCH: Benchmarking Large Language Model Capabilities for Generating Triton Operators | ACL | Tianjin University | `L2` | `Code Generation` `Correctness` | [paper](https://arxiv.org/pdf/2502.14752) · [code](https://github.com/thunlp/TritonBench) |

### Database & Data Systems

*Databases, data warehouses, graph/data systems*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents | arXiv | UC Berkeley | `L2` | `Correctness` `Knowledge & Understanding` | [paper](https://arxiv.org/pdf/2603.20576) · [blog](https://ucbepic.github.io/DataAgentBench/) · [code](https://github.com/ucbepic/DataAgentBench) |

### Cloud & Cluster Operations

*Cloud ops, Kubernetes, cluster scheduling, AIOps*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Developing AI Agents for IT Automation Tasks with ITBench | AAAI 2026 Tutorial and Lab Forum | IBM Research ITBench team | `L2` `L3` | `End-to-End Tasks` | [blog](https://aaai.org/conference/aaai/aaai-26/tutorial-and-lab-forum/) · [code](https://github.com/itbench-hub/ITBench-Tutorials) |
| 2026 | Why Do AI Agents Systematically Fail at Cloud Root Cause Analysis? | ASPLOS | Taeyoon Kim; Woohyeok Park; Hoyeong Yun; Kyungyong Lee | `L2` | `Modeling & Reasoning` `Correctness` | [blog](https://cloudintelligenceworkshop.org/program.html) |
| 2025 | AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds | arXiv | UIUC | `L2` | `End-to-End Tasks` `Correctness` | [paper](https://arxiv.org/pdf/2501.06706) · [code](https://github.com/microsoft/AIOpsLab) |
| 2025 | An open platform for AI-driven systems research on cloud system management (ITBench Tutorial) | SOSP | IBM Research ITBench team | `L2` `L3` | `End-to-End Tasks` | [blog](https://sigops.org/s/conferences/sosp/2025/workshops.html) · [code](https://github.com/itbench-hub/ITBench) |
| 2025 | ITBench: Evaluating AI Agents across Diverse Real-World IT Automation Tasks | ICML | IBM | `L2` | `End-to-End Tasks` | [paper](https://arxiv.org/pdf/2502.05352) · [code](https://github.com/itbench-hub/ITBench) |

### LLM Serving, Training & Agent Infra

*Inference serving, distributed training, ML platforms, agent runtimes*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents | arXiv | Tübingen AI Center | `L2` | `Efficiency & Performance` `End-to-End Tasks` | [paper](https://arxiv.org/pdf/2607.20468) · [blog](https://inferencebench.ai/) · [code](https://github.com/aisa-group/InferenceBench) |
| 2026 | PithTrain: A Compact and Agent-Native MoE Training System | arXiv | CMU | `L4` | `Efficiency & Performance` `End-to-End Tasks` | [paper](https://arxiv.org/abs/2605.31463) · [blog](https://blog.mlc.ai/2026/06/01/pithtrain-compact-agent-native-moe-training-system) · [code](https://github.com/mlc-ai/ate-bench) |
| 2026 | VibeServe: Can AI Agents Build Bespoke LLM Serving Systems? | ICML 2026 DL4C (also arXiv) | Keisuke Kamahori; Shihang Li; Simon Peter; Baris Kasikci | `L2` `L4` | `End-to-End Tasks` `Code Generation` | [paper](https://arxiv.org/abs/2605.06068) · [blog](https://dl4c.github.io/papers/) · [code](https://github.com/vibe-serve) · [paper](https://arxiv.org/pdf/2605.06068) · [blog](https://syfi.cs.washington.edu/blog/2026-05-12-introducing-vibeserve/) · [code](https://github.com/uw-syfi/vibesys) |
| 2025 | Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems | MLSys | Northwestern University Lawrence Berkeley National Laboratory | `L2` | `Efficiency & Performance` | [paper](https://arxiv.org/abs/2511.16964) · [code](https://github.com/pike-project/pike) |

### Hardware & Chip Design

*EDA, RTL, architecture, accelerators, HW/SW co-design*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | ArchEval: Measuring AI Agents as Computer Architects | ISCA | Chenyu Wang et al. (Harvard and collaborators) | `L2` `L3` | `Modeling & Reasoning` `Knowledge & Understanding` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Benchmarking Agentic HLS Design Tasks With HLS-Eval | ISCA 2026 Architecture 2.0 | — | `L2` `L3` | `Code Generation` `Correctness` | [paper](https://arxiv.org/abs/2504.12268) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Fail2Bench: Turning RTL Agent Failures into a Self-Curating Benchmark | ISCA 2026 Architecture 2.0 | — | `L2` `L3` | `Correctness` `Code Generation` | [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | ICLAD-DAC 2026 GenAI Chip Hackathon | DAC | ICLAD | `L2` `L3` | `Code Generation` `End-to-End Tasks` | [blog](https://iclad.ai/hackathon) |
| 2026 | QuArch and ArchEval: Datasets and Characterization of AI Agents as Computer Architects | IISWC 2026 | Chenyu Wang et al. (Harvard and collaborators) | `L2` `L3` | `Modeling & Reasoning` `Knowledge & Understanding` | [paper](https://arxiv.org/abs/2607.03601) · [blog](https://iiswc.org/iiswc2026/program.html) |

### HPC & Scientific Computing

*HPC facilities, workflows, numerical computing*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2025 | ParEval-Repo: A Benchmark Suite for Evaluating LLMs with Repository-level HPC Translation Tasks | ICPP | University of Maryland | `L2` | `Code Generation` `Correctness` | [paper](https://dl.acm.org/doi/full/10.1145/3754598.3754669) |

### General Software Engineering

*General SE, repository-level code, program repair*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | SWE-Explore: Benchmarking How Coding Agents Explore Repositories | arXiv | Shanghai Jiao Tong University | `L2` | `Exploration & Search` `Knowledge & Understanding` | [paper](https://arxiv.org/pdf/2606.07297) · [code](https://github.com/Qiushao-E/SWE-Explore-Bench) |
| 2025 | GSO: Challenging Software Optimization Tasks for Evaluating SWE-Agents | — | UC Berkeley | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2505.23671) · [blog](https://gso-bench.github.io/) · [code](https://github.com/gso-bench/gso) |
| 2025 | SWE-fficiency: Can Language Models Optimize Real-World Repositories on Real Workloads? | ICML | Harvard University | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2511.06090) · [blog](https://swefficiency.com/) · [code](https://github.com/swefficiency/swefficiency) |
| 2025 | SWE-Perf: Can Language Models Optimize Code Performance on Real-World Repositories? | ICML | Xi’an Jiaotong University | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2507.12415) · [blog](https://swe-perf.github.io/) · [code](https://github.com/swe-perf/swe-perf) |

### Cross-Domain & General Systems

*Cross-domain, generic, and vision-level systems work*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AIChilles | Tech Report | UCB Sky | `L1` `L2` | `Correctness` `Modeling & Reasoning` | [blog](https://ucbskyadrs.github.io/blog/aichilles/) |
| 2026 | Edge Bench | arXiv | ByteDance Seed | `L1` | `End-to-End Tasks` `Efficiency & Performance` | [paper](https://arxiv.org/abs/2607.05155) · [blog](https://edge-bench.org/) · [code](https://github.com/ByteDance-Seed/EdgeBench) |
| 2026 | LongCLI-Bench: A Preliminary Benchmark and Study for Long-horizon Agentic Programming in Command-Line Interfaces | ACL | NKU, SII, Shanda AI Research Tokyo | `L2` | `End-to-End Tasks` `Code Generation` | [paper](https://arxiv.org/pdf/2602.14337) · [code](https://github.com/finyorko/longcli-bench) |
| 2026 | system-intelligence-benchmark | GitHub | Microsoft | `L2` | `Knowledge & Understanding` | [code](https://github.com/sys-intelligence/system-intelligence-benchmark) |
| 2026 | Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces | — | Stanford University | `L2` | `End-to-End Tasks` | [paper](https://arxiv.org/pdf/2601.11868) · [code](https://github.com/harbor-framework/terminal-bench) |
| 2025 | InfraGym: Empowering LLM Agents for Real-World Computer System Optimization | NeurIPS 2025 ML for Systems | MLSysOps | `L3` | `Efficiency & Performance` `End-to-End Tasks` | [paper](https://openreview.net/forum?id=4BxM63tTgc) · [blog](https://neurips.cc/virtual/2025/129126) |
| 2025 | ISO-Bench: Benchmarking Multimodal Causal Reasoning in Visual-Language Models through Procedural Plans | arXiv | Stony Brook University | `L2` | `Modeling & Reasoning` | [paper](https://arxiv.org/abs/2507.23135) · [blog](https://huggingface.co/datasets/StonyBrookNLP/ISO-Bench) |
| 2025 | OSWorld-Human: Benchmarking the Efficiency of Computer-Use Agents | MLSys | UC San Diego GenseeAI | `L1` | `End-to-End Tasks` `Efficiency & Performance` | [paper](https://arxiv.org/abs/2506.16042) · [blog](https://mlsys.wuklab.io/posts/oshuman/) · [code](https://github.com/WukLab/osworld-human) |
| 2025 | SysMoBench: Evaluating AI on Formally Modeling Complex Real-World Systems | ICLR | Nanjing University | `L2` | `Modeling & Reasoning` `Code Generation` | [paper](https://arxiv.org/abs/2509.23130) · [code](https://github.com/specula-org/SysMoBench) |

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) — in short: add one line to [`data/entries.jsonl`](data/entries.jsonl), run `python3 tools/build.py --write`, and open a PR containing both the data change and the regenerated README.

## Star History

If you find this list useful, please consider giving it a ⭐.
