# Inkling 2 Mini on MI300X — compatibility and launch gate

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature Inference Factory (M1-007), independent evaluator M1-008  
**Status:** BLOCKED_PLATFORM_COMPATIBILITY for the documented MI300X ROCm lanes; no hardware launch authorized  
**Candidate accelerator:** exactly one AMD Instinct MI300X (gfx942), 192 GB HBM3  
**Requested model:** \`thinkingmachines/Inkling-2-Mini\`

## 1. Verified model identity

The official Thinking Machines Lab model card identifies Inkling 2 Mini as:

- 26.4B total parameters.
- Approximately 20 GB mixed NVFP4/MXFP8 checkpoint.
- 3.4B active parameters per first pass and 5.4B effective active parameters per generated token when the three-pass loop is included.
- 24 decoder layers; the middle 12 layers run three times with shared weights.
- Text and image inputs; text output.
- Apache 2.0 release dated 2026-11-20.
- Vendor guidance recommends at least 32 GB VRAM for other GPU platforms.

This corrects the earlier conflation with the much larger Inkling/Inkling 2 Small checkpoints. Do not use the 975B/full-Inkling figures or the \`lightseekorg/Inkling-MXFP4\` full-model recipe as the Mini model profile.

Primary sources:
- https://thinkingmachines.ai/model-card/inkling-2-mini/
- https://huggingface.co/thinkingmachines/Inkling-2-Mini
- https://thinkingmachines.ai/news/inkling-2-mini/

## 2. Hardware fit is not runtime compatibility

MI300X has 192 GB HBM3 and 5.3 TB/s peak theoretical bandwidth. The Mini checkpoint is far below the raw HBM capacity. That makes memory capacity plausible; it does not prove that the model's special looped-core operations and NVFP4/MXFP8 expert kernels execute correctly on gfx942.

Current published runtime evidence reviewed for this mission:

| Runtime / published path | Inkling 2 Mini | MI300X / ROCm | Mission verdict |
|---|---|---|---|
| vLLM ROCm | Explicitly listed as \`Inkling2LoopForConditionalGeneration\` (Mini) | Current supported-model note says Mini is not supported on ROCm | **BLOCKED** |
| SGLang | Mini has a dedicated optimized serving path | Published Mini hardware list includes MI350X/MI355X but not MI300X | **BLOCKED / UNQUALIFIED** |
| SGLang on MI350X/MI355X | Published supported lane | Different GPU architecture from MI300X | Not evidence for MI300X |
| Hugging Face / Transformers custom ROCm | Vendor model card lists Hugging Face generally | No exact MI300X ROCm kernel/serving qualification established here | EXPERIMENTAL ONLY |
| llama.cpp / GGUF | Vendor card lists quantized GGUF availability | Exact Mini architecture, looped-core semantics, multimodal path and gfx942 support are not qualified here | EXPERIMENTAL ONLY |
| TokenSpeed | Vendor card lists TokenSpeed generally | No exact published MI300X + Mini + pinned ROCm recipe verified here | UNQUALIFIED |

References:
- vLLM supported models: https://docs.vllm.ai/en/latest/models/supported_models/
- SGLang Inkling 2 day-0 support (updated 2026-11-20): https://www.sglang.io/blog/inkling-2-small-day0-support
- SGLang AMD GPU platform notes: https://github.com/sgl-project/sglang/blob/main/docs/docs/hardware-platforms/amd_gpu.mdx
- AMD MI300X specifications: https://www.amd.com/en/products/accelerators/instinct/mi300x.html

The vLLM note explicitly excludes Inkling 2 Mini from ROCm. SGLang's published Mini hardware matrix names MI350X/MI355X but not MI300X. Do not infer MI300X support from generic AMD support, from an MI350X image, from the model's small checkpoint size, or from Inkling 2 Small support.

The default resolver result for \`thinkingmachines/Inkling-2-Mini + MI300X/gfx942 + ROCm\` is therefore:

\`BLOCKED_PLATFORM_COMPATIBILITY\`

It must not download weights or start a serving process under that profile.

## 3. Safe ways to proceed

There are two distinct campaigns; never mix their receipts:

### Campaign A — activate the MI300X platform

1. Run PREFLIGHT_ONLY: verify AMD credit/account status, region, exact single-MI300X SKU, current hourly rate, storage/network charges, remaining credit and destruction method.
2. Resolve a separately named MI300X-compatible platform-control model and exact pinned serving image. The active single-card DeepSeek 1017 target remains separately BLOCKED_UNQUALIFIED for TP1 unless its own exact profile proves otherwise.
3. Request explicit owner approval for the precise SKU, maximum spend, time window and teardown plan.
4. Only after approval, create one ephemeral MI300X node and record provider instance ID, GPU UUID, gfx architecture, HBM, CPU, RAM, NUMA, PCIe, OS, driver and ROCm fingerprints.
5. Serve the platform-control model, verify API correctness, run a small bounded coding/retrieval workload, collect profiler and quality receipts, drain and destroy the instance, then verify provider state and actual cost.

Campaign A proves the card/runtime/control-plane path. It does **not** prove Inkling 2 Mini runs on MI300X.

### Campaign B — qualify exact Inkling 2 Mini

Use a documented supported hardware lane, such as the SGLang-published H200 / B200 / B300 / MI350X / MI355X / RTX PRO 6000 / RTX 5090 / DGX Spark / TPU7x list, or obtain new upstream evidence for a different lane.

This is outside the current MI300X-only credit profile unless an explicitly approved separate provider/hardware budget exists. Do not silently switch the $100 campaign to another GPU.

### Experimental MI300X port

A custom Transformers/ROCm, SGLang or llama.cpp adaptation may be researched in a no-spend development branch. Before any GPU launch or model download it must show:
- exact supported operators/kernels for the loop controllers, attention, MoE routing and NVFP4/MXFP8 paths;
- a pinned container/runtime/ROCm/driver/commit set;
- numerical parity and image/text processor correctness against the official reference;
- structured tool-call correctness;
- bounded memory, HBM/host RAM/PCIe behavior and no hidden CPU fallback;
- independent coding/reasoning quality and sustained inference receipts;
- rollback to the last known-good runtime.

An unsupported port remains EXPERIMENTAL and cannot be the default launch route.

## 4. The "loop" question — two different loops

### Internal model loop (expected, fixed and finite)

Inkling 2 Mini is a looped transformer by design: the same middle 12 layers are applied three times per token. This is a fixed part of the checkpoint architecture, not an outer agent recursively calling itself forever.

Do not disable, skip, shorten or patch out these passes as a speed hack. That changes the model's computation and may invalidate output correctness and quality. The serving runtime must implement the trained forward pass faithfully.

### Outer agent/tool loop (must be bounded)

The orchestration shell is responsible for preventing endless action cycles. Every TaskSpec must carry a finite \`agent-loop-policy.v1\`:

- maximum agent steps;
- maximum model calls and new tokens per call;
- maximum tool calls and retry count;
- maximum child tasks and recursion depth (default child spawning is disabled);
- model request, tool and total wall-clock deadlines;
- repeated action-signature threshold;
- no-progress window based on task/checkpoint state hashes;
- idempotent retry-only policy;
- cancellation propagation and process-tree cleanup.

When the agent repeats the same tool input, repeatedly emits the same patch/checkpoint hash, cycles through the same dependency states or exhausts a budget, the governor records \`STALLED\` or \`BUDGET_EXHAUSTED\`, checkpoints bounded state, stops new admissions and pauses or fails according to the policy. It never lets the worker raise its own limits.

Model request timeout, inference server health timeout, tool timeout and whole-agent deadline are different timers. STOP overrides all of them. A hung model request is cancelled; if the worker process does not exit, the supervisor reaps the process tree and records confirmed termination.

A three-pass internal transformer is not an agent runaway loop. We monitor model request duration and tokens, but do not mistake the expected three passes for repeated tool actions.

## 5. Launch state machine and spend controls

\`PREFLIGHT_ONLY → APPROVAL_PENDING → LAUNCH_AUTHORIZED → RUNNING → DRAINING → STOPPED → DESTROY_VERIFIED\`

- This PR does not authorize cloud spend.
- \`auto_gpu_provision=false\` remains mandatory.
- Approval must include provider, SKU, physical GPU count, region, displayed hourly price, maximum spend, maximum duration, storage/network charges and teardown.
- No model download or cloud node creation before the compatibility resolver and spend approval both pass.
- A powered-off node is not treated as destroyed or no-longer-billable.
- If runtime compatibility is blocked, stop before provisioning and return the exact blocker.

## 6. Qualification receipt

A valid receipt records:
- model repo/revision, checkpoint and tokenizer/renderer SHA-256;
- runtime, container digest, driver, ROCm, kernel and adapter commits;
- exact GPU SKU/count/UUID, gfx architecture, HBM, host RAM, NUMA and PCIe topology;
- exact launch command and environment allowlist;
- startup/load time, model-load status, health probes, test prompts and structured tool outputs;
- prompt/output/cache/draft counters separately;
- TTFT, TPOT/ITL, p50/p90/p95/p99, committed output TPS and error rate;
- memory/temperature/power where exposed, quality and accepted-task receipts;
- cancellation, restart, recovery and teardown verification;
- provider cost and owner approval receipt.

No throughput goal (30M, 100M, 300M or 500M tokens/hour) is declared achieved without sustained exact-model/hardware measurement and an independent quality pass.

## 7. Definition of Done

- Exact model identity and checkpoint hashes are pinned.
- The model/GPU/runtime compatibility resolver returns a truthful result and blocks the unsupported MI300X ROCm path by default.
- A no-spend preflight can verify hardware and credit metadata without creating an instance.
- A separately named control model can qualify the MI300X platform only after approval.
- The Inkling 2 Mini internal three-pass computation is preserved.
- The outer agent loop governor prevents unbounded model/tool/task recursion and records a reasoned stop.
- Any Inkling Mini GPU result identifies the exact supported card/runtime and is never relabelled as MI300X.
- Every run has reproducible benchmark, quality, cost, cancellation and teardown receipts.
