# Continuous Parallel Inference Campaign and Optimisation Loop

**Date:** 2026-12-04  
**Owner:** Miniature inference control plane (M1-007), independent evaluator (M1-008)  
**Parent:** PR #94 — `CC-MASTER-2026-12-04`  
**Status:** Execution contract. No GPU is claimed to be connected, launched or benchmarked by this document.

## 1. Correction: parallel workstreams, not serial project stages

This document supersedes the old linear sequence that required the complete Command Center, then the one-agent/two-worker swarm, then GPU qualification, then inference optimisation.

The mission is one **continuous, parallel, evidence-driven loop**. Each task starts as soon as its own dependencies, ownership reservation, capability grants and budget policy pass. There is no global stage barrier. The following tracks progress together:

| Track | Work that proceeds concurrently | Its local gate |
|---|---|---|
| Control plane, durability and STOP | EventStore, task/lease fencing, checkpoints, process supervision, external artifact storage, budget/STOP receipts | The relevant API/storage/process contract and deterministic tests pass |
| Inkling/model/runtime discovery | Hardware inventory, source and license audit, model/checkpoint hashes, ROCm/CUDA backend matrix, alternate runtime research | Exact candidate, backend and source provenance are pinned |
| Early GPU baseline | First bounded Inkling 2 Mini-compatible smoke and raw throughput measurements | Candidate compatibility, external durable receipt path, process-tree STOP/destroy path and explicit spend approval |
| Inference optimisation | Profiling, one-variable experiments, A/B comparisons, regression checks and rollback | A reproducible baseline receipt exists; every new run reuses the same benchmark contract |
| Agent coding goodput | One coding worker, deterministic evaluation, then two isolated workers and capacity sweeps | Each worker's own TaskSpec, lease, worktree and evaluator conditions pass |
| Command Center and workbench | Agent Floor, Inspector, tab restore, browser/editor and optional PC connectors | The underlying event/API and permission interfaces for each feature are ready |

The first raw GPU benchmark **does not wait for W2-06 (two-worker swarm qualification)**. Conversely, GPU qualification is not a prerequisite for implementing the control plane, tab, worker runtime or deterministic evaluator. A real coding worker can start when its own TaskSpec/lease/worktree contracts are ready while model provenance and GPU setup continue.

## 2. Shared control loop and resource isolation

Every track writes evidence to the same canonical mission/task/run/event/artifact/evaluation/decision graph. No track creates a second scheduler, EventStore, Library or source-of-truth registry.

The coordinator uses this event-driven loop:

`OBSERVE → SELECT_READY_TASKS → RESERVE → EXECUTE → EVALUATE → PERSIST_RECEIPTS → UPDATE_PRIORITY → REPEAT`

Models propose implementation or experiment candidates. Deterministic admission checks task dependencies, source ACLs, exact revisions, path/interface reservations, finite budgets, hardware availability and stop state. No LLM is required for heartbeat, scheduling, budget enforcement, process supervision, STOP or evaluator execution.

**One physical MI300X is one exclusive measurement resource.** During a raw benchmark window, only the declared benchmark workload may issue GPU requests. CPU-side coding, repository indexing, test development, UI, source audits and other non-GPU work continue in parallel. Agent-generated requests may share the GPU only in a deliberately labelled agent/concurrency workload; they must never contaminate the isolated baseline. Logical agent count, active model requests, active decode streams and physical GPUs are separate counters.

The scheduler admits 1, 2, 4 and 8 concurrent decode streams as explicit benchmark points, subject to HBM headroom and runtime support. It records both aggregate throughput and per-request latency. More simultaneous streams are not automatically better.

## 3. Fast path to the first real Inkling 2 Mini measurement

### 3.1 Run candidate discovery immediately

Start the no-spend source/runtime audit in parallel with the control-plane and worker implementation. Do not spend the first campaign waiting for the complete IDE or media/history ingestion.

Candidate paths must remain separately named and vendor-qualified:

1. **MI300X / gfx942 first candidate:** `seekr-org/Inkling-2-Mini-FP8-ROCm`, a converted row-scaled E4M3FNUZ checkpoint served by a Seekr ROCm vLLM fork. Its model card reports a single-MI300X run, but identifies the serving code only by short commit prefix `391877c0f3`. Resolve the full commit, immutable model revision, every file hash, conversion manifest and runtime/container provenance before downloading or executing it. Keep this lane EXPERIMENTAL until independently reproduced. The conversion is not byte-identical to the original upstream checkpoint.
2. **Stock upstream vLLM on MI300X:** keep BLOCKED for Inkling 2 Mini while the current upstream support matrix excludes `Inkling2LoopForConditionalGeneration` on ROCm. Do not confuse Inkling 2 Small MXFP8 support with Mini support.
3. **Adjacent TokenSpeed reference (Inkling 2 Small, not Mini):** LightSeek's published TokenSpeed article documents Inkling 2 Small on NVIDIA Blackwell and AMD MI350X, not Inkling 2 Mini. It may inform shared scheduler/kernel design, but it is not Mini support or MI300X/gfx942 evidence. Do not label it as a Mini runtime candidate.
4. **NVIDIA Mini path:** audit the separately published FLARE Inkling 2 Mini path for NVIDIA SM120/Blackwell. Its model card reports a C1/C8 pair of 201.0/865.4 tok/s on RTX PRO 6000 Blackwell TP1, but the metric definition and independent reproducibility must be resolved. It is not MI300X evidence and must have its own hardware, model, runtime, publisher-key, artifact-integrity and cost receipt.
5. **Independent engine research:** NInfer-all and other custom engines may be inspected as additional candidates, but code, GGUF quantisation, GPU architecture and benchmark methodology must be pinned before comparison.

A candidate that fails one backend's compatibility gate produces a typed blocker and does not stop research or implementation in the other tracks.

### 3.2 Minimum micro-gates before any cloud GPU launch

The first benchmark needs only the following local gates, not the finished Tab or two-worker swarm:

- Exact source repository and full runtime commit; immutable model revision; all file/LFS hashes; license; conversion and build provenance.
- Exact physical SKU/GPU UUID/architecture, driver, runtime, compiler, framework, kernel set and container digest.
- A pinned backend verdict. For the first short measurement, an explicitly labelled `EXPERIMENTAL_RUN_AUTHORIZED_PENDING_REPRODUCTION` verdict is sufficient after source/model hashes and basic compatibility checks pass; do not require production promotion or a one-hour sustained run before obtaining the first load/correctness/throughput receipt.
- Canonical event/run identity plus an external durable artifact destination independent of the GPU VM.
- A working serving-process supervisor and verified process-tree STOP.
- A preflight showing provider SKU, price/credit rate, maximum approved spend, time limit, storage/network charges and the provider-side **destroy** operation.
- Explicit owner approval for that exact launch envelope. No automatic provisioning, model download or spend.

The full W1-16 browser-tab recovery acceptance continues in parallel. For the first isolated benchmark, the minimum durable run receipts can be written through W1-02 and W1-09, while the serving process is supervised by W1-10. Do not weaken the required external persistence or verified STOP/destroy sequence.

### 3.3 Bounded baseline sequence

Run the following as a single immutable experiment series:

1. Preflight without allocating the GPU; validate hashes, container and compatibility.
2. Launch one pinned candidate with one serving engine/replica. Verify that the runtime loaded the expected checkpoint and did not fall back to CPU or another model.
3. Run a short cold-start/model-load smoke. Persist logs, hardware telemetry, memory and correctness evidence. This first experiment is an independent reproduction attempt, not a promotion to production; a failed/partial result remains an experimental or blocked receipt.
4. Warm up and establish concurrency-1 baseline on fixed prompt/context/output fixtures.
5. Run controlled concurrency points 2, 4 and 8 where supported. Report aggregate decode and end-to-end throughput **and** per-request latency; do not report a shared decode window as end-to-end output speed.
6. Run a separately labelled sustained test only after the smoke and short sweep pass. Record warm/cold start separately.
7. Flush events, logs, config, metrics, stdout/stderr and artifacts to external durable storage; verify SHA-256, byte length and ACL; persist a terminal run receipt.
8. Stop and reap the serving process, then destroy the cloud instance and verify provider-side destruction and billing/credit state. Power-off alone does not satisfy teardown.
9. Only after teardown and evidence verification, compare the result and decide the next experiment. Full sustained stress, expanded correctness and workload-quality checks are later promotion gates, not prerequisites for the first bounded throughput result.

Use a short bounded run first. A longer one-hour test is a follow-on measurement, not a prerequisite to discovering whether the model loads and produces correct tokens.

## 4. Metric contract: never collapse different meanings of tokens/s

Every benchmark receipt reports at least:

- **Prefill/input throughput:** prompt tokens processed per second, with prompt lengths and cache state.
- **Decode/output throughput:** generated tokens per second while requests are in the decode window; report per-stream and aggregate.
- **End-to-end output throughput:** committed output tokens divided by wall time including queueing, prefill and generation.
- **Request experience:** time-to-first-token (TTFT), time-per-output-token/inter-token latency (TPOT/ITL), total latency and queue wait, with p50/p95.
- **Concurrency:** logical sessions, queued requests, active generations and decode streams, each separately.
- **Resource/cost:** HBM and host RAM peak/average, GPU utilisation/power/temperature where available, model load time, instance uptime, credits/cost and wasted/retried tokens.
- **Correctness/quality:** model-load, numerical/parity checks where applicable, deterministic prompt fixtures, tool-call correctness, task evaluation and any quality delta from quantisation or loop changes.
- **Engineering output:** accepted tasks/hour, accepted patch rate, regression/rework rate and cost per accepted task, measured separately from raw model throughput.

The Seekr model card reports 1,190.9 shared-window decode tokens/s at concurrency 8 but 122.2 end-to-end output tokens/s for its technical-document workload. Those are different metrics; neither is our benchmark result until independently reproduced.

## 5. Continuous optimisation: baseline → stop → change → rerun

W4-08 owns the iterative loop. After the first baseline, run the next experiment without waiting for the entire agent swarm or full workbench:

`BASELINE → PROFILE BOTTLENECK → FORM HYPOTHESIS → CHANGE ONE VARIABLE → RUN MATCHED TEST → EVALUATE QUALITY/COST → STOP/DESTROY → COMPARE → PROMOTE OR ROLLBACK`

Candidate optimisation dimensions include:

- Prefill chunk size, maximum batched tokens, queue discipline and continuous batching.
- Active sequence/decode concurrency and fairness under realistic prompt/output distributions.
- KV-cache layout/dtype, prefix caching and memory headroom, with correctness/quality checks.
- DSpark speculative decoding, proposal/acceptance counts and draft/target compatibility.
- ROCm AITER/HIP kernels, Triton paths, CUDA-specific kernels and model/backend-specific fused operations.
- Compilation/graph capture, warmup/autotuning, CPU/NUMA placement, host-to-device transfer and launch overhead.
- Weight format/quantisation only as separately versioned candidates with measured numerical and task-quality impact.

Change one material variable at a time for causal attribution; compound changes are allowed only after single-factor effects are understood. Each run gets a new immutable config hash and run ID. Keep the prior best profile and rollback path. A faster result is promoted only if it preserves the required correctness/quality and improves the declared objective (throughput, latency, cost or accepted goodput) without a disqualifying regression.

### Keep the trained loop distinct from research variants

The canonical `thinkingmachines/Inkling-2-Mini` checkpoint's trained three-pass core is the reference profile and must not be silently shortened or patched out. A separately published variable-loop research checkpoint, or an explicitly supported alternative loop profile, may be tested as a **different model/config identity**. Run pass-count variants as a speed/quality frontier, preserve the three-pass reference, and never label a reduced-pass result as the unchanged canonical three-pass model. Speculative decoding constraints must match the exact checkpoint/runtime.

## 6. Agent coding goodput runs alongside inference work

The agent lane begins with one real worker when its own TaskSpec, lease/fencing, isolated worktree, sandbox and evaluator are ready. It proceeds in parallel with model audit and the first raw GPU baseline.

- First measure a pinned-repository read/retrieval task.
- Then measure one bounded reversible patch with deterministic tests and independent evaluation.
- When path reservations and worker/process supervision are ready, measure two real overlapping workers on disjoint worktrees.
- Scale concurrency only on accepted coding goodput, correctness, rework, p95 latency and cost evidence.

This worker progression is a separate workload. It is not a gate for raw model throughput. Later, deliberately run a coding-agent load profile through the same GPU inference scheduler and report model throughput and accepted coding goodput together. Keep the single-stream baseline and agent-load runs distinct.

## 7. STOP, persistence and spend semantics

STOP is deterministic and out-of-band from the model. At STOP, budget deadline, idle deadline, provider error or user request:

1. Reject new GPU admissions and cancel queued requests.
2. Finish or cancel in-flight generation under a bounded drain timeout.
3. Flush events, benchmark output, configs, checkpoints and artifacts to external durable storage.
4. Verify hashes, byte lengths, ACLs and terminal receipts.
5. Stop/reap the serving process tree.
6. Destroy the cloud instance and verify provider-side state and billing/credit cessation.
7. Leave the browser Tab, task ledger and receipts available without automatic GPU re-provisioning.

A local process stop and a provider instance destroy are distinct operations. A powered-off AMD cloud VM may still consume credits/billing; destroy it when the run is complete. Persistent object storage or control-plane services may have separate charges and must be budgeted explicitly.

No run may exceed its approved wall-time, cost/credit or output-token envelope. The coordinator cannot silently raise a cap or relaunch a destroyed instance. A new experiment requires a new immutable run/config receipt and any required approval.

## 8. Success condition

The first success is not a target headline or a maximum number of agents. It is a reproducible receipt proving that a named Inkling 2 Mini candidate loaded on a named physical GPU/runtime, generated correct output, reported all metric definitions, and was stopped and destroyed without losing the run evidence.

The ongoing success condition is a series of matched, quality-preserving improvements with verified teardown and an independently evaluated coding-goodput curve. If an experiment is slower, wrong, too costly or untraceable, preserve the result as evidence and test the next justified candidate.


## 9. Intelligence source and tool boundary

The canonical intelligence baseline is the official open-weight `thinkingmachines/Inkling-2-Mini` checkpoint and its Thinking Machines model card. Pin full immutable revisions, per-file hashes, tokenizer/renderer, quantization and license before execution. The model's reported post-training knowledge cutoff is 2026-09-26; a live Internet Research Tab is therefore a required external knowledge/tool capability, not a cosmetic UI. The model is the reasoner, not the browser, scheduler, task ledger or authority. See `INKLING_INTERNET_TAB_SWARM_AND_CROSS_INSTANCE_CONTINUITY_2026-12-04.md` for the integrated product contract.

