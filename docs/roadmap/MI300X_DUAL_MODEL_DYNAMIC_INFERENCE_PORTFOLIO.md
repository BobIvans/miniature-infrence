# MI300X Dual-Model Dynamic Inference Portfolio

**Date:** 2026-12-11  
**Status:** Proposed model portfolio and qualification contract; not a tested co-resident deployment.  
**Hardware scope:** One physical AMD MI300X (gfx942, 192 GB HBM3).  
**Candidates:** Nanbeige4.3-3B + Inkling 2 Mini.  
**Canonical control plane:** Task 001 / Mission DAG / EventStore / resource governor / inference admission.  
**Safety:** Documentation and configuration design only. No model download, GPU launch, hardware mutation, spend, deployment or merge is authorized.

## 1. Executive decision

Use **Nanbeige4.3-3B as the high-volume worker candidate** and **Inkling 2 Mini as an on-demand senior reviewer / complex-task / vision candidate**. Do not run every worker through both models, and do not assume 10–20 concurrent generations are useful before the MI300X saturation sweep.

The recommended control pattern is:

1. Many logical agent sessions create independent bounded tasks, evidence requests or candidate patches.
2. One global inference-admission scheduler sends ordinary short-turn and patch-generation work to Nanbeige.
3. Deterministic tools (RepoIntel, grep/tree-sitter, formatters, static analysis, tests and evaluators) do as much work as possible without inference.
4. Escalate only high-complexity, ambiguous, cross-file, multimodal or repeatedly failing cases to Inkling.
5. Inkling reviews a ranked shortlist, not every draft. It can return a structured review, risks and next action; it cannot approve its own changes.
6. Independent tests/evaluation determine acceptance. Store evidence and checkpoint task state before workers release their leases.

This is a candidate division of labour, not a claim that either model has already passed our repository-specific evaluations.

**Do not hard-code a 110 GB / 70 GB split.** Those values are not derived from measured model weights, runtime buffers, KV allocation or concurrency. Allocate against the observed free-memory budget after both engines are pinned and profiled.

## 2. Model facts and qualification boundaries

### 2.1 Nanbeige4.3-3B

Canonical model: Nanbeige/Nanbeige4.3-3B.

The current Hugging Face model files report approximately 8.36 GB of checkpoint files and BF16 tensors. The configuration reports 4.17B total parameters (about 3B non-embedding), 22 physical layers, num_loops=2, 48 query heads, 8 KV heads, head dimension 128, vocabulary 166,144 and maximum position length 524,288. This is a **looped dense model**, not an ordinary one-pass 3B transformer.

The model card publishes generic SGLang and vLLM quickstarts, but those examples are not proof that the selected ROCm/SGLang or ROCm/vLLM build works on MI300X. Nanbeige-on-MI300X remains a P0 qualification task. The official repository currently exposes BF16 weights; do not assume an official FP8 checkpoint exists. Start with the pinned BF16 checkpoint, then test a backend-supported quantized candidate only as a separate quality-gated experiment.

Recommended role:
- fast task decomposition, extraction, classification and short-turn tool work;
- bounded alternative patch/diff generation;
- test-failure summarization and repair proposals;
- context/checkpoint draft compaction when the GPU is idle, with deterministic validation.

Use the model's non-thinking mode only for low-risk quick tasks. For multi-turn coding/tool workflows, preserve the task's necessary conversational state, but do not persist hidden provider reasoning as durable memory. Use the model card's tool-call format guidance and test actual parser compatibility in the pinned server build.

### 2.2 Inkling 2 Mini

Canonical upstream model: thinkingmachines/Inkling-2-Mini.  
MI300X candidate: seekr-org/Inkling-2-Mini-FP8-ROCm.

The upstream model is a 26.4B-parameter multimodal looped MoE with 5.4B effective active parameters at its default three passes. It has 24 physical decoder layers; layers 6–17 run three times, giving 48 layer visits. The text config reports 8 KV heads, head dimension 128, 20 local-attention layer IDs with a 1,024-token sliding window, 4 physical full-attention layers, and a three-pass loop. Each visit retains its own KV and short-convolution state.

The official mixed NVFP4/MXFP8 checkpoint is about 20 GB. Seekr's MI300X ROCm conversion is about 29 GB and uses row-scaled E4M3FNUZ expert weights; its published conversion scan reports 2.41% relative RMS reconstruction error against upstream quantized expert weights. This is a weight-reconstruction statistic, not a task-quality score.

Seekr publishes an experimental MI300X/gfx942 vLLM recipe and benchmark. Treat it as vendor-published candidate evidence until independently reproduced. The current official SGLang Inkling deployment matrix lists MI350X/MI355X but not MI300X; therefore **do not claim official SGLang Inkling-on-MI300X support**. Use the exact Seekr ROCm vLLM fork as the first Inkling qualification candidate. A different engine or branch is a separate experiment.

Recommended role:
- architecture review and multi-file reasoning when deterministic retrieval is insufficient;
- final review of the best one or two worker candidates;
- difficult failure analysis after repeated deterministic test failures;
- selective screenshot/UI interpretation and visual evidence review;
- high-impact decision proposals, with human approval and independent verification.

Inkling is not the unrestricted controller. Its model card warns about repeated reasoning loops, weak tool reliability and possible destructive actions without confirmation. Keep its tools sandboxed, use bounded turns/output, and require explicit ChangeIntent approval for destructive or privileged actions.

## 3. Exact architectural KV payload estimates

These are **architectural payload calculations**, not measured engine allocations. They exclude block metadata, cache quantization scales, alignment, allocator fragmentation, graph pools, activations, vision tokens, model weights, convolution state, cross-pass messages, speculative-draft state and runtime workspaces. Use runtime allocator/engine logs to establish the actual pool.

### 3.1 Nanbeige

The current config has 22 physical layers reused for 2 passes. For cache accounting, the two passes require distinct logical cache entries per token. Assuming all 44 logical layer visits retain full-attention KV:

KV_bytes_per_token = 44 × 8 × 128 × 2(K,V) × bytes_per_element

| KV element type | Payload per token |
|---|---:|
| BF16 (2 bytes) | 180,224 B = 176 KiB |
| FP8 (1 byte) | 90,112 B = 88 KiB |

| Context per independent sequence | BF16 KV | FP8 KV |
|---:|---:|---:|
| 4K | 704 MiB | 352 MiB |
| 8K | 1.375 GiB | 704 MiB |
| 16K | 2.75 GiB | 1.375 GiB |
| 32K | 5.5 GiB | 2.75 GiB |
| 64K | 11 GiB | 5.5 GiB |
| 128K | 22 GiB | 11 GiB |
| 512K | 88 GiB | 44 GiB |

FP8 values are conditional on the exact server/backend supporting the required cache format on gfx942 and passing quality tests. They are not a launch default.

### 3.2 Inkling

The effective 48 visits comprise 40 sliding-window visits and 8 full-attention visits:
- 40 local-window visits × 8 KV heads × 128 dimensions × K/V;
- 8 global visits × 8 KV heads × 128 dimensions × K/V.

For context length L ≥ 1,024 and a nominal one-byte KV payload:

KV(L) ≈ 80 MiB + L × 16 KiB

The 80 MiB term is the full 1,024-token local-window payload across 40 visits. The unbounded term is the 8 global-attention visits. For BF16, double this nominal KV payload.

| Context per independent sequence | FP8 KV estimate | BF16 KV estimate |
|---:|---:|---:|
| 4K | 144 MiB | 288 MiB |
| 8K | 208 MiB | 416 MiB |
| 16K | 336 MiB | 672 MiB |
| 32K | 592 MiB | 1.156 GiB |
| 64K | 1.078 GiB | 2.156 GiB |
| 128K | 2.078 GiB | 4.156 GiB |
| 1M | 16.078 GiB | 32.156 GiB |

The Inkling estimate explicitly excludes convolution-state caches and other loop/runtime allocations. Do not use the above table to set max-num-seqs until the pinned server reports actual allocated bytes per sequence and the model has passed long-context tests.

### 3.3 Shared-prefix and active-sequence rules

- Radix/prefix caching can reuse only byte/token-identical prefixes within the same compatible model server and cache implementation. It does not create cross-model KV sharing.
- Count shared prefix blocks once in the pool and each branch's private suffix separately. Record cache hits, evictions, retained blocks and cache bytes.
- A logical agent waiting for tools, CI, user approval or I/O has no reason to retain an active decode stream. Checkpoint it and release active inference resources.
- max-running-requests / max-num-seqs is a concurrency ceiling, not a prediction of useful parallel agents.
- Calculate measured maximum active sequences as:

Nmax = floor((measured_KV_pool_bytes - guard_bytes - shared_cache_reserve) / measured_private_KV_bytes_per_sequence)

For mixed context lengths, use a token/block admission budget rather than one fixed N. Validate with worst-case context spikes and allocator telemetry.

## 4. Working-context and infinite-memory policy

The system should have **unbounded logical task history, not an unbounded prompt or live KV cache**. Durable state remains in the existing Task Ledger/EventStore, MemoryArchive, RepoIntel and Artifact Store. The Context Compiler reconstructs only the task-specific working set.

Recommended initial active-context targets (to be tuned from workload traces):

| Task class | Initial context target | Escalation |
|---|---:|---|
| Classification, extraction, short tool result | 2K–4K | Add source evidence only |
| Ordinary coding iteration | 4K–8K | 16K for multiple related files |
| Patch generation/review | 8K–16K | 32K for cross-file reasoning |
| Complex debug / architecture investigation | 16K–32K | 64K+ only when evidence demands it |
| Long-running project memory | Not in prompt | Checkpoint + progressive retrieval |

Use a dynamic ContextPack with: objective/acceptance criteria, exact repo SHA and worktree, relevant source ranges, current diff, recent tool/test outcomes, decisions with provenance, blockers, remaining budget and one next action. Keep raw logs, screenshots and old transcripts external and addressable by immutable reference.

Checkpoint/compaction policy:
- checkpoint at task boundaries, before handoff, before risky mutation, after accepted milestones and when context pressure is reached;
- start compaction at approximately 70–75% of the configured working-context budget, leaving room for the current tool result and final checkpoint;
- preserve facts, decisions, negative results, provenance, source hashes and artifacts; never summarize away the only copy of raw evidence;
- deterministic extraction/deduplication happens first; a model may draft a structured summary, but schema checks and evidence links must validate it;
- use CPU-only compaction when the GPU is busy. Permit model-assisted compaction only during an approved low-load window and only through global inference admission;
- never store hidden provider chain-of-thought as durable memory.

No task should require a full project transcript. If a replacement worker needs more context, it requests exact source/artifact references and the compiler expands the ContextPack.

## 5. Dynamic one-chip portfolio and scheduler strategy

### 5.1 Initial hardware profile

Start with **SPX/NPS1** as the full-device baseline: one logical GPU with the full 192 GB HBM pool. Keep the physical-card lease and global inference admission as the single control boundary.

Do not automatically switch partition modes. Compare **DPX/NPS2** only as a separate, owner-approved experiment: two logical devices with 96 GB each may isolate the engines, but each receives only part of the compute. It may improve interference or locality, but can reduce single-model peak performance. Check exact firmware/driver support and drain all GPU processes before any partition change. CPX/NPS4 is not the initial dual-model profile.

### 5.2 Co-resident SPX strategy

Two persistent inference services may be tested in SPX:
- Nanbeige server on its own pinned ROCm-compatible build and local-only port;
- Inkling server on the exact pinned Seekr ROCm vLLM fork and a separate local-only port;
- one Miniature admission controller is the only route from agents to either server;
- one physical-GPU memory ledger tracks model weights, KV pool, runtime buffers, graph capture, speculative draft, vision state, allocator fragmentation and safety headroom for both processes.

**Do not start both processes using independent guessed memory fractions.** SGLang mem-fraction-static and vLLM gpu-memory-utilization are per-engine controls, not a shared cross-process reservation protocol. Start and profile each service alone, then start the second serially under an explicit aggregate memory reservation. Refuse co-hosting if the sum of measured reservations plus guard headroom does not fit. Do not dynamically enlarge one server's KV pool by silently shrinking the other server's allocation.

At runtime, dynamically change **request admission and active sequence counts**, not assumed live HBM partition ownership. Rebalancing static KV pools requires engine-supported resizing or a controlled drain/restart and fresh qualification.

### 5.3 Admission modes

| Mode | Nanbeige | Inkling | Trigger / objective |
|---|---|---|---|
| Worker throughput | Main request share; progressive concurrency sweep | Loaded but idle or low-priority | Backlog of independent low/medium-risk tasks |
| Expert escalation | Continue bounded worker queue | One priority review request at a time | High-risk, ambiguous, cross-file or repeated failures |
| Deep review | Pause new low-priority worker admissions | One bounded complex task; at most a measured small batch | Architecture decision, hard debugging, visual/UI review |
| Recovery | Stop retries and compact/checkpoint | Review recovery evidence only if needed | OOM, repeated tool loop, test regression or stale state |
| Idle maintenance | No background generation by default | No background generation by default | CPU-side compaction, index maintenance, artifact compression |

Start concurrency at 1, 2, 4 and 8 active decode streams per model in isolated tests. Increase only while measured output goodput improves and p95 latency, failure rate, KV headroom and evaluator reserve remain within the configured limits. Ten to twenty logical workers are acceptable; ten to twenty simultaneous decode streams are not a default.

The scheduler should use weighted priority and preemption at request boundaries:
- reserve capacity for control/health and independent evaluation;
- keep one Inkling review slot available only when an escalated task is waiting; do not force the GPU to run Inkling continuously;
- increase Nanbeige admissions when its queue grows and the card has measured headroom;
- throttle Nanbeige when Inkling has a high-priority review or when total queue/KV pressure exceeds policy;
- pause admissions, checkpoint workers and drain safely on memory pressure, OOM, thermal/power violation or stale runtime identity;
- do not use GPU utilization alone as the admission signal. Combine queue delay, output rate, KV blocks, HBM headroom, token latency, errors and accepted-goodput.

The first useful control loop is deterministic threshold/rule-based. Add a learned/RL scheduler only after sufficient labelled benchmark receipts exist and always compare it against the deterministic policy.

### 5.4 Model routing policy

Route to Nanbeige by default for:
- routine extraction, issue summaries and structured classification;
- independent small patch proposals;
- code navigation after RepoIntel has selected relevant files;
- short repair suggestions tied to a concrete test failure;
- tool-result normalization and task checkpoint drafts.

Escalate to Inkling when:
- a task spans multiple interacting subsystems or requires architectural synthesis;
- deterministic tests and the worker fail repeatedly without new evidence;
- a candidate diff is security-sensitive or has nontrivial regression risk;
- visual evidence must be interpreted;
- the best few candidates need a senior review before independent evaluation.

Do not route every candidate to Inkling. Rank worker alternatives using deterministic tests, patch size, source evidence, changed-file scope and evaluator signals; ask Inkling to review only the best small shortlist. Its judgment is advisory, never the only acceptance gate.

### 5.5 Optimization strategy selection

The Strategy Intelligence agent should rank experiments using:
- evidence strength and measured bottleneck attribution;
- expected accepted coding-goodput lift, not raw token lift alone;
- HBM/KV cost, host transfer and latency impact;
- compatibility with exact model, checkpoint, ROCm, kernel, engine and firmware;
- correctness/quality risk and rollback cost;
- reproducibility and integration effort.

Priority order:
1. exact model/runtime/driver pins and clean single-model baselines;
2. dual-model memory ledger and serial co-resident qualification;
3. request admission, continuous batching, queue fairness and cancellation;
4. prompt/context reduction through RepoIntel retrieval and checkpoint resume;
5. prefix cache on byte-identical repeated prefixes, measured separately from decode;
6. DSpark for Inkling only on the exact Seekr-supported path, with accepted/rejected draft telemetry;
7. model-specific KV precision and layouts, each behind accuracy/quality tests;
8. profiler-led tokenizer/CPU/NUMA/PCIe/HIP launch optimizations;
9. AITER/MoE/expert GEMM/attention kernels only where traces identify the hotspot;
10. alternative engines, DPX/NPS2 and other hardware modes only as separate experiments.

Do not combine changes before establishing single-variable causality. Do not multiply unrelated reported speedups. Keep the 15K tok/s and 100M/hour goals as unqualified research targets until the exact dual-model workload is independently measured; Seekr's published Inkling result is 1,190.9 decode output tok/s at concurrency 8 and 122.2 end-to-end output tok/s for its 32K technical-document workload, not a forecast for the dual-model service.

## 6. Starting runtime recipes and flags

These are **qualification references**, not a co-resident launch script.

### 6.1 Nanbeige: first SGLang ROCm qualification

The upstream model card publishes this generic SGLang option:

~~~bash
MODEL_PATH=Nanbeige/Nanbeige4.3-3B
python -m sglang.launch_server \
  --model-path "$MODEL_PATH" \
  --host 127.0.0.1 \
  --port 30000 \
  --tp-size 1 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder
~~~

This intentionally omits an aggressive static memory fraction, FP8 KV, max-running-requests, lpm, mixed-chunk or other performance flags. First prove that the exact pinned SGLang ROCm build loads the model and passes tool/loop correctness on gfx942. Run the server alone and record the engine's actual KV pool. Only then add one flag at a time. The model-card example's mem-fraction-static 0.8 is a single-model generic starting example, **not** a safe second-engine co-host allocation.

### 6.2 Inkling: Seekr MI300X single-model baseline

Use the published Seekr environment and launch recipe as the exact first candidate, pinned to its stated fork commit and image. The published recipe uses:

~~~bash
export HIP_FORCE_DEV_KERNARG=0
export OMP_NUM_THREADS=1
export VLLM_ROCM_USE_AITER=1

vllm serve seekr-org/Inkling-2-Mini-FP8-ROCm \
  --tensor-parallel-size 1 \
  --max-model-len 33280 \
  --max-num-batched-tokens 2048 \
  --max-num-seqs 8 \
  --reasoning-parser inkling \
  --limit-mm-per-prompt '{"image":2}' \
  --no-enable-prefix-caching \
  --long-prefill-token-threshold 256 \
  --long-prefill-token-threshold-adaptive \
  --no-enable-extensible-kv-cache \
  --gpu-memory-utilization 0.65 \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY","decode_cudagraph_capture_request_sizes":[1,2,4,8],"use_breakable_cudagraph":false}' \
  --kernel-config '{"enable_jit_warmup":false}'
~~~

The 0.65 memory utilization is the published **single-model** profile and must not be copied unchanged into a dual-engine deployment. The exact Seekr build includes Inkling loop and row-FP8 support; upstream ROCm vLLM support is not interchangeable with that custom branch.

### 6.3 Co-resident launch policy

There is no approved static co-host launch command yet. Do not combine mem-fraction-static 0.57 with gpu-memory-utilization 0.36 based on a spreadsheet split. For co-host qualification:
1. pin and load Nanbeige alone; record weights, static KV pool, graph/workspace and peak HBM;
2. stop cleanly; pin and load Inkling alone; record the same;
3. choose a conservative aggregate HBM guard from observed peak memory and allocator headroom;
4. start the first server, reserve its observed static and peak memory, then start the second with a derived cap;
5. reject startup if the second process would consume another server's reservation or the guard;
6. test both idle, then concurrent, then burst/escalation modes;
7. test cancellation, restart, OOM, cache eviction and repeated long-context spikes;
8. only after all gates pass, publish a versioned co-resident profile.

Do not expose either model server to the public network. Keep both behind the authenticated Miniature Control API and global inference admission.

## 7. Vision, PC activity and voice capture

### 7.1 Vision routing

Nanbeige4.3-3B is text-only. Inkling 2 Mini accepts text and image inputs. Therefore:
- default PC/repository observation should use structured text: UI Automation/accessibility tree, active application/window metadata, browser DOM/accessibility snapshots, process/service events, terminal output, Git diffs and explicit tool receipts;
- capture screenshots only on UI-change events, explicit operator request, visual test failure or when the accessibility/DOM representation is insufficient;
- route selected screenshots/crops to Inkling, with source timestamp, window identity and privacy redaction;
- do not send continuous screen frames to either model;
- keep images as external artifacts and inject only selected visual evidence into an Inkling ContextPack.

### 7.2 Low-compute 24/7 voice and PC event pipeline

"Near-zero compute" is realistic for **event capture and compression**, not for accurate continuous transcription. Speech recognition still consumes CPU/NPU/GPU compute. Keep it off the MI300X inference hot path.

Recommended capture pipeline:
1. event-first PC observer: foreground app/window, browser tab metadata, UI Automation tree changes, approved terminal/Git/test events and resource telemetry; no keylogging and no unrestricted clipboard capture;
2. small VAD gate (for example Silero VAD) to segment speech and avoid storing long silence;
3. encode speech segments as mono Opus, start at 16–20 kbit/s wideband speech quality; this is approximately 7.2–9 MB/hour of continuous speech before container overhead, multiplied by the measured speech duty cycle;
4. store encrypted, timestamped chunks and event metadata; batch and deduplicate text events;
5. transcribe asynchronously with a quantized multilingual CPU ASR candidate such as whisper.cpp. Its published multilingual GGML artifacts include tiny-q5_1 (~31 MiB), base-q5_1 (~57 MiB), small-q5_1 (~181 MiB) and large-v3-turbo-q5_0 (~547 MiB); these are model file sizes, not full runtime RAM. Use multilingual weights (not .en-only), select auto/en/ru/lv as appropriate, and benchmark word-error rate plus real-time factor on real English/Russian/Latvian samples from the target PC. Start with tiny-q5_1 or base-q5_1 for the lowest CPU load; use small-q5_1 or large-v3-turbo-q5_0 only if measured accuracy justifies the extra work;
6. keep transcription as a deferred background job with a CPU quota and backpressure. If CPU budget is near zero, defer it and retain compact encrypted Opus segments until an approved batch window or explicit retrieval;
7. compress text/event JSONL with Zstandard at a low online level (for example level 1–3); use a trained dictionary only after measuring repeated project vocabulary. Reserve high compression levels for offline archival, not always-on capture.

For screen capture, prefer Windows UI Automation events and filtered accessibility/control trees; Microsoft's UIA exposes desktop controls as a tree and supports event subscriptions, which is much cheaper and more searchable than periodic full screenshots. Use event-triggered keyframes (WebP/AVIF) only when visual evidence adds information. Store source hashes and retention/deletion metadata. Recording must be visible, consented where other people may be captured, locally controlled and protected from secrets or unrelated private content.

## 8. Benchmarks and acceptance gates

### P0 — separate single-model qualification
- Nanbeige exact model/config/tokenizer/checkpoint hash; SGLang ROCm model-load and loop-cache correctness on gfx942.
- Inkling exact Seekr fork/image/checkpoint/conversion manifest hash; reproduce the published 32K workload and record deviations.
- For each model: single request, concurrency 1/2/4/8, prompt 4K/8K/16K/32K, generated output, tool calls, cancellation, p50/p95 latency, output TPS, KV bytes/blocks, HBM and quality.
- No 15K tok/s claim from extrapolation.

### P0 — dual-resident qualification
- both engines have immutable identities and separate ports;
- co-hosting stays within measured HBM reservations plus guard;
- one scheduler enforces combined request admission and per-model budgets;
- queue fairness works without one model starving the other;
- no OOM, unexpected process reset or hidden GPU workload contention;
- measure both models alone, co-resident-but-idle, co-resident-concurrent and escalation mode;
- compare SPX/NPS1 with DPX/NPS2 only in a separate approved experiment.

### P1 — portfolio quality and routing
- matched repository tasks routed to Nanbeige only, Inkling only and Nanbeige→Inkling review;
- evaluate accepted patches, tests, regressions, tool-call correctness, task completion time, model tokens, p95 latency and HBM cost;
- retain only routing policies that improve accepted task throughput per hour without lowering quality;
- independent evaluator decides acceptance; proposing worker and reviewer cannot self-approve.

### Promotion
A candidate profile is promoted only after three matched repetitions and a sustained workload soak, an independent evaluator pass, rollback proof, complete config/model/runtime hashes, raw metric receipts and a signed owner decision. Keep all unqualified profiles visibly labelled CANDIDATE or UNQUALIFIED.

## 9. New work packages

- **INF-095 — Dual-model portfolio contract and dynamic model router (P0):** role routing, complexity/escalation rules, model identity, unified admission and evaluator separation.
- **INF-096 — Nanbeige ROCm MI300X qualification (P0):** exact SGLang/vLLM compatibility matrix, model-loop cache correctness, BF16 baseline and optional quantization gate.
- **INF-097 — Co-resident HBM/KV reservation and two-engine qualification (P0):** physical-card memory ledger, serialized engine startup, aggregate guard, co-resident stress/recovery tests.
- **INF-098 — Dual-model workload and routing evaluation (P1):** Nanbeige-only, Inkling-only and cascade comparison on sealed repository task sets.
- **INF-099 — Dynamic ContextPack and model-aware KV admission (P1):** 4K–32K initial context policy, threshold checkpointing, task-conditioned retrieval and per-model KV-aware admission using INF-094/INF-081 rather than a new memory store.
- **INF-100 — Low-compute PC/voice observation pipeline (P2):** consent-aware event capture, VAD/Opus, deferred multilingual ASR, UIA-first screen evidence and encrypted artifacts.

These packages extend the existing INF-058..094 DAG; they do not create a second scheduler, EventStore, memory database, profiler or artifact store.

## 10. References

- Nanbeige4.3-3B model card and quickstarts: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Nanbeige4.3-3B exact config: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/config.json
- Nanbeige4.3-3B model implementation: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/modeling_nanbeige.py
- Inkling 2 Mini model card and config: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling 2 architecture and loop/cache explanation: https://huggingface.co/blog/inkling2mini
- Seekr MI300X ROCm FP8 conversion and serving recipe: https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
- SGLang Inkling support and hardware matrix: https://www.sglang.io/blog/inkling-2-small-day0-support
- SGLang memory-fraction tuning: https://github.com/sgl-project/sglang/blob/main/docs/docs/advanced_features/hyperparameter_tuning.mdx
- AMD MI300X partitioning: https://rocmdocs.amd.com/projects/amdsmi/en/latest/conceptual/partition.html
- Opus recommended voice bitrates: https://www.rfc-editor.org/rfc/rfc7587\n- whisper.cpp multilingual quantized model inventory: https://huggingface.co/ggerganov/whisper.cpp\n- Windows UI Automation overview and event model: https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview

## 11. Handoff

The first operator report must state, in Russian: exact model/runtime support status per engine, single-model and co-resident measured memory, KV payload estimate versus actual allocated pool, active decode streams versus logical workers, routing policy, top measured bottleneck, quality outcome, blockers and next action.

No GPU launch, model download, host mutation, remote spend, deployment or merge is implied by this document.
