> **CURRENT HARDWARE SCOPE (2026-12-15).** Active benchmark campaigns use exactly one physical MI300X (gfx942). Qwen4-35B-A3B is the selected model candidate; its gfx942 QSA kernel path exists, but whole-model MI300X serving remains BLOCKED_UNQUALIFIED until the exact profile is independently qualified ([profile](../roadmap/QWEN4_MI300X_SINGLE_CARD_PROFILE.md)). DeepSeek 1017 TP1 remains a separate blocked/historical target. The 500M output-token/hour goal is an unqualified research target. Never report multi-GPU normalized, total-token, cached-input or speculative-draft counters as single-card committed output.

# Benchmark Contract

## 1. Purpose

This contract prevents the factory from confusing:
- newly generated output with input/prefill;
- uncached input with cache-read tokens;
- active decode streams with admitted agent sessions;
- per-GPU normalized results with a single physical GPU result;
- peak bursts with sustained serving;
- raw token counts with correct, accepted code.

All headline metrics must have an explicit unit, numerator, denominator, hardware scope and workload identity.

## 2. Canonical counters

| Counter | Definition |
|---|---|
| input_tokens | New input tokens submitted to the model |
| cached_input_tokens | Prompt/prefix tokens served from a reusable cache |
| uncached_prefill_tokens | New input tokens actually processed by prefill |
| output_tokens | Committed generated tokens, including visible reasoning if emitted |
| code_output_tokens | Subset of committed output classified as code |
| reasoning_output_tokens | Reasoning-channel/tokens, reported separately |
| draft_tokens | Speculative tokens proposed by a draft head/model |
| accepted_draft_tokens | Draft tokens accepted and committed by verification |
| rejected_draft_tokens | Draft tokens discarded by verification |

Canonical rates:

- output_tps = output_tokens / wall_clock_seconds
- code_output_tps = code_output_tokens / wall_clock_seconds
- total_tps = (input_tokens + output_tokens) / wall_clock_seconds
- cache_read_tps = cached_input_tokens / wall_clock_seconds
- uncached_prefill_tps = uncached_prefill_tokens / measured_prefill_seconds
- committed_hourly_output = output_tps × 3600

Cached input may be included in a reporting total only when explicitly labeled. Do not count a cache hit as newly generated output. Expose both client-observed and server-reported counters when they differ.

## 3. Latency and concurrency

Report:
- TTFT p50/p90/p99;
- TPOT and ITL p50/p90/p99;
- end-to-end latency p50/p90/p99;
- request queue delay;
- prefill duration and decode duration;
- active decode streams at each sample;
- admitted sessions, tool-waiting sessions and sessions paused for memory pressure;
- error, timeout, cancellation and retry rates;
- good-request fraction and quality-qualified goodput.

An agent waiting for Git, a compiler or a tool is a live session but not an active decode stream. Report both counts.

## 4. Workload matrix

Run at least these classes:

1. **Single-stream decode:** fixed prompt/output sizes; isolates per-agent experience.
2. **Throughput sweep:** concurrency sweep from low to saturation; report output TPS and total TPS separately.
3. **AgentX-style replay:** preserve arrival timing, context length, tool gaps, prefix reuse and burstiness.
4. **Repository coding replay:** real, pinned Studious Pancake tasks with deterministic test suites; output code and task success are scored.
5. **Long-context matrix:** populated context buckets at 300K, 400K, 500K, 700K and 1M tokens; vary distribution and report actual populated length, not only max-model-len.
6. **Mixed agent population:** mix active coding, research, reviewers, tool-waiting sessions and dormant sessions.
7. **Memory pressure:** HBM-only, host-offload, shared-DRAM cache and cold-resume experiments.
8. **Soak/recovery:** sustained run, controlled process restart, worker interruption, provider interruption and cache rebuild.

The workload manifest must pin prompt traces, tokenizer, source repository SHA, task set, tool outputs, random seeds and replay schedule.

## 5. Required configuration dimensions

Each benchmark run records:

- GPU model, count, HBM capacity, interconnect topology and host CPU/RAM/NVMe;
- ROCm, kernel driver, compiler, container digest and runtime commit;
- model revision, quantization, tokenizer and reasoning-effort setting;
- engine (vLLM/SGLang/ATOM/TileRT) and exact backend;
- TP/TEP/EP/DP/DEP/CP and prefill/decode layout;
- DSpark/MTP settings, acceptance length, acceptance rate and verification overhead;
- AITER/CK/Triton/Gluon/FlyDSL/TileLang kernels and graph settings;
- KV format, block size, prefix cache, replay policy and offload backend;
- scheduler limits, batching interval, batched-token budget and sequence caps;
- host-memory pinning, UVA/UMBP/RDMA/CXL/NVMe tier configuration.

Only vary one major dimension at a time for initial ablations. Once the effect is stable, run a small factorial/interaction study.

## 6. Quality contract

A candidate optimization is not accepted solely because it raises raw TPS.

Required evaluations:
- fixed answer equivalence or task-level correctness for inference microbenchmarks;
- compilation, unit tests, integration tests and repository-specific acceptance tests for code generation;
- independent review of non-trivial patches;
- regression suite for reasoning, tool-call correctness and long-context retrieval;
- comparison at matched reasoning effort and workload difficulty;
- failure analysis for quantization, cache, offload and speculative-decoding changes.

The Evaluation Agent must own the test set and score the candidate without implementing the candidate change. Hidden evaluator cases must not be modified by the implementation owner.

## 7. Sustained headline gate

A headline result must:
1. use committed output tokens, not total tokens;
2. use one explicitly declared hardware scope (one physical GPU, one node, or cluster);
3. run a warmed baseline and at least three measured repetitions;
4. report median and range, p90/p99 latency, goodput and errors;
5. include a sustained soak long enough to expose memory pressure, clock/thermal changes and restart behavior;
6. preserve required quality gates;
7. include exact image/model/engine/config hashes and raw result artifacts;
8. report both full-session concurrency and active decode concurrency.

Use peak results for research exploration, never as the production headline. The default production headline is sustained, quality-qualified output TPS.

## 8. Target math

| Output tokens/hour | Required output TPS |
|---:|---:|
| 20,000,000 | 5,555.6 |
| 100,000,000 | 27,777.8 |
| 300,000,000 | 83,333.3 |
| 500,000,000 | 138,888.9 |
| 1,200,000,000 | 333,333.3 |
| 2,000,000,000 | 555,555.6 |

These are arithmetic requirements, not expected throughput. For per-agent stream rate r, continuously decoding streams are target_output_tps / r. If decode duty cycle is d, admitted session capacity is approximately target_output_tps / (r × d), before queueing and safety headroom.

## 9. Cost accounting

Report:
- GPU/node rental per hour and total spend;
- host DRAM/CXL/NVMe/network/egress costs;
- cold-start and autotune cost;
- failed or interrupted run waste;
- engineering and operational overhead when comparing architecture choices;
- dollars per 1M committed output tokens;
- dollars per verified task/accepted patch.

A provider's advertised starting price is not a complete quote for a compatible multi-GPU node. Record actual instance SKU, region, interconnect and billed unit.


## 10. Cache-aware and long-horizon agent accounting

A benchmark must optimize cost per accepted result, not prompt length in isolation. Record, where exposed by the engine/provider:
- logical input tokens;
- cached input tokens and cache-hit ratio;
- uncached input/prefill tokens;
- output and code-output tokens;
- KV blocks reused, evicted, transferred and recomputed;
- session-to-replica affinity and cache identity;
- compaction events, tokens saved, cache disruption and foreground stall time;
- model/tool call count after compression or retrieval;
- accepted task/patch outcome and total elapsed time.

Do not infer a 1:1 mapping between provider prompt-cache accounting and a self-hosted engine's GPU KV-cache residency. Report each layer independently.

## 11. Matched experiments for token-saving changes

For context compression, repository graph retrieval, tool-schema selection, code primitives, model routing and asynchronous compaction:
1. pin the task set, repository SHA, model/runtime, tool versions and budget;
2. compare against a no-change baseline;
3. preserve or report exact prefix-cache behavior;
4. measure whether the intervention changes the number of model/tool turns;
5. grade the accepted result with the same independent evaluator;
6. report total cost, time, regressions and quality, not just tokens removed.

A method is promoted only when it reduces cost or time per accepted result without violating quality or safety. A 40% smaller prompt that triggers more model turns or destroys cache reuse is not a successful optimization.

## 12. Persistent-session evaluation

Include dependent tasks against the same evolving repository, with realistic tool/test output growth and repeated compaction events. Evaluate retrieval of old decisions, source attribution, stale facts, constraint preservation and context recovery after worker restart. Short one-shot tasks are insufficient to qualify long-horizon compaction or memory strategies.


## 13. Test adequacy and protocol-model evidence

For critical code changes, report separately:
- line/branch coverage of changed executable code;
- tests that exercise new or changed error-handling paths;
- mutation operators, killed/survived/equivalent mutants and unexplained survivors;
- property-based, metamorphic, differential and replay outcomes;
- evaluator-owned hidden-test result;
- TLA+/TLC model version, invariants, liveness assumptions, state-space bounds and counterexample traces for modeled control protocols.

A passing test suite is not adequate merely because all tests pass. Mutations should represent realistic defects in the changed behavior. Equivalent mutants must be justified. The implementation agent must not control the protected test oracle.

A TLC pass applies to the bounded formal model and stated assumptions; it is not proof of the complete runtime. Pair formal specifications with runtime conformance tests, concurrent stress tests and failure injection.


## 14. DeepSeek V4.1-Flash-1017 dual-SKU identity and hardware-scope gate

For results claimed against the target deployment, the exact model identifier is `deepseek-ai/DeepSeek-V4.1-Flash-1017` (FP8 1017 weight update). Record the immutable model revision, every checkpoint shard digest, model config, tokenizer and processor revisions. The older `deepseek-ai/DeepSeek-V4.1-Flash` FP8 0909 checkpoint is a distinct artifact: its numbers may be retained as a historical/control comparison, but must never be relabelled as 1017 results.

The same inference-factory codebase must support two separate hardware profiles:

| SKU | Architecture | Reference TP | Physical GPUs | Key profile constraints |
|---|---|---:|---:|---|
| MI300X | gfx942 | TP4 | 4 | Engram pinned-host offload; Triton MXFP4 experts (no FP4 MFMA); FULL_DECODE_ONLY graphs; breakable off; eager prefill |
| MI355X | gfx950 | TP2 | 2 | Engram pinned-host offload; gfx950 AITER/CK/Triton capability profile; supported breakable-graph path |

The current vLLM recipe states MI300X TP2 has negative available KV-cache memory and does not offer that profile. MI355X TP4 is an alternative; MI355X TP1 is experimental. A complete one-physical-GPU 1017 serving profile is not established by the current AMD recipe on either SKU.

For every 1017 run, record separately:

- Model/checkpoint bytes, model-resident HBM, Engram offload, DSpark state, vision encoder/aligner, scale tensors, indexer buffers, graph/workspace memory, global KV, indexer KV and SWA replay.
- Actual device-reported HBM bytes and units (GB vs GiB); do not copy rounded marketing/recipe units into the device memory ledger without checking.
- Exact vLLM, ROCm, driver, AITER and container versions/digests, plus the full serving command and environment.
- Hardware profile: MI300X/gfx942 or MI355X/gfx950, physical GPU count, TP size, topology, graph mode and expert/attention kernel family.
- Text-only (`--language-model-only`) vs multimodal profile. They are separate workloads and cannot share a headline result.
- Native DSpark configuration and draft/accepted/rejected counters. DeepSeek V4.1-Flash-1017 uses DSpark; do not assume legacy MTP/EAGLE/DFlash compatibility. Count only committed output tokens.
- TP size and actual physical GPU count. Report MI300X TP4 and MI355X TP2 reference qualifications separately from TP1 experiments.

MI300X-specific graph and kernel workarounds must not be forced onto MI355X; gfx950-only kernel/mono flags must not be enabled on MI300X without a separate gfx942 qualification.

A 500M committed-output-token/hour headline requires at least 138,888.9 committed output tokens/sec from one explicitly declared physical scope. The claim is not established by total-token TPS, cached-input TPS, accepted synthetic drafts, multi-GPU normalized TPS or a TP2/TP4 benchmark.
