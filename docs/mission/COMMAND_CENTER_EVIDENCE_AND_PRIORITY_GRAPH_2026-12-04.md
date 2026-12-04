# Command Center Priority, Evidence Graph and Review Bundle

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature  
**Status:** Required control-plane contract

## 1. One graph from user aim to verified result

Every user-visible objective and every code change must be traceable through this graph:

AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION

Attach source records to the appropriate nodes:

SOURCE → CONVERSATION → MESSAGE → ARTIFACT → TOPIC / IDEA / DECISION

Repository identity is immutable per version:

REPOSITORY + COMMIT_SHA + PATH + QUALIFIED_SYMBOL + SIGNATURE → FUNC_VERSION

A semantic topic or idea can have aliases and relations. It is never a substitute for a function's exact code identity.

## 2. Stable records and links

Every node should include:
- stable ID and schema version;
- canonical owner and current state;
- created/updated timestamp with source precision;
- exact parent/source IDs and content hashes;
- related repo/commit/path/symbol where applicable;
- ACL/tenant scope and provenance;
- dependencies and blocking reason;
- last successful action and evaluation evidence;
- next suggested task and explicit acceptance criteria.

Relations are typed rather than plain text links: DERIVED_FROM, MENTIONS, SAME_IDEA_AS, RELATED_TO, EVOLVES_FROM, REVIVES, CONFLICTS_WITH, SUPERSEDES, IMPLEMENTS, CALLS, TESTED_BY, BLOCKED_BY, RUN_AS, PRODUCED, EVALUATED_BY.

## 3. Topic and function prioritisation

Priority is calculated by a deterministic, inspectable projection. A language model may suggest input ratings; it may not override policy gates or secretly set the final priority.

Initial scoring dimensions (weights configurable and versioned):
- goal impact;
- critical-path/blocker leverage;
- reuse across functions and projects;
- evidence/readiness;
- probability of passing independent evaluation;
- urgency;
- estimated effort and resource cost;
- security and privacy risk;
- file/path contention risk;
- dependency readiness.

The UI must show both score and reasons, not a black-box rank. Hard gates override score:
- permission missing → BLOCKED;
- owner or base SHA unknown → BLOCKED;
- no acceptance test → PLANNING_ONLY;
- destructive or externally visible action without human approval → BLOCKED;
- budget/provider entitlement unknown → no spend-bearing admission;
- source evidence incomplete → PARTIAL/UNKNOWN, not VERIFIED.

## 4. Function lifecycle

For every discovered function or capability, choose one next action:
- REUSE
- VERIFY
- REPAIR
- IMPLEMENT
- OPTIMIZE
- CONNECT
- DORMANT
- DEFER

Every catalogue entry has one of these evidence states:
DOCUMENTED_ONLY, PLANNED, READY, RUNNING, BLOCKED, TESTED, VERIFIED, SIMULATED, UNQUALIFIED, UNKNOWN, ACCEPTED, SUPERSEDED.

A README or UI label is not evidence that a code path works. VERIFIED requires a source symbol, exact SHA, test/runtime evidence and independent receipt appropriate to the claim.

Do not silently delete a function or merge function versions by title/embedding similarity. DORMANT is reversible and retains history.

## 5. Priority bands and first milestones

| Priority | Work area | Required observable outcome |
|---|---|---|
| P0 | Mission API, auth, task/event durability, STOP, lease fencing, audit/security | Authorized task control, duplicate command idempotency, durable restart and stop receipt |
| P0 | W0 repo/PR/system audit and contract freeze | Machine-readable owner map, live SHAs, paths, symbols, tests and dependency map |
| P1 | Real worker loop and integration writer | At least two real overlapping isolated workers, one parent PR integration writer, independent evaluator |
| P1 | Memory and context retrieval | Exact source/topic/function retrieval, provenance, ACL, context completeness and fixed benchmark |
| P1 | Repo/function graph | Clickable repo → function → task → diff → evaluator receipt |
| P1 | Browser Command Center / agent inspector | Real live session, actual events, artifacts, pause/resume/STOP |
| P2 | Remote IDE/workspace | Authenticated isolated workspace, file/terminal/diff/test surface |
| P2 | Inference routing and AMD/NVIDIA adapters | Real node receipts, separate hardware/runtime compatibility, cost and quality accounting |
| P2 | Supabase adapter | Optional Auth/Postgres/Storage/Realtime integration with RLS and tenant-isolation receipts |
| P3 | Media, voice and full history | User-approved capture, unchanged original, transcript/timecodes, completeness receipt |
| P4 | Studious Web3 / flashloan research | Exact-state evidence, simulation and replay; no live financial authority |

Order is dependency-driven. P0 security, STOP and data ownership cannot be outranked by a higher-scoring feature request.

## 6. Event and evidence model

The runtime writes structured events out-of-band:
mission.created, command.accepted, task.created, task.claimed, lease.renewed, worker.started, model.admitted, tool.started, tool.finished, file.read, file.changed, patch.bundle.created, integration.applied, test.started, test.finished, evaluation.accepted, evaluation.rejected, task.paused, task.stopped, artifact.flushed, worker.heartbeat, budget.updated.

Each event includes mission/task/run/agent IDs, exact source/base SHA, timestamp, actor, idempotency key, payload schema, artifact refs and correlation/trace ID. Do not store private keys, provider secrets or model hidden reasoning in event payloads.

The event stream updates the web UI. The UI must not poll an LLM to narrate status or manufacture activity.

## 7. Review Bundle: how ChatGPT and other reviewers inspect the system

Add a user-requested export called ReviewBundle containing:
- mission ID, PR URL, manifest SHA and exact branch/base/head SHAs;
- current task graph and priority reasons;
- machine-readable repository/function owner map;
- selected source/message/topic IDs and hashes;
- context capsule manifest and explicit omissions;
- task/run/session IDs and event timeline;
- changed paths, patch hash and diff;
- exact test commands, exit codes and sanitized logs;
- independent evaluation receipt and unresolved findings;
- benchmark run config and result hashes;
- permissions used, blocked actions and cost/token counters.

Large logs, media and repository snapshots remain in object storage; the bundle carries stable references and signed/expiring access where needed. It excludes secrets, cookies, hidden chain-of-thought and unrelated personal data.

Provide read-only API/MCP methods such as:
- mission.get
- mission.status
- task.search
- task.get
- repo.map
- function.get
- context.search
- context.bundle
- run.trace
- artifact.read
- evaluation.get
- benchmark.compare

Write/launch scopes are separate:
- mission.plan is read-only;
- mission.launch, mission.pause, mission.resume, mission.stop require authenticated actor authorization and policy checks;
- Git writes, external provider spend, deployment, signing and financial actions each require their own explicit scope and human approval.

This is the evidence interface through which ChatGPT, DeepSeek or another authorized assistant can retrieve the exact graph and inspect a small code change without ingesting the entire repository or conversation archive.

## 8. UI presentation

Every topic and function card should answer:
1. What user aim does this support?
2. Why is it this priority?
3. What is implemented versus only documented?
4. Which source files/functions and dependencies prove that status?
5. What was the last attempted action?
6. What result/evaluator receipt did it produce?
7. What is blocked and by whom/what?
8. What is the next smallest verified action?

Selecting a node opens its evidence, not just another text description. The graph must support search, filter by repository/priority/state, chronological history, source links and task action.

