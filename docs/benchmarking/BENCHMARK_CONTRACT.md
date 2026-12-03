> **CURRENT HARDWARE SCOPE (2026-11-29).** Active benchmark campaigns target exactly one physical MI300X (gfx942) and `thinkingmachines/Inkling-2-Mini`. The exact Mini/gfx942 profile is BLOCKED_UNQUALIFIED for every candidate engine until proven. **Runtime priority (one engine per experiment, sequential):** 1. Seekr FP8 + ROCm vLLM (primary baseline candidate, pin `391877c0f3`; locally UNQUALIFIED until reproduced), 2. Radiance IQ4R-V4+DFlash2 (challenger; artifact identity unverified upstream), 3. SGLang (challenger; Mini/gfx942 UNQUALIFIED), 4. llama.cpp/ROCmFPX (fallback + correctness reference). The active stretch target is 30M committed output tokens/hour (8,333.33 output TPS), UNQUALIFIED. Never report multi-GPU-normalized, total-token, cached-input or rejected speculative-draft counters as committed single-card output.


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
5. **Context-length matrix:** populated context buckets at 8K, 16K, 32K, 64K, 128K, 256K, 512K and (only where safe) 1M tokens; vary distribution and report actual populated length, not only max-model-len. Treat 8K–32K as a likely short/high-throughput class and 128K+ as a heavy class to measure, not a permanent admission policy.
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

| Output tokens/hour | Required committed output TPS |
|---:|---:|
| 5,000,000 | 1,388.9 |
| 10,000,000 | 2,777.8 |
| 20,000,000 | 5,555.6 |
| **30,000,000 (active stretch target)** | **8,333.3** |
| 40,000,000 | 11,111.1 |
| 50,000,000 | 13,888.9 |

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


## 14. Inkling-2-Mini identity and MI300X/gfx942 qualification gate

For results claimed against the active target, the exact model ID is `thinkingmachines/Inkling-2-Mini`. Record immutable revision, checkpoint/shard digests, config, tokenizer, processor and chat-template revisions. The documented model uses mixed NVFP4/MXFP8 routed experts; do not relabel MXFP4, generic Q4 or a third-party GGUF as the exact HF checkpoint.

The current official SGLang Mini cookbook lists MI350X/MI355X (gfx950) for AMD and states that other ROCm GPUs refuse at launch. SGLang #52751 is Mini on gfx950; #53100 is Inkling-2-Small on gfx942. These do not establish Mini on MI300X. A target run is blocked until an exact pinned one-card gfx942 profile passes launch, numerical and task-quality tests.

Every Inkling-2-Mini run must record:
- exact model/tokenizer/processor/config revisions and file hashes;
- NVFP4/MXFP8 layer map and backend/kernel path for each expert class;
- loop pass count (three-pass reference), loop KV/cache settings and any non-default loop changes;
- DSpark algorithm, draft count, acceptance distribution, accepted/rejected drafts and verifier overhead;
- runtime and engine SHA, container digest, ROCm/driver/compiler, SGLang/vLLM/llama.cpp fork and all kernel commits;
- one physical MI300X/gfx942 identity, HBM bytes, CPU/RAM/NUMA/PCIe/NVMe topology, clocks and temperature where exposed;
- attention backend, router, expert GEMM, loop-mixing and graph-capture settings;
- actual context-length distribution, prefill chunk size, concurrency, cache identity, Radix/HiCache/LMCache configuration;
- model-resident HBM, workspace/graph/allocator, loop state, KV pool, host cache and all offload buffers.

A valid 30M/hour headline requires **8,333.33 committed output tokens/sec sustained** from exactly one physical MI300X. The headline includes committed reasoning and code output, with code/reasoning reported as separate subsets. It excludes input, cache reads, prefill, rejected drafts and tool payload bytes. It is not established by MI350X/MI355X, 8× MI300X, TP4/EP4, a multi-GPU-normalized figure, a short peak burst or simulated DSpark acceptance.

The previous DeepSeek 500M/hour and 300M code-output/hour targets are historical/superseded for this campaign. The 300M aggregate coding-token budget is unrelated to inference throughput.


## 15. Streaming output integrity and runtime safeguards

A production-quality throughput run must qualify not only final task scores but also the runtime's ability to detect and stop a corrupted stream before the worker consumes it.

Report:
- detector enabled/disabled configuration and measured per-token/response overhead;
- repeated token n-gram/span and punctuation-collapse trips;
- reasoning-channel loop trips (where the engine exposes a separable reasoning channel);
- malformed structured tool-call/schema events and repeated identical tool actions;
- cancellation latency, partial tokens discarded, attempts retried and retry-budget consumption;
- backend/model/runtime profile quarantine events and whether safe fallback was available;
- false-positive/false-negative results on code, JSON, markdown, punctuation-heavy tests, normal repeated syntax and long-form reasoning.

A trip invalidates the entire affected attempt unless the engine exposes a safe committed-prefix contract. Partial corrupted output is not counted as committed tokens and must not reach tool execution or repository mutation. Any retry is bounded and may use only an independently qualified profile for the exact model/precision; otherwise fail closed. Preserve a hashed evidence artifact and trace for each trip.

### Backend promotion gate

A faster attention or MoE backend is not promotable from raw TPS alone. Test the exact tuple:

`model revision × weight format × attention backend × KV dtype × runtime commit × concurrency × context class`.

The REPOMIND report documented a Qwen3-Coder-Next-FP8 + FP8-KV AITER attention configuration that produced repeated punctuation in 137/144 cells, while the tested default Triton configuration had 0/144 broken. This is a model/config-specific regression report, not proof that AITER breaks every model. Use it to justify adversarial output-correctness testing for Inkling-2-Mini; do not transfer the failure rate or throughput multiplier to Inkling without reproduction.

No optimization may promote if it degrades tool-call parsing, code correctness, reasoning quality, long-context recall or accepted-task goodput beyond the agreed per-category floor.
