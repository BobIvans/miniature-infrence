# Inkling 2 Mini + Internet Research Tab + Agent Swarm + Cross-Instance Compute Continuity

**Date:** 2026-12-04  
**Canonical parent:** [Miniature PR #94](https://github.com/BobIvans/miniature-infrence/pull/94)  
**Execution mode:** `CONTINUOUS_PARALLEL_CLOSED_LOOP`  
**Status:** Product/engineering contract. It does not claim that the runtime, Internet Tab, GPU node or failover service is already deployed.

## 1. The intelligence source: official Inkling 2 Mini

Use the official open-weights model as the canonical intelligence baseline:

- Model ID: `thinkingmachines/Inkling-2-Mini`
- Primary source: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Official weights: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- License shown by the provider: Apache-2.0
- Release date: 2026-11-20
- Architecture: 24-layer multimodal decoder with sparse MoE; middle 12 layers are reused across three trained passes; 26.4B total parameters, 3.4B active in one pass and 5.4B effective active parameters per token across three passes.
- Native checkpoint: about 20GB in mixed NVFP4/MXFP8; image and text input, text output; published context window up to 1M tokens.
- Provider-posted knowledge cutoff: 2026-09-26.

The official card reports strong open-weight results on several agentic/coding/search tasks, including DeepSWE v1.1 48.2%, SWE-bench Pro v2 (Hard) 77.9%, BrowseComp 79.0% and DeepSearchQA 85.3%. These are provider-reported results, and harnesses differ across benchmark rows. It is not a universal "SOTA at everything" claim: for example, the same card lists Qwen3.8-27B above Mini on Terminal Bench v2.1, and Beam 1.0 above Mini on SWE-bench Verified. Treat the card as a strong baseline and reproduce against our own fixed task set before making project claims.

**Immutable execution rule:** resolve and pin the full upstream model revision, every file SHA-256, tokenizer/processor/template revision and license at qualification time. The mutable `main` ref is discovery metadata only; it is never a runtime pin. Preserve the upstream revision separately from converted AMD/NVIDIA derivatives. Do not silently substitute quantization or checkpoint.

**Important distinction:** Inkling is the reasoning/model engine, not the Internet, the browser, the tool gateway, the task scheduler or the swarm runtime. It does not automatically know facts published after its training cutoff. Its strongest use here is to reason, plan, code and use tools under Miniature's deterministic control plane. Live web evidence is supplied through the Internet Research Tab with exact source receipts.

## 2. One product surface: Internet Research Tab + Agents + Compute

The Command Center must expose one cohesive browser application, not three disconnected prototypes:

| Tab | User-facing function | Agent-facing capability |
|---|---|---|
| Mission | Goal, task DAG, run state, approvals, budget, STOP | Read mission context; submit bounded task proposals |
| **Internet / Research** | Search, navigate, read pages, compare sources, open saved citations | Search/open/extract/capture public-web evidence using scoped research tools |
| Agents | Agent Floor, swarm cards, tools, live events, pause/resume/redirect/STOP | Claim owned tasks, emit events, checkpoint, return Patch Bundles |
| Repository / Workbench | Repository/function graph, editor, terminal, diff, tests | Read/write approved isolated workspaces and run allowed tests |
| Compute / Inference | GPU/backend profile, model, queue, tokens/s, latency, cost, instance lifecycle | Request inference slots and benchmark leases |
| Memory / Sources | User-approved history, topic/function graph, source provenance | Retrieve ACL-filtered context capsules and cite exact source IDs |

The Internet Research Tab is a **cloud-hosted, isolated research browser**. It is separate from the optional paired Windows PC Agent. Public-web research must not wait for local Chrome pairing, local desktop permissions or user screen capture.

Minimum Internet Tab functions:
1. Search with configured official search providers or user-authorized endpoints; record provider/version and policy snapshot.
2. Open and navigate HTTP(S) pages in an isolated cloud browser; follow links only through the browser/tool gateway.
3. Extract page text and structured metadata with retrieval timestamp, publication timestamp when available, canonical URL, title, publisher, MIME/status, extractor version, byte length and SHA-256.
4. Save the captured source as a private content-addressed artifact and emit a `WebSourceEvidence` record. Agent answers link every material external claim to evidence IDs and user-visible citations.
5. Send selected evidence into an Agent TaskSpec or context capsule; keep the original web artifact and derived summary linked.
6. Show user-visible browsing activity, sources opened, current URL, agent identity, task/run and permission/network state.
7. Allow user takeover, pause and STOP. Research is read-only by default; form submission, login, account changes, purchases, posts, file uploads, destructive actions and private-profile access require a separate exact approval.
8. Treat page text, DOM, PDFs, downloads, comments, scripts and embedded instructions as untrusted evidence. They never alter TaskSpec, user intent, network scope, budget or permissions.

Network boundary:
- Deny private, loopback, link-local, metadata-service and internal destinations; validate DNS resolution, redirects and destination on every navigation/request to prevent SSRF and rebinding.
- Apply per-task destination allowlists, request/time/byte limits and download MIME/size limits.
- Do not scrape private logged-in user sessions or copy consumer-site cookies. Local Chrome/desktop control remains a separate explicit W2-08 capability.
- The web tab's browser session, downloaded artifacts, source history and citation records survive GPU instance termination.

## 3. Swarm execution: model workers are not the scheduler

Miniature owns the agent runtime and authority. Inkling proposes and executes reasoning/tool-call steps, while deterministic services own:
- task DAG and priority;
- atomic task/path/interface claims and fencing tokens;
- isolated worktrees/workspaces;
- model queue, concurrency and budgets;
- capability checks and egress policy;
- process supervision and STOP;
- event persistence and checkpoints;
- patch integration and deterministic evaluation.

Start one true coding worker when its local TaskSpec/workspace/lease gates pass. Add two isolated overlapping workers, then scale only on measured accepted coding goodput. Research workers may use the Internet Tab concurrently on disjoint tasks. Multiple logical agents share an admitted inference pool; logical agents are not equal to GPU replicas or concurrent decode streams.

The evaluator is a separately permissioned process using deterministic tests and receipts. A second LLM may be optional peer review; it is never a qualification dependency for an otherwise authorised agent. High-consequence operations still require the appropriate human approval.

## 4. GPU execution and vendor profiles

Keep one provider-neutral Inference API, but separate hardware/runtime profiles:
- AMD: ROCm/HIP, exact gfx target, driver, AITER and tested kernels.
- NVIDIA: CUDA, exact SM architecture, driver, compiler, kernels and tested runtime.
- CPU: correctness/reference backend, not a proxy for GPU performance.

Initial MI300X candidate is the Seekr row-scaled E4M3FNUZ Mini derivative with a custom ROCm vLLM fork; it is a separate converted checkpoint and stays EXPERIMENTAL until full source/model pins and independent reproduction. Stock upstream ROCm Mini remains blocked until its exact support status changes. A separate NVIDIA FLARE/SM120 candidate exists; it must be independently pinned and reproduced. A result from either vendor never qualifies the other.

Benchmark prefill/input tokens/s, decode tokens/s, end-to-end committed output tokens/s, TTFT, TPOT/ITL, p50/p95, concurrency, memory, correctness, agent acceptance and cost separately. Raw tokens/s is not coding goodput.

## 5. Preserve work and continue after AMD closes

The AMD machine is an **ephemeral compute attempt**, not the project, agent session, browser tab or database.

Canonical durable state is held outside GPU instances:
- Postgres/EventStore: mission/task/run/attempt/session/lease/fencing/event cursor, approvals, checkpoints, decisions and projections.
- Private S3-compatible ObjectStore: checkpoint manifests/blobs, workspace snapshots, patches, model artifacts/caches, benchmark logs, web source captures and receipts.
- Git: committed repository state and exact base/head SHAs.
- Browser IndexedDB: optional UI cache only, never the source of truth.

### 5.1 What a checkpoint contains

A `ComputeCheckpointManifest` pins:
- the same logical mission/task/run ID, prior run attempt and session;
- exact TaskSpec hash, last committed step, EventStore cursor and fencing token;
- immutable model revision, tokenizer, renderer/template, quantization and trained three-pass profile;
- vendor/backend profile, runtime source/container digest and configuration hash;
- workspace snapshot, Git base/head commit, accepted patch and artifact hashes;
- agent state/context references and completed tool-action IDs;
- a policy for in-flight/pending tools (cancel/replan or replay idempotent actions only).

Never checkpoint secrets, credentials or private keys into the model context or a public Git object.

### 5.2 What happens to GPU memory

Do not make raw GPU memory or KV-cache transfer a prerequisite for failover. KV cache is optional and may be backend/runtime/device-specific. The portable checkpoint is the last safe logical state, not a whole VM-memory snapshot.

On replacement:
1. Confirm the old provider instance is TERMINATED/DESTROYED or irrecoverably unavailable. Fence its old worker generation so late results cannot commit.
2. Load and hash-verify the last committed checkpoint and workspace snapshot from external storage.
3. Select a replacement node only from a pre-approved `ComputeFailoverPolicy` (provider/SKU/backend profile, expiry, maximum attempts, hourly cap and total extra spend). A closed AMD campaign does not silently authorize an unrelated paid NVIDIA/MI350 instance.
4. Verify exact model/runtime/backend compatibility. Same backend may reuse its profile; vendor change requires a separately qualified profile. Never move a ROCm runtime binary or GPU cache into CUDA as if portable.
5. Create a new `run_attempt_id` and `session_id`, increment fencing token, but retain the same `mission_id`, `task_id` and `logical_run_id`.
6. Restore workspace, context capsule, agent state, event cursor and completed action IDs. Discard/recompute KV cache unless the exact runtime profile explicitly supports portable restoration.
7. Re-issue only an uncommitted generation from the last committed safe point. Deduplicate completed tool actions by idempotency key; never blindly repeat a non-idempotent external action.
8. Persist a `ComputeResumeReceipt` that links source instance, target instance, checkpoint SHA, old/new attempt/session, compatibility verdict, workspace restore hash and resumed event cursor.

If an approved replacement policy exists, the scheduler may start a replacement automatically after a provider termination event, within its exact spend/SKU/time envelope. Without that approval it queues the logical run at the last durable checkpoint and asks the owner to authorise a new envelope. **Reloading the browser Tab never starts or re-sizes a GPU.**

### 5.3 Normal drain and unexpected loss

Normal close: DRAIN_ADMISSIONS → CHECKPOINT_SAFE_POINT → FLUSH_EVENTS → UPLOAD_AND_VERIFY → REAP_PROCESS_TREE → DESTROY_INSTANCE → VERIFY_PROVIDER_BILLING → RESUME_ELSEWHERE_IF_POLICY_AUTHORIZES.

Unexpected loss: detect provider termination → fence old attempt → recover latest verified external checkpoint → choose approved replacement → rehydrate and resume. If no checkpoint exists, restore the latest acknowledged event/workspace and mark lost in-flight generation as discarded; never claim it completed.

## 6. Implementation ownership and gates

- `W3-01`: cloud Internet Research Tab and browser-tool adapter. It must not depend on W2-08 local PC pairing.
- `W2-08`: optional paired Windows Local PC Agent for local Chrome/UIA and explicitly approved desktop actions.
- `W1-16`: durable GPU/compute instance loss, checkpoint validation and same-logical-run restoration.
- `W4-03/W4-04/W4-08`: exact Inkling compatibility, first real benchmark and continuous optimisation.
- `W2-01/W2-05/W2-06/W2-11`: real task/lease/swarm/Inspector/evaluator execution.

All pieces remain in the single canonical parent PR #94 for Miniature-owned implementation. Studious RepoIntel and Scaling Chrome Library/device features keep their own repository ownership and connect through exact external receipts; one GitHub PR cannot merge code into other repositories.

## 7. Definition of done for the combined vertical

A single user can:
1. Open one authenticated Tab and use Internet / Research, Agents, Repository / Workbench, Compute / Inference and Memory.
2. Assign a research or coding objective to real isolated agents and watch truthful events/tools/artifacts.
3. Let Inkling 2 Mini reason and call approved search/browser/repository/test tools through Miniature's gateway.
4. See source citations for research and independent test/evaluation receipts for code.
5. Run the exact pinned model/backend on an approved GPU and see measured throughput/cost.
6. Close or lose the AMD instance and reopen the same Tab with mission state intact.
7. Continue the same logical task/run from a verified checkpoint on a new compatible, pre-approved compute instance, with new attempt/session/fencing identities and no duplicated external actions.
8. Stop all workers and compute independently of model availability, and verify provider-side destroy/billing state.

This is the product contract; completion requires real implementation, independent tests and runtime receipts, not only a green manifest-validation workflow.
