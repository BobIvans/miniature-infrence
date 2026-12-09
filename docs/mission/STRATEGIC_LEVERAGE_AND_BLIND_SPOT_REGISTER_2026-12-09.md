# Strategic Leverage and Blind-Spot Register

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature Inference  
**Integration counterpart:** Studious Pancake  
**Date:** 2026-12-09  
**Status:** strategic prioritisation and qualification plan; no new runtime capability is claimed

## 1. Executive correction: tokens are not the mission

Token efficiency is an implementation constraint and an economic lever. It is not the top-level product objective.

The product objective is:

> Convert an authorised user Aim into a useful, independently verified and recoverable outcome, while minimising total cost, delay, operator attention, rework and risk.

Do not optimise raw tokens/second, tokens/hour, context compression ratio, agent count, cache hit rate or number of PRs in isolation. Those are diagnostic metrics. A smaller/cheaper response that misses a critical requirement, causes rework or requires repeated human intervention is not more efficient.

Use an outcome scorecard rather than one misleading scalar:

- **Outcome:** accepted missions, verified deliverables, task correctness, user-reported value and repeat use.
- **Time:** time to first useful result, time to verified completion, critical-path delay and recovery time.
- **Human attention:** operator minutes, interruptions, approval wait, unresolved decisions and review rework per accepted mission.
- **Full resource cost:** provider/API usage, GPU/CPU time, storage, network/egress, retries, failed work, support and human review.
- **Trust:** source coverage, unsupported-claim rate, permission violations, cross-tenant leakage, irreversible-action incidents and recovery completeness.

Optimise these dimensions together. A token-saving change is accepted only when quality, provenance, privacy, safety and the total lifecycle outcome do not regress.

## 2. The highest-leverage overlooked problem: human attention is a finite control-plane resource

Miniature's ambition is to coordinate many logical tasks, workers, providers, repositories and applications. The system can scale task generation faster than a human can review every question, patch, permission request, warning and status event.

A swarm that sends the founder hundreds of notifications, duplicate approval requests or low-value progress messages has only moved the bottleneck from inference to the operator. More agents can make this worse.

The product needs an **Operator Attention and Decision Control Plane**. This is not another task scheduler or event store. It is a risk-aware projection over the existing Mission DAG, EventStore, NextActionCandidate, Agent Floor and evidence records.

### 2.1 Required operator experience

- One consolidated **Decision / Exception Inbox**: show only items that require a human decision, intervention or acknowledgement. Routine worker events remain in the trace and timeline, not as individual interruptions.
- Risk and reversibility classification: distinguish informational, reversible low-risk, consequential, externally visible, financial, security-sensitive and irreversible operations.
- Evidence-first approval cards: exact actor, task, target, action, arguments/change summary, source/context used, permission grant, cost envelope, deadline, side effects, rollback/cancel plan and verifier state.
- Safe batching: group repeated low-risk requests under the same already-granted scope and exact policy. Never use a broad approval to authorise a changed target, changed arguments, new permission, public post, payment, financial transaction, merge or deployment.
- Escalation: interrupt immediately for STOP failures, suspected credential exposure, policy violation, data leakage, uncertain consequential side effects or a high-risk blocker. Routine updates can be digested.
- Quiet hours and notification controls: non-urgent work can queue; expiry and lease policy remain visible. Silence must not be interpreted as approval.
- Decision receipts: record the decision, reviewer, timestamp, exact request hash, scope, rationale/category and any conditions. Replaying a receipt must not grant a broader or newer capability.
- Recovery view: show what is blocked, what can continue safely, what needs reconciliation and what can be resumed without asking the user to reconstruct the mission.

### 2.2 Acceptance metrics

- Operator minutes per independently accepted mission.
- Human interruptions and approval requests per accepted mission.
- Median and p95 approval wait; age of unresolved high-risk decisions.
- Duplicate or unnecessary approval rate.
- Fraction of approvals containing complete, accurate evidence.
- Number of silent approvals: must remain zero.
- Number of consequential actions performed after a changed request without a new grant: must remain zero.
- STOP/revoke acknowledgement and process-termination latency.
- User correction rate for task priorities and proposed decisions.

### 2.3 Existing ownership to reuse

Reuse Miniature #94's Agent Inspector, NextActionCandidate, priority projection, Agent Floor, EventStore and explicit STOP/grant contracts. Do not create a second task queue, approval authority or observability store.

**Candidate work package:** OPERATOR-ATTENTION-01 — decision inbox, evidence-first approval projection and attention metrics. Start as a read-only projection and simulated UI; connect real approvals only after the underlying command/grant/receipt path is qualified.

## 3. P0: finish the known execution-truth and safety gaps before scaling

This is not a new architecture proposal. The existing ARCHITECTURE_GAP_AUDIT_AND_FOUNDATION_EXECUTION_2026-12-04.md and the founder-only vertical slice already identify the core defects. They should outrank new feature expansion.

The known implementation sequence is:

1. Atomic task claims and repository path/interface reservations.
2. Generation-fenced heartbeat, checkpoint, release and submit.
3. Fencing validation and protected state/artifact handoff in one transaction.
4. Atomic event-ledger and materialized-projection updates; outbox/idempotency and reconstruction.
5. Durable hierarchical reservations and actual-usage settlement.
6. Checkpoint/restart recovery with safe-point restore and stale-worker rejection.
7. Out-of-band STOP that terminates the process/container tree and rejects future tool calls.
8. A real host/OS sandbox boundary; a Git worktree alone is not a security sandbox.
9. Concurrency/fault tests before increasing fan-out.

**Do not open a second PR for this list if the existing M1-000/M1-008 and RES-01, RES-02, STATE-01, BUDGET-01, STOP-01 and PAR-01 owners remain valid.** Dispatch the existing tasks with exact base SHAs and path ownership.

### P0 end-to-end proof

Use the already defined founder-only vertical slice in PR #94 section 9.4:

Aim → authorised Context Bundle → TaskSpec → isolated real worker → real events/checkpoint → patch/artifact → independent evaluator → operator review → STOP/restart proof

One successful path is more valuable now than a much larger catalogue of unconnected functions. The acceptance run must label simulated components, real processes, connected providers and qualified capabilities separately.

## 4. Cross-repository contract qualification: Miniature ↔ Studious

The repositories have distinct canonical owners:

- **Miniature:** product, mission/task control, provider/API integration, local PC authority, memory consumption, operator interface and inference control.
- **Studious:** Web3/market-domain code intelligence, canonical repository graph, source evidence and read-only RepoIntel/Market Fabric production.

The producer/consumer direction is already designed: Studious #723 → Miniature #16, with the Studious OCA graph/MCP chain behind #703. The PR descriptions establish a candidate contract and local validation; they do not prove a merged, deployed, continuously compatible cross-repository integration.

### 4.1 Missing proof to close

Create a pinned compatibility manifest containing:
- producer repository, exact commit SHA and graph generation;
- capsule schema/version, pack hash, source repository SHA and task/query hash;
- supported block types/resolutions and tokenizer/budget semantics;
- consumer repository, exact commit SHA and supported schema range;
- required verification suite and current receipt;
- explicit FRESH, STALE, UNAVAILABLE, PARTIAL, REJECTED or INCOMPATIBLE state.

### 4.2 Cross-repository acceptance

- Producer CI emits a deterministic capsule fixture and receipt from a pinned repository snapshot.
- Consumer CI validates the same fixture independently, including tamper, stale SHA, wrong schema, path traversal, omitted references, oversized blocks and unavailable graph.
- A compatibility matrix records which producer versions are accepted by which consumer versions.
- An update to either repo cannot silently change the contract; incompatible changes require an explicit version bump and migration note.
- The consumer never trusts producer PASS labels alone; it verifies hashes and source identity independently.
- No merge automation crosses repository boundaries. Each repo keeps its own review, checks and owner approval.

**Candidate work package:** CROSS-REPO-CONTRACT-01 — a consumer-driven contract fixture and pinned release manifest for Studious #723 and Miniature #16. First inspect whether the existing #723/#16 branches already contain any of these tests; add only the measured missing parts.

## 5. External side effects: reconcile uncertainty instead of blindly retrying

The function/skill registry already specifies side-effect class, idempotency, timeout/retry rules, approval, rollback/cancel and audit events. The key risk is whether those rules are consistently enforced when a remote system performs an action but the response is lost.

Examples include a provider request, GitHub write, browser form submission, public post, purchase, payment or future Web3 operation. A timeout does not prove that the action failed.

Required generic state model for a consequential external operation:

DRAFTED → AUTHORISED → RESERVED → DISPATCHED → ACKNOWLEDGED → INDEPENDENTLY_VERIFIED → COMMITTED

Uncertain or interrupted operations enter NEEDS_RECONCILIATION; they must not be blindly retried. Where a supported compensating operation exists, it requires its own permission, request identity and receipt. Some actions cannot be rolled back; the UI must say so before approval.

Acceptance:
- stable idempotency key binds actor, task/attempt, target, arguments, policy/grant and operation version;
- external request ID and response receipt are stored where the provider exposes them;
- timeout after dispatch is treated as unknown, not failed;
- query/reconciliation happens before any retry of an uncertain side effect;
- changed target or arguments require a new grant;
- duplicate webhooks/replays cannot duplicate an action;
- STOPPED means future dispatch is blocked and active process termination is verified; it does not falsely claim an already completed external action was undone.

**Disposition:** qualify this through existing function/skill and Action/DecisionReceipt owners. Do not create a second generic transaction manager until the audit proves one is missing.

## 6. Source revocation and deletion must propagate through derived memory

The Memory Fabric correctly treats originals as canonical and indexes/caches as derived. The strategic gap to qualify is whether revoking a source or deleting a record propagates through every derivative and restore path.

A source can be copied into transcripts, chunks, translations, summaries, embeddings, graph edges, cache entries, context packs, provider requests, exports and backups. Deleting only the original row while leaving a searchable derivative can violate user expectations and legal obligations.

Required contract:
- every derived artifact records parent source IDs, ACL/purpose and retention lineage;
- revocation immediately blocks future retrieval and task-context inclusion;
- deletion creates an auditable tombstone and a bounded deletion job over all derived stores;
- derived indexes, embeddings, caches, search exports and queued jobs are invalidated or quarantined;
- provider deletion/retention claims are represented according to each provider's actual policy, not assumed;
- backups have explicit expiry/restore rules; a restore must replay tombstones and cannot resurrect deleted access;
- legal hold and retention exceptions are explicit and reviewable;
- deletion receipt reports complete, partial, blocked and unknown destinations separately.

**Candidate work package:** MEMORY-REVOCATION-01 — end-to-end source revocation/deletion propagation and restore non-resurrection tests. Reuse Memory Fabric, ArtifactReceipt, source lineage and storage owners; do not make a new Library.

## 7. Untrusted content and prompt-injection qualification

The architecture already identifies prompt-injection isolation, source trust labels, secret redaction, SSRF/egress controls and least-privilege grants. This must be an executable qualification gate across the actual ingestion-to-action path, not only a written rule.

Treat imported chat messages, web pages, documents, code comments, tool output, transcripts, model output and third-party agent patches as untrusted data unless separately authenticated as an instruction from the authorised user or control plane.

Required tests:
- untrusted source text cannot modify system policy, TaskSpec authority, user grants, budgets or protected paths;
- a document or webpage cannot make a model reveal secrets, call tools, expand scope or execute embedded instructions;
- retrieved content keeps source trust labels and provenance through chunking, summarisation, translation and cross-provider handoff;
- model-generated plans cannot self-approve, self-promote a skill or change permission state;
- prompt injection in a repository issue/README/test fixture cannot bypass the worker sandbox or evaluator;
- malicious provider responses, malformed tool outputs and replayed webhook events fail closed;
- adversarial fixtures remain held out from training/tuning for the same evaluation.

**Disposition:** reuse the Golden Data / Agent Floors security and adversarial-testing owners. Do not build a parallel security framework.

## 8. Prove a repeatable user outcome, not only a technically successful demo

PR #94's first founder-only vertical slice is the right technical gate. It is not product-market-fit evidence. A task may pass tests and still fail to save the user enough time or create enough value to justify the product.

After the founder workflow is reliable, run a small, consented design-partner experiment around one narrow problem, likely repository-to-verified-change:

- record the manual baseline: elapsed time, operator effort, error/rework rate and existing tool/API cost;
- run the same class of tasks through Miniature with a matched acceptance rubric;
- record setup time, successful completion rate, review time, recovery, full cost and user satisfaction;
- observe whether the customer returns and chooses to use it again without founder prompting;
- capture objections, missing integrations, trust concerns and support burden;
- test willingness to pay or BYOK/hosted preferences without assuming demand from positive feedback alone.

Do not count downloads, generated tokens, agent count, GitHub stars or a successful founder demo as customer value. Do not start broad marketing before the workflow and claims are evidenced.

**Candidate work package:** DESIGN-PARTNER-01 — one repeatable customer workflow with baseline, outcome receipt and post-pilot interview. This is a product experiment, not necessarily a code PR.

## 9. Token and inference optimisation: support the outcome, do not lead it blindly

Token efficiency remains important, but it belongs inside the verified-outcome scorecard and should be measured on a frozen workload.

Recommended sequence:
1. Establish a real end-to-end accepted-task baseline, including failed attempts and human review.
2. Record actual provider-reported usage when available, local tokenizer counts when applicable, estimated usage only as estimates, and unknown usage as unknown.
3. Reconcile Scaling #27's atomic reservation contract with Miniature #89's hierarchical budgets and #94's EventStore; retain one canonical authority.
4. Compare deterministic CPU/RepoIntel, local AMD inference, low-cost API and frontier models on matched tasks and held-out examples.
5. Optimize task-aware routing only when quality, latency, reliability and privacy remain acceptable.
6. Add exact request coalescing first; add semantic caching only after evidence of repetition and a safe permission/freshness model.
7. Include retries, failed work, rework, GPU warmup, storage, egress and human-review time in total cost.

A provider route that is 30% cheaper but produces a materially lower acceptance rate can be more expensive overall. A cache hit that crosses an ACL boundary or serves a stale market fact is a failure, not a saving.

## 10. Recommended direction and priority

| Priority | Direction | Status / owner | Why this order |
|---|---|---|---|
| P0 | Finish existing atomic claims, path/interface reservations, generation fencing, event/projection consistency, durable checkpoints, STOP and real sandbox | Already documented in PR #94 and Architecture Gap Audit; reuse RES-01/02, STATE-01, STOP-01, PAR-01 and related owners | Prevents duplicate work, stale agents, corrupted state and false completion |
| P0 | One real founder mission end to end with one worker and independent evaluator | Already defined in PR #94 sections 9.4–9.5 and 10.7 | Converts architecture into a verified usable product path |
| P1 | Qualify the Studious #723 → Miniature #16 producer/consumer pair against exact SHAs and schemas | Existing PR chain; add only missing compatibility tests | Makes the two-repository architecture a real integration rather than parallel specifications |
| P1 | Operator Attention / Decision Inbox | New candidate OPERATOR-ATTENTION-01; reuse EventStore, NextActionCandidate and Agent Floor | Prevents human review and approval load becoming the scaling bottleneck |
| P1 | External side-effect reconciliation tests | Qualification of existing Function/Skill and DecisionReceipt contracts; not a new transaction engine by default | Prevents duplicate or uncertain externally visible actions |
| P1 | Prompt-injection and authority-boundary runtime campaign | Reuse existing Golden Data / Agent Floors security owners | Protects tools and private data from hostile imported content |
| P2 | Memory revocation/deletion propagation and restore non-resurrection | New candidate MEMORY-REVOCATION-01; reuse canonical Memory Fabric | Makes personal-data capture and long-term memory trustworthy |
| P2 | One design-partner outcome experiment | New candidate DESIGN-PARTNER-01; after founder vertical slice | Tests repeatable value and willingness to return/pay |
| P2 | Shared usage accounting, task-aware routing and cache | Existing Scaling #27/#28/#29 plus Miniature usage owners; reconcile before coding | Reduces total lifecycle cost after a correctness baseline exists |
| P3 | Broad media, wearables, marketplace, multi-tenant scale and large GPU federation | Existing roadmap; gated | Expands surface area before the core workflow is qualified |

## 11. What not to build now

- No new global scheduler, memory database, repository graph, MCP server, generic provider router, approval engine or semantic cache without a demonstrated owner gap.
- No large multi-agent fan-out before P0 claim/fencing/STOP/sandbox and two-worker tests pass.
- No multi-tenant SaaS launch before tenant isolation, deletion, billing, support and incident response are qualified.
- No broad scraping or unrestricted PC automation; app/source/device permissions remain explicit and revocable.
- No marketplace claims, transferable subscription-token pool, guaranteed unlimited inference or model-equivalence claims.
- No new feature PR solely because a capability is interesting. Every candidate must identify user outcome, canonical owner, evidence gap, dependency, acceptance test and rollback.

## 12. Decision

The highest-leverage direction is **verified end-to-end execution plus human-attention control**, not token minimisation.

For immediate engineering, finish the known Miniature P0 control-plane work and prove one real task through a real worker, independent evaluator, artifact receipt, STOP and restart. In parallel, qualify the exact Studious-to-Miniature context-capsule pair. The first genuinely new product-control candidate is the Operator Attention / Decision Inbox, because a large swarm that overwhelms its human supervisor is not a scalable product.

Treat token usage, routing and cache as measurable subsystems in this outcome loop. Optimise them after the workflow has a trustworthy quality and recovery baseline. Then run one design-partner experiment before expanding into a universal marketplace.


## Addendum — MI300X inference optimisation is a parallel technical campaign (2026-12-09)

The outcome-first product priority does **not** mean we should postpone inference optimisation. It means the 30M/hour objective is a concrete technical programme inside the Inference Factory, not a substitute for accepted user outcomes. Future swarms should run this campaign in parallel with Command Center, LAYA, worker and evaluator work, using the existing INF-094..INF-100 owners rather than creating duplicate work packages.

The campaign contract, metric separation, reuse map across Miniature/Studious, parallel work lanes, one-GPU experiment isolation, browser-tab boundary and one-versus-two-MI300X decision are documented in [ONE_MI300X_30M_CODING_INFERENCE_OPTIMIZATION_CAMPAIGN_2026-12-09.md](docs/mission/ONE_MI300X_30M_CODING_INFERENCE_OPTIMIZATION_CAMPAIGN_2026-12-09.md). The primary 30M counter is delivered coding-task completion output on one physical MI300X; raw generated output, code-artifact tokens and accepted coding goodput remain separate. No GPU run or spend is implied.


## Addendum — 100M/hour stretch goal and fast-first paired-observer quality loop (2026-12-09)

The new inference stretch target is **100M delivered output tokens/hour on one pinned physical MI300X** (27,777.78 delivered output tokens/s). The prior 30M/hour target is retained as Stage 1. This is an unqualified target, not a claimed hardware result.

Use [ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md](ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md) as the current experiment charter. It records 130 distinct software/runtime candidates, model fit and ROCm corrections, the Top-20 experiment order, explicit measurement gates, and the reuse map for Miniature INF-094..INF-100 and the existing Studious RepoIntel/event/diagnostic PR owners.

The accepted quality pattern is **fast planner/scout → isolated primary implementer → two asymmetric, evidence-constrained observers → conflict-triggered arbiter → bounded fix loop → independent sealed evaluator → immutable artifact/evaluation/usage receipt**. Observers review diffs and source/test evidence, not the entire prior chat by default. They consume real compute; they are not free output acceleration. Speculative decoding is a distinct token-level runtime technique and must be benchmarked separately. No majority vote replaces tests or independent evaluation.

Cautionary evidence corrections:
- 100M/hour requires 27,777.78 delivered output tokens/s; a small-model batched decode benchmark cannot be presented as a frontier coding-model result.
- DeepSeek V4.1 Flash is documented as 552B total with 8–16B active; the current vLLM MI300X recipe uses TP4/offload and notes TP2 fails the tested KV fit. It is not a one-card candidate merely because active parameters are low.
- Inkling 2 Mini is an open-weight, 26.4B total / 3.4B active looped MoE with a published ~20GB artifact, but its native NVFP4/MXFP8 representation does not itself prove a supported, correct or fast ROCm/gfx942 deployment.
- No claimed multiplier may be stacked from isolated AITER, batching, KV, quantization or speculative-decoding reports. Only matched end-to-end receipts establish combined gains.
