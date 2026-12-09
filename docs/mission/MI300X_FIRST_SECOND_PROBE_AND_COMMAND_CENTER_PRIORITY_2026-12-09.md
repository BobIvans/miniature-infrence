# MI300X First-Second Probe and Command-Center Priority

**Date:** 2026-12-09  
**Parent:** Miniature PR #94  
**Status:** Decision and implementation plan only. No GPU run, model download, paid compute, deployment, merge or profile promotion is claimed or authorized by this document.

## 1. Executive decision

Do not launch three independent model servers on one MI300X. The first target is **one verified serving engine, one model artifact, one physical-GPU lease, and one traceable one-second probe**, followed by evidence-led SPX → DPX → CPX experiments. The Chrome command center and agent shell can then be built around that real job lifecycle while the Web3 and other product work proceeds on CPU/offline fixtures.

For Inkling 2 Mini on MI300X/gfx942, the most concrete starting point found is **Seekr's ROCm-specific vLLM build and row-FP8 checkpoint**, not the generic upstream vLLM command and not the published SGLang Mini recipe. This is third-party experimental evidence, not an upstream AMD certification.

The primary target is **100M delivered coding-task output tokens/hour** (27,777.78 output tok/s). The **300M/hour** target (83,333.33 output tok/s) is an extreme stretch, not a forecast. The historic 30M delivered-coding-output gate is the first strict output-only qualification step. Prefill, cache-served input and mixed processed tokens are reported separately and never count toward the coding-output numerator.

## 2. Current compatibility evidence and engine decision

### vLLM: first candidate for MI300X

The official vLLM v0.35.0 release adds Inkling 2 Mini support across listed NVIDIA generations (Blackwell, Hopper, Ada, Ampere and Rubin); that release note does not establish MI300X/gfx942 support.

A separate Seekr checkpoint and ROCm vLLM branch document an actual single-MI300X/gfx942 validation:
- model artifact: `seekr-org/Inkling-2-Mini-FP8-ROCm`, about 29 GB;
- expert weights converted to row-scaled AMD E4M3FNUZ FP8; non-expert weights and bundled DSpark draft retain upstream precision;
- reported relative RMS reconstruction error: 2.41% against the upstream quantized expert weights;
- serving build pinned to Seekr branch commit `391877c0f3`;
- documented MI300X settings: `HIP_FORCE_DEV_KERNARG=0`, `OMP_NUM_THREADS=1`, `VLLM_ROCM_USE_AITER=1`, TP=1, max model length 33,280, max batched tokens 2,048, max sequences 8, prefix caching disabled, GPU memory utilization 0.65, DSpark speculative config, decode-only graph capture.

The checkpoint page reports a single MI300X validation with 32,768 input tokens and 384 generated tokens/request:
- technical-document shared-window decode throughput at concurrency 8: 1,190.9 output tokens/s while requests are decoding;
- technical-document end-to-end output throughput at concurrency 8: 122.2 output tokens/s, including prefill time;
- concurrency-1 decode 246.3 tokens/s and end-to-end output 88.8 tokens/s.

Treat these as third-party reported measurements to reproduce, not our benchmark. The conversion and code branch must be pinned and reviewed before execution.

### SGLang: do not make it the MI300X default yet

The official Inkling 2 Mini SGLang example specifies an `SM103` prerequisite and uses the `fa4` attention backend. That is not evidence for gfx942/MI300X. AMD's SGLang ROCm guide demonstrates general SGLang support on AMD GPUs, but generic ROCm support does not prove that the Mini's looped architecture, attention path and MoE kernels run correctly on MI300X.

Decision:
1. Reproduce the documented Seekr vLLM/gfx942 baseline first, if a compatible MI300X node and approved compute budget are available.
2. Keep SGLang as a separate compatibility/porting experiment after the control plane and baseline harness exist.
3. Do not compare the two engines until the same model artifact, prompt mix, concurrency, cache state, precision/quality checks and measurement definitions can be held constant.

### Why Inkling is a special case

Inkling 2 Mini is not a generic dense 26B transformer. Its 24 physical decoder layers include a middle 12-layer block executed three times, giving 48 logical layer applications per token; it is a sparse MoE with 8 of 128 experts routed per layer and mixed local/global attention. Kernel support and cache behaviour must be checked against this looped execution model. The 5.4B active-parameter figure already includes the loop passes; it must not be used to infer that inactive expert weights disappear from memory.

## 3. Reject or defer the proposed launch assumptions

| Proposed setting/claim | Decision for MI300X first pass | Reason |
|---|---|---|
| Three vLLM processes, each `gpu-memory-utilization=0.31` | **Reject** | Three processes duplicate weights, KV pools, graphs and runtime allocations; 0.93 aggregate configured utilization leaves little headroom and does not partition compute units. A single GPU is still one shared compute and HBM resource. |
| Nginx/Envoy least-connections across those three engines | **Defer** | There is no proven multi-engine benefit. Use one queue/admission controller and one engine first. A router may later front several proven nodes/replicas. |
| `--quantization fp8` | **Do not copy** | The validated Seekr artifact carries its own quantization configuration; its documented launch does not add this generic flag. Upstream mixed MXFP8/NVFP4 semantics are not interchangeable with the AMD row-FP8 conversion. |
| `--kv-cache-dtype fp8` | **A/B later** | It is not part of the published Seekr baseline. First establish correctness, cache memory and baseline latency, then test supported KV dtypes separately. |
| `--enable-prefix-caching` | **Keep disabled for baseline; then A/B** | Seekr's MI300X recipe explicitly disables it. Prefix caching skips repeated prefill only for exact matching prefixes; it does not turn a cache hit into zero HBM traffic and does not remove decode-time attention over the cached context. No generic 2x–5x claim is established. |
| `--enable-chunked-prefill --max-num-batched-tokens 16384` | **Tune later** | Validated baseline uses 2,048 batched tokens and an adaptive long-prefill threshold. Sweep 2,048 → 4,096 → 8,192 only after the clean baseline; do not jump directly to 16,384. |
| `--max-num-seqs 256` | **Do not start there** | Validated MI300X baseline uses 8. Ramp 1/2/4/8 first, observing HBM, queue, latency and errors. |
| AITER gives a universal 15–25% speedup | **Unsupported as a fixed claim** | AITER is an important ROCm kernel path and is enabled in the Seekr baseline, but the gain must be measured for the exact artifact and workload. |
| Disable speculation above concurrency 32 | **Do not hard-code** | The documented MI300X baseline includes DSpark speculation with seven speculative tokens. Compare DSpark on/off and record acceptance/overhead by workload and concurrency. |
| One CPU scheduler caps throughput at 18–22k tok/s | **Unverified** | There is no evidence here that the Python scheduler is the bottleneck. Instrument CPU scheduling, tokenizer, queue, IPC and GPU stalls before adding model processes. |

## 4. First-second probe: what we actually measure

A one-second probe is a **smoke/trace window**, not a performance qualification. Model download, process start, graph compilation and warm-up must be outside the timed interval. If the machine is not already available and approved, build and test the harness offline; do not rent or download by implication.

### Probe sequence

1. **Preflight receipt:** physical GPU UUID, `gfx942` check, GPU count, HBM capacity/free memory, temperature, clocks, power, driver, ROCm, HIP, PyTorch, engine commit, checkpoint hashes and conversion manifest. Unknown values stay UNKNOWN.
2. **Load and warm-up:** load the pinned model once; complete warm-up and graph capture before the clock starts. Record cold-start/load duration separately.
3. **One-second offered-load window:** sample the pinned engine's verified monotonic token counters at T0, submit the fixed offered load for exactly 1.000 second, then sample at T1. Use engine metrics or exact timestamped token events with documented semantics. Do not infer token counts from SSE chunk counts or backfill the interval using final usage for requests that finish later. If the pinned engine exposes no trustworthy one-second counters/events, report the probe as UNSUPPORTED/INCONCLUSIVE rather than fabricating a TPS number. Let in-flight requests drain after T1, but exclude post-T1 work from the one-second numerator.
4. **Repeat:** at minimum three one-second windows per test cell. Label this EARLY_SIGNAL, not PASS.
5. **Stability follow-up:** only after the one-second smoke trace, run the existing longer completion-based trials and then 10–60 second samples. A one-hour soak is a later qualification gate, not something inferred from the first second.

**Existing PR #19 benchmark audit:** `src/inference_factory/benchmarking/mi300x_live.py` currently defaults to 30-second trials and rejects `trial_seconds < 5`; its window runner waits for request futures to complete and summarizes exact completed-request usage over elapsed wall time. This is a useful longer qualification path, but it is not a strict one-second token-window sampler. Do not simply lower the 5-second minimum or reuse completion-time usage to claim one-second throughput. Extend the existing benchmark path with a separate one-second metrics/event probe, keep its longer-trial gate intact, and add tests proving that post-window drain tokens are excluded. PR #19 is Open Draft; its benchmark and tests still require normal branch/CI review.

### Initial test cells

- Exact documented Seekr baseline, concurrency 1, then 4, then 8.
- Decode-heavy short prompt and generation; prefill-heavy prompt; fixed 32K prompt/384-output reproduction workload.
- DSpark on/off as a separate variable.
- Prefix cache off/on as a separate variable, with identical exact-prefix and changed-prefix cases.
- KV-cache dtype and batched-token budget only after the initial baseline has a clean receipt.

### Required trace fields

Record per-window:
- monotonic start/end and wall-clock timestamps;
- request/sequence IDs, prompt and requested completion lengths, completed output tokens;
- uncached prefill tokens, cache-reused logical tokens and cache hits in distinct counters;
- prefill latency, TTFT, inter-token latency, decode tokens/s and end-to-end completion output tokens/s;
- queue wait, running/queued sequences, cancellation, retries, errors and OOMs;
- GPU UUID, HBM used/free, GPU utilisation, clocks, temperature and power where available;
- CPU utilisation, tokenizer time, scheduler time, request serialization and IPC;
- model/tokenizer/build/config hashes, DSpark acceptance length, output correctness/evaluator result;
- cost/energy only when sourced from actual metering.

Do not count cached prompt tokens as newly computed prefill. Do not combine cached logical input, actual prefill and generated output into one unqualified number. A mixed processed-token rate may be reported only when input processing and output generation are attributed to the same wall-clock window and request set.

### Target math and current evidence

100M delivered coding-task output tokens/hour = 27,777.78 coding-output tokens/s. 300M/hour = 83,333.33 coding-output tokens/s. Prefill and cache reuse are diagnostic dimensions; do not add them to generated coding output.

The Seekr concurrency-8 result of 1,190.9 shared-window decode output tokens/s is about 23.3x below the 100M coding-output target and about 70x below the 300M stretch. Its 122.2 end-to-end output tokens/s is about 227x below 100M and 682x below 300M. These are different published metrics; treat the ratios as scale comparisons, not forecasts.

For orientation only: if the documented 122.2 end-to-end output tokens/s is divided by the fixed 384 output tokens/request, it implies roughly 0.318 completed requests/s. At 32,768 input tokens/request, that corresponds to about 10.4k input tokens/s plus 122 output tokens/s, or roughly 38M mixed logical tokens/hour. This derived figure assumes uniform prompt/completion sizes and the published request-rate definition; it is not an official reported mixed-throughput result and must be reproduced before use.

## 5. Chrome Command Center and shell architecture

The browser tab is the operator control plane; it is not the GPU runtime and must not execute arbitrary shell commands directly.

- **Chrome UI:** missions, Task DAG, named agents/sessions, GPU node, active lease owner, model/profile, queue, benchmark traces, logs, artifacts, evaluator results and operator decisions.
- **Miniature Control API:** authenticated typed commands, durable Mission/Task/EventStore, admission, priorities, idempotency keys, lease/fencing, STOP, approvals and audit trail.
- **Node Agent on the MI300X host:** allowlisted process lifecycle, AMD SMI/ROCm telemetry, runtime health, benchmark launch, log/trace collection and verified teardown.
- **Inference engine:** begin with one vLLM process on SPX/NPS1. DPX two-replica and CPX partitioned replicas are explicit experimental profiles only after physical/logical topology discovery and per-partition model-fit checks. Agent requests enter the bounded shared queue.
- **Browser connection:** HTTPS plus authenticated WebSocket/event stream. Closing/reloading Chrome must not duplicate or silently terminate a durable run.
- **Decision Inbox:** surface only decisions and anomalies requiring user action; routine trace samples remain queryable in the event timeline.

The node agent accepts typed operations such as `health`, `probe`, `start_profile`, `stop_job`, `collect_receipt` and `reap_process`; it does not accept a raw arbitrary command string from the browser. STOP and lease fencing remain effective if the tab disconnects.

## 6. Work priority: make the application useful before long inference tuning

### P0 — immediate, small inference truth probe

Implement/adapt the one-second benchmark through the existing PR #19 benchmark path after auditing its stack and code. Do not create another benchmark framework. Add the exact Seekr/gfx942 profile only as a pinned experimental compatibility target. If a valid MI300X node is not already available, run the preflight parser and deterministic fixture tests offline and mark hardware execution NOT_RUN.

### P0 — real shell and Node Agent contract

In parallel, implement the existing Miniature mission/task/event/lease contracts: read-only node health, process identity, typed commands, idempotency, STOP/reap, durable receipts and reconnect semantics. Use one exclusive GPU lease. Do not add a second scheduler or telemetry database.

### P1 — real Chrome operator tab

Wire UI controls to the Control API and real EventStore events. Show the difference between NOT_CONNECTED, NOT_RUN, RUNNING, STOPPED, FAILED and VERIFIED; never fabricate GPU presence or benchmark success. Include one-second trace views with drill-down to raw receipts and config hashes.

### P1 — other product and Web3 work proceeds concurrently

Run shell UX, repo/task navigation, agent-session inspection, browser workflows, Web3 research, schemas, tests and offline simulations in isolated CPU-side worktrees. Web3 work remains read-only/simulation/fixture-only unless separately authorized; no key handling, signing, sending, borrowing, spending or deployment. These tasks must not invoke the MI300X engine outside its lease.

### P2 — schedule inference tuning after the first useful app vertical slice

Once the Chrome → Control API → Node Agent → EventStore → STOP/receipt path works, schedule bounded inference experiments through the same mission queue. Keep one short baseline probe early to avoid building against an unsupported runtime, but defer long parameter sweeps and one-hour qualification until the shell and priority Web3/product workflows are usable.

## 7. Agent dispatch contract

Use the existing INF-094..INF-100 work-package owners in PR #94/#88; do not duplicate IDs or invent a second manager.

| Lane | Can work now without GPU | Must wait for a GPU lease |
|---|---|---|
| Compatibility/research | Verify exact branch, artifact hashes, config parser, upstream diffs, docs | Runtime import/load and actual kernel validation |
| Benchmark/observability | Harness schema, event mapping, deterministic fixtures, receipt validator | One-second real GPU windows and profiling |
| Shell/Node Agent | Typed command API, process lifecycle tests, fencing, STOP, fake-node contract | Actual process control on a GPU host |
| Chrome UI | Agent inspector, node panel, queues, traces, STOP and reconnect UI against fixtures | Live hardware status and measured traces |
| Web3/product | Read-only research, simulations, code and tests in isolated worktrees | Any future live action requires separate explicit approval |
| Inference tuning | Config matrix, hypotheses, test manifest, correctness/evaluator | One-variable-at-a-time GPU experiments |

**Integration rule:** agents may prepare independent patches in parallel; the coordinator integrates against pinned SHAs and runs tests. All live inference tests on the single MI300X are serialized by the existing lease/fencing mechanism.

## 9. Dynamic chip allocation and immediate agent dispatch

The linked work order is the canonical implementation brief: [MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md](MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md).

Key changes from the earlier conservative profile:
- Treat AMD SPX/DPX/CPX as measurable hardware execution profiles, not as dynamic per-request knobs.
- Add a physical-socket/partition topology model. One MI300X in CPX enumerates eight logical GPUs; the benchmark still records one physical card.
- DPX is the first multi-worker packing candidate because each logical device has 96 GB. CPX is gated on 24 GB per partition and exact model/runtime/KV fit; the 29 GB Seekr row-FP8 artifact does not fit independently in one CPX partition.
- Use AMD Hyperloom as an agentic optimization researcher under deterministic benchmark/evaluator control; do not accept its Qwen-specific speedup as an Inkling result.
- Add Octave KV (`gfx942`) as a high-priority KV-capacity experiment only after exact Inkling attention-path and quality validation.
- Model P/D disaggregation across partitions in simulation first; the 8-GPU published P/D gains are not single-chip evidence.
- Build a dynamic resource allocator for compute, HBM/KV, queue slots, CPU/tokenizer threads, storage/network and agent admission. Do not let the optimizer change hardware partition mode or reload the driver.

The current no-GPU coding wave is split into benchmark/topology truth, dynamic allocator/simulator, Hyperloom/runtime compatibility, Chrome/Node Agent UI, and coding-output accounting/evaluator. All work reuses existing owners and EventStore/lease/STOP; no parallel scheduler or benchmark is created.

## 10. Source references

- Thinking Machines Lab, Inkling 2 Mini model card: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Hugging Face, Inkling 2 Mini architecture and inference guide (including SGLang `SM103` prerequisite): https://huggingface.co/blog/inkling2mini
- vLLM v0.35.0 release notes: https://github.com/vllm-project/vllm/releases
- Seekr MI300X ROCm checkpoint, launch profile and measurements: https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
- AMD ROCm vLLM V1 performance optimization and AITER: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- AMD ROCm SGLang support guide: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/inference/sglang.html
- vLLM engine arguments: https://docs.vllm.ai/en/stable/configuration/engine_args/

**Safety and evidence boundary:** this document does not run hardware, download the model, rent compute, create spend, deploy a node, execute live Web3 actions, merge PRs or promote a model profile. All live actions remain behind the existing explicit approval, safety-default-off and exclusive-lease gates.

- AMD MI300X compute/memory partitioning: https://instinct.docs.amd.com/projects/amdgpu-docs/en/latest/gpu-partitioning/mi300x/overview.html
- AMD SMI partition lifecycle and physical socket identity: https://rocmdocs.amd.com/projects/amdsmi/en/latest/conceptual/partition.html
- AMD Hyperloom agentic optimization: https://github.com/AMD-AGI/Hyperloom
- vLLM Octave KV on gfx942: https://github.com/vllm-project/vllm/issues/59773
- MI300X dynamic resource allocator and agent work order: MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md
