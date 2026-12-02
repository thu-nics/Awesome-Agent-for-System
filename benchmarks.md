# Part III: Benchmarks

*Benchmarks evaluating agent capability on systems tasks (L1/L2) and system agentability (L3/L4).*

## Contents

- [Kernel & Operator Generation](#kernel--operator-generation)
- [Database & Data Systems](#database--data-systems)
- [Networking](#networking)
- [Cloud & Cluster Operations](#cloud--cluster-operations)
- [LLM Serving, Training & Agent Infra](#llm-serving-training--agent-infra)
- [Hardware & Chip Design](#hardware--chip-design)
- [HPC & Scientific Computing](#hpc--scientific-computing)
- [General Software Engineering](#general-software-engineering)
- [Cross-Domain & General Systems](#cross-domain--general-systems)

## Kernel & Operator Generation

*GPU/NPU kernels, operator generation, kernel DSLs*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization | MLSys 2026 (also ISCA 2026 Architecture 2.0 Workshop) | Stanford University / Amazon Web Services / University of Toronto | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/abs/2511.15915) · [code](https://github.com/zhang677/AccelOpt) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | CommBench: Can LLMs Write Correct and Efficient GPU Communication Code? | arXiv | UC Davis | `L2` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2608.04450) |
| 2026 | CUDABench: Benchmarking LLMs for Text-to-CUDA Generation | arXiv | SJTU | `L2` | `Code Generation` `Correctness` | [paper](https://arxiv.org/pdf/2603.02236) · [code](https://github.com/CUDA-Bench/CUDABench) |
| 2026 | CUDAHercules: Benchmarking Hardware-Aware Expert-level CUDA Optimization for LLMs | arXiv | University of Minnesota | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2605.08467) |
| 2026 | FlashInfer AI Kernel Generation Contest | MLSys 2026 FlashInfer AI Kernel Generation Contest | MLSys | `L2` `L3` | `Code Generation` `Efficiency & Performance` | [blog](https://mlsys.org/Conferences/2026) · [blog](https://mlsys26.flashinfer.ai/) |
| 2026 | FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems | MLSys | University of Washington / Carnegie Mellon University / NVIDIA / UC Berkeley | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/abs/2601.00227) · [blog](https://bench.flashinfer.ai/) · [code](https://github.com/flashinfer-ai/flashinfer-bench) |
| 2026 | LLM-Generated CUDA Kernels: Are We There Yet? | NVIDIA GTC 2026 | NVIDIA / Meta Platforms | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [blog](https://research.nvidia.com/benchmarks/sol-execbench/blog/introducing-sol-execbench) · [blog](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81653/) |
| 2026 | Metal-Sci: A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon | ICML 2026 DL4C | — | `L2` | `Code Generation` `Correctness` `Efficiency & Performance` | [paper](https://arxiv.org/abs/2605.09708) · [blog](https://dl4c.github.io/papers/) |
| 2026 | NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation | ICML 2026 DL4C | Amazon Web Services | `L2` | `Code Generation` `Correctness` | [paper](https://arxiv.org/abs/2607.04395) · [blog](https://dl4c.github.io/papers/) |
| 2026 | ParallelKernelBench: Can LLMs Write Fast Multi-GPU Kernels? | NeurIPS | Together AI | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://openreview.net/forum?id=nQ2uJYyc4s) · [blog](https://neurips.cc/virtual/2026/loc/sydney/poster/139064) · [code](https://github.com/togethercomputer/ParallelKernelBench) · [blog](https://www.together.ai/blog/parallelkernelbench) |
| 2026 | When AI Starts Writing Systems Code | MLSys | Meta | `L2` | `Code Generation` `Correctness` | [blog](https://www.coreauto.com/blog/when-ai-starts-writing-systems-code) · [blog](https://mlsys.org/Conferences/2026) |
| 2026 | 基于AI/Agent的NPU算子自动生成赛 | CCF Open Source Innovation Competition | CCF | `L2` `L3` | `Code Generation` `Correctness` `Efficiency & Performance` | [blog](https://www.mindspore.cn/activities/zh/2026-3-26) |
| 2025 | compute-eval | GitHub | Nvidia | `L2` | `Code Generation` `Correctness` | [code](https://github.com/NVIDIA/compute-eval) |
| 2025 | KernelBench: Can LLMs Write Efficient GPU Kernels? | ICML (also ICLR 2025 DL4C, ICLR 2025 Self-Improvement) | Stanford University / Princeton University | `L2` `L3` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/abs/2502.10517) · [blog](https://iclr.cc/virtual/2025/10000476) · [blog](https://iclr.cc/virtual/2025/workshop/23976) · [paper](https://proceedings.mlr.press/v267/ouyang25a.html) |
| 2025 | KernelBot: The World's First Competitive GPU Programming Platform | PyTorch Conference 2025 (talk) | Meta / GPU Mode | `L2` `L3` | `Efficiency & Performance` `Code Generation` | [blog](https://pytorchconference.sched.com/event/27QDH/lightning-talk-kernelbot-the-worlds-first-competitive-gpu-programming-platform-mark-saroufim-meta) |
| 2025 | MultiKernelBench: A Multi-Platform Benchmark for Kernel Generation | arXiv | Nanjing University / Zhejiang University | `L2` | `Code Generation` `Correctness` `Efficiency & Performance` | [paper](https://arxiv.org/pdf/2507.17773) · [code](https://github.com/wzzll123/MultiKernelBench) |
| 2025 | SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization | NeurIPS (also NeurIPS 2025 ML for Systems) | Harvard University / AMD / Stanford University | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://openreview.net/forum?id=a5aJi9OAr0) · [blog](https://neurips.cc/virtual/2025/129101) · [paper](https://arxiv.org/pdf/2508.20258) |
| 2025 | Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization | arXiv | Sakana AI | `L2` | `Correctness` `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2509.14279) · [code](https://github.com/SakanaAI/robust-kbench) |
| 2025 | TRITONBENCH: Benchmarking Large Language Model Capabilities for Generating Triton Operators | ACL | Tianjin University / Harbin Institute of Technology / HKUST (Guangzhou) / Tsinghua University | `L2` | `Code Generation` `Correctness` | [paper](https://arxiv.org/pdf/2502.14752) · [code](https://github.com/thunlp/TritonBench) |

## Database & Data Systems

*Databases, data warehouses, graph/data systems*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents | arXiv | UC Berkeley / University of Washington / Hasura / PromptQL | `L2` | `Correctness` `Knowledge & Understanding` | [paper](https://arxiv.org/pdf/2603.20576) · [blog](https://ucbepic.github.io/DataAgentBench/) · [code](https://github.com/ucbepic/DataAgentBench) |

## Networking

*Network management, diagnosis, 5G/6G, SDN, optical*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | RoutingBench: Can Agentic Routing Analysis Scale to Production Datacenter Networks? | NeurIPS 2026 | The Chinese University of Hong Kong / Microsoft Research Asia / Microsoft / University of Illinois Urbana-Champaign | `L2` `L3` | `Modeling & Reasoning` `Correctness` `Efficiency & Performance` | [paper](https://arxiv.org/abs/2609.22848) · [paper](https://neurips.cc/virtual/2026/poster/139370) |

## Cloud & Cluster Operations

*Cloud ops, Kubernetes, cluster scheduling, AIOps*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | Why Do AI Agents Systematically Fail at Cloud Root Cause Analysis? | ASPLOS | Hanyang University / OKESTRO Co., Ltd. | `L2` | `Modeling & Reasoning` `Correctness` | [blog](https://cloudintelligenceworkshop.org/program.html) · [paper](https://cloudintelligenceworkshop.org/papers/aiops26-Kim.pdf) |
| 2025 | AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds | arXiv | UIUC / UC Berkeley / Microsoft / Indian Institute of Science | `L2` | `End-to-End Tasks` `Correctness` | [paper](https://arxiv.org/pdf/2501.06706) · [code](https://github.com/microsoft/AIOpsLab) |
| 2025 | ITBench: Evaluating AI Agents across Diverse Real-World IT Automation Tasks | ICML | IBM | `L2` | `End-to-End Tasks` | [paper](https://arxiv.org/pdf/2502.05352) · [code](https://github.com/itbench-hub/ITBench) |

## LLM Serving, Training & Agent Infra

*Inference serving, distributed training, ML platforms, agent runtimes*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents | arXiv | Tübingen AI Center | `L2` | `Efficiency & Performance` `End-to-End Tasks` | [paper](https://arxiv.org/pdf/2607.20468) · [blog](https://inferencebench.ai/) · [code](https://github.com/aisa-group/InferenceBench) |
| 2026 | PithTrain: A Compact and Agent-Native MoE Training System | arXiv (also MLC Community blog) | CMU / Xlue / NVIDIA | `L3` `L4` | `Efficiency & Performance` `End-to-End Tasks` | [paper](https://arxiv.org/abs/2605.31463) · [blog](https://blog.mlc.ai/2026/06/01/pithtrain-compact-agent-native-moe-training-system) · [code](https://github.com/mlc-ai/ate-bench) · [code](https://github.com/mlc-ai/pith-train) |
| 2026 | VibeServe: Can AI Agents Build Bespoke LLM Serving Systems? | ICML 2026 DL4C (also arXiv) | University of Washington | `L2` `L4` | `End-to-End Tasks` `Code Generation` | [paper](https://arxiv.org/abs/2605.06068) · [blog](https://dl4c.github.io/papers/) · [paper](https://arxiv.org/pdf/2605.06068) · [blog](https://syfi.cs.washington.edu/blog/2026-05-12-introducing-vibeserve/) · [code](https://github.com/uw-syfi/vibesys) |

## Hardware & Chip Design

*EDA, RTL, architecture, accelerators, HW/SW co-design*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | ArchEval: Measuring AI Agents as Computer Architects | arXiv (also ISCA 2026 Architecture 2.0 (tutorial), IISWC 2026 Architecture 2.0 (tutorial)) | Harvard University / Massachusetts Institute of Technology | `L2` `L3` | `Modeling & Reasoning` `Knowledge & Understanding` | [paper](https://arxiv.org/abs/2607.03601) · [blog](https://iiswc.org/iiswc2026/program.html) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | Embedded-Arena: Building Hardware-in-the-Loop Coding Agents to Run AI on Microcontrollers | NeurIPS 2026 | University of Washington / University of California San Diego / Northeastern University | `L2` `L3` | `End-to-End Tasks` `Efficiency & Performance` `Correctness` | [paper](https://arxiv.org/abs/2606.16190) · [code](https://github.com/ubicomplab/embedded-arena) · [paper](https://neurips.cc/virtual/2026/poster/149789) |
| 2026 | Fail2Bench: Turning RTL Agent Failures into a Self-Curating Benchmark | ISCA 2026 Architecture 2.0 | — | `L2` `L3` | `Correctness` `Code Generation` | [paper](https://harvard-edge.github.io/isca-26-arch-2-workshop/papers/fail2bench.pdf) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) |
| 2026 | HLS-Eval: A Benchmark and Framework for Evaluating LLMs on High-Level Synthesis Design Tasks | ISCA 2026 Architecture 2.0 | Georgia Institute of Technology / Georgia Tech Research Institute | `L2` `L3` | `Code Generation` `Correctness` | [paper](https://arxiv.org/abs/2504.12268) · [blog](https://harvard-edge.github.io/isca-26-arch-2-workshop/) · [code](https://github.com/sharc-lab/hls-eval) |
| 2026 | ICLAD-DAC 2026 GenAI Chip Hackathon | ICLAD-DAC 2026 GenAI Chip Hackathon | ICLAD | `L2` `L3` | `Code Generation` `End-to-End Tasks` | [blog](https://iclad.ai/hackathon) |

## HPC & Scientific Computing

*HPC facilities, workflows, numerical computing*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2025 | ParEval-Repo: A Benchmark Suite for Evaluating LLMs with Repository-level HPC Translation Tasks | ICPP | University of Maryland | `L2` | `Code Generation` `Correctness` | [paper](https://dl.acm.org/doi/full/10.1145/3754598.3754669) |

## General Software Engineering

*General SE, repository-level code, program repair*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | MdEval: Massively Multilingual Code Debugging | ACL (Findings) | College of Computer Science and Engineering, Beihang University / M-A-P | `L1` | `Code Generation` `Correctness` | [paper](https://aclanthology.org/2026.findings-acl.1041/) |
| 2026 | SWE-Explore: Benchmarking How Coding Agents Explore Repositories | arXiv | Shanghai Jiao Tong University / Xinjiang University / UIUC / Chinese University of Hong Kong | `L1` | `Exploration & Search` `Knowledge & Understanding` | [paper](https://arxiv.org/pdf/2606.07297) · [code](https://github.com/Qiushao-E/SWE-Explore-Bench) |
| 2026 | SWE-fficiency: Can Language Models Optimize Real-World Repositories on Real Workloads? | ICML | Harvard University / Google DeepMind / Princeton University / Xi’an Jiaotong University / Google | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2511.06090) · [blog](https://swefficiency.com/) · [code](https://github.com/swefficiency/swefficiency) |
| 2026 | SWE-Perf: Can Language Models Optimize Code Performance on Real-World Repositories? | ICML | Xi’an Jiaotong University / TikTok / National University of Singapore / UC San Diego | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2507.12415) · [blog](https://swe-perf.github.io/) · [code](https://github.com/swe-perf/swe-perf) |
| 2025 | GSO: Challenging Software Optimization Tasks for Evaluating SWE-Agents | — | UC Berkeley | `L2` | `Efficiency & Performance` `Code Generation` | [paper](https://arxiv.org/pdf/2505.23671) · [blog](https://gso-bench.github.io/) · [code](https://github.com/gso-bench/gso) |

## Cross-Domain & General Systems

*Cross-domain, generic, and vision-level systems work*

| Year | Work | Venue | Org | Level | Tags | Links |
|---|---|---|---|---|---|---|
| 2026 | AIChilles | Tech Report | UCB Sky | `L1` `L2` | `Correctness` `Modeling & Reasoning` | [blog](https://ucbskyadrs.github.io/blog/aichilles/) |
| 2026 | EdgeBench: Unveiling Scaling Laws of Learning from Real-World Environments | arXiv | ByteDance Seed | `L1` | `End-to-End Tasks` `Efficiency & Performance` | [paper](https://arxiv.org/abs/2607.05155) · [blog](https://edge-bench.org/) · [code](https://github.com/ByteDance-Seed/EdgeBench) |
| 2026 | FrontierCS 2: A Benchmark for Computer Science R&D | arXiv | UC Berkeley | `L2` | `End-to-End Tasks` `Correctness` `Code Generation` | [paper](https://arxiv.org/abs/2610.29932) |
| 2026 | LongCLI-Bench: A Preliminary Benchmark and Study for Long-horizon Agentic Programming in Command-Line Interfaces | ACL | NKU / SII / Shanda AI Research Tokyo / Shanghai AI Laboratory / SJTU / PolyU | `L2` | `End-to-End Tasks` `Code Generation` | [paper](https://arxiv.org/pdf/2602.14337) · [code](https://github.com/finyorko/longcli-bench) |
| 2026 | OSWorld-Human: Benchmarking the Efficiency of Computer-Use Agents | MLSys | UC San Diego / GenseeAI | `L1` | `End-to-End Tasks` `Efficiency & Performance` | [paper](https://arxiv.org/abs/2506.16042) · [blog](https://mlsys.wuklab.io/posts/oshuman/) · [code](https://github.com/WukLab/osworld-human) |
| 2026 | SysMoBench: Evaluating AI on Formally Specifying Complex Real-World Systems | ICLR | Nanjing University / Microsoft Research Asia / University of British Columbia / UIUC | `L2` | `Modeling & Reasoning` `Code Generation` | [paper](https://arxiv.org/abs/2509.23130) · [code](https://github.com/specula-org/SysMoBench) · [paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/438c34f45d7b5d82aef1b6016e695d5a-Abstract-Conference.html) |
| 2026 | system-intelligence-benchmark | GitHub | Microsoft | `L2` | `Knowledge & Understanding` | [code](https://github.com/sys-intelligence/system-intelligence-benchmark) |
| 2026 | Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces | — | Stanford University | `L2` | `End-to-End Tasks` | [paper](https://arxiv.org/pdf/2601.11868) · [code](https://github.com/harbor-framework/terminal-bench) |
| 2025 | InfraGym: Empowering LLM Agents for Real-World Computer System Optimization | NeurIPS 2025 ML for Systems | MLSysOps | `L3` | `Efficiency & Performance` `End-to-End Tasks` | [paper](https://openreview.net/forum?id=4BxM63tTgc) · [blog](https://neurips.cc/virtual/2025/129126) |
| 2025 | ISO-Bench: Benchmarking Multimodal Causal Reasoning in Visual-Language Models through Procedural Plans | arXiv | Stony Brook University | `L1` | `Modeling & Reasoning` | [paper](https://arxiv.org/abs/2507.23135) · [blog](https://huggingface.co/datasets/StonyBrookNLP/ISO-Bench) |

---

[← Back to the README](README.md)
