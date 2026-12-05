# Inkling 2 Mini on MI300X — compatibility and launch gate

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature Inference Factory (M1-007), independent evaluator M1-008  
**Status:** Upstream/default MI300X lane remains BLOCKED; a third-party ROCm FP8 candidate exists and is EXPERIMENTAL pending full pin and independent reproduction. No hardware launch is authorized.  
**Candidate accelerator:** exactly one AMD Instinct MI300X (gfx942), 192 GB HBM3  
**Requested upstream model:** `thinkingmachines/Inkling-2-Mini`  
**Candidate converted checkpoint:** `seekr-org/Inkling-2-Mini-FP8-ROCm`

## 1. Verified model identity

The official Thinking Machines Lab model card identifies Inkling 2 Mini as:

- 26.4B total parameters.
- Approximately 20 GB mixed NVFP4/MXFP8 upstream checkpoint.
- 3.4B active parameters per single pass and 5.4B effective active parameters per token with the trained three-pass core.
- 24 decoder layers; the middle 12 layers run three times with shared weights.
- Text and image inputs; text output.
- Apache 2.0 release dated 2026-11-20.

The internal three-pass forward computation is a fixed trained model architecture, not an outer agent recursion. Do not use the 975B/full-Inkling figures or the `lightseekorg/Inkling-MXFP4` full-model recipe as the Mini model profile.

Primary sources:
- https://thinkingmachines.ai/model-card/inkling-2-mini/
- https://huggingface.co/thinkingmachines/Inkling-2-Mini
- https://thinkingmachines.ai/news/inkling-2-mini/

## 2. Hardware fit and upstream runtime are separate facts

MI300X has 192 GB HBM3. Capacity is plausible, but HBM capacity alone does not establish that the special looped-core operations and expert kernels execute correctly on gfx942.

Current upstream/default runtime evidence:

| Runtime / published path | Inkling 2 Mini | MI300X / ROCm | Mission verdict |
|---|---|---|---|
| Upstream vLLM ROCm | `Inkling2LoopForConditionalGeneration` (Mini) is explicitly excluded from ROCm in the current supported-model note | No upstream-qualified Mini/gfx942 lane | **BLOCKED** |
| SGLang | Dedicated Mini serving path exists | Published Mini hardware list names MI350X/MI355X but not MI300X | **BLOCKED / UNQUALIFIED** |
| SGLang on MI350X/MI355X | Published supported lane | Different accelerator SKU/architecture from MI300X | Not MI300X evidence |
| Official Transformers/Hugging Face | Framework supports model architecture | No official exact MI300X ROCm deployment recipe found in the upstream model card | Not MI300X-qualified |

References:
- https://docs.vllm.ai/en/latest/models/supported_models/
- https://www.sglang.io/blog/inkling-2-small-day0-support
- https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/inkling2_loop.md
- https://www.amd.com/en/products/accelerators/instinct/mi300x.html

The default resolver result for the **upstream** `thinkingmachines/Inkling-2-Mini + MI300X/gfx942 + stock ROCm vLLM` profile remains `BLOCKED_PLATFORM_COMPATIBILITY`. It must not download the upstream checkpoint or start that unsupported serving lane.

## 3. Newly identified MI300X candidate — Seekr row-FP8 ROCm port

A third-party model card published by Seekr now describes a separate MI300X-specific conversion:

- Candidate checkpoint: `seekr-org/Inkling-2-Mini-FP8-ROCm`.
- Approximate download size: 29 GB, including the model shard, DSpark draft, tokenizer and processor.
- The 48 expert projection tensors are converted from NVFP4/MXFP8 to row-scaled E4M3FNUZ FP8; other nonexpert weights and the DSpark draft retain their upstream precision.
- Seekr reports a scan over 24.46B expert values and 2.41% relative RMS reconstruction error against upstream quantized expert weights.
- Its card states that a ROCm vLLM build with Inkling 2 Mini and prequantized row-FP8 support was validated on one MI300X (gfx942), with a 32,768-token prompt and room for generation.
- The card identifies the validated Seekr vLLM branch using the short commit prefix `391877c0f3`; it does not, in the card text inspected for this mission, provide a full 40-character source SHA and fully reproducible repository/build tuple.

Published author-reported measurements on one MI300X:

| Workload | Concurrency | Shared-window decode tokens/s | End-to-end output tokens/s |
|---|---:|---:|---:|
| Technical documents | 1 | 246.3 | 88.8 |
| Technical documents | 8 | 1,190.9 | 122.2 |
| Prose | 8 | 645.5 | 106.9 |

The 1,190.9 figure is shared-window aggregate decode throughput while concurrent requests are decoding; it is **not** per-agent end-to-end throughput. The same row reports 122.2 end-to-end output tokens/s including prefill. Seekr also reports selected arithmetic/image checks and 19/20 on a small five-shot GSM8K sample. These are author-reported selected tests, not independent qualification or a guaranteed result for our workload.

### What the published numbers mean for our target

At the reported concurrency-8 end-to-end rate of 122.2 output tokens/s, the arithmetic equivalent is approximately 439,920 output tokens/hour. This is roughly 68 times below the earlier 30M-output-tokens/hour target, which requires approximately 8,333 output tokens/s continuously. This comparison is only a scale check: it does not predict linear scaling or prove the candidate's actual MI300X performance.

The 1,190.9 shared-window decode figure is a different metric measured only while requests are decoding; it must not be multiplied into an end-to-end hourly claim or treated as output per agent. We must reproduce both prefill-inclusive and decode-only metrics separately and record concurrency, output lengths and workload.

The 30M/hour target therefore remains **UNQUALIFIED**. The first useful success criterion is a correct, bounded single-agent read → write → evaluator cycle, then two isolated workers and only later concurrency 4/8. A single MI300X is one inference server with batched/admitted requests, not one physical GPU per logical agent.

Sources:
- https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
- https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm/blob/main/UPSTREAM_README.md

### Candidate lane status
### W4-05 — no-spend source and provenance audit

The manifest assigns W4-05 to M1-007 and gates W4-02 hardware launch, W4-03 model qualification and W4-04 benchmarking. It is metadata/source inspection only:

- Resolve the repository URL and full 40-character vLLM fork commit behind `391877c0f3`. The current Seekr model card supplies only the prefix; a full source repository/build tuple has not yet been resolved in this mission's public-source audit.
- Resolve the converted model's immutable revision and every file size/LFS SHA-256 without downloading the weight files.
- Inspect conversion-manifest hashes, shard fingerprints, tensor shapes/scales, the reported 2.41% RMS conversion error, loader and kernel implementation.
- Resolve an immutable ROCm/vLLM/AITER/PyTorch/container build tuple, build provenance, dependency lockfiles/SBOM and licenses.
- Record the published numbers as third-party claims; the source audit does not reproduce them.
- Produce a signed/provenance-linked audit receipt or a typed blocker such as `BLOCKED_UNTRACEABLE_SOURCE`, `BLOCKED_HASH_MISMATCH`, `BLOCKED_LICENSE` or `BLOCKED_RUNTIME_PIN`.

No weights, model binaries or 29GB artifacts may be downloaded in W4-05. It does not execute candidate code, build containers, start an inference process or create a GPU instance. The audit can end in BLOCKED if the full source cannot be identified; that is a valid result, not a reason to guess a fork URL.


`EXPERIMENTAL_CANDIDATE_PENDING_FULL_PIN_AND_REPRODUCTION`

This changes the research decision: MI300X is no longer a "no known route" assumption. However, the candidate is not the stock upstream vLLM lane, and a model card's claim of validation is not enough to launch our credit-funded instance.

Before using it, the qualification worker must:

1. Resolve the Seekr vLLM source repository and full 40-character commit for the documented `391877c0f3` prefix. Verify the commit belongs to the expected source tree and contains the claimed Inkling Mini + row-FP8 implementation.
2. Resolve a full immutable Hugging Face model revision and SHA-256 for every checkpoint, config, tokenizer, processor, conversion manifest and DSpark draft file. Never use mutable `main` for the measured run.
3. Inspect the conversion manifest, quantization loader and relevant kernels. Recompute or independently verify shard fingerprints and the conversion error summary.
4. Pin the ROCm image/container digest, OS/kernel, AMD driver, ROCm, Python, PyTorch, vLLM, AITER and all additional dependencies. Confirm that no hidden CPU fallback or unreported checkpoint mutation is used.
5. Pass model-load, memory, tokenizer/chat-template, image/text, fixed-three-pass forward, deterministic tool-call and numerical parity checks.
6. Reproduce the reported smoke workload first on a pre-existing, owner-approved MI300X host; compare definitions for decode versus end-to-end output rates.
7. Only then change the candidate from experimental to a qualified MI300X lane. A code/docs change or a passed static CI test alone cannot promote it.

Until all exact pins are available, the compatibility resolver must retain the upstream/default lane as BLOCKED and the Seekr lane as EXPERIMENTAL. It may run a **no-spend source/build audit**; it must not download 29 GB, create a GPU instance or start a benchmark before explicit owner approval.

## Official intelligence baseline and live knowledge boundary

The canonical model source is the upstream `thinkingmachines/Inkling-2-Mini` repository and Thinking Machines Lab model card:
- https://huggingface.co/thinkingmachines/Inkling-2-Mini
- https://thinkingmachines.ai/model-card/inkling-2-mini/
- Apache-2.0; released 2026-11-20; provider-posted knowledge cutoff 2026-09-26.
- 24-layer multimodal looped transformer; middle 12 layers run for three trained passes; 26.4B total, 3.4B active for one pass, 5.4B effective active parameters per token across three passes; native checkpoint about 20GB NVFP4/MXFP8; text/image input; text output; published 1M context.

The provider's card reports competitive open-weight scores on agentic coding and search (for example DeepSWE v1.1 48.2%, SWE-bench Pro v2 Hard 77.9%, BrowseComp 79.0% and DeepSearchQA 85.3%). These are provider-reported results with different harnesses by benchmark, not our independent scores or a universal SOTA claim. The same card lists other models ahead on some rows. Our own coding-goodput/evidence evaluation remains mandatory.

The model does not itself supply live Internet access or the agent control plane. Miniature must expose the authenticated cloud Internet / Research Tab and agent-callable web search/open/extract tools with untrusted-source labels, source hashes and citations. Its public-web research function must not depend on W2-08 local Windows pairing. Pin the full upstream model revision and all files; do not treat mutable `main` or a converted FP8 derivative as the upstream model identity.

## 4. First GPU baseline runs in parallel with the coding and Tab tracks

The old read → write → two-worker → GPU sequence is superseded by `CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md`.

- Start the no-spend model/runtime source audit and backend work as soon as hardware/security facts are known.
- Start the raw GPU baseline as soon as exact model/runtime pins, independent durable artifact storage, supervised STOP/destroy and explicit owner approval pass. Do not wait for W2-06, two cloud workers or the full Command Center.
- In parallel, the control-plane team builds the Tab/Agent Floor/STOP path, and the coding team starts one real worker as soon as its own TaskSpec, leases, worktree and evaluator are ready.
- Keep the GPU exclusive to each isolated raw benchmark. CPU-side code/research/tests/UI work continues; agent requests use a separately labelled concurrency profile.
- After every bounded benchmark: persist and hash-verify metrics/logs/config, stop and reap the process tree, destroy the cloud VM and verify billing/credit state. Only then change one variable and run the next matched experiment.
- Later, measure the integrated one-agent/two-worker accepted coding goodput separately. This does not gate the initial token-generation baseline.

### Current fast-path candidates (each is a distinct profile)

| Candidate | Hardware/runtime evidence | Decision |
|---|---|---|
| Seekr row-FP8 vLLM fork | Published MI300X/gfx942 result, but only short runtime commit prefix `391877c0f3` is published | First MI300X candidate to source-audit; remain experimental until full pin and independent reproduction |
| Stock upstream vLLM ROCm | Current support matrix excludes Inkling 2 Mini on ROCm | Keep blocked for Mini |
| LightSeek TokenSpeed (Inkling 2 Small) | Published article documents Inkling 2 Small on B300 and MI350X, not Mini | Adjacent kernel/serving reference only; not Mini support |
| FLARE Mini | Published NVIDIA RTX PRO 6000 Blackwell SM120 TP1 path; model card reports C1/C8 201.0/865.4 tok/s | Separate CUDA candidate; resolve metric, pin publisher/runtime and reproduce independently; never merge results with MI300X |
| Variable-loop research checkpoint | Distinct Inkling 2 Mini research checkpoint supports a variable number of loop passes | Optional speed/quality frontier; separate checkpoint/config identity and evaluator receipt, not a silent change to canonical three-pass Mini |

The fixed three-pass canonical checkpoint remains the reference. Reduced-pass experiments may be useful only as separately identified research variants; report quality loss as well as speed and never label them as unchanged canonical Mini.
## 5. Two different loops — and the runaway guard

### Internal model loop — fixed and finite

Inkling 2 Mini runs its middle 12 layers three times per token. This is trained model computation. Do not disable, skip, shorten or patch out these passes as a speed hack; doing so changes the model and invalidates the intended computation.

### Outer agent/tool loop — controlled by Miniature

The official model card explicitly warns that Inkling 2 Mini can repeat reasoning or re-check its own work without progress, particularly during code debugging. It recommends limits on output tokens and agent turns. It also notes weaker tool reliability and possible unconfirmed destructive file actions.

Therefore every TaskSpec must require finite `agent-loop-policy.v1` limits:

- maximum agent steps, model calls, tool calls, retries, input/output token budgets and monetary budget;
- maximum new tokens per call and distinct model-request, tool and whole-run deadlines;
- child-task and recursion caps (initial profile disables recursive child spawning);
- repeated action-signature threshold and no-progress window based on source/patch/checkpoint/test-state hashes;
- retries only for idempotent tools with stable idempotency keys;
- independent process supervisor and cancellation propagation.

Initial SMOKE qualification defaults for simple read/write coding tasks (not universal ceilings for complex work):

| Limit | Initial value |
|---|---:|
| Agent steps | 8 |
| Model calls | 12 |
| Tool calls | 20 |
| Retries | 2 |
| Child tasks / recursion depth | 0 / 0 |
| New output tokens per model call | 4,096 |
| Total wall time | 900 seconds |
| Model request / tool timeout | 120 / 120 seconds |
| Repeated identical action limit | 2 |
| No-progress window | 2 completed steps |

These are initial SMOKE-profile values, not universal task limits. The mission manifest defines QUICK, SMOKE, BALANCED, DEEP and EXPERIMENTAL profiles. Complex or unfamiliar tasks may use DEEP/EXPERIMENTAL with finite, approved budgets. Each TaskSpec selects the task-appropriate profile; the worker cannot raise its own limits.

A progress event must be evidenced by a changed relevant patch/source hash, newly passing test, resolved dependency, accepted artifact or explicit state transition. Repeating the same action and receiving the same result does not count as progress. Reads may be cached/deduplicated; repeated non-idempotent actions are denied.

On stagnation or limit exhaustion:

1. Emit `STALLED` or `BUDGET_EXHAUSTED` with the exact reason and action/checkpoint hashes.
2. Checkpoint bounded state and stop new model/tool admissions.
3. Cancel in-flight work and reap worker/tool child processes.
4. Pause for evaluator/human review or route a new, bounded attempt to a different approved model profile.
5. Never automatically resume the same stalled task with the same model and unchanged state. A resumed run needs fresh approved limits and a new run/attempt identity.

STOP and user pause override every retry, recovery and model call. The governor is deterministic control-plane code; it cannot be overridden by the model's natural-language request.

## 6. Launch state machine and spend controls

`PREFLIGHT_ONLY → APPROVAL_PENDING → LAUNCH_AUTHORIZED → RUNNING → DRAINING → STOPPED → DESTROY_VERIFIED`

- This PR does not authorize cloud spend.
- `auto_gpu_provision=false` remains mandatory.
- Approval must include provider, SKU, physical GPU count, region, displayed hourly price, maximum spend, maximum duration, storage/network charges and teardown.
- No instance creation or model weight download before both the compatibility resolver and spend approval pass.
- A powered-off node is not treated as destroyed or no-longer-billable.
- If an AMD provider action has no supported documented API, the UI must say that provisioning is manual/approval-gated rather than inventing an API call.

## 7. Qualification receipt

A valid receipt records exact source and runtime revision, checkpoint/tokenizer/renderer hashes, runtime/container/driver/ROCm/kernel/AITER/vLLM commits, exact GPU SKU/count/UUID/gfx/HBM, launch command and environment allowlist, load and health status, TTFT/TPOT, decode and end-to-end throughput definitions, concurrency, memory, failures, retries, model/tool quality, accepted read/write patches, cost, cancellation, recovery and verified teardown.

No 30M/100M/300M/500M tokens/hour or agents/hour target is PASS without a sustained exact-model/hardware/runtime measurement, real overlapping workers and independent accepted-task quality receipts.

## 8. Definition of Done

- Upstream/default compatibility is honestly BLOCKED unless its exact runtime supports Mini on gfx942.
- The Seekr candidate has full source/model/runtime hashes or stays EXPERIMENTAL.
- No-spend source audit can run without provisioning a GPU or downloading weights.
- One human-approved MI300X launch can start one exact model/runtime lane and produce a load receipt.
- Single-agent read and write tasks pass independent evaluation before concurrency grows.
- Two real isolated workers overlap and serialize integration safely before 4/8-worker tests.
- The fixed three-pass model architecture is preserved.
- W2-09 prevents unbounded outer agent/tool loops and records why it stopped.
- Every run has reproducible quality, cost, cancellation and teardown evidence.


## 5A. Task-aware profiles and user-approved extension

The 8-step pilot is a smoke-test envelope, not a reason to abort an unfamiliar architecture, multi-repository investigation or long-horizon task. Use the profile selected in the immutable TaskSpec: QUICK for short bounded operations; SMOKE for first-run correctness; BALANCED for ordinary multi-step implementation; DEEP for unfamiliar requirements, cross-module reasoning and complex research; EXPERIMENTAL for isolated new-model/tool evaluations.

Every profile remains finite across steps, model/tool calls, retries, total tokens, wall time, cost, children and recursion. No-progress windows scale with the task profile and source/patch/checkpoint/test state. Read-only exploration does not count as stagnation solely because the source tree did not change; repeated identical destructive actions and unchanged patches remain strong stop signals.

When limits are insufficient, checkpoint and request a user-approved extension. Approval creates a new immutable TaskSpec/budget revision and a linked new attempt/run. Workers cannot self-escalate or silently switch model/profile. STOP and revocation remain immediate.


## 9. Current upstream ROCm distinction and accelerator qualification strategy

**Checked 2026-12-04 against the current vLLM Supported Models matrix.** Do not treat all Inkling variants as one architecture/runtime target:

- Inkling 2 Small with routed MXFP8 experts is listed as supported on ROCm for the documented MI300/MI350 conditions.
- Inkling 2 Mini uses `Inkling2LoopForConditionalGeneration` and remains listed as not supported on ROCm in the current upstream vLLM compatibility matrix.
- Therefore, an MI300X/ROCm platform smoke test using a separately named, supported control model can validate basic device visibility, driver/runtime/container, memory, process supervision, storage, network and teardown. It **does not** qualify Inkling 2 Mini.
- The Seekr converted Mini FP8 ROCm candidate remains its own experimental lane. It requires the complete no-spend W4-05 source/model/runtime audit and independent W4-03 reproduction before any weight download or spend-bearing launch.
- A CUDA/NVIDIA backend is a separate qualification. General CUDA support or a successful MI300X test does not prove the exact Mini architecture, quantization, speculative/draft path or kernels on a particular NVIDIA SKU.

Backend strategy:
- Use one shared inference request/receipt interface and three separately built profiles: AMD ROCm/HIP, NVIDIA CUDA and CPU correctness reference.
- Pin exact GPU model/architecture, firmware/driver, ROCm/CUDA, PyTorch/vLLM, kernel/AITER/Triton versions, container digest, checkpoint revision and quantization.
- HIP/HIPIFY can port a documented subset of CUDA source/API use; they do not automatically provide every CUDA library, kernel or performance characteristic. Missing operations need a qualified implementation or a compatible named model.
- Qualify one physical GPU at a time; no silent change of GPU vendor, SKU, model, quantization or runtime. Preserve numerical parity and model-specific tool-call tests.

References:
- vLLM Supported Models (current model/ROCm matrix): https://docs.vllm.ai/en/latest/models/supported_models/
- AMD HIP programming model: https://rocm.docs.amd.com/en/docs-10.1.0/reference/hip-programming.html
- HIP CUDA porting guide: https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/hip_porting_guide.html
