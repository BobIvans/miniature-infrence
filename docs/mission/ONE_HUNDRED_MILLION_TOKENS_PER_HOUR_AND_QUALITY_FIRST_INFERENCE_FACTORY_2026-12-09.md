# 100M Tokens/Hour + Quality-First Inference Factory

**Date:** 2026-12-09  
**Owner:** Miniature Inference Factory / Command Center  
**Status:** Proposed research and engineering charter. No GPU run, model download, rental, deployment, merge or spend is claimed.  
**Scope clarification:** the primary target is 100M **delivered coding-task output tokens/hour** (27,777.78 output tokens/s) on one physical MI300X. **300M coding-output tokens/hour** (83,333.33 output tokens/s) is a separate extreme research stretch, not a forecast. The historic 30M delivered-coding-output target remains a first qualification gate. Mixed processed tokens (uncached prefill + output) are diagnostic only and never count toward the output-only target.  
**Canonical parent:** Miniature PR #94.  
**Related source plan:** `ONE_MI300X_30M_CODING_INFERENCE_OPTIMIZATION_CAMPAIGN_2026-12-09.md`.
**Related execution priority:** `MI300X_FIRST_SECOND_PROBE_AND_COMMAND_CENTER_PRIORITY_2026-12-09.md`.

---

## 1. New target and the exact arithmetic

The primary target is **100,000,000 delivered coding-task completion output tokens in one measured 3,600-second interval** on one pinned physical MI300X.

`100,000,000 / 3,600 = 27,777.78 delivered coding-task output tokens/second`.

The **300,000,000/hour stretch** requires `83,333.33 delivered coding-task output tokens/second`. This is an extreme research stretch, not a forecast or an established capability. The historic 30M delivered-coding-output/hour gate is retained as the first strict qualification rung. Input/prefill, cache-served logical input, mixed processed tokens, raw output, rejected speculative drafts, retries and duplicate delivery are separate counters and do not inflate the coding-output numerator.

There are two distinct programme objectives:

1. **Capacity objective:** 100M delivered coding-task completion output tokens/hour, counted once by eligible TaskSpec/request/sequence/delivery identity. Exclude input/prefill, cache-served logical input, rejected speculative drafts, abandoned responses, retries, duplicate delivery and non-coding workload output. The 300M/hour value is an extreme stretch on the same definition.
2. **Intelligence and work objective:** maximize validated work completed per hour without degrading task quality, safety, correctness or operator control. This is measured separately as accepted tasks, accepted patches, independent evaluation pass rate, regression rate, cost per accepted result and operator interventions.

A single GPU can potentially reach very high aggregate token rates with a small model and a batch-heavy workload. That does **not** establish frontier-model throughput, useful coding throughput or Sonnet-class reasoning. The model, benchmark suite, prompt/output distribution and quality threshold must accompany every throughput number.

### 1.1 Required counter hierarchy

| Counter | Definition | Use |
|---|---|---|
| Input tokens | Newly processed prompt tokens | Prefill cost; never output throughput |
| Cached input tokens | Prompt tokens served from a verified cache hit | Cache effectiveness; not fresh prefill |
| Prefill tokens | Newly computed prompt/context tokens | Prefill throughput |
| Raw target output tokens | Tokens emitted by the target model before delivery filtering | Diagnostic only |
| Accepted/committed output tokens | Tokens retained after any speculative verifier or runtime rejection | Decode accounting |
| Delivered output tokens | Accepted tokens actually delivered once to the caller | General output-only diagnostic | 
| Delivered coding-task output tokens | Delivered output attributed to eligible code TaskSpecs, exactly once | **100M/hour primary numerator; 300M/hour stretch** |
| Qualified processed tokens | Uncached prefill actually computed + delivered output | Secondary mixed-workload diagnostic only |
| Coding-task output tokens | Delivered tokens attributed to a declared code TaskSpec | Coding-specific throughput |
| Code artifact tokens | Tokenizer count of the actual patch/files, not all model prose | Artifact efficiency |
| Accepted goodput | Evaluator-passed tasks/patches per hour, with severity and regression checks | Primary engineering outcome |

For retries and stream reconnects, use immutable request/sequence IDs and delivery offsets so a replay cannot inflate output totals. A speculative draft token counts only after target verification and delivery. Keep reasoning tokens, tool payloads and user-visible output separately tagged where the API exposes them.

### 1.2 No unsupported multiplication

Never multiply estimated gains from quantization × AITER × batching × graphs × speculation. These optimizations interact, and some operate on mutually exclusive kernels or on different bottlenecks. A combined profile receives one matched end-to-end benchmark receipt. Local kernel speedups are not system speedups.

---

## 2. Evidence and model feasibility corrections

### 2.1 MI300X baseline reality

MI300X is a 192 GB HBM device. Public results show that throughput is highly model- and workload-dependent:

- AMD's MLPerf v4.1 reporting for a single MI300X Llama 2 70B configuration is about 3,063 offline tokens/s (with about 2,520 server tokens/s). This is a historical, model-specific result, not a ceiling for every smaller model.
- A public MI300X comparison lists batched decode above 30k tokens/s for a 0.8B-class model. This demonstrates that the 100M/hour arithmetic is not physically absurd for a small model; it does not demonstrate frontier intelligence.
- vLLM and AMD report 1.2–4.4x AITER throughput improvements for selected MHA/MLA comparisons. That result is backend/model/workload-specific and is not a universal multiplier.
- A reported 28,308 tokens/s would mathematically equal 101.9M tokens/hour, but this campaign does not accept that number as a verified single-MI300X frontier-model result until the original model, GPU count, precision, context, concurrency, measurement window and metric definition are checked.

### 2.2 Inkling 2 Mini: promising quality lane, not yet MI300X-qualified

Thinking Machines Lab describes Inkling 2 Mini as a looped MoE transformer: 26.4B total parameters, 3.4B active parameters (5.4B weight activations per token when accounting for looping), with most weights represented in NVFP4 and the final four layers in MXFP8; the published checkpoint footprint is about 20 GB. Its published scores include 48.2% on DeepSWE v1.1, 77.9% on SWE-bench Pro v2 Hard, and 79.2% on SWE-bench Verified in a bash-only setup. These are author-reported benchmark results with different harnesses and task sets; they do not prove equivalence to Claude Sonnet 5.5 or guarantee the same score in our shell.

Important limitations in the same model report include weaker results on MultiChallenge and ComplexConstraints, and weaker performance than larger models on some reasoning-intensive knowledge benchmarks. The model should therefore be evaluated as a specialist coding/long-horizon agent, not assumed to be the universal arbiter for every task.

The NVIDIA-oriented NVFP4/MXFP8 checkpoint description does not by itself prove a correct or fast ROCm/gfx942 serving path. The exact weight representation, conversion/runtime support, tokenizer, chat template, custom model code, kernel path, numerical behavior and quality must be verified before an MI300X run. Treat Inkling as the first model candidate, not an already qualified GPU artifact.

### 2.3 DeepSeek V4.1 Flash: do not confuse active parameters with resident weights

The current vLLM recipe describes DeepSeek V4.1 Flash as a 552B-backbone MoE model with 8–16B active parameters depending on token/workload, up to 1M context, and model-specific DSpark drafting. The recipe's MI300X/gfx942 lane requires a four-GPU tensor-parallel configuration, CPU offload for Engram tables, an MXFP4 expert fallback because gfx942 lacks the specified FP4 MFMA path, and FULL_DECODE_ONLY graph capture with prefill eager. Its notes explicitly say TP2 did not fit the tested MI300X configuration because the KV-cache budget became negative. The recipe is marked as a verified platform lane, but it is not a one-card 100M/hour recipe.

**Active parameters control compute per token; total resident/offloaded weights and model-specific buffers control fit.** A 552B model cannot be treated as a 8–16B model for HBM capacity. DeepSeek V4.1 Flash is a later multi-GPU/offload research lane, not the first single-MI300X benchmark target.

The recipe also documents that on AMD the adaptive DSpark verification flag is currently refused and the full trained five-token block is verified. That is a model-specific experimental path, not a general speculative-decoding recommendation.

### 2.4 Model-selection rule

Keep Inkling 2 Mini as the first high-intelligence open-weight candidate for qualification. Choose a second model only after a same-suite comparison proves a complementary capability gap and the exact quantized artifact has a credible MI300X runtime path. DeepSeek V4.1 Flash can be a cluster-lane candidate after multi-GPU/offload qualification, but must not be used to claim single-card feasibility. A smaller model that scores well but lacks verified coding/tool ability is a throughput baseline, not a replacement for the frontier coding lane.

---

## 3. What the inference factory optimizes

The optimization objective is a constrained Pareto frontier, not a single TPS scalar:

`maximize (accepted work/hour, delivered tokens/hour, quality, availability)`
subject to `quality >= frozen baseline`, `safety invariants hold`, `latency SLOs hold`, `cost/energy budget holds`.

The factory must retain per-profile scores for:
- delivered coding-task output tokens/s and tokens/hour (primary target); generated output across all workloads; uncached prefill; mixed processed tokens as a separate diagnostic;
- single-request decode speed and p50/p95/p99 inter-token latency;
- TTFT and total completion latency;
- prefill tokens/s and queue depth;
- accepted coding tasks/hour, patch pass rate and regression rate;
- GPU utilization, HBM use, memory bandwidth, power, clocks, temperature and host CPU;
- cache hit rate (by cache type), KV eviction/offload, OOM, retries and failed requests;
- input/output tokens, target-committed tokens, delivered tokens, tool calls and wasted/aborted output;
- dollars and joules per million delivered tokens and per accepted patch.

A higher token rate that lowers task pass rate or violates resource control is a regression, not an optimization.

---

## 4. Fast-first + paired observers: quality architecture

The requested pattern is adopted as a **quality-control protocol**, not as a claim that extra agents create free GPU capacity.

### 4.1 Default coding-task path

1. **Fast planner / scout:** reads a SHA-bound ContextPack and produces a compact TaskSpec, assumptions, acceptance criteria and an initial plan. Use a smaller/cheaper profile for bounded reconnaissance.
2. **Primary implementer:** owns one isolated worktree and produces the first Patch Bundle quickly. It cannot alter the task contract, evaluator or protected policies.
3. **Paired observer A — evidence reviewer:** inspects only the diff, changed symbols, test logs and relevant source evidence. It must return file/line evidence and classify findings by severity.
4. **Paired observer B — adversarial verifier:** checks invariants, edge cases, security, failure recovery and whether tests actually detect regressions. It must not merely paraphrase observer A.
5. **Arbiter:** runs only when blocking findings conflict or evidence is ambiguous. Prefer deterministic tests, owner-defined rules and a sealed evaluator; invoke a stronger independent model only for residual judgment.
6. **Bounded fix loop:** at most two default fix/re-review cycles, with a higher bound requiring explicit task-budget rationale. Unresolved blockers escalate instead of producing endless agent debate.
7. **Independent evaluator:** clean checkout, sealed holdout, mutation/property tests where applicable, baseline comparison and exact artifact provenance.
8. **Receipt and memory:** store TaskSpec, ContextPack hash, model/runtime/profile pins, worker/session/lease IDs, Patch Bundle, tests, observer findings, evaluator receipt, token/cost ledger and negative results.
9. **Promotion:** a human-authorized policy decision selects the profile or skill. The agent that wrote an optimizer cannot self-approve it.

### 4.2 Do not confuse three techniques

- **Speculative decoding** is a model-runtime algorithm: a draft proposes tokens and the target verifies them. It can reduce per-sequence decode time when the target is bottlenecked and acceptance is high; it can lose at high concurrency or when draft overhead consumes the device.
- **Draft-then-refine** is a task-level pipeline: a cheaper model creates a candidate, the stronger model edits only defects. It may reduce total expensive tokens, but the result depends on the refinement workload and acceptance rate.
- **Paired observers / adversarial review** is an evaluation pipeline. Each observer consumes compute and tokens. It improves confidence only when reviewers are meaningfully independent and forced to cite evidence. It must be budgeted as overhead.

If reviewers share the same GPU, their work competes for decode, prefill, HBM and KV-cache resources. Use short diff-focused inputs, asynchronous queues and a low-cost model where validated. Schedule higher-cost observers on a second card or external authorised provider only when available and approved. Do not silently run three copies of the frontier model for every trivial edit.

### 4.3 Independence contract

Reviewer independence is not established by different agent names or prompts. Record model ID/version, provider, system prompt version, context hash, temperature/sampling, tool permissions and whether the reviewer saw the implementation plan. Use cross-model review for high-severity work only when the models have distinct failure modes. A third reviewer resolves conflicts; majority vote never replaces deterministic tests or owner judgment.

---

## 5. Experiment protocol and promotion gates

Every experiment has immutable inputs:
- source revision and dirty-tree status;
- model repository/revision, artifact hashes and tokenizer/chat-template hashes;
- runtime container digest, ROCm, PyTorch, vLLM/SGLang, AITER and kernel source SHAs;
- GPU SKU/UUID, host CPU/NUMA, memory, PCIe/Infinity Fabric topology, power/clock/thermal observations;
- configuration and all environment variables;
- benchmark workload manifest, request trace seed, input/output lengths, concurrency and offered load;
- warm-up interval and measured interval;
- evaluator suite, baseline and quality threshold.

### 5.1 One-variable experiment loop

`Observe → Hypothesis → Freeze → Change one variable → Matched run → Correctness/evaluator → Receipt → Promote or rollback`.

- Run a short smoke test first, then a controlled concurrency sweep, then a separate steady-state benchmark.
- Sweep concurrency geometrically (for example 1, 2, 4, 8, 16, 32, 64, 128 and beyond only if memory and admission gates permit).
- Sweep prompt length, output length and batch-token budgets independently.
- Record both offered load and completed throughput; a server that queues indefinitely must not look faster merely because it accepted requests.
- Repeat important points, report median and spread, and retain all failures.
- Change one variable for attribution. Test selected interactions only after individual effects are understood.
- Keep a negative-results ledger. Do not retest a failed combination without a new hypothesis or changed prerequisite.

### 5.2 One-hour acceptance

Warm up outside the measured interval. Start a new immutable measurement window and run for exactly 3,600 seconds. A profile meets the primary 100M/hour target only when at least 100M eligible delivered coding-task completion output tokens are reconciled during that interval on one declared physical MI300X, with:
- no hidden model/runtime fallback;
- no unaccounted restart, OOM, duplicated retry or delivery;
- fixed model, tokenizer, runtime, precision and workload manifest;
- successful request accounting and complete usage reconciliation;
- frozen coding/quality gate maintained for the declared quality workload;
- stable GPU/host telemetry and no resource-limit breach.

Report separate results for (a) raw capacity load, (b) realistic mixed agent workload and (c) coding/evaluator workload. Only (b) and (c) inform product capacity; (a) is a capacity ceiling.

---

## 6. Ranked optimisation experiment catalogue — 130 candidates

All multipliers below are **unknown until matched measurement**, unless supported by a specific public result cited in the multiplier ledger. The items are experiment candidates, not claims that the current repositories already implement them. Priority: P0 = qualify immediately; P1 = high-value after baseline; P2 = model-specific research; P3 = only when evidence identifies the bottleneck.

### A. Model and workload shape

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| M01 | Select the fastest model that passes the same held-out task suite | Quality vs delivered tokens/s | P0 |
| M02 | Compare dense, MoE and looped model families at matched quality | Active/total parameters, HBM, accepted tasks/hour | P0 |
| M03 | Measure model-specific output-length distribution by task type | Tokens/task and completion time | P0 |
| M04 | Route trivial extraction to a small model, difficult coding to frontier model | Accepted goodput by route | P1 |
| M05 | Distill a bounded specialist for repeated sub-tasks | Distillation quality vs latency | P2 |
| M06 | Prune low-value layers/experts only with a validated artifact | Quality, HBM and throughput | P3 |
| M07 | Use adapters/LoRA for narrow task families where supported | Load/merge overhead and task pass rate | P2 |
| M08 | Test loop-count/early-exit policies on looped architectures | Reasoning quality vs per-token compute | P2 |
| M09 | Compare reasoning-budget allocation by task difficulty | Accepted result vs hidden reasoning cost | P1 |
| M10 | Separate model profiles for chat, code, review and arbitration | End-to-end task completion | P1 |

### B. Weight precision and quantization

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| Q01 | BF16 reference profile | Quality/control baseline | P0 |
| Q02 | FP16 where model/runtime kernels support it | Throughput, quality, overflow | P1 |
| Q03 | FP8 weight profile with exact format verification | GEMM throughput, quality and numerical drift | P1 |
| Q04 | FP4/MXFP4/NVFP4 profile only where the hardware path is supported | HBM, kernel path, quality | P1 |
| Q05 | Per-channel vs per-group scaling | Kernel utilization and outlier error | P2 |
| Q06 | Mixed precision by layer sensitivity | Quality per HBM byte | P2 |
| Q07 | Quantization calibration from representative coding traces | Calibration error and coding regression | P2 |
| Q08 | Compare PTQ recipes (AWQ/GPTQ/other compatible route) | Artifact size and task quality | P2 |
| Q09 | Fused dequantize-GEMM vs unpack-then-GEMM | Kernel time, memory traffic | P2 |
| Q10 | Validate scale metadata, saturation and FP8 format conversions | Numerical correctness and token divergence | P0 |

### C. ROCm/runtime and serving engine

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| R01 | Pin supported ROCm/PyTorch/runtime matrix per model | Reproducibility and startup success | P0 |
| R02 | Compare supported vLLM and SGLang versions for same model | E2E throughput and quality | P0 |
| R03 | Validate HIP kernel-argument launch configuration | Launch overhead | P1 |
| R04 | Compare hipBLASLt and default BLAS selection | GEMM time | P1 |
| R05 | Validate GPU-accelerated safetensors loading | Cold-start only; not steady-state TPS | P2 |
| R06 | Pin allocator settings and measure fragmentation | HBM headroom, OOM, cache capacity | P1 |
| R07 | Compare AITER enabled/disabled per operation | Kernel-level and full-model throughput | P0 |
| R08 | Capture complete runtime/backend environment in each receipt | Reproduction variance | P0 |
| R09 | Compare supported model runners without changing the model artifact | Scheduler/graph overhead | P2 |
| R10 | Remove CPU-side per-token work from the serving hot path | CPU/GPU idle gaps | P1 |

### D. Attention, GEMM and MoE kernels

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| K01 | AITER attention vs supported Triton/HIP attention | Attention kernel time and total throughput | P0 |
| K02 | AITER MLA vs fallback for compatible MLA models | Attention throughput and quality | P1 |
| K03 | Compare paged-attention backends under long-context load | Decode latency, cache bandwidth | P0 |
| K04 | Fused RMSNorm/normalization kernels | Launch count and layer time | P2 |
| K05 | Fused gated activation/SwiGLU kernels | Layer time and numeric parity | P2 |
| K06 | MoE fused route/top-k/dispatch kernels | Expert-layer latency | P1 |
| K07 | Tune expert GEMM tile sizes and split-K | Occupancy, bandwidth, output quality | P2 |
| K08 | Reduce intermediate tensor writes through operator fusion | HBM traffic and kernel time | P2 |
| K09 | Compare kernel paths for small-batch vs large-batch shapes | Decode vs prefill throughput | P1 |
| K10 | Verify all padding, masks, scales and router logits under stress | Exact repeatability and correctness | P0 |

### E. Compilation, graph capture and autotuning

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| G01 | FULL_DECODE_ONLY graph capture | Decode overhead and stability | P1 |
| G02 | FULL graph capture if every required kernel supports it | End-to-end throughput and capture failures | P2 |
| G03 | PIECEWISE capture where runtime/model path supports it | Mixed prefill/decode workload | P2 |
| G04 | Sweep graph capture batch/sequence shapes | Replay hit rate and unused graph memory | P1 |
| G05 | Cache compiled Triton/HIP kernels between restarts | Cold start only | P2 |
| G06 | Offline compile stable shapes | Startup/JIT overhead | P2 |
| G07 | Tune torch.compile boundaries and graph breaks | Eager fallback and graph compile overhead | P2 |
| G08 | Autotune kernel tile parameters offline | Kernel throughput by shape | P2 |
| G09 | Persistent/monolithic decode kernel only for supported model/shape | Launch overhead and occupancy | P2 |
| G10 | Compare graph modes under exact production concurrency, not microbench alone | E2E throughput and p99 | P1 |

### F. Scheduling, continuous batching and admission

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| B01 | Enable/validate continuous batching | GPU utilization and total output TPS | P0 |
| B02 | Sweep maximum batched tokens | Aggregate TPS, TTFT and HBM | P0 |
| B03 | Sweep maximum active sequences | Saturation curve and KV eviction | P0 |
| B04 | Context-length-aware admission | Prefill queue and p99 latency | P1 |
| B05 | Length-bucket requests to reduce padding/stragglers | Batch efficiency and tail latency | P1 |
| B06 | Deadline/SLO-aware queue scheduling | Completed requests within SLO | P1 |
| B07 | Fair-share scheduling across tenants/tasks | Starvation and useful goodput | P1 |
| B08 | Preempt or defer long prefill to protect decode | Decode ITL and prefill completion | P1 |
| B09 | Coalesce identical concurrent requests where semantics allow | Duplicate work avoided | P2 |
| B10 | Compare one shared server with TP=1 replicas when the model fits | Aggregate TPS, HBM and p99 | P1 |

### G. Prefill/decode separation

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| P01 | Chunked prefill | Decode interference and TTFT | P0 |
| P02 | Interleave prefill/extend/decode | Aggregate throughput under mixed load | P0 |
| P03 | Tune prefill chunk size | Prefill throughput, decode ITL | P1 |
| P04 | Prefill/decode disaggregation across separate accelerators | Transfer overhead vs goodput | P2 |
| P05 | Use stable prompt prefixes to reduce repeat prefill | Cache hits and prefill tokens | P1 |
| P06 | Admission based on predicted prompt cost | Queue stability and p95 TTFT | P1 |
| P07 | Separate short and long context queues | Head-of-line blocking | P1 |
| P08 | Overlap CPU prompt preparation with GPU compute | GPU idle gaps | P2 |
| P09 | Compare prefill and decode batch policies independently | Phase-specific utilization | P1 |
| P10 | Test prompt truncation only against a coverage/quality gate | Input savings and task pass rate | P2 |

### H. KV cache, prefix reuse and context memory

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| V01 | Sweep KV block/page sizes | Waste, fragmentation and throughput | P1 |
| V02 | FP8 KV cache with model-specific quality tests | KV capacity and decode speed | P1 |
| V03 | INT4 KV cache with accuracy and stability tests | KV capacity, latency and quality | P2 |
| V04 | Mixed-precision KV by layer/head | Memory reduction vs quality | P2 |
| V05 | Prefix caching with canonical prompt serialization | Cache hit rate and avoided prefill | P0 |
| V06 | Session affinity for cache locality | Cache hit rate vs load balance | P1 |
| V07 | Copy-on-write shared prefix blocks | Memory per concurrent session | P2 |
| V08 | KV eviction based on reuse probability and request state | Eviction churn and hit rate | P2 |
| V09 | CPU DRAM KV offload only where transfer costs are justified | HBM pressure vs ITL | P2 |
| V10 | Shared/compressed multi-agent KV research (PolyKV/KVCOMM-like) | Reuse correctness, memory and reviewer independence | P3 |

### I. Speculative and multi-token decoding

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| S01 | Draft-model speculative decoding with compatible tokenizer | Accepted draft length and target speedup | P2 |
| S02 | Model-native MTP/DSpark path | Verified tokens per target step | P2 |
| S03 | Adaptive speculative depth by concurrency | Aggregate TPS and acceptance rate | P2 |
| S04 | Fixed-depth sweep for each supported draft | Throughput and rejection overhead | P2 |
| S05 | N-gram/speculation for repetitive code or boilerplate | Acceptance rate by task class | P3 |
| S06 | Tree/token-tree speculation where supported | Verify cost vs accepted tokens | P3 |
| S07 | EAGLE-like feature-level drafting where supported | End-to-end throughput and quality | P3 |
| S08 | Turn speculation off above measured saturation threshold | Aggregate throughput at high concurrency | P1 |
| S09 | Attribute draft, rejected and committed tokens separately | Accounting truth | P0 |
| S10 | Test speculation on code/tool-call/JSON traces, not only prose | Structured output validity | P1 |

### J. CPU, host, memory and I/O

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| H01 | Pin tokenizer and serving processes to appropriate CPU/NUMA nodes | CPU stalls and H2D latency | P1 |
| H02 | Use asynchronous tokenization/serialization | Queueing and host-side CPU time | P1 |
| H03 | Benchmark Rust/native tokenizer against current path | Tokens/s CPU and output parity | P2 |
| H04 | Pinned host buffers where transfer workload benefits | Copy overlap and transfer latency | P2 |
| H05 | Overlap model loading with independent setup work | Cold-start wall time | P3 |
| H06 | Benchmark NVMe read and safetensors shard layout | Load time only | P3 |
| H07 | Remove redundant JSON/Jinja/template serialization passes | CPU overhead per request | P1 |
| H08 | Tune thread pools and avoid oversubscription | CPU utilization and scheduling delay | P1 |
| H09 | Batch network writes and stream chunks efficiently | Network backpressure | P2 |
| H10 | Track GPU clocks, power, thermal and memory bandwidth | Stable throughput and throttling | P0 |

### K. Context, retrieval and model routing

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| C01 | Tokenizer-accurate context budgeting | Prompt tokens and truncation errors | P0 |
| C02 | SHA-bound RepoIntel ContextPack | Retrieval precision and provenance | P0 |
| C03 | Progressive disclosure from graph summaries to source excerpts | Context tokens and task pass rate | P1 |
| C04 | Stable-prefix prompt ordering | Prefix-cache hit rate | P1 |
| C05 | Constraint-pinned compaction | Preserved invariants and cache reuse | P0 |
| C06 | Exact symbol/line retrieval before broad repository context | Prefill tokens and patch quality | P1 |
| C07 | Task-aware routing between small and frontier models | Accepted goodput by task family | P1 |
| C08 | Request deduplication and idempotent result reuse | Duplicate compute avoided | P1 |
| C09 | Cache retrieval results by source SHA and query identity | Cache hits and staleness | P2 |
| C10 | Keep evaluators/sealed holdouts outside implementer context | Leakage rate and evaluator validity | P0 |

### L. Agent shell, quality loop and governance

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| A01 | Fast planner → isolated implementer → paired observers | Accepted patches/hour and review cost | P0 |
| A02 | Diff-only evidence reviewers instead of full-history re-reading | Reviewer prefill and finding coverage | P0 |
| A03 | Independent model reviewer for high-severity changes | Missed-defect rate on holdout | P1 |
| A04 | Conflict-triggered arbiter instead of always-on third reviewer | Cost per accepted patch | P1 |
| A05 | Bounded fix/re-review iterations | Convergence, token waste, unresolved blockers | P0 |
| A06 | Sealed holdout evaluator | Generalization and leakage | P0 |
| A07 | Mutation testing of the evaluator/test suite | Test sensitivity | P1 |
| A08 | Property-based/invariant testing of critical components | Bugs per run and invariant coverage | P1 |
| A09 | Negative-result retrieval with exact failure conditions | Duplicate failed experiments avoided | P1 |
| A10 | Outcome-weighted skill promotion with sealed re-evaluation | Skill uplift vs regression | P2 |

### M. Telemetry, experiment reproducibility and recovery

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| T01 | One shared token-usage ledger across provider/runtime/worker events | Counter reconciliation | P0 |
| T02 | Per-request/sequence event correlation | Attribution completeness | P0 |
| T03 | ROCm profiler traces on representative saturated runs | Kernel/CPU/IO bottleneck | P0 |
| T04 | Low-overhead telemetry sampling | Measurement overhead | P1 |
| T05 | Immutable benchmark and artifact receipts | Reproduction success | P0 |
| T06 | One-variable experiment registry and automatic rollback | Regression containment | P0 |
| T07 | GPU lease with exclusive ownership and fencing | Concurrent benchmark contamination | P0 |
| T08 | Process-tree STOP and verified GPU process exit | Stop latency and orphan count | P0 |
| T09 | Idempotent retries and external-side-effect reconciliation | Double actions and lost outputs | P0 |
| T10 | Cost/energy per delivered million tokens and accepted patch | Capacity economics | P1 |

### N. Multi-GPU, routing and topology

| ID | Candidate experiment | Bottleneck / measurement | Priority |
|---|---|---|---|
| X01 | Verify one-host 2-GPU PCIe/xGMI/Infinity Fabric topology | Collective bandwidth and latency | P0 |
| X02 | Compare TP=2/4/8 for a model that otherwise cannot fit | End-to-end throughput and KV headroom | P2 |
| X03 | Compare two independent TP=1 replicas | Aggregate output vs per-request latency | P1 |
| X04 | Run A/B profiles on separate GPUs | Experimental isolation and time saved | P1 |
| X05 | Separate prefill and decode across GPUs only after transfer measurement | ITL, TTFT and total goodput | P2 |
| X06 | Route by model capability and node health | Accepted task result and failover | P1 |
| X07 | Consistent-hash session routing for prefix-cache locality | Cache hit rate and skew | P2 |
| X08 | Admission against per-node memory/queue headroom | OOM and tail latency | P1 |
| X09 | Capacity pool across heterogeneous nodes with explicit capability labels | Goodput and routing correctness | P2 |
| X10 | Treat separate rented machines as independent nodes unless topology proves otherwise | Avoid false TP assumptions | P0 |

**Total:** 130 distinct candidate experiments across model, precision, runtime, kernels, graphs, scheduling, prefill/decode, KV, speculation, host, context, agent quality, telemetry/recovery and multi-GPU topology. The IDs above are catalogue identifiers only; the canonical implementation owners remain the existing INF-094..INF-100 work packages. No candidate receives a numeric speedup until its matched receipt exists.

---

## 7. Public multiplier ledger: narrow claims, not stacked gains

| Evidence | Reported observation | What it can justify | What it cannot justify |
|---|---|---|---|
| AMD MI300X validation guide | Single-MI300X Llama 2 70B offline about 3,063 tokens/s | Historical dense-model reference point | A universal cap or frontier-model estimate |
| PIE public MI300X table | Qwen3.5-0.8B batched decode about 30,823 tokens/s (project-reported) | Shows a small model can cross the 27,778 TPS arithmetic threshold in a batched benchmark | Sonnet-level intelligence or coding quality at that rate |
| vLLM/AMD AITER backend comparison | 1.2–4.4x TPS for selected MHA/MLA backend/model comparisons | High-priority candidate for compatible models | 1.2–4.4x whole-model gain for every workload |
| AMD speculative decoding write-up | SSD speedups are reported for a specific Llama 70B draft/target setup | Speculation deserves a model/runtime-specific experiment | Universal speedup on Inkling or high-concurrency DeepSeek |
| vLLM DeepSeek V4.1 Flash recipe | MI300X uses TP4, CPU Engram offload, Triton MXFP4 expert path and FULL_DECODE_ONLY graphs; TP2 failed the stated KV fit test | Model-specific fit/runtime blockers and engineering work | One-card serving or 100M/hour on one MI300X |

For the primary target, report measured `delivered_coding_task_output_tokens / 3600` and output TPS. The 100M threshold is 27,777.78 coding-output tokens/s; the 300M stretch is 83,333.33 coding-output tokens/s. Report prefill and mixed processed tokens separately. If measured coding-output TPS is below target, report the exact measured gap; do not imply that combining speculative multipliers will close it.

---

## 8. First 20 experiments to run after the no-spend audit

1. **M01/R01:** freeze model artifact, tokenizer, serving stack and runtime pins.
2. **T01/T02:** prove request/sequence-level input, committed-output and delivered-output accounting.
3. **P0 baseline:** measure a single server with concurrency 1, then a sweep.
4. **B02/B03:** sweep batched-token budget and maximum active sequences independently.
5. **P01/P03:** chunked-prefill sweep with decode ITL guard.
6. **K01/K03/R07:** compare compatible AITER/Triton/ROCm attention paths; record actual fallback selection.
7. **G01/G03/G04:** compare graph modes and capture sizes on supported gfx942 paths.
8. **V05/C04:** stable prompt templates and prefix-cache hit instrumentation.
9. **V01/V02:** KV block-size and FP8 KV tests; do not skip layers unless the kernel path and quality are verified.
10. **C01/C02/C05:** tokenizer-correct context and constraint-pinned RepoIntel bundles.
11. **H01/H07/H08:** profile tokenizer, JSON/Jinja and CPU/NUMA overhead.
12. **K06/K07/K10:** inspect MoE routing, GEMM and output correctness.
13. **S01/S03/S08:** test speculative decoding only after baseline and at multiple concurrencies.
14. **B05/B06/B07:** context-length grouping, admission and fair scheduling.
15. **B10/X03:** compare one shared engine against multiple TP=1 replicas only if the model fits HBM.
16. **T03:** profile a saturated but representative run with ROCm tools.
17. **A01/A02/A04:** implement fast-first paired observers with diff-only contexts and conflict-triggered arbitration.
18. **A06/A07/A08:** independent holdout, mutation and property tests.
19. **T05/T06/T07/T08:** receipts, rollback, exclusive GPU lease and verified STOP.
20. **T10:** compute economics per delivered million tokens and accepted patch.

Run these in priority order only on the GPU-dependent lane. Research, code review, CPU tests, documentation, synthetic workloads and independent branches can proceed concurrently.

---

## 9. Integration with the current repositories — preserve existing owners

### Miniature owns the inference factory and agent shell

PR #94 is the canonical parent mission; PR #88 is the single-MI300X runtime portfolio source; PR #19 is the approval-gated one-card benchmark harness. Their current status at the time of this revision: all three are OPEN and Draft; PR #19 is stacked on a worker-lifecycle branch. Do not treat any as merged, deployed or benchmark-qualified.

Reuse the existing PR #88 work packages:
- **INF-094:** measurement truth, workload manifest, baseline and telemetry contracts.
- **INF-095:** ROCm/runtime, attention/MoE kernels, precision and graph profiles.
- **INF-096:** continuous batching, admission, scheduling and prefill/decode coordination.
- **INF-097:** KV cache, prefix reuse, context shaping and retrieval interaction.
- **INF-098:** model/profile router and capability-based routing.
- **INF-099:** output attribution, task/artifact linkage and accepted-goodput evaluation.
- **INF-100:** exclusive GPU lease, process supervisor, fencing, STOP and immutable experiment receipts.

These are role descriptions for reconciliation, not permission to create parallel implementations. Check the actual manifest and owner symbols before allocating code.

### Studious Pancake owns deterministic repository intelligence and source diagnostics

Current relevant PRs, all OPEN and NOT MERGED at this audit:
- **#702** tokenizer-accurate loss-aware task context retrieval.
- **#706** runtime event capture and first producers.
- **#713** performance diagnostics with fault-injection causality gate.
- **#703** nine-tool read-only MCP/client handoff.
- **#723** SHA-bound RepoIntel context capsule producer, stacked on #703.
- **#684 / #685 / #686 / #700** deterministic repo graph, adaptive retrieval, unified read-only data plane and polyglot SHA-bound retrieval.

These remain source candidates, not proof of mainline runtime operation. Use #702/#723/#684-700 to reduce context cost without breaking evidence; #706/#713 to support attributable events and diagnostics; #703/#723 for read-only cross-repo handoff. No duplicate graph, tokenizer service, MCP host, cache, event database or scheduler should be introduced.

### Product control plane

The Chrome/LAya-style browser tab is a control plane: mission, model/node selection, task queue, event stream, Agent Cards, diff/test/evaluator views, experiment comparisons, receipts, pause/resume and human decisions. It does not need an MI300X itself. A separate local/cloud inference node owns ROCm, vLLM/SGLang, model weights, KV cache and GPU execution. One tab can supervise one or multiple nodes through authenticated APIs and a durable event stream. Closing/reloading the tab must not kill or duplicate a job.

---

## 10. Swarm dispatch without GPU contention or coordination collapse

Parallel work is useful for source discovery and offline implementation; physical GPU measurement is an exclusive resource.

### Parallel lanes

- Evidence researchers validate papers, repos, benchmark claims and licenses.
- Runtime workers inspect vLLM/SGLang/ROCm compatibility and prepare isolated patch bundles.
- Kernel workers prototype CPU/simulator/unit tests and microbench harnesses without acquiring the production GPU.
- Scheduler/context workers implement offline trace replay, queue simulation, prompt canonicalization and cache instrumentation.
- Quality workers prepare sealed task suites, mutation tests and evaluator receipts without changing the implementation.
- Product workers build the UI against recorded/synthetic event fixtures, clearly labelled NOT_LIVE.
- Integrator reconciles interfaces and merges accepted patches serially after independent review; no worker writes to the parent branch.

### Serial GPU operations

Only the lease owner may use the designated MI300X during a benchmark window. The lease is keyed by GPU UUID, host, runtime, experiment ID and fencing generation. A stale worker cannot renew, submit, promote or publish results. STOP first blocks new admission, then terminates the owned process tree, verifies that the GPU process exited, records uncommitted outputs and releases the lease. Unknown process state is not treated as stopped.

### Human attention control

All reviewer conflicts, quality regressions, budget exceptions, new provider permissions, external side effects and profile promotions flow into one Decision Inbox. Collapse routine PASS events; surface only actionable blockers, conflicts, regressions, approvals and high-value proposals. A swarm must not overwhelm the operator with 100 duplicate notifications or silently widen permissions.

---

## 11. Problems to solve before calling this SOTA

1. Exact MI300X support for Inkling's native NVFP4/MXFP8 artifact and its custom looped architecture.
2. No independently reproduced single-MI300X 100M/hour result for a frontier coding model.
3. Correct separation of output tokens, code artifact tokens and accepted coding goodput.
4. DeepSeek V4.1 Flash is a multi-GPU/offload lane, not a one-card assumption.
5. Model/precision/kernel mismatches can silently route to slow fallbacks.
6. Quantization and mixed-precision KV can alter reasoning, long-context recall and structured tool outputs.
7. Prefix-cache gains depend on stable exact prefixes; aggressive context compaction can destroy cache reuse or constraints.
8. Speculative decoding can consume more compute than it saves at high concurrency.
9. Batching may raise total throughput while violating per-request latency, fairness or cancellation requirements.
10. Host tokenization, template rendering, network serialization and CPU scheduling can starve the GPU.
11. The evaluator may be correlated with the implementer or leak holdout tests.
12. Multiple reviewers may agree without evidence; conflict arbitration and deterministic tests are required.
13. Agents can duplicate tasks, race on shared GPU state or submit stale patches unless leases/fencing are real.
14. GPU shutdown must terminate the full process tree; agent requests to continue cannot override STOP.
15. Retries and stream recovery can inflate usage counters or duplicate external side effects.
16. Context compaction and memory retrieval must preserve protected constraints, source hashes and revocation/deletion lineage.
17. Benchmark reports need exact model/runtime/workload artifacts, repeats and uncertainty.
18. Multi-GPU scaling depends on topology and all-reduce costs; separate rented machines are not one TP fabric.
19. The browser control plane must show real liveness and telemetry rather than simulated RUNNING states.
20. Cost/token is incomplete without energy, availability, accepted result quality and operator review cost.

### Claims requiring primary-source reproduction before entering the default profile

Do not hard-code the pasted report's specific claims such as `PYTHONHASHSEED=0` being universally required for cache hits, a 33% prompt reduction causing a 608% prefill increase, an AITER quality regression in 137/144 cells, fixed DSpark K values for unrelated models, PolyKV/KVCOMM gains on large concurrent agent fleets, or generic shutdown-sabotage percentages. They may be useful leads, but each requires a traceable primary source, matching environment and/or a local reproduction before becoming a product requirement. The same applies to FP8 FNUZ/OCP assumptions and any layer clamp: only apply checkpoint-specific numerical transformations documented by the model author and verified against reference outputs.

---

## 12. Acceptance, rollback and status semantics

Each optimization profile uses:
- `PROPOSED`: hypothesis exists.
- `SOURCE_VERIFIED`: upstream/model/hardware support is documented.
- `IMPLEMENTED`: code/config exists on a pinned branch.
- `SMOKE_PASS`: startup and basic correctness pass.
- `BENCHMARKED`: matched load result with complete receipt exists.
- `QUALITY_PASS`: independent task suite has no disqualifying regression.
- `PROMOTED`: owner-approved profile is selected.
- `ROLLED_BACK`: regression or instability was found.
- `BLOCKED`: missing hardware, unsupported kernel/model path or evidence.
- `NOT_APPLICABLE`: strategy does not fit the architecture/workload.

A profile cannot skip from IMPLEMENTED to PROMOTED. Optimizer authors cannot approve their own changes. Unknown throughput is reported as unknown, never zero or an inferred win. Failed and rejected combinations stay in the negative-results store with exact environment and reason codes.

---

## 13. Research-only safety boundary

No model weights are downloaded, no cloud GPU is provisioned or rented, no provider account or paid service is created, no GPU experiment is launched, no deployment is performed and no PR is merged as part of this document revision. The user must separately approve any future spend, download, hardware execution, provider activation, deployment or merge. Existing financial/Web3 safety defaults remain unchanged:
`live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.

**Decision:** adopt 100M delivered coding-task completion output tokens/hour as the one-MI300X primary target, retain 30M/hour as the first strict output-only gate, and record 300M/hour as an extreme research stretch. Optimize the full stack against independently accepted work; reuse INF-094..INF-100 and current Studious PR owners; dispatch broad parallel offline research but serialize physical GPU experiments under one physical-card lease; never trade correctness, quality or operator control for a raw TPS headline.


---

## 14. Primary references and provenance

The following sources are starting evidence, not proof that this repository has reproduced their results:

- **Thinking Machines Lab — Inkling 2 Mini release and model evaluation table (20 November 2026):** https://thinkingmachines.ai/news/inkling-2-mini/ . Author-reported architecture, model size, weight footprint and benchmark results. The page explicitly notes that evaluation setups vary by model.
- **AMD — MLPerf v4.1 MI300X submission analysis:** https://www.amd.com/en/blogs/2024/engineering-insights-unveiling-mlperf-results-on.html . Vendor-reported single-card and 8-GPU Llama 2 70B comparison; distinguish the one-card entry from multi-card system totals. **AMD — MI300X Performance Validation Guide:** https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/product-briefs/amd-instinct-mi300x-performance-validation-guide.pdf . Hardware reference.
- **AMD ROCm — MI300X LLM inference best practices:** https://rocm.blogs.amd.com/artificial-intelligence/LLM_Inference/README.html . Vendor-reported deployment and serving configuration guidance.
- **PIE Project — AMD MI300X benchmark dashboard:** https://pie-project.org/benchmarks/platforms/amd . Third-party project benchmark results; verify exact benchmark version, request mix, batch and output-count methodology before comparing.
- **vLLM — ROCm attention backends and AITER:** https://vllm.ai/blog/2026-02-27-rocm-attention-backend . Maintainer/vendor ecosystem benchmark claims for selected attention paths, not a universal model multiplier.
- **AMD ROCm — vLLM V1 performance optimization:** https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html . Vendor guidance for environment flags, graph modes and backend selection.
- **DeepSeek — V4.1 Flash model card:** https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash . Model-authored architecture and parameter disclosures.
- **vLLM — DeepSeek V4.1 Flash serving recipe:** https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml . Maintainer recipe with platform-specific MI300X TP4/offload/graph notes and reported TP2 fit failure.
- **AMD ROCm — speculative decoding on MI300X:** https://rocm.blogs.amd.com/artificial-intelligence/ssd_mi300x/README.html . Vendor-reported results for specific Llama 70B/draft workloads; not Inkling/DeepSeek evidence.
- **vLLM issue #70172 — FP8 KV skip-layer fallback report (26 November 2026):** https://github.com/vllm-project/vllm/issues/70172 . Author-reported single-MI300X issue and measurements; treat as a regression lead, not a general rule.
- **PolyKV paper:** https://arxiv.org/abs/2604.24971 . Research prototype for shared compressed KV; its evaluated models/context/agent count are much narrower than a production swarm.
- **Anthropic — Claude Sonnet 5.5 announcement:** https://www.anthropic.com/claude-sonnet-5-5 . Vendor-reported model claims. Cross-model equivalence requires same task set, harness, tool permissions and budgets; this charter does not claim that equivalence.

Evidence labels in receipts must say one of: `vendor-reported`, `maintainer-reported`, `author-reported`, `third-party-measured`, `independently-reproduced` or `forecast`. Do not collapse these provenance tiers.
