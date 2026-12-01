# Voice AgentOS: Visible Desktop Workspace MVP

**Date:** 2026-12-01  
**State:** proposed product/implementation contract; not an implemented desktop application  
**Owner:** miniature-infrence (execution, agent orchestration, provider routing, local desktop runner)  
**Context owner:** BobIvans/studious-pancake (RepoIntel, exact-SHA repository context and context packs)  
**Stack:** follow PR #10 → #11 → #12; this document is stacked on PR #12.

## 1. User problem and product promise

ChatGPT Free Voice can provide a spoken conversation without exposing a useful live execution workspace. This project must not claim to modify or embed controls into ChatGPT's proprietary Voice UI. Build a separate Windows-first desktop application that accepts explicit voice commands and displays what the system understood, planned, started, completed, blocked, or needs approved.

The first release is a **visible task cockpit**, not a general-purpose autonomous computer operator. The user must be able to use keyboard/mouse as well as voice. Speech recognition is an input method; it is not authorization.

### MVP success condition

A user speaks: "Inspect miniature-infrence, identify the first safe implementation task, prepare a draft PR, run its offline checks, and show me the result."

The app displays a persistent task card and event timeline, creates a bounded plan, asks for approval before consequential actions, dispatches an isolated worker, shows actual evidence and cost, and returns a reviewable GitHub PR link. A task is never shown as completed merely because an agent said it was done.

## 2. First user-visible screen

The main workspace has five persistent regions:

1. **Voice / command composer** — push-to-talk by default, visible transcript preview, edit-before-submit, stop/cancel control and source indicator.
2. **Task board** — Requested → Context retrieval → Planned → Approval required → Running → Verifying → Reviewable → Completed / Blocked / Cancelled.
3. **Live event stream** — timestamped events with agent, task ID, action, status, artifact reference and elapsed time. Distinguish planned, attempted and confirmed actions.
4. **Evidence and artifacts** — diff, tests, logs, PR URL, benchmark receipt, source-SHA and generated documents. Redact secrets and private content.
5. **Budget / model panel** — provider/model, input/output tokens, queue time, latency, estimated and billed cost, quota remaining where provider supplies it, and task-level spend cap.

The UI must work when no microphone, screen capture, provider or cloud connection is available. Show explicit disconnected/permission-denied states rather than an empty panel. Persist task state locally so a refresh/restart does not erase the activity history.

## 3. Minimal architecture and ownership

- **Desktop shell:** Windows-first; choose a small existing UI stack after repository audit. Do not introduce a second orchestration engine.
- **Voice adapter:** local or explicitly selected ASR provider; show transcript and let user correct it before task submission. Keep audio ephemeral by default; saving a recording requires a separate opt-in.
- **Task API:** use the existing goal/task DAG, durable ledger, leases/fencing, ChangeIntent, Budget Governor, Safety Supervisor and evaluator. The UI is a client, not a second source of truth.
- **Repo context:** call Studious Pancake RepoIntel through a thin adapter. Pin repository URL, commit SHA, context-pack ID/hash and retrieval timestamp. Do not build a competing symbol graph or memory database here.
- **Worker adapters:** Google AI Studio/Gemini, OpenAI-compatible endpoints, local OpenCode/Codex/other installed CLIs and a self-hosted inference endpoint are replaceable adapters. Never assume account credits, quotas or access from a model label.
- **Inference plane:** keep model routing separate from task scheduling. A task may use a small planner, a stronger implementation/review model and deterministic tests, subject to quality gates and budget.
- **Event transport:** use the existing durable event/outbox design. WebSocket/SSE is a presentation transport, not the canonical ledger.

## 4. Consent and computer-use safety

Use explicit capability grants, scoped to one task and one duration. Default-deny microphone recording persistence, screen capture, clipboard access, filesystem writes, browser sessions, email/messages, purchases, payments, account changes, deployment, signing and transaction submission.

Before a worker acts, display: requested operation, target application/path/site, data leaving the device, permission scope, expected side effects, budget and rollback. Require a fresh user approval for destructive actions, external publication, money movement, account/security changes, deployment, purchases or sending communications. Conversational "yes" outside the active approval flow is not a substitute for a required native approval.

Provide a physical/visible stop control, kill switch, task cancellation, audit log and revocation. Isolate workers in disposable worktrees/sandboxes; validate actual diffs against ChangeIntent; one integration writer; independent evaluator. Never let voice transcription, an LLM plan or a retrieved document override policy.

## 5. Provider economics and model-quality routing

The objective is **quality-adjusted useful work per euro**, not raw tokens/hour. Model aliases are configuration labels, not proof of a public model, available quota or measured capability.

Evaluate Google AI Studio/Gemini, OpenAI-compatible providers, local models and the proposed "Inkling-2-Mini" target using a frozen task suite. The 30-million-tokens/hour figure is an unverified aggregate throughput hypothesis, not a current benchmark or an SLA. Measure:
- accepted tasks per hour and verified useful output tokens/hour;
- output TPS and total TPS separately;
- pass rate on hidden tests, review defect rate and regression rate;
- time-to-first-token, p50/p95 latency, queue time and retry rate;
- cost per accepted task and cost per verified useful output;
- concurrency, context size, cache hit rate, failure/recovery and GPU utilization.

Do not equate an unverified "Sonnet 5.5-level" comparison with a measured result. Compare model versions on the same tasks, prompts, tool permissions, context and evaluator. Route hard/security-sensitive tasks to a stronger model or human review; route deterministic/simple tasks to cheaper models only after quality thresholds pass.

Commercial pricing must be based on a transparent service unit (completed, evaluated task; managed workflow; or reserved capacity), support and reliability—not merely marking up tokens. Publish fair-use, latency, privacy, data retention and model-subprocessor terms. Do not promise a higher intelligence level or guaranteed output unless measured and contractually supportable.

## 6. Delivery slices

### Slice A — visible, read-only cockpit
- Render voice command transcript, task lifecycle, event stream, provider status and artifacts.
- Replay synthetic/offline event fixtures and restart recovery.
- No microphone persistence, PC control, paid inference or external writes.

### Slice B — approved repo worker
- Read-only RepoIntel context retrieval with exact SHA.
- Plan and ChangeIntent preview.
- User-approved isolated worktree, patch, tests and draft PR.
- Independent evaluator and budget cap.

### Slice C — scoped desktop actions
- Add allow-listed filesystem/browser/editor operations one at a time.
- Preview exact action and target; approval for side effects.
- Cancellation, audit, replay and recovery tests.

### Slice D — multi-provider inference and service economics
- Add provider adapters only after credentials/quotas are explicitly configured.
- Benchmark quality and cost on the frozen suite.
- Add customer tenancy, quotas, billing and privacy controls only after security review.

## 7. Funding evidence package

Use this MVP as a potential R&D work package for a Latvian/EU innovation application only after confirming the programme's current eligibility and the applicant's status. A voucher is not unrestricted cash or a general GPU allowance. Separate eligible external R&D deliverables from internal salaries, cloud credits, hardware, subscriptions and operating expenses; ask LIAA/provider to confirm each line before committing.

Evidence to collect: dated architecture baseline, prototype acceptance criteria, research questions, supplier scope/quotes, test protocol, reproducible benchmark receipts, IP ownership, data-protection assessment, SME/eligibility documents and a costed work plan. Do not state that a grant or voucher has been awarded.

## 8. Explicitly deferred research

- Non-invasive brain-computer interfaces, sleep/headwear/glasses/headphone sensing and intent inference: research-only; no medical, mind-reading or sleep-improvement claim. Require evidence, consent, privacy and device safety review.
- "Zero EMF" claims: do not promise zero electromagnetic exposure. Any radio/wireless reduction goal needs measurable device-specific exposure testing and must not replace medical advice.
- Hair/water/filter/wellness commerce, CBD, medicines, "smart drugs", pharmacy fulfilment and health claims are separate products/workstreams. No controlled/recreational drug sales, medical diagnosis or unsafe health recommendations are part of this desktop-agent MVP. Any future EU commerce requires product, advertising, pharmacy, consumer, GDPR and claims compliance review.
- Autonomous ads and marketing: draft-only by default; no publishing, targeting, spend or customer-data processing without explicit authorization and compliance controls.

## 9. Acceptance gates

- UI never renders a blank state for missing services; it renders a meaningful offline/error state.
- Every event has durable task/run identity, timestamp, actor, state and artifact/evidence reference.
- Planned/attempted/confirmed/failed/cancelled are distinct.
- Transcript can be edited before submission; audio is not retained by default.
- No PC side effect occurs without a task-scoped grant; high-impact actions require approval.
- Task cancellation and emergency stop are tested.
- Restart/replay reproduces task state without duplicate side effects.
- Provider budget limits are enforced before dispatch and on retries.
- Repo context is bound to exact commit SHA and sourced from Studious RepoIntel.
- PR completion requires actual diff inspection, deterministic tests and independent evaluation.
- Benchmark claims include reproducible environment, model revision, quality and cost; no unsupported 30M/hour or "Sonnet-level" claim.

## 10. Non-goals

This PR does not implement a desktop app, modify ChatGPT UI, access either ChatGPT account's private memory, record the user's screen/audio, enable unrestricted PC control, buy GPU capacity, activate paid providers, deploy a service, or claim grant eligibility. It defines the smallest safe product contract for subsequent implementation.
