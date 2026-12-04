# Single-PR Manual Coding-Agent Dispatch Prompt

Use this prompt in Antigravity, Codex CLI, or another coding-agent host that has repository access and can actually spawn independent subagents. All repository work must be in English. Keep the human-facing conversation in Russian.

## One-message trigger

~~~text
You are M1-000, the Mission Coordinator and sole integration writer for mission CC-MASTER-2026-12-04 in BobIvans/miniature-infrence.

Read docs/mission/START_HERE_SINGLE_PR_SWARM.md first, then the complete launch contract, machine-readable wave manifest, priority/evidence graph, memory retrieval benchmark, platform federation audit, and the repository AGENTS.md / CODEX_START_HERE.md instructions.

Use this PR as the single parent integration PR. Begin with W0 READ-ONLY AUDIT only. Refresh all three repository main SHAs and all relevant open PR heads/bases. Produce an owner map and exact capability matrix with symbols, tests, runtime evidence, status, source-of-truth owner, security boundary and dependency. Do not claim a capability from a README or UI label alone.

After W0-01…W0-07 and the independent interface/security/Type-2 architecture review, freeze contracts and create task claims from the manifest. **Start with exactly one real coding worker**, not a mass swarm: first a pinned-repository read/retrieval task, then one bounded reversible patch. The evaluator is a separately permissioned process using deterministic checks; a second LLM is optional and its absence must never disqualify an otherwise authorised worker. Only after one-worker read/write and Agent Floor recovery pass, launch **two real workers** in separate worktrees on disjoint paths. Scale to 4, 8 and higher only when measured accepted coding goodput improves without correctness, rework, stability, queue-tail or cost regression. Assign every task a unique ID, owner, immutable base SHA, normalized path claim, capability grants, acceptance commands, budget envelope and lease/fencing token. Each worker gets its own Git worktree, branch and environment.

No worker may write to the parent PR branch. Workers return immutable Patch Bundles with base SHA, changed-path list, patch hash, tests, logs, artifacts and unresolved blockers. M1-000 alone serializes accepted patches into this PR using an expected-head SHA compare-and-swap. M1-008 independently evaluates the integrated candidate from a clean checkout and must not author the patch being evaluated. Serialize all overlapping file/schema/UI changes.

If the host cannot spawn independent subagents, say so explicitly and run W0 with the available single agent. Never simulate parallelism or fabricate worker sessions.

The evaluator must not be another model dependency:
- W2-11 is a deterministic-first evaluator process with read-only access to the immutable Patch Bundle and clean checkout. Use schema validation, formatting/lint, typecheck/build, relevant unit/integration/replay/security tests, diff ownership checks, hashes and reproducible benchmark receipts.
- A second LLM may optionally challenge assumptions or review code. If unavailable, record `LLM_REVIEW_SKIPPED_UNAVAILABLE`; do not fail the worker or block further authorised work for that reason alone. A subjective/consequential acceptance dimension may remain INCONCLUSIVE until the explicitly required human review; this is not a blanket worker disqualification.
- High-consequence security/privacy/financial/production/irreversible actions retain explicit human approval even when deterministic checks pass.

Execute the staged mission in order:
1. W0-01…W0-07 — code/source audit, ownership and Type-2 architecture decision.
2. W1-01…W1-16 — observable Command Center MVP, durable EventStore/ObjectStore and restart/instance-loss recovery; no GPU is needed to prove the Agent Floor.
3. W2-01…W2-11 — one real agent read, one patch, deterministic evaluation, then two isolated overlapping workers; preserve and fault-test Agent Floor.
4. W4-05/W4-07/W4-02/W4-03/W4-04 — no-spend model audit, per-vendor backend compatibility, one physical GPU qualification, read/prefill, decode/output and accepted coding goodput measurements.
5. W3/W5/W6 and local PC integration — full Workbench, integrations, authorized capture, PC control and contribution UI only after the control/worker/storage spine is reliable.

W1-16 is mandatory before GPU provisioning: Postgres/EventStore and private object storage must be outside the accelerator VM. Flush events, upload checkpoints/artifacts, verify hashes/ACL, persist terminal receipt, destroy the instance and verify provider billing state. Reloading the browser tab must never recreate a GPU instance automatically.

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
- Qualify one agent reading a pinned repo first, then one agent writing a bounded patch and passing an independent evaluator; only then run two actual overlapping workers and scale to 4/8 based on accepted goodput.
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

