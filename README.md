# Awesome-Agent-for-System

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Entries](https://img.shields.io/badge/entries-336-blue)
![Coverage](https://img.shields.io/badge/covers-2022--10_to_2026--11-green)

> AI agents collect every entry and maintain the entire catalog for researchers studying **LLM agents for computer systems**. Explore papers, technical posts, code, and benchmarks on how agents build, optimize, and operate systems, from kernels and compilers to databases, networks, chips, and LLM infrastructure. The catalog also covers systems designed around agents.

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

![Speedups on systems tasks relative to each measurement's stated baseline](images/efficiency-scatter.png)

The figure contains **43 measurements**, including 24 at single-operator scope and 7 at multi-instance or distributed scope. Within each column, works run from earlier to later by work date. Preprints use their v1 submission date, PRs their opening date, and competition entries the public event date. Month-only dates retain the precision of the catalog. Horizontal spacing shows order. Variants of a work sit together, and a work evaluated at multiple scopes appears in each applicable column. Multi-kernel includes operator sequences and suites that span single and fused operators. Distributed includes coordinated ranks or parallel devices on a single node.

The dashed **1×** line means parity with each point’s own baseline. Solid markers use expert implementations or production software. Faded markers use other comparators such as eager execution, compiler defaults, initial implementations or automated search. Squares identify pull request benchmarks, including unmerged submissions. Colors identify the first [agent method tag](agent-methods.md) assigned to each work. Gray marks measurements with no assigned method tag.

<details>
<summary>Measurements, baselines and sources (43 points)</summary>

Larger values indicate higher throughput or shorter runtime. Some papers report benchmark scores with fallback for failed runs. The notes identify the reported statistic or the source values used in our calculation. Ratios and geometric means computed here use the published precision and are rounded to at most four decimal places.

| Scope | Work date | Plot label | Speedup | Baseline | Measurement | Evidence |
|---|---|---|---:|---|---|---|
| Single Kernel | 2022-10 | AlphaTensor (V100) | 1.085× | Standard JAX dot (cuBLAS on V100) | V100, size 8192: measured speedup +8.5%. Figure 5a, GPU-optimized matrix multiplication at the target size 8192×8192. The released benchmark computes the median of paired runtime ratios over 200 runs. | [source](https://www.nature.com/articles/s41586-022-05172-4/figures/5) |
| Single Kernel | 2023-06 | AlphaDev (VarSort) | 1.0525× | Human VarSort3/4/5 routines | Table 1b human/AlphaDev latencies: 246040/236498, 294963/279339, 331198/312079. Table 1b, all three variable-length CPU sorting routines. Equal weight for matched human/AlphaDev latency ratios. Each latency is the fifth percentile across 100 machines. | [source](https://www.nature.com/articles/s41586-023-06004-9/tables/1) |
| Single Kernel | [2025-11-05](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/) | KernelFalcon (attn) | 0.33× | AMD AITER flash attention | Ave, Table 1 and Figure 2b. Independent MI300X evaluation. Figure 2b uses GPT-5.6 Sol. The table reports geometric-mean throughput across attention shapes. Table 1 also gives 0.09× and 0.10× with the two DeepSeek models. | [source](https://arxiv.org/abs/2604.18616v2) |
| Single Kernel | 2025-11-19 | AccelOpt | 1.04× | Fastest expert AWS NKI Mamba tutorial kernel | Mamba case study. The optimized kernel and the expert comparator achieved 54.6% and 52.7% of peak throughput on the same accelerator. | [source](https://arxiv.org/abs/2511.15915) |
| Single Kernel | 2025-12-02 | CUDA-L2 | 1.114× | cuBLASLt-AutoTuning (offline) | Offline HGEMM, mean gain +11.4% vs cuBLASLt-AutoTuning. 1,000 HGEMM configurations. Offline, back-to-back execution; autotuning selects the fastest of up to 100 suggested algorithms. Standard cuBLAS is a separate +19.2% comparison. | [source](https://arxiv.org/abs/2512.02551v5) |
| Single Kernel | 2025-12-18 | cuPilot | 3.09× | KernelBench PyTorch reference operators | cuPilot evaluation on A100, 100 single-operator tasks. The reported average already aggregates the benchmark. | [source](https://arxiv.org/abs/2512.16465) |
| Single Kernel | 2026-02-13 | HF RMSNorm | 1.94× | PyTorch RMSNorm | Transformers Qwen3-8B example, H100 BF16. The authors separately report 1.88× on the diffusers example. | [source](https://huggingface.co/blog/custom-cuda-kernels-agent-skills) |
| Single Kernel | 2026-03-13 | TorchAO colwise | 2.2123× | TorchAO default AMD Triton configuration | Kernel times (µs): 573/243, 1339/492, 417/218, 1005/515. MI300X colwise kernel. Equal weight for all four K/expert shapes. The original AMD block configuration was untuned. | [source](https://github.com/pytorch/ao/pull/4069) |
| Single Kernel | 2026-05-19 | JAXBench (8 kernels) | 1.6× | XLA on TPU v6e (floor at 1×) | Table 3. Autocomp returned six correct kernels out of eight. The published geomean floors slow or missing kernels at the XLA baseline. Tokamax has its own floored 2.08× score; dividing the two would not give a measured agent/expert speedup. | [source](https://arxiv.org/abs/2607.20466v1) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | Auto-kernel | 1.5321× | Auto-kernel initial implementation (0cc6daf) | Mean latency 1.524421→0.995000 ms. Team Insider, §3 milestones. Same project benchmark, initial kernel vs final measured candidate. The timing table supplies no matched FlashInfer denominator for the old 0.47× claim. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/Insider-MoE-Full-Agent.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | BitsEvolve MoE | 1.68× | FlashInfer contest MoE kernel | BitsEvolve report. The submitted MoE kernel achieved 1.68× overall against FlashInfer. The much larger figures in the report use a naïve PyTorch baseline. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/KernelEvolve_MoE_AgentAssisted.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | Cong DSA | 29.5× | FlashInfer DSA wrapper (DeepGEMM/TRT-LLM) | The author reports the DSA submission score across the indexer and sparse-attention workloads in the project README. | [source](https://github.com/luongthecong123/learn-cutedsl) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | Dogacel DSA (assisted) | 37.07× | Official FlashInfer DSA baselines | Team Dogacel agent-assisted report, Performance Analysis. Mean across DSA workloads. This is the separate agent-assisted submission. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/Dogacel_DSA_AgentAssisted.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | Dogacel DSA (full) | 34.93× | Official FlashInfer DSA baselines | Team Dogacel full-agent report, Performance Analysis. Mean across the DSA workloads (indexer and attention), distinct from the agent-assisted entry. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/Dogacel_DSA_FullAgent.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | Fused MoE (B200) | 1.48× | FlashInfer/TRT-LLM FP8 MoE | Team Wombat MoE report. Geometric mean over the 19 fused MoE workloads on B200. The 28.96× geomean in the separate DSA submission covers 151 other workloads. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/TeamWombat_MoE_AgentAssisted.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | HAN Lab KDA | 2.4408× | Official FlashInfer kernel baselines | Table 1: 4.5425×, 19.0758×, 0.6504×, 0.8023×, 1.9158×. HAN Lab Kernel Mafia, Table 1. Equal weight for the five submitted operators. Each input is the report’s arithmetic-mean speedup for that operator. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/HANLabKernelMafia_FullAgent.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | LLM-CUDA (assisted) | 6.6816× | Official FlashInfer kernel baselines | Agent-assisted rows: 1.62×, 18.05×, 29.68×, 1.12×, 13.70×. LLM-CUDA comparative results, FlashInfer column. Equal weight for the five operators in the Agent-Assisted rows. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/LLM-CUDA_AgentAssisted.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | LLM-CUDA (full) | 1.6648× | Official FlashInfer kernel baselines | Full-agent rows: 0.27×, 3.81×, 14.54×, 0.83×, 1.03×. LLM-CUDA comparative results, FlashInfer column. Equal weight for MoE, DSA indexer, DSA attention, GDN decode and GDN prefill, using the Full-Agent rows. | [source](https://github.com/flashinfer-ai/mlsys26-contest/blob/95b4605881dd2f474a86dd77e687139dad9f6a91/writeups/LLM-CUDA_AgentAssisted.pdf) |
| Single Kernel | [2026-05-22](https://flashinfer.ai/mlsys26-contest/) | MoE Kernel Agent | 25.7× | Reference PyTorch MoE | GEMM People full-agent submission. The project describes a median over its PyTorch reference; the contest rank uses a separate scoring baseline. | [source](https://github.com/Jerry2423/MoE-Kernel-Agent) |
| Single Kernel | 2026-06-11 | MakoraGenerate | 1.85× | TorchInductor Triton kernels | Five-problem CuTe DSL benchmark, full-memory configuration at five iterations. The 1.78× observation is a separate optimization-memory ablation. | [source](https://ucbskyadrs.github.io/blog/makora/) |
| Single Kernel | 2026-07-09 | MLA: SM103 cutlass | 1.2714× | FlashInfer CUTLASS before split-KV change | Four CUTLASS timings: 1.39×, 1.43×, 1.24×, 1.06×. B300, median timings. Equal weight for all four batch/KV-length shapes. This is a within-backend production comparison; the PR also reports a faster CuTe DSL backend for one shape. | [source](https://github.com/flashinfer-ai/flashinfer/pull/3888) |
| Single Kernel | [2026-07-10](https://dl4c.github.io/schedule/) | Hawkeye | 0.669× | Expert Flash Linear Attention kernels | Hopper: 0.92× causal linear attention, 0.31× DeltaNet, 1.05× forgetting attention. Equal weight for the three published family geomeans on Hopper against FLA. Excludes comparisons on other hardware. The date is the July 2026 DL4C workshop presentation. | [source](https://openreview.net/pdf/b635c08f50c0b6b899b8847fd4078ce6d74699ec.pdf) |
| Single Kernel | 2026-07-12 | Triton: fused RoPE | 3.9999× | Transformers eager rotate-half implementation | All six sequence lengths: 3.0×, 5.4×, 3.6×, 3.8×, 4.2×, 4.4×. Unmerged PR microbenchmark. GB10, FP16, sequence lengths 256–8192. Equal weight for all six published speedups. Compares the eager path to a third-party fused kernel. | [source](https://github.com/huggingface/transformers/pull/47278) |
| Single Kernel | 2026-07-29 | AgenticCANN | 6.4159× | Standard PyTorch RMSNorm on Ascend | Two Pangu RMSNorm shapes: 6.65× and 6.19×. RMSNorm execution-time table. Equal weight for shapes (1,1,1536) and (1,26,1536). These are operator timings, separate from model inference speed. | [source](https://arxiv.org/abs/2607.26661) |
| Multi Kernel | 2025-07-16 | Kevin (mixed) | 1.1× | PyTorch eager | Table 1. Evaluation mixes single operators and fusion tasks (20 held-out KernelBench tasks plus 80 new tasks). Best of 16 trajectories per task; incorrect trajectories score zero. The 180 tasks are training data. | [source](https://arxiv.org/pdf/2507.11948) |
| Multi Kernel | 2025-07-18 | CUDA-L1 (KB L2) | 2.91× | Torch Compile (A100) | KernelBench Level 2 operator sequences. The Torch Compile row reports a 2.91× mean on A100. The 2.77× mean pools all three levels. | [source](https://arxiv.org/abs/2507.14111) |
| Multi Kernel | 2025-11-21 | PIKE-B (L3-pike) | 2.88× | PyTorch eager on H100 | Figure 3 and task-wise results. PIKE-B on the 30 Level 3-pike model subgraphs; the authors use a clamped geometric mean. | [source](https://arxiv.org/abs/2511.16964) |
| Multi Kernel | 2026-02-27 | CUDA Agent (KB L2) | 2.8× | torch.compile | Table 1, CUDA Agent, Level 2. This row covers operator sequences eligible for fusion. The 2.11× overall entry also includes Levels 1 and 3. | [source](https://arxiv.org/abs/2602.24286) |
| Single Instance | 2026-03 | Bespoke OLAP | 11.78× | DuckDB v1.1.4 | TPC-H SF20 total across the query workload. Per-query medians, maxima and CEB results use other aggregates. | [source](https://ucbskyadrs.github.io/blog/bespoke-olap/) |
| Single Instance | 2026-04 | CoreML EP | 1.1161× | ONNX Runtime CoreML EP before patch | Mean latency 3.798→3.403 ms. YOLOv10n, M3 Max, MLProgram, batch 1, 1,500 pooled iterations. The upstream squash commit records both timings. | [source](https://github.com/ROCm/onnxruntime/commit/d0203e1c4238bed871b69ddb8f8c0b7857760c29) |
| Single Instance | 2026-05-07 | VibeServe (H100) | 1.05× | SGLang, Llama-3.1-8B-Instruct | Token throughput +5% vs SGLang. Scenario A, Figure 3. Llama-3.1-8B on one H100. Uses the standard serving throughput comparison. The separate MacBook, speech and image cases have different baselines and metrics. | [source](https://arxiv.org/abs/2605.06068v2) |
| Single Instance | 2026-05-20 | InferenceBench | 0.7008× | SMAC hyperparameter search | Table 2 aggregate scores 8.08× and 11.53× vs the shared naïve baseline. Single H100, two-hour budget. Claude Sonnet 4.6 and SMAC aggregates use the same four serving scenarios. Shown as the ratio of their published aggregate scores. | [source](https://arxiv.org/abs/2607.20468v1) |
| Single Instance | [2026-05-22](https://mlsys.org/media/SponsorLightningTalks/sponsors/MLSys%202026/3-amazon-loc3.pdf#page=16) | Trainium MoE (E2E) | 4.12× | AWS competition Qwen3-30B-A3B implementation | NKI-MoE report, abstract. Full model inference on a single Trainium3 chip after replacing multiple kernels. The project README confirms the one-chip deployment. | [source](https://raw.githubusercontent.com/thustorage/NKI-MoE/main/Report.pdf) |
| Single Instance | 2026-06-01 | KForge | 1.0212× | TensorRT-LLM v1.3.0rc9 | Output throughput +2.12%. Table II. End-to-end gpt-oss-20b decode on B200, means over seven iterations. This is the system measurement after integrating the optimized kernels. | [source](https://arxiv.org/abs/2606.02963) |
| Single Instance | 2026-06-21 | Sol Video (1 GPU) | 2.5676× | SGLang video diffusion pipelines | LTX-2.3 2.38×, SANA-Video 2.77×. Table 1. Equal weight for the two single-B200 end-to-end latency ratios. Cosmos3-Super uses four B200s with sequence parallelism and is recorded separately. | [source](https://arxiv.org/abs/2606.23743v2) |
| Single Instance | 2026-07-07 | Gemma4 serving | 1.309× | TensorRT-LLM main (f4742f6868) | Output throughput +30.9%. Unmerged PR benchmark. Single B200, Gemma-4-31B-IT-NVFP4, 1,024 prompts at concurrency 1,024. 1,324.44→1,732.96 output tokens/s. | [source](https://github.com/NVIDIA/TensorRT-LLM/pull/16033) |
| Multi-Instance / Distributed | 2024-10-21 | Runtime Mapper | 0.9197× | Expert-written Legion mappers | Table A1 mean normalized throughputs: 1.33, 1.01, 1.03, 1.09, 0.86, 0.57, 0.98, 0.52, 1.25. §5 and Table A1. Equal weight for the nine benchmark means over five runs, including failed runs as scored in the paper. Tasks and data are mapped across processors on one four-P100 node. 1.34× is the best Circuit run. | [source](https://arxiv.org/abs/2410.15625v4) |
| Multi-Instance / Distributed | 2026-03-13 | TorchAO FP8 training | 4.2× | TorchAO main, FP8 training | End-to-end training on 8×MI300X, batch 4, torch.compile enabled on both sides. Approximately 2,480→10,500 tokens/s. | [source](https://github.com/pytorch/ao/pull/4069) |
| Multi-Instance / Distributed | 2026-05-07 | VibeServe (TP/EP) | 2.333× | Ported, VibeServe-tuned SGLang | Peak SLO goodput: 2,242 vs 961 tok/s. Scenario B, Figure 4. Four MI300As with tensor/expert parallelism. Both use MTP k=3. The authors used VibeServe to port and tune the comparison stack. | [source](https://arxiv.org/abs/2605.06068v2) |
| Multi-Instance / Distributed | [2026-05-21](https://mlsys.org/virtual/2026/poster/3843) | PROMPTS | 2.1561× | Starting TPU sharding configurations | Fig. 1 mean throughput improvement +115.61%. Figure 1 and Tables 1–2. Eight distributed TPU workloads. Relative to the starting configuration in each case; the black-box search found the same final gains with more trials. | [source](https://storage.googleapis.com/gweb-research2023-media/pubtools/1038279.pdf) |
| Multi-Instance / Distributed | 2026-06-21 | Sol Video (4 GPUs) | 2.27× | SGLang Cosmos3-Super deployment | Table 1 and §5.1. Cosmos3-Super uses sequence parallelism across four B200s. This row is independent of the two single-GPU models. | [source](https://arxiv.org/abs/2606.23743v2) |
| Multi-Instance / Distributed | 2026-07-19 | verl FSDP1 sync | 1.4964× | verl FSDP1 before deferred sync | FSDP1 affected-path medians 1.301×, 1.534×, 1.679×. Two CPU Gloo ranks on M3 Max. Equal weight for accumulation 2, 4 and 8. Accumulation 1 is a no-op control. Measures optimizer-step synchronization on the affected path. | [source](https://github.com/verl-project/verl/pull/7095) |
| Multi-Instance / Distributed | 2026-07-24 | DSpark TP | 1.0352× | vLLM sharded DSpark head | TP2 161.5→166.8 and TP4 207.0→214.8 tok/s. Qwen3-14B, B300, batch 1, dummy weights. Equal weight for TP=2 and TP=4 throughput ratios. | [source](https://github.com/vllm-project/vllm/pull/49731) |

</details>

---

## Contributing

Have a paper, benchmark, measurement, or correction to share? **Ask your agent** to read [CONTRIBUTING.md](CONTRIBUTING.md), verify the change against the original source, and open a pull request.

If you find this list useful, please consider giving it a ⭐.
