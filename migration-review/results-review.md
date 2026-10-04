# 测量层评审

共 70 次测量，其中 48 条为 `selected`。

## 需要人工判断的三类

1. `selected` 但目录里没有对应条目：7 个作品，需补条目或改标签。
2. 提不出加速比的测量：7 条（指标形态不是可解析的倍数，见下）。
3. baseline 无法按关键词判定是否 human SOTA：1 条——这一条直接影响图上半透明点位的解释，必须人工过。

## selected 但目录里没有条目的作品（需补条目）

- ASAP
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning
- CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning
- Hawkeye
- JAXBench / Autocomp
- Kevin: Multi-Turn RL for Generating CUDA Kernels
- LLM runtime-mapper optimizer

## baseline 判定为 unknown 的测量

| 作品 | scope | baseline 原文 | 指标 |
|---|---|---|---|
| AlphaEvolve | Single Kernel | 团队宣称与 SOTA 对比，但是原表没说具体 SOTA 是什么 | 1.23× |

## 未被选中的候选（保留可查，不参与出图）

- [NVIDIA] Fix PTX codegen segfaults on consumer Blackwell (sm [Multi Kernel] !!! 无速度指标；训练 700+ 步 0 segfault — 同工作同 scope 已有更优候选（[NVIDIA] Fix PTX codegen segfaults on consumer Blackwell (sm_120)）
- AgenticCANN [Multi Kernel] 54 operators / Ascend 910B；feasibility 57%→86%（knowledge 注入） — 同工作同 scope 已有更优候选（AgenticCANN）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×2.77 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×2.81 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×2.81 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×2.88 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×2.88 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×3.12 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- CUDA-L1: Improving CUDA Optimization via Contrastive Reinfor [Multi Kernel] ×3.12 — 同工作同 scope 已有更优候选（CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning）
- Kevin: Multi-Turn RL for Generating CUDA Kernels [Multi Kernel] 1.10× — 同工作同 scope 已有更优候选（Kevin: Multi-Turn RL for Generating CUDA Kernels）
- Optimizing PyTorch Inference with LLM-Based Multi-Agent Syst [Multi Kernel] 1.85× — 同工作同 scope 已有更优候选（Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems）
- [fsdp, perf] feat: defer gradient sync during accumulation [Multi-Instance / Distributed] FSDP2 accum=2/4/8 → 1.297×/1.545×/1.688× — 同工作同 scope 已有更优候选（[fsdp, perf] feat: defer gradient sync during accumulation）
- [Kubernetes] Detect a volume that will not bind while waitin [Multi-Instance / Distributed] 无加速比；坏卷 33s 报错 vs master 1800s；健康 RWX 卷 223s 超时→600s 内 bound — 同工作同 scope 已有更优候选（[Kubernetes] Detect a volume that will not bind while waiting for pods）
- fix(vllm): unblock InstrumentedScheduler decode benchmark in [Multi-Instance / Distributed] 无速度指标；disagg decode 自基准 0/8→8/8 — 同工作同 scope 已有更优候选（fix(vllm): unblock InstrumentedScheduler decode benchmark in disagg + at batch>1）
- Remove O(DP-world-size) overhead from distributed optimizer  [Multi-Instance / Distributed] 无实测；推导：gather 暂存内存约 2×、init 分配 O(DP×buckets)→O(buckets) — 同工作同 scope 已有更优候选（Remove O(DP-world-size) overhead from distributed optimizer init and dp_zero checkpoint paths）
- Fix RecursionError in strands, semantic_kernel, and haystack [Single Instance] 无速度指标；回归测试 0/3→3/3 通过 — 同工作同 scope 已有更优候选（Fix RecursionError in strands, semantic_kernel, and haystack autologgers with shared tracer provider）
- fix(vllm): unblock InstrumentedScheduler decode benchmark in [Single Instance] 无速度指标；agg decode 自基准 1/8→8/8 — 同工作同 scope 已有更优候选（fix(vllm): unblock InstrumentedScheduler decode benchmark in disagg + at batch>1）
- Restore mp_start_method config and add mp_forkserver_preload [Single Instance] 0.86×/0.83×（vs 旧栈仍 +17%/+20% 内存） — 同工作同 scope 已有更优候选（Restore mp_start_method config and add mp_forkserver_preload config）
- VibeServe [Single Instance] 6.27 — 同工作同 scope 已有更优候选（VibeServe）
- AccelOpt: A Self-Improving LLM Agentic System for AI Acceler [Single Kernel] 1.40× — 同工作同 scope 已有更优候选（AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization）
- CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplica [Single Kernel] 1.19× cuBLAS；1.22× PyTorch；1.17x cuBLASLt-heuristic; 1.11x cuBLASLt-AutoTuning — 同工作同 scope 已有更优候选（CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning）