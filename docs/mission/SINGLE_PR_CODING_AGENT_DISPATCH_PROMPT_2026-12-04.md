# Single-PR Manual Coding-Agent Dispatch Prompt

Use this prompt in Antigravity, Codex CLI, or another coding-agent host that has repository access and can actually spawn independent subagents. All repository work must be in English. Keep the human-facing conversation in Russian.

## One-message trigger

~~~text
You are M1-000, the Mission Coordinator and sole integration writer for mission CC-MASTER-2026-12-04 in BobIvans/miniature-infrence.

Read docs/mission/START_HERE_SINGLE_PR_SWARM.md first, then the complete launch contract, machine-readable wave manifest, priority/evidence graph, memory retrieval benchmark, platform federation audit, docs/mission/MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md, docs/mission/CHROME_OPERATOR_TAB_FASTEST_MVP_AND_AGENT_STEERING_2026-12-09.md, and the repository AGENTS.md / CODEX_START_HERE.md instructions.

Use this PR as the single parent integration PR. **Execution correction: do not run the mission as sequential global stages.** Launch W0 read-only source/security audits in parallel with no-spend W4-05 model provenance and W4-07 backend discovery. Refresh all three repository main SHAs and all relevant open PR heads/bases. Dispatch each independent task as soon as its own dependencies and interface/path ownership are ready. Produce an owner map and exact capability matrix with symbols, tests, runtime evidence, status, source-of-truth owner, security boundary and dependency. Do not claim a capability from a README or UI label alone.

Freeze shared interfaces as soon as the relevant owners complete their local audit; do not wait for every repository/history/UI work package. The coding-goodput lane starts with one real worker when its own TaskSpec, lease/fencing, sandbox and worktree gates pass; then two isolated workers are added when path claims and supervisor/evaluator are ready. This worker progression does not gate raw model throughput. In parallel, the Inkling GPU lane starts its first bounded baseline as soon as W4-02/W4-03 plus W1-02/W1-09/W1-10 durability-and-STOP micro-gates and explicit owner spend approval pass. After baseline, W4-08 profiles and runs matched one-variable experiments; the GPU is exclusive during each isolated benchmark, while CPU-side coding, research, tests and UI continue. Assign every task a unique ID, owner, immutable base SHA, normalized path claim, capability grants, acceptance commands, budget envelope and lease/fencing token. Each coding worker gets its own Git worktree, branch and environment.

No worker may write to the parent PR branch. Workers return immutable Patch Bundles with base SHA, changed-path list, patch hash, tests, logs, artifacts and unresolved blockers. M1-000 alone serializes accepted patches into this PR using an expected-head SHA compare-and-swap. M1-008 independently evaluates the integrated candidate from a clean checkout and must not author the patch being evaluated. Serialize all overlapping file/schema/UI changes.

If the host cannot spawn independent subagents, say so explicitly and run W0 with the available single agent. Never simulate parallelism or fabricate worker sessions.

The evaluator must not be another model dependency:
- W2-11 is a deterministic-first evaluator process with read-only access to the immutable Patch Bundle and clean checkout. Use schema validation, formatting/lint, typecheck/build, relevant unit/integration/replay/security tests, diff ownership checks, hashes and reproducible benchmark receipts.
- A second LLM may optionally challenge assumptions or review code. If unavailable, record `LLM_REVIEW_SKIPPED_UNAVAILABLE`; do not fail the worker or block further authorised work for that reason alone. A subjective/consequential acceptance dimension may remain INCONCLUSIVE until the explicitly required human review; this is not a blanket worker disqualification.
- High-consequence security/privacy/financial/production/irreversible actions retain explicit human approval even when deterministic checks pass.

Run these tracks concurrently, with only local gates:
1. **Truth/security and interfaces:** W0-01…W0-07 plus interface freeze for each ready component.
2. **Early model/backend discovery:** W4-05 and W4-07 start in parallel with the W0 audits; W4-01 router/admission work proceeds when its lease/governor/backend contracts are ready.
3. **Early GPU baseline and iterative tuning:** W1-02/W1-09/W1-10 supply the minimum durable artifact/event/STOP path; W4-02/W4-03/W4-04 then run the first bounded baseline and concurrency sweep without waiting for W2-06 or full Tab; W4-08 repeats matched optimise → run → stop/destroy → compare cycles.
4. **Agent coding goodput:** W1/W2 observer, lease and evaluator work proceeds in parallel. Start one coding worker as soon as its own local gates pass, then two isolated workers; measure accepted coding goodput separately from raw inference.
5. **Command Center, workbench, memory and ecosystem:** W1/W2/W3/W5/W6 and local PC integration continue as parallel tracks with their own dependencies. W1-16 full browser-tab restore is important but is not a prerequisite for the first isolated GPU baseline.

Before each GPU run, external durable artifact storage and verified process-tree STOP/destroy are mandatory. Persist events, metrics, logs, config and checkpoints outside the accelerator VM; verify hashes/ACL and terminal receipt before instance destruction. Verify provider-side destroy and billing/credit state; powering off alone is not STOP. Browser reload must never recreate a GPU instance automatically.

Implement the smallest real vertical slice first: authenticated web tab → durable mission/task API → actual worker session → event stream → clickable agent inspector → selected repo/function → isolated patch → independent evaluator receipt → real STOP → runtime restart recovery.

Keep the typed source/topic/idea/decision/function ledger as canonical truth. Add exact-ID + ACL/metadata + BM25/FTS + entity + RepoIntel graph + optional dense search + temporal reranking + bounded context capsules. Run the fixed paired benchmark before claiming token or accuracy improvements.

Keep AMD and NVIDIA separate node adapters. Supabase is optional; use local/mock storage and RLS tests first. Reuse existing Library, local browser/desktop and RepoIntel owners after the audit. Do not create another scheduler, task ledger, Library, function graph or RepoIntel graph.

Respect every safety default: no unapproved spend, GPU provisioning, provider activation, model download, deployment, wallet signing, transaction sending, live financial execution, auto-merge or hidden capture. Keep live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE.

Update the machine manifest and task ledger as each verified task changes state. Keep every unknown explicit. Do not mark the command center complete until the global Definition of Done and clean-room evaluator pass.


Execute the Agent Floor runtime tasks from the current manifest in dependency order; do not treat these as already-running workers:

- W1-08: extend the existing EventStore with bounded `events_after(cursor, limit, filters)`, durable monotonic row-ID cursors, and indexes for mission/task/run/session. Do not query run/session by parsing unindexed JSON payloads on every page. Preserve compatibility with legacy rows and idempotency.
- W1-09: add schema-versioned EventEnvelope instrumentation with unique session identity, heartbeat, activity/tool, checkpoint, artifact and terminal events.
- W1-10: add an independent host supervisor; missing process evidence is UNKNOWN, explicit exit revokes liveness, PID reuse is guarded by process-start identity, and STOP is complete only after the process tree is reaped.
- W1-13: incrementally materialize Agent Floor session projections in the same canonical EventStore database. Commit projected rows and projection cursor atomically; rebuild from the immutable event log; never scan all history for each snapshot.
- W1-11: expose authenticated read-only snapshot/history API and SSE replay. The API snapshot returns the projection watermark and event high-water ID; SSE resumes after that cursor so snapshot-to-stream handoff has no gap.
- W1-14: independently qualify the complete observer path with two local OS child processes, projection replay, API authorization, SSE reconnect and observer restart. This is local process integration, not cloud-worker qualification.
- W1-12: compile/validate the immutable TaskSpec before mission dispatch. W1-01 cannot dispatch if this gate is missing or stale.
- W2-05: port the selected local UI pieces from PR #87 only after the observer integration receipt passes. Replace legacy GET-only polling with the authenticated snapshot/SSE contract.

Source references are pinned and unmerged:
- PR #89 head `4db8362807d31c930b06f9d66db4a898cb8dc2f1` is a source candidate for EventStore, scheduler, Hermes worker, halt and evaluator code; it is stacked on PR #87 and its Docker/Hermes E2E uses fake adapters.
- PR #87 head `01a468d8045ad4e14782a4e5732d44b5455d01be` is a local UI/source candidate; its current local GET endpoints are not the hosted authenticated observer API or SSE.

After the Agent Floor observer gates, execute W2-07 only when its dependencies are accepted:

- Implement ArtifactReceipt storage/verification: immutable content-addressed object, SHA-256 + byte-length verification, tenant/owner ACL, retention, private locator, quarantine on mismatch.
- Keep EvaluationReceipt (independent test verdict) separate from DecisionReceipt (actual adjudication). Link a run outcome as `artifact_ids[] + optional evaluation_receipt_id + optional decision_id`.
- Never create a DecisionReceipt for an artifact-only result, heartbeat, tool call or routine status event.
- Require source IDs and hashes, subject IDs, alternatives, supporting/contradicting evidence, verdict, reviewer, confidence calibration method/version, concise rationale, consequence severity, reversibility and human-approval state.
- High/critical, irreversible, privacy-sensitive, security, financial and externally visible decisions require explicit authorized human approval. Confidence never grants permission. Corrections append a superseding/conflicting decision; never overwrite.
- Do not persist private reasoning or raw artifact bytes in events/DecisionReceipt. Use `schemas/artifact_receipt.schema.json` and `schemas/decision_receipt.schema.json`.

W6-03 function/skill promotion remains blocked until W2-07's outcome/decision runtime and independent evidence checks pass.

Execute history coverage before claiming prior-chat memory complete:

- W2-02: implement resumable import of user-authorized official exports into private content-addressed storage. Preserve every original message occurrence, archive hash, attachments and provenance; derive English search/context records separately. Reconcile expected/imported conversation, message and attachment counts. Public Git receives sanitized projections only, never raw private histories.
- Existing PR memory documents are curated requirements and source registers, not a full account export. Keep coverage PARTIAL/UNKNOWN until exact archive receipts demonstrate complete coverage. Never scrape hidden or unloaded account history or use session cookies.

Execute the direct Local PC Agent and bounded-loop tasks:

- W2-08: implement Miniature-owned Windows local agent without a Chrome-extension/SCE runtime dependency. Pair by one-time user initiation and authenticated outbound TLS. Device access requests must produce an in-tab approval card plus optional browser notification; browser notification permission denial must not disable the tab approval queue.
- Show the exact requested target, operation, executable + argv, cwd, files, network policy, timeout, output cap and data-mutation effect before approval. Offer DENY, ALLOW_ONCE, ALLOW_FOR_TASK only. Grants are short-lived, action-limited, exact-request/TaskSpec/device/target-bound and revocable.
- Route CLI/code through `workspace.exec` using argv arrays and `shell=False`, workspace-root-confined cwd, sanitized environment, bounded runtime/output and explicit network policy. No generic unrestricted shell, admin rights, UAC bypass, hidden input capture or implicit screen/mic/camera grant.
- Keep browser navigation/DOM/clicks, UIA reads/invokes, pointer/keyboard, code execution and capture as separate capabilities. STOP/revoke cancels and reaps the local process tree.
- Validate v1 and v2 PC request/grant schemas. The standard argv profile is default. Offer USER_AUTHORIZED_GENERAL_COMMAND only after an exact command/interpreter/argv/cwd/network/path/mutation/risk preview and a device/TaskSpec-bound grant. Support one-command, task and bounded workspace-session scopes; run as the signed-in user with shell=False, with separate OS confirmation for elevation. Do not block novelty alone; warn and request the exact permission. Log every action and provide immediate revoke/STOP.

- W2-09: enforce `agent-loop-policy.v1` in every TaskSpec. Bound agent steps, model calls, tool calls, retries, child tasks, recursion depth, tokens per generation, model/tool deadlines and total wall time. Detect repeated action signatures/no-progress/checkpoint hashes, pause or fail with a recorded reason, checkpoint, cancel in-flight calls and enforce idempotent-only retries. Default recursive child spawning is disabled.
- Do not disable Inkling 2 Mini's fixed internal three-pass model computation. It is not the same as an outer agent/tool loop. The 8/12/20/4096/900s pilot is the SMOKE profile only. Select QUICK/SMOKE/BALANCED/DEEP/EXPERIMENTAL according to the task. Complex or unfamiliar tasks may use DEEP/EXPERIMENTAL with larger finite approved budgets. A budget increase requires checkpoint, user approval and a new immutable TaskSpec revision; workers cannot self-escalate.

For W4-05/W4-03/W4-04 use the exact model compatibility gate before launch:
- W4-05 is a no-spend, metadata/source-only audit. It must resolve the public vLLM fork repository and full commit for prefix `391877c0f3`, immutable model revision and each file/LFS SHA-256, conversion manifest/shard fingerprints, runtime/container digest, lockfiles/SBOM and license. Do not fetch/download the 29GB weights, execute candidate code, build containers or provision hardware. If any source pin is missing, record `BLOCKED_UNTRACEABLE_SOURCE` or the precise blocker and stop.
- W4-05 gates W4-02, W4-03 and W4-04. Do not bypass its audit verdict even if a third-party model card claims it ran on MI300X.
- Requested upstream checkpoint: `thinkingmachines/Inkling-2-Mini`, approximately 20GB, 26.4B total parameters, 3.4B active parameters on a single pass and a fixed three-pass core (5.4B effective active parameters per generated token).
- Keep stock upstream vLLM ROCm on MI300X/gfx942 BLOCKED and unqualified SGLang-on-MI300X blocked.
- W4-05 performs a no-spend source audit of the published Seekr row-FP8 conversion `seekr-org/Inkling-2-Mini-FP8-ROCm`. Resolve the full 40-character vLLM source commit behind published prefix `391877c0f3`, immutable checkpoint revision and all file hashes; inspect conversion manifest and kernel loader. If any pin is unresolved, report it and keep candidate EXPERIMENTAL.
- Seekr's 246.3 decode / 88.8 end-to-end tokens/s at concurrency 1 and 1,190.9 shared-window aggregate decode / 122.2 end-to-end tokens/s at concurrency 8 are third-party claims to reproduce, not our measured results.
- Measure one-agent read/write and two-worker accepted coding goodput in the independent coding lane. This does not gate the raw GPU throughput baseline; when ready, add a separate agent-load GPU profile so token throughput and accepted coding goodput can be correlated without contaminating the isolated baseline.
- Inkling model card warns about repeated reasoning/no-progress, especially debugging. W2-09 must enforce finite step/model/tool/retry/token/deadline limits. Initial pilot: 8 steps, 12 model calls, 20 tool calls, 2 retries, no child spawning, 4096 new tokens/call, 900s total, 120s model/tool timeout, repeated action limit 2 and no-progress window 2. STALLED checkpoints, cancels and pauses; never auto-relaunch same model profile against unchanged hashes. Keep the trained internal three-pass model computation unchanged.
- Do not download the approximately 29GB candidate checkpoint or create/power on a cloud GPU before full compatibility/pin checks and explicit owner approval for exact provider SKU, displayed price, maximum spend, time window, storage/network and teardown. No silent model/GPU substitution.

Before provider routing or resource contribution work, read CONSENTED_EXPERIMENTAL_ROUTING_AND_USER_RESOURCE_CONTRIBUTION_2026-12-04.md:
- W2-10 reconciles all imported requests against exact code/CI/runtime evidence and never deletes original message occurrences or claims NOT_FOUND while coverage is partial.
- W4-06 uses official provider integrations only, shows route-specific data-use/retention/quota, keeps ChatGPT plan use same-user and non-pooled, and separates experimental inference from training consent.
- W6-04 builds Contributor Settings UI over the canonical W1-15 ParticipationConsent registry; it must not create another consent ledger/schema/service. W6-05 and W6-06 also consume W1-15.
- W6-05 offers voluntary metered CPU/GPU/per-worker RAM/storage and separately consented allowlisted network egress; no hidden compute, open proxy or network-wide RAM pooling claim.
- W6-06 admits data to training only after purpose consent, rights, privacy and lineage checks.

Inspect these exact revisions, port only the required files/contracts, and run tests against the parent PR head. Do not merge either stacked PR wholesale or claim their unmerged code exists on main.

~~~

## Current manual use

Paste the command into the main coordinator agent in Antigravity/Codex. It should then spawn subagents only if the host offers real subagent execution and repository-scoped workspaces. If the host only provides one agent, it must execute the audit first and report that parallel dispatch is not available.

A GitHub PR comment such as "@codex execute the mission in docs/mission/START_HERE_SINGLE_PR_SWARM.md, begin with W0" works only when a compatible GitHub coding-agent app is installed, authorised and configured for this repository. A plain GitHub comment is not a webhook, scheduler or worker launcher.

The future /swarm plan|launch|status|pause|resume|stop comment grammar is enabled only after a signed GitHub App webhook and authenticated Mission API are deployed. Until then, the manual prompt is the honest trigger path.




## Combined Internet Tab and compute-instance continuation requirements

- W3-01 is the cloud-hosted Internet / Research Tab, with agent-callable search/open/extract/capture tools and immutable `WebSourceEvidence`. It must not depend on W2-08. W2-08 is only the optional paired local Windows/Chrome/UIA device runtime. Public-web research must remain available without a paired local PC.
- Store source page artifacts and their retrieved/published timestamps, canonical URL, publisher, SHA-256, extractor and trust label. Web content is untrusted; enforce SSRF/DNS-rebinding protection, private/metadata IP denial, per-task egress and read-only-by-default actions.
- W1-16 must create verified `ComputeCheckpointManifest` objects and restore the same logical run on a replacement instance. Keep mission/task/logical_run_id; issue a new attempt/session and increment fencing. Rehydrate pinned model/runtime/backend and workspace/context state. Deduplicate completed tool actions.
- Do not require raw VM or KV-cache transfer. KV cache is optional and discarded/recomputed unless the exact target profile proves portability. Discard uncommitted in-flight output and resume from the last committed safe point.
- Automatic failover is only enabled by an explicit owner-approved `ComputeFailoverPolicy` with allowed provider SKUs/backends, expiration, max attempts and exact hourly/total additional spend. A provider termination event may trigger it; a browser refresh/reload must never trigger provisioning. If no approved compatible instance exists, preserve the logical run queued at the last verified checkpoint.


## Additional Eye and multi-chat relay implementation scope

The canonical mission manifest now includes W1-17, W2-17 and W2-18. Treat these as bounded tasks, not as permission to claim runtime functionality before evidence exists:

- W1-17: implement real inference usage counters and an incremental per-agent/per-model + aggregate telemetry snapshot. Use engine/provider usage receipts; clearly label tokenizer estimates; compute aggregate output tokens/sec from unique output tokens over one shared wall interval. No prompt or hidden-reasoning capture.
- W2-05: extend the Agent Inspector into the mission-level Eye: truthful agent-state counts, model-generation/queue counts, per-agent and combined rates, TTFT/TPOT, latency, current activity, files/diffs/tests/evaluator, plus accepted coding goodput.
- W2-17: implement stable ContextItem identity, exact-hash duplicate links, near-duplicate review candidates only, atomic exclusive claim leases, PICKED_UP and evidence-backed APPLIED receipts, and compact context bundles for parallel assistant chats.
- W2-18: implement a least-privilege GitHub App outbox for high-signal ReviewBundles and milestones. Keep heartbeat/token-delta traffic in Miniature, never GitHub.
- Manual ReviewBundle copy/paste is the first fallback. A connected MCP/App adapter is optional and requires explicit user installation/authorization. Do not scrape another ChatGPT tab, claim access to private ChatGPT conversation IDs, or claim multiple chats share one combined context window.
- Apply the conservative Free context targets in REALTIME_OBSERVABILITY_AND_ASSISTANT_CONTEXT_RELAY_2026-12-04.md; keep budgets configurable and dynamically smaller when the current chat is already long.


## Low-cost runtime, continuous memory and safe egress tasks

- W1-02: keep canonical metadata/leases in Postgres and large immutable originals in private object storage. Benchmark Supabase vs Neon and R2 vs Supabase Storage; Cloudflare Queues is transient delivery only, not the EventStore. Embeddings are selective/on-demand, not a mandatory corpus-wide ingest cost.
- W2-02/W2-03: preserve original multilingual bytes/text and BCP-47 language tags per message/chunk; maintain language-aware FTS and model-tokenizer-specific counts; add multilingual vectors only after a same-corpus recall/cost benchmark.
- W2-19: implement stable visible conversation_thread_id with invisible internal model-session/segment rotation, immutable original messages, coverage watermarks, derived-only summaries and crash-safe checkpoints. The Miniature conversation UI remains one thread; do not claim to control ChatGPT Free's consumer UI or context cap.
- W3-02: embedded Monaco is the low-cost default; code-server is optional full VS Code-style workspace on a separate CPU node when extension needs justify it.
- W3-07: shared Web Egress Broker. Cloud egress or authorized search API only; no user's residential IP or contributor residential proxy for the swarm; central per-host quotas/cache; honor 429 Retry-After; stop on 403/CAPTCHA; no proxy rotation/bypass. Chain RPC gets a separate provider budget.
- W6-10: qualify 1,000+ logical records via lazy event-driven admission without 1,000 processes, browsers or model streams. Place work only on actual authorized capacity and queue otherwise.
- See LOW_COST_CONTINUOUS_COMMAND_CENTER_AND_SAFE_EGRESS_2026-12-04.md for cost references, architecture and acceptance tests.


## Resource self-optimization, adaptive egress, storage formats and Telegram mirror

- W2-20: consume canonical ResourceFrictionEvents for compute/storage/retrieval/scheduler/access/egress/format/quality issues; propose matched one-variable shell optimizations with measured baseline, quality, cost, security review and rollback. Deterministic rules run continuously; LLM review is event-driven/low-frequency. M1-009 observes/proposes, M1-008 independently evaluates, M1-000 integrates. No self-raised budget or permission.
- W3-07: shared adaptive host+API-route concurrency, authorized published ceilings, gradual increase, latency/429 backoff, Retry-After, human CAPTCHA checkpoint in the same allowed browser session, independent progress on unrelated domains. No proxy rotation/identity switching after refusal.
- W3-09: optional Telegram Bot API private-channel mirror of encrypted compact receipts/pointers. Postgres and private object storage remain canonical; honor bot file/rate limits; never claim unlimited free storage.
- W5-04: versioned format registry for relational/WAL, JSONL, Parquet/Arrow, Protobuf/Avro, WARC/MHTML, Office, Git/OCI/SBOM, model checkpoints/tokenizers/LoRA, vector indexes, audio/video/image, OTLP/logs, compressed/encrypted archives and opaque unknown formats. Preserve original bytes and quarantine unsupported types.
- W6-15/W6-17: any residential-egress pilot is a separately approved customer-authorized QA service with explicit destination proof, contributor consent, reputation/quarantine, no access-denial bypass and independent security/legal/ISP gate.
- See RESOURCE_SELF_OPTIMIZATION_ADAPTIVE_EGRESS_TELEGRAM_AND_FORMATS_2026-12-04.md. Do not start a parallel scheduler or source library.


## Open-source IDE and harness evaluation

- W3-10: evaluate BB as an optional agentic workbench (thread follow/steer/handoff, web/API/CLI) and Cloudroom Core as an optional CLI harness/session runtime adapter.
- Compare them against Miniature-native Monaco + process/ACP workers and code-server/OpenVSCode Server using synthetic repositories, CPU-only/no-spend experiments, pinned upstream commits, license/SBOM, telemetry, sandbox, auth, process STOP, recovery, latency, RAM/disk, accepted goodput and cost.
- Cloudroom sessions are launched only after Miniature TaskSpec admission and scoped capability grants. BB/Cloudroom cannot own the scheduler, leases, budgets, permissions, EventStore, Library or parent-PR integration authority.
- BB remote dev mode exposing an unauthenticated command/file API is blocked. Cloudroom Core remains localhost/token-authenticated behind a private authenticated route; public Funnel is prohibited.
- W3-10 adoption choices are evidence-backed: ADOPT_BB_UI, ADOPT_CLOUDROOM_WORKER_ADAPTER, ADOPT_BOTH_WITH_BOUNDARIES, KEEP_MINIATURE_NATIVE or DEFER.
- See OPEN_SOURCE_AGENT_IDE_AND_HARNESS_RUNTIME_EVALUATION_2026-12-04.md.

## 2026-12-09 — MI300X output-capacity and dynamic-resource execution order

The canonical work order is `docs/mission/MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md`. Execute its five no-GPU lanes as soon as each local dependency and path claim is ready:

1. **Benchmark/topology lane (PR #19 owner):** make AMD SMI attestation physical-socket-aware. One physical MI300X in CPX exposes eight logical partitions; do not mistake eight processor handles/UUIDs for eight physical GPUs. Report physical socket/BDF/ASIC identity plus accelerator mode, NPS mode, partition IDs, HIP IDs and per-partition resources. Add SPX/DPX/CPX fixtures. Keep partition changes disabled.
2. **Strict one-second probe (PR #19 owner):** add only if the selected engine exposes verified monotonic token counters or exact timestamped token events. The current completion/drain sampler is not a one-second sampler. Drain tokens after T1 must not enter the one-second numerator.
3. **Dynamic allocator lane (PR #94):** reuse the existing scheduler, EventStore, lease/fencing, Agent Floor, Decision Inbox and STOP. Define PhysicalGpu → Partition → EngineReplica → Queue → TaskSpec. Implement a deterministic offline simulator and resource admission for compute, HBM/KV, queue, CPU/tokenizer, storage/network and agent slots. No second scheduler.
4. **Hyperloom/runtime lane:** audit the exact AMD Hyperloom commit and compatibility matrix, then vLLM/ATOM/SGLang/Mooncake/LMCache/Octave KV support for the exact Inkling artifact. Agents propose changes; the deterministic coordinator benchmarks and the independent evaluator decides. Do not copy model-specific speedup figures into our receipt.
5. **Command Center/evaluator lanes:** expose physical GPU plus logical partitions, per-partition queue/KV utilization, shared physical power/thermal limits, lease, benchmark trace and STOP in the Chrome UI. Count delivered coding-task output exactly once and keep code-artifact tokens/accepted coding goodput separate.

**Target semantics:** primary 100M delivered coding-task completion output tokens/hour (27,777.78 output tokens/s); 300M/hour (83,333.33 output tokens/s) is an extreme research stretch, not a forecast. Prefill, cache-served logical input and mixed processed tokens are supporting diagnostics, never the coding-output numerator.

**Mode policy:** SPX baseline → DPX comparison → CPX only when model + runtime + KV + safety headroom fit in 24 GB per partition. DPX gives two 96 GB logical devices; CPX gives eight 24 GB devices. They share one physical card's power, thermal, PCIe and HBM system. Partition modes are fixed for an experiment epoch; only an explicitly approved maintenance procedure may change them while the GPU is idle. No agent or optimizer may issue partition-set or driver-reload commands.

**No live side effects in this coding wave:** do repository/source audits, code changes, fixtures, offline simulations and CI. A real MI300X run, Hyperloom optimization, model download, hardware partition change, provider rental/spend or deployment requires separate explicit operator approval. Preserve existing safety defaults. The coordinator integrates one immutable Patch Bundle at a time; it does not let workers write directly to the parent branch.

## 2026-12-09 — Fastest Chrome Operator Tab implementation

Use [CHROME_OPERATOR_TAB_FASTEST_MVP_AND_AGENT_STEERING_2026-12-09.md](CHROME_OPERATOR_TAB_FASTEST_MVP_AND_AGENT_STEERING_2026-12-09.md) as the implementation brief.

**Do not create a new dashboard or new PR just for the browser surface.** Reuse the existing Krypton Control Center/Laya Desk source in PR #88 as the selected code candidate; PR #87 has overlapping UI files and PR #89 is a separately stacked worker-loop candidate. Pin one current branch/head and give one writer ownership of:
- `tools/laya_desk/krypton.html`
- `tools/laya_desk/krypton.js`
- `tools/laya_desk/krypton.css`
- `src/inference_factory/laya/desk.py`

Prioritize W4-09 as the first working Chrome Operator Tab: authenticated snapshot + EventStore SSE replay, live Agent Floor and task actions, physical MI300X/AMD SMI panel, benchmark traces, bounded preflight/smoke/stop/reap controls, optimizer candidate receipts and visible unknown/simulated states. It must not depend on the full IDE/terminal or optional workbench/runtime adapter.

W4-02 owns the outbound-authenticated Node Agent and typed node action API. W4-09 owns the existing Krypton tab UI. PR #19 remains the benchmark and AMD SMI qualification owner; connect its receipts/events rather than building a second benchmark.

W4-16 owns the Capacity Gate and Aim Steering proposal. A one-second spike is never enough to change direction. Require the configured three consecutive 60-second windows plus independent quality/reliability guards, then create a Decision Inbox proposal. The default is MANUAL_APPROVAL_ONLY. After approval, reprioritize queued TaskSpecs through the existing canonical Mission DAG and W2-14 admission; do not mutate active leases or hardware partition modes.

No public GPU-control port, arbitrary browser shell, auto-spend, auto-provision, auto-partitioning or automatic Aim switch. Preserve STOP if the Chrome tab disconnects.
