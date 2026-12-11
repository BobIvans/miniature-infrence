# TASK 003 — Inkling 2 Mini / One MI300X / 300M-Hour Optimization Campaign

**Date:** 2026-12-10  
**Status:** PROPOSED OWNER-DIRECTED RESEARCH ROADMAP — not a qualified serving profile or achieved benchmark.  
**Hardware:** exactly one physical AMD Instinct MI300X, gfx942, 192 GB HBM3.  
**Model candidate:** Thinking Machines Inkling 2 Mini using Seekr's ROCm FP8 conversion and custom serving branch.  
**Primary engine candidate:** the exact Seekr ROCm vLLM branch used by its published validation, with AITER enabled.  
**Related work:** Task 001 agent shell; Task 002 DeepSeek-1017 feasibility; INF-074..079 benchmark/goodput; PR #120 observation/distillation/memory specification; Studious Pancake RepoIntel.

## 0. Mission and target semantics

Build the most efficient reproducible coding-agent inference service that one physical MI300X can actually sustain, and direct coding agents toward measured bottlenecks rather than another generic list of optimizations.

The ambitious research target is **300,000,000 committed code-output tokens/hour**, equal to **83,333.33 code-output tokens/second** sustained. It is not a forecast, current result, acceptance promise or reason to weaken quality gates.

Keep two variants distinct:
- **300M committed total output tokens/hour** = 83,333.33 committed output TPS.
- **300M committed code-output tokens/hour** = 83,333.33 committed code-output TPS; total output must be higher whenever code is less than 100% of output. This is the stricter coding target already represented by INF-079.

Also report accepted code tokens, reasoning-output tokens, verified patches/tasks per hour, total tokens, input, cached input, uncached prefill and rejected speculative drafts separately. The cumulative 300M coding-token service allowance is a separate resource budget, not GPU throughput.

Primary product outcome: verified coding goodput per hour and per dollar. Raw TPS is a capacity metric, not a quality metric.

## 1. Verified model, hardware and compatibility evidence

### Inkling 2 Mini

Thinking Machines' model card specifies:
- 26.4B total parameters and 5.4B active parameters with the default three loop passes;
- 3.4B active parameters for one pass through the looped middle layers, with each additional pass adding about 1.0B;
- a 24-layer decoder-only MoE with the middle 12 layers run three times;
- 8 of 128 experts routed per layer/token;
- hybrid local/global attention and up to 1M context;
- mixed native NVFP4 and MXFP8 numerics.

Do not incorrectly call 3.4B the three-pass active count. The three-pass active count is 5.4B.

### MI300X roofline sanity check

AMD specifies one MI300X with 192 GB HBM3, 5.3 TB/s peak theoretical memory bandwidth, 2.61 PFLOP/s peak FP8 and 1.3 PFLOP/s peak BF16/FP16. These are hardware ceilings, not application-throughput promises.

A first-order check for 300M total output tokens/hour:
- 5.4B active parameters × approximately 2 FLOPs/parameter ≈ 10.8 GFLOPs per generated token;
- 10.8 GFLOPs × 83,333 tokens/s ≈ 0.9 PFLOP/s;
- approximately 34.5% of theoretical dense FP8 peak before attention, MoE routing, non-FP8 operators, sampling, cache traffic, kernel inefficiency and system overhead.

For 300M code-output tokens/hour, if fraction c of output is classified as code, total output must reach 83,333.33 / c tokens/s. The simplified compute estimate becomes approximately 0.9 / c PFLOP/s. Measure c from coding-agent traces; never assume it.

This is not a complete roofline. For MoE batching, per-token active parameters are not equal to unique expert-weight bytes read per scheduler iteration: a large batch can touch many or nearly all experts. Instrument unique experts touched, expert bytes, tokens per expert, padding waste, dispatch cost and achieved HBM traffic.

### Published Seekr MI300X result

Seekr publishes an experimental E4M3FNUZ row-scaled FP8 conversion of Inkling 2 Mini and a ROCm vLLM recipe validated on one MI300X (gfx942). Its conversion scan covers 24.46B expert values and reports 2.41% relative RMS reconstruction error against upstream quantized expert weights. The package is approximately 29 GB. This is a conversion error metric, not a model-quality score.

Its reported workload uses a 32,768-token prompt and 384 generated tokens per request:

| Workload | Concurrency | Decode tokens/s | End-to-end output tokens/s |
|---|---:|---:|---:|
| Technical documents | 1 | 246.3 | 88.8 |
| Technical documents | 8 | 1,190.9 | 122.2 |
| Prose | 8 | 645.5 | 106.9 |

These are vendor-published validation results and must be independently reproduced before becoming our baseline. The 1,190.9 decode TPS result is about 70× below 83,333.33 TPS; 122.2 end-to-end output TPS is about 682× below it. This comparison is indicative only: workload, code-output fraction and sustained duration are not identical to our target.

The published Seekr launch recipe is a starting point, not a saturation result. It uses TP=1, max sequences=8, max batched tokens=2,048, GPU memory utilization=0.65, prefix caching disabled, decode graph buckets 1/2/4/8, DSpark with 7 draft tokens and AITER enabled. The 8-sequence cap means the published result does not show performance at larger batch sizes. Raising concurrency must not be assumed to scale linearly.

### Upstream support versus custom fork

Current vLLM supported-model documentation lists Inkling 2 Mini's looped architecture as unsupported on ROCm and lists LoRA as unsupported for this ROCm model path. Seekr's custom ROCm vLLM branch and converted weights demonstrate a candidate path, not upstream vLLM support.

Requirements:
- pin Seekr branch commit, container, ROCm, PyTorch, vLLM, AITER and checkpoint hashes;
- verify model load, correctness, tool calls, cancellation and long-context behavior;
- record upstream and custom-fork profiles separately;
- do not assume online LoRA works on this ROCm path;
- if the custom branch cannot be reproduced, return BLOCKED_UNQUALIFIED rather than silently switching engine or model.

AITER supports gfx942 generally, but that does not prove each Inkling-specific operator or dtype path uses an optimized AITER kernel. Capture the actual backend/operator path.

## 2. Optimization order: measure first, then attack the bottleneck

Do not start by implementing custom kernels. First reproduce the baseline, identify the roofline and profile the top bottleneck. Each optimization is an isolated, reversible ablation.

### P0 — exact baseline, capacity sweep and instrumentation

1. Reproduce the Seekr profile and exact published workload as closely as possible; record deviations.
2. Pin model/tokenizer/checkpoint/conversion hashes, Seekr commit, container digest, driver, ROCm, PyTorch, vLLM, AITER, compiler and launch settings.
3. Add an exclusive single-card benchmark lease. No two benchmark experiments may contend for the MI300X.
4. Sweep active decode concurrency progressively: 1, 2, 4, 8, 16, 32, 64, 96, 128 and higher only when engine, HBM and KV gates permit.
5. Sweep prompt/output lengths separately: short-context decode saturation, medium coding prompts, 32K reproduction, long-context pressure and real repository task replay.
6. Measure output TPS, code-output TPS, accepted code TPS, verified patches/tasks/hour, TTFT, TPOT/ITL, p50/p90/p99, queue delay, errors, retries and sustained soak.
7. Capture GPU busy/compute utilization, achieved HBM bandwidth and bytes, HBM allocation, KV blocks/tokens, host-to-device traffic, clocks, power, temperature, CPU saturation, tokenization and kernel-launch gaps.
8. For MoE capture expert routing histograms, unique experts touched per iteration/batch, tokens per expert, expert GEMM dimensions, grouped-GEMM utilization, padding/wasted rows, dispatch time and expert-weight bytes read.
9. Keep active decode streams distinct from sessions waiting for tools, tests, CI, repository retrieval or approval.

Never count prefill or cached input as output. Never count unaccepted speculative drafts. Never infer sustained performance from a short burst.

### P1 — batching, memory and runtime scheduling

Test one variable at a time:
- max sequences and batch size, using the progressive sweep above;
- max batched tokens around the AMD ROCm guide's suggested 8K–64K range, retaining the Seekr 2K baseline;
- scheduler interval, continuous batching and decode admission;
- GPU memory utilization above the current 0.65 only with measured allocator/KV headroom;
- graph capture sizes beyond 1/2/4/8 only if the exact ROCm engine/model path supports them and capture memory is measured;
- chunked prefill and prefill/decode fairness under mixed coding traffic;
- exact-prefix/automatic prefix caching on repeated-prefix workloads; retain an off variant for decode-only tests;
- KV cache dtype/layout/block policy and eviction behavior;
- AITER versus supported Triton/other backends for each exact operator and dtype.

AMD documents an AITER KV cache layout option for high-concurrency MHA workloads at 32 or more requests. Apply it only after confirming Inkling uses the compatible AITER MHA/FA backend. Do not copy generic flags without checking the selected path.

### P1 — MoE and kernel optimization

Profile the exact model before kernel work. Prioritize:
1. expert dispatch, token sorting, grouped GEMM shape efficiency and routing imbalance;
2. AITER fused-MoE kernel selection and online tuning when the supported path requires it;
3. block-scaled/row-scaled GEMM efficiency and weight layout;
4. attention kernels for Inkling's actual hybrid local/global pattern;
5. quantize/dequantize, RMSNorm, RoPE, sampling and loop-boundary overhead;
6. launch overhead and graph replay gaps;
7. memory coalescing, expert-weight reuse and HBM bandwidth efficiency.

Candidate kernel sources: ROCm AITER, Triton/Gluon, Composable Kernel and FlyDSL. Do not import an entire competing inference engine for one operator. Pin source commit/license and keep a correctness/reference kernel. Only optimize hotspots shown in a profile. No local speedup claim without end-to-end measurement.

### P1 — DSpark speculative decoding

The Seekr recipe already includes bundled DSpark with 7 speculative tokens. Treat it as a tunable baseline, not a guaranteed speedup.

Sweep supported draft configurations and record proposed, accepted and rejected tokens; acceptance length/rate by position; verification compute/latency; output TPS; TPOT; quality; stop/tool-call correctness. Evaluate at low and high concurrency because the best draft length may change with batch size. Unaccepted drafts never count as committed output.

### P2 — adaptive loop compute and runaway-loop watchdog

Evaluate the separate variable-loop research checkpoint as a distinct model revision. Compare fixed 1/2/3/4+ pass configurations on matched tasks and quality tests. Only then test per-request adaptive routing from calibrated uncertainty, task complexity or verifier signals.

Do not claim per-token dynamic routing exists just because a research checkpoint exposes a configurable loop count. Do not assume entropy alone is reliable confidence. Record chosen loop count, reason, latency, quality and recovery behavior.

Add a watchdog for repeated outputs, repeated tool calls, unchanged diffs, recurring test failures and cycles without new evidence. It must cause a bounded pivot or stop, not another unbounded reasoning loop.

### P2 — model portfolio and verified student specialization

If Inkling reaches a measured compute/memory ceiling far below the target, benchmark smaller open-weight or distilled specialists as separately named candidates. Never silently relabel another model as Inkling. Compare accepted coding quality, tool correctness, long-task reliability, throughput, cost and independent task success.

Use deterministic tools for formatting, schema validation, parsing, search and test orchestration; small models for low-risk classification/extraction; Inkling for complex coding; and a separate reviewer/evaluator for independent verification. Faster generation does not meet the target if verified code quality materially falls.

## 3. Autonomous Strategy Intelligence Agent — coding-agent direction

Build a closed-loop optimization agent, not another research-summary chatbot.

**Collect source → Normalize hypothesis → Search current code/RepoIntel → Classify status → Identify bottleneck → Rank measured value → Create bounded work package → Assign isolated coding agents → Test → Acquire exclusive GPU lease → Run paired experiment → Independent evaluation → Store receipt → Promote/reject → Select next experiment.**

Required functions:
- ingest papers, official docs, X discussions, benchmark logs, model cards, issue/PR threads and user research;
- preserve URL, publication date, event date, exact commit and evidence;
- normalize each idea with target bottleneck, preconditions, model/hardware compatibility, expected metric, quality risk and kill criteria;
- search Miniature source and Studious RepoIntel before proposing code;
- classify ideas as merged runtime, merged docs, open implementation, open spec, partial, missing, incompatible or research-only;
- deduplicate overlapping proposals without losing distinct mechanisms;
- rank candidates by expected quality-adjusted throughput lift, evidence strength, cost, regression risk, compatibility and dependency readiness;
- generate a DAG with one owner/task, isolated worktrees, declared files/symbols, budgets, acceptance tests and rollback;
- enforce the exclusive MI300X benchmark lease;
- store positive and negative receipts and update the next recommendation;
- show a compact Russian operator summary: current action, result, blocker and evidence links. Technical specs, source code, task packets and PR text remain English.

The agent must not invent benchmark improvements, treat paper speedups as local results, multiply independent speedups or replace raw evidence with generated summaries.

### Coding-agent role split

| Role | Owns | Must not do |
|---|---|---|
| Coordinator / Strategy Intelligence | Repo audit, hypothesis ranking, task DAG, interface freeze, integration queue | Implement everything or self-approve |
| Runtime qualification engineer | MI300X fingerprint, Seekr/vLLM profile, model load, serving health | Approve its own benchmark |
| Kernel / MoE performance engineer | AITER, expert routing, GEMM, attention, graphs and profiler-led kernels | Tune blind or weaken quality gates |
| Benchmark / capacity engineer | Replay corpus, concurrency sweeps, receipts and roofline | Change candidate code or holdout tests |
| Agent-systems engineer | Worker adapters, resource admission, task leases, event/status and stop controls | Equate logical agents with active decode streams |
| Independent evaluator | Protected quality suite, correctness, task replay and regression | Implement the candidate being evaluated |
| Security / reliability reviewer | Capability boundaries, dependency/license audit, failure/halt tests | Self-approve production privileges |

Start with 3–5 focused workers plus coordinator and independent evaluator. Expand only when task independence and integration capacity are demonstrated. Code/research work may proceed in parallel; the one MI300X benchmark lease remains exclusive.

## 4. Future model-learning and weight-space research

This extends the Observation Distillation / Memory Gate direction in Miniature PR #120. Reuse the canonical EventStore, MemoryArchive, task ledger, RepoIntel graph, evaluator, resource governor and benchmark receipts. Do not create a second memory database or scheduler.

### GoldenTrajectoryBuffer

Store validated task episodes: task/goal and repository SHA; exact context capsule and evidence refs; visible outputs and tool calls; deterministic tool results; diffs/artifact hashes; tests/evaluator labels and failure codes; token/latency/resource measurements; model/runtime/checkpoint/adapter revisions; permission, retention and deletion metadata.

Do not capture hidden provider chain-of-thought or use unreviewed transcript text as training targets. Distinguish user statements, assistant proposals, tool evidence and evaluator-verified outcomes.

### Permissioned self-distillation and adapters

Proposed route:
1. collect licensed/consented task examples and independent verifier labels;
2. deduplicate and remove secrets/credentials and unrelated private data;
3. create train/validation/held-out splits with leakage checks;
4. distill successful tool-use, planning, repair and constraint-following into a separate candidate;
5. evaluate coding, tool-call, multilingual, safety and long-horizon behavior;
6. version adapter/base/dataset and issue a model receipt;
7. promote only after the independent quality gate; retain rollback.

Methods to investigate: offline LoRA/adapters, on-policy self-distillation, failure-driven corrective examples, periodic adapter refresh, selective test-time adaptation and specialist adapters for planning, code repair, tool use and memory updates.

**Current blocker:** official vLLM documentation lists LoRA as unsupported for the Inkling 2 Mini ROCm path. This work is research-only until a compatible route is demonstrated. Do not claim online LoRA updates are available on the Seekr MI300X profile.

Do not mutate active base weights during serving. Train a separate candidate in a reserved resource window with a stable rollback target.

### Dynamic routing and latent-space modulation

Research dynamic expert routing, loop-depth selection, memory-conditioned gating, residual-stream steering and small task-specific adapters as separate hypotheses. External memory retrieval is not equivalent to changing model weights. Temporary test-time adaptation needs a reversible state boundary. No technique becomes an implementation requirement until Inkling exposes a supported hook and the benchmark proves a quality-adjusted benefit.

### Theta / weight-space learning

Weight Space Labs released Theta on 2026-12-08. It is a 3B model trained on weights from 50,000 curated open-weight networks, selected from a pool of more than 3.2M models. Its reported experiments concern encoding/decoding, refinement and latent optimization; showcased task-optimization examples use small networks such as a CNN, tiny ViT and MLP.

Theta is **research-only** here. The release does not establish that it can safely edit, optimize or reconstruct Inkling's 26.4B MoE weights, looped architecture or quantization formats. First test on a small adapter or compact model, with reconstruction/evaluation/rollback. Do not put Theta in the serving hot path or let it write production weights.

Every candidate model/adapter/loop/routing policy needs immutable identity, training-data provenance, base revision, evaluation-suite version, scorecard, hardware/runtime compatibility, resource cost and rollback pointer.

## 5. Proposed work packages

These extend the existing INF-058..082 backlog; they are future work, not merged implementation.

| ID | Priority | Work package | Output |
|---|---|---|---|
| INF-083 | P0 | Inkling / Seekr ROCm single-MI300X qualification | Exact compatibility, reproducible launch, correctness and baseline receipt |
| INF-084 | P0 | Inkling workload corpus, decode saturation and concurrency sweep | Fixed manifests, safe 1..256+ sweep, long soak and per-workload metrics |
| INF-085 | P1 | MoE/AITER profiler-led optimization | Expert telemetry, kernel attribution and controlled ablations |
| INF-086 | P1 | DSpark speculative decoding tuning | Accepted/rejected draft telemetry and batch-aware best config |
| INF-087 | P1 | Adaptive loop controller and runaway-loop watchdog | Variable-loop comparison, bounded control and repeated-action detection |
| INF-088 | P1 | Autonomous Strategy Intelligence optimizer | Repo-aware ranking, work DAG, experiment choice and evidence memory |
| INF-089 | P2 | GoldenTrajectoryBuffer and permissioned learning dataset | Source-linked, verifier-labeled examples with privacy/retention/split controls |
| INF-090 | P2 | Self-distillation, adapter/LoRA and test-time adaptation lifecycle | Offline candidate training and registry; blocked for ROCm until support is proven |
| INF-091 | P3 | Theta / weight-space feasibility | Adapter/small-model reconstruction and latent-optimization experiment |
| INF-092 | P1 | Candidate promotion, canary, scorecard and rollback gate | Immutable model profile, quality floor and rollback proof |

Existing 48-strategy catalogue, cache/context/scheduler strategies and INF-058..082 remain canonical. Do not duplicate them.

## 6. First execution sequence — the next problems

1. **INF-083: reproduce the exact candidate.** Audit upstream vLLM support, Seekr fork commit, checkpoint hashes, conversion manifest, launch arguments and dependencies. Produce a pass/fail compatibility matrix. No GPU spend/launch without prospective owner approval.
2. **INF-084: make the baseline measurable.** Reproduce published 1/8 concurrency runs, then expand sequence/batch sweeps with controlled prompt/output distributions. Build profiler and receipts before custom-kernel work.
3. **Choose the largest measured bottleneck.** Under-utilized GPU → batch admission, graphs, dispatch and launch gaps. HBM saturated → expert traffic, memory layout, quantization and MoE reuse. Compute saturated → fused GEMM/attention and loop count. KV saturated → cache policy, context routing and safe admission.
4. **INF-085/086: optimize the hot path.** AITER/MoE and DSpark are independent ablation families; run one at a time and preserve baseline.
5. **INF-087: quality-per-compute.** Compare variable-loop research checkpoint and watchdog behavior on identical coding tasks.
6. **INF-088: direct the swarm.** Automate ranking/dispatch only after real benchmark receipts exist.
7. **INF-089..092: compound experience.** Collect verified episodes first; add adapter training only after compatibility, permission and holdout evaluation. Explore Theta on small artifacts, not live Inkling weights.

Research milestones:
- 30M/hour = 8,333.33 committed tokens/s;
- 100M/hour = 27,777.78 committed tokens/s;
- 300M/hour = 83,333.33 committed tokens/s.

Publish total-output and code-output ladders separately. A short peak run is exploratory; the headline requires warmed sustained tests, multiple repetitions, quality checks, latency/errors and raw receipts.

## 7. Acceptance and safety gates

Accept only when exact hardware is one MI300X/gfx942; model/runtime/kernel hashes are pinned; workload/concurrency/duration are declared; run uses an exclusive GPU lease; output/code/reasoning/input/cache/prefill/rejected drafts are separate; independent coding evaluation passes; latency, errors, HBM/KV, achieved bandwidth, power/clocks/thermal and resource use are captured; at least three measured repetitions plus a sustained soak support headline claims; and negative results remain visible.

Cloud spend, model downloads, GPU starts, provider spend, production deployments and merges require the appropriate explicit owner approval.

Maintain:
- live_enabled=false
- sign_enabled=false
- send_enabled=false
- execution_authority=NONE
- no automatic merges
- no unapproved compute spend

## 8. Source references

- AMD MI300X specs: https://www.amd.com/en/products/accelerators/instinct/mi300x.html
- AMD ROCm vLLM V1 performance guide: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- Thinking Machines Inkling release: https://thinkingmachines.ai/news/inkling-2-mini/
- Inkling model card: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Seekr Inkling FP8 ROCm conversion and single-MI300X benchmark: https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
- vLLM supported-models / ROCm caveats: https://docs.vllm.ai/en/latest/models/supported_models/
- ROCm AITER: https://github.com/ROCm/aiter
- Weight Space Labs Theta: https://weightspacelabs.ai/theta/
- Existing benchmark contract: docs/benchmarking/BENCHMARK_CONTRACT.md
- Existing 300M code-output qualification package: INF-079
- Observation / distillation / adaptive-memory spec: Miniature PR #120 (Draft, not merged)
- Repo intelligence: BobIvans/studious-pancake

## 9. Handoff

The first coding-agent response must be a short Russian status summary: repository SHA/PR state, model/runtime support verdict, reproduced/not reproduced evidence, top three telemetry-backed bottlenecks, next bounded packages/dependencies, and whether GPU execution occurred with owner approval.

Do not return a huge unranked optimization catalogue. The Strategy Agent reads the evidence and assigns the next experiment; the operator sees compact status and can expand the traces/artifacts.


## 10. Additional required engineering direction

Before implementing model-specific kernels, execute the platform and agent-continuity work in [MI300X System Capacity and Agent Memory Continuity](../architecture/MI300X_SYSTEM_CAPACITY_AND_AGENT_MEMORY_CONTINUITY.md).

This adds two explicit requirements:
- qualify the complete host/CPU/NUMA/PCIe/firmware/HBM/runtime path and profile the request-to-token waterfall, including Inkling's per-pass KV and convolution-state caches;
- externalize durable agent task state through checkpoint → verify → handoff/release → context recompile → resume, so workers can be replaced without losing evidence or repeating accepted work.

Reuse Task 001's task ledger and leases, MemoryArchive, Observation Distiller, RepoIntel and evidence store. Do not build duplicate memory/scheduler/graph systems. Model KV cache and durable agent memory remain separate. Agent count must not control GPU decode concurrency.


## 11. Dual-model portfolio extension — Nanbeige workers + Inkling senior reviewer

The new [MI300X Dual-Model Dynamic Inference Portfolio](MI300X_DUAL_MODEL_DYNAMIC_INFERENCE_PORTFOLIO.md) extends Task 003 with a second model candidate and a model-aware serving policy.

**Portfolio decision (proposed, unqualified):**
- Nanbeige4.3-3B is the high-volume worker candidate for short-turn extraction, tool use, test-failure triage and bounded patch alternatives.
- Inkling 2 Mini remains the senior architecture/review and selective vision candidate. Route only the best small shortlist and high-complexity cases to it; its review is advisory and independent evaluation remains authoritative.
- Deterministic repository retrieval, parsers, static analysis, tests and evaluators should handle work that does not require model inference.
- Logical worker sessions are not active GPU decode streams. Begin isolated concurrency sweeps at 1/2/4/8 and scale only when accepted coding goodput, p95 latency, error rate and memory headroom support it.

**Critical compatibility boundary:**
- Nanbeige's generic model-card SGLang recipe is not proof of ROCm/gfx942 compatibility. INF-096 must qualify exact SGLang/vLLM builds, model-loop cache correctness, tool parser and BF16 baseline on MI300X before any serving claim.
- Inkling's first MI300X candidate remains the exact pinned Seekr ROCm vLLM fork and converted checkpoint. The current published SGLang support matrix does not qualify Inkling on MI300X; do not silently substitute upstream SGLang or upstream vLLM.
- The 110 GB / 70 GB split and independent 0.57 / 0.36 server fractions are not approved co-host settings. INF-097 must measure actual weights, KV pools, graph/workspace, runtime peak and guard headroom, then serialize startup under one physical-GPU memory ledger.
- Start SPX/NPS1 as the whole-device baseline. DPX/NPS2 is a separate owner-approved experiment; CPX/NPS4 is not an initial full-Inkling profile.

**KV and context policy:**
- Treat published KV arithmetic as an architectural payload estimate, not the serving allocator's measured reservation. Nanbeige's two loop passes require pass-specific cache accounting; Inkling has 40 local-window and 8 global attention layer-visits at its configured three-pass depth, plus separate convolution-state/runtime costs.
- The detailed per-context tables and Nmax formula live in the dual-model portfolio document. Runtime allocation, not spreadsheet estimates, is the source of truth for max active sequences.
- Use dynamically compiled 4K–8K working ContextPacks for ordinary coding, 8K–16K for patch review and 16K–32K for complex debugging. Expand to 64K+ only when relevant evidence requires it.
- "Unlimited memory" means durable external task history plus progressive retrieval, not unlimited prompt or live KV. Start compaction at 70–75% of the configured working window and at task/handoff/milestone boundaries. Keep raw source evidence addressable and preserve provenance; do not persist hidden model chain-of-thought.

**New proposed work packages:** INF-095 dual-model router; INF-096 Nanbeige ROCm qualification; INF-097 co-resident HBM/KV reservation and two-engine qualification; INF-098 routing/quality evaluation; INF-099 dynamic ContextPack and model-aware KV admission; INF-100 low-compute PC/voice observation. All remain proposed and must pass owner approval, compatibility and independent evaluation gates.

No co-resident server, model download, GPU execution, hardware change, provider spend, deployment or merge is implied by this extension.


## 12. Local Google memory search, ingestion and decision engine

The new [Local Google — Memory Fabric, Hybrid Search and Decision Engine](../architecture/LOCAL_GOOGLE_MEMORY_FABRIC_RETRIEVAL_AND_DECISION_ENGINE_2026-12-11.md) specification fills the data collection, durable transfer, search-index, graph-ranking and bilingual context-normalization gaps around the existing memory architecture.

Reuse PR #94's typed identity/provenance graph, EventStore, Task Ledger, ReviewBundle, hybrid retrieval and multi-index chunking; reuse PR #120's selected-source observation, raw evidence archive, Universal Distiller, Memory Gate, MemoryArchive and adaptive Context Compiler; reuse Studious Pancake RepoIntel for SHA-bound repository/function retrieval. Do not introduce a second knowledge graph, event store, archive, scheduler or task ledger.

New design requirements:
- selected-source ingestion with a durable local outbox, immutable artifact hashes, idempotent cursors, resumable transfer and partial-import receipts;
- CPU-first exact, multilingual lexical/BM25, entity, vector and query-conditioned graph retrieval, fused by RRF and evidence-aware reranking;
- typed episodic/relational/action/outcome records with provenance, observed-time, valid-time, verification, ACL and supersession/conflict links;
- Pydantic/JSON Schema validation, Arrow/Parquet for bulk data only, DuckDB FTS as an optional rebuildable projection, and a vector-index adapter selected by benchmark;
- DuckDB VSS/HNSW remains experimental pending durability/recovery and recall/p95 evaluation; it must not become canonical memory storage;
- FastText language identification and multilingual CPU embeddings are candidates, but no unmeasured per-event latency promise;
- RU↔EN translation is a derived sidecar/context view. Tree-sitter and a Markdown parser protect code, identifiers, links and source hashes; Python docstrings are not rewritten automatically;
- MCTS is offline/replay-only until it beats deterministic best-first/beam search on evaluator-owned holdouts at comparable budgets;
- PC/voice capture reuses PR #120/INF-100, is explicit and revocable, uses Windows UI Automation and VAD-gated encrypted audio, and does not become covert surveillance.

New proposed work packages INF-101..INF-107 cover durable ingestion/transfer, Local Google retrieval, temporal GraphRank, CPU multilingual embeddings, code-safe RU/EN translation, bounded typed planning and the end-to-end retrieval benchmark. They remain proposed and must be reconciled with PR #94's mission manifest and PR #120's observation DAG before implementation.

No service is deployed, no throughput or retrieval latency is claimed, and no model download/GPU launch/provider spend/deployment/merge is authorized by this specification.


## 13. Pre-launch capacity and evolutionary coding strategy

The new [MI300X Pre-Launch Capacity and Evolutionary Swarm Playbook](MI300X_PRELAUNCH_CAPACITY_AND_EVOLUTIONARY_SWARM_PLAYBOOK_2026-12-11.md) and [Small-Model Agent Brief](MI300X_SMALL_MODEL_AGENT_BRIEF_2026-12-11.md) are the implementation-facing entrypoints for small English coding models.

The operating decision is **independent divergence first, evidence exchange second, selective expert review last**:
- Start with three Nanbeige candidate roles: correctness/minimal, performance/resource and alternative/robustness.
- Run deterministic tests/static checks/benchmarks before cross-pollination.
- Keep a diverse 3–5 candidate Hall of Fame and revise only the top two using compact diffs and exact failure/benchmark receipts.
- Preserve a fresh independent branch where budget permits; stop after 2–3 rounds or on stagnation.
- Red-Team outputs are untrusted test proposals until checked against the task contract/reference behavior. Candidate code/tests require a real unprivileged sandbox; /dev/shm is not a sandbox.
- Inkling reviews only high-risk/cross-file/disputed tasks and the top one or two candidates. It cannot self-approve.
- Compare independent sampling, private self-revision, top-2 cross-pollination, Red-Team and selective-Inkling arms at the same total model-call/token/resource budget.
- Start active decode concurrency at 1/2/4/8 sweeps per model. Three logical candidate workers do not imply three or twenty active GPU sequences.
- Optimize accepted coding goodput and accepted tasks/hour, not raw TPS or consensus alone.

This extends W2-11/W2-15/W2-20/W2-25 and W4-08/W4-10 of PR #94. The matching canonical task is W2-27. The matching Task 003 work package is INF-108; INF-098 now includes the matched topology evaluation. No new scheduler, EventStore, evaluator, RepoIntel graph or memory archive is created.

No measured throughput uplift, sandbox qualification, multi-model fit or runtime deployment is implied by these documents.
