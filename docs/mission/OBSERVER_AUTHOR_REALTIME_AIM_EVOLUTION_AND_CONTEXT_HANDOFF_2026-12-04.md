# Observer-Author Evolution, Real-Time Evidence Relay and Open-World Aim Iteration

**Mission:** CC-MASTER-2026-12-04  
**Canonical PR:** BobIvans/miniature-infrence#94  
**Status:** future implementation contract; no new runtime capability is implied  
**Primary reasoner:** Inkling 2 Mini  
**Capability target:** Sonnet 5.5-class performance on the project's own agentic coding, repository, browser-research and long-horizon evaluation suite; this is a qualification target, not model identity or a universal parity claim.

## 1. Purpose and non-duplication rule

The swarm must be able to notice something important, preserve it immediately, explain why it matters, propose an expansion of the current aim, and—when authorized—turn that observation into implementation work without waiting for the whole mission to finish.

An observer must therefore be able to do more than watch. It may:
- write a durable observation while it is watching;
- keep a private draft and decide to share it later;
- publish a source-linked hypothesis or TaskProposal to the mission supervisor;
- request a new child task or an AimRevisionProposal while the mission is running;
- take a separately authorized child task, work in its own isolated workspace and return a Patch Bundle;
- continue observing after handing off implementation.

This is an extension of M1-009, the canonical EventStore, Agent Floor, Mission DAG, Assistant Context Relay and single-writer integration architecture. It must not create another event ledger, source Library, scheduler, task graph, consent registry, budget authority, model router or integration writer.

The mission is open-world across its lifetime: new evidence may reveal missing fundamentals, a new dependency, a better architecture or a higher-level requirement. Logical task count and DAG depth are not capped by an arbitrary lifetime number. Actual concurrent execution is bounded by authorized compute, worker slots, provider quotas, evaluator/integrator capacity, per-task budget and STOP. Each execution attempt remains finite and checkpointable.

## 2. Observer modes: observe, write, share, author

Do not collapse observation, publication and implementation into one permission.

| Mode | Capability | Default |
|---|---|---|
| OBSERVE | Read only authorized sources and event streams; append structured observations to the observer's private work area | Allowed only under a valid source grant |
| DRAFT | Write notes, evidence maps, hypotheses, alternative designs, TaskProposals and AimRevisionProposals; preserve them without publishing | Allowed when note creation is within the grant |
| SHARE | Submit a selected draft or evidence bundle to a named audience with a precise source/artifact allowlist | Explicit approval or an exact pre-authorized policy |
| AUTHOR | Claim an approved child TaskSpec, acquire path/interface/resource leases and write code or other artifacts in an isolated worktree | Separate task admission and capability grant |
| HANDOFF | Return a bounded, source-linked summary, patch or checkpoint to the coordinator/evaluator | Allowed for the task's authorized destination |
| INTEGRATE | Modify the canonical parent branch or approve a patch | Reserved to M1-000 / the sole integration writer |
| EVALUATE | Independently judge the author's output and promotion evidence | Reserved to an independent evaluator; author cannot self-approve |

### 2.1 Write now, share later

An observer must be able to save a finding without making it visible to every agent or every connected service.

Each draft has:
- a stable draft ID and content hash;
- owner/tenant and author identity;
- visibility: OWNER_PRIVATE, NAMED_SUPERVISORS or APPROVED_TASK_TEAM;
- exact source/event/artifact references and their permission snapshots;
- purpose, classification, retention and expiry;
- status: DRAFT, READY_FOR_REVIEW, SHARE_REQUESTED, SHARED, WITHDRAWN or SUPERSEDED;
- a version history; revisions never overwrite the prior observation.

OWNER_PRIVATE is the safe default. A private draft is not silently copied into shared prompts, vector indexes, training data, partner capsules or external model requests. The author may explicitly request a later share. A share operation checks the current source grants again; an old permission snapshot is evidence of what was allowed at capture time, not a way to bypass a later revocation.

When the draft is shared, the system records the exact audience, approved fields and attached source references. Sharing a summary does not grant access to the underlying private source. If a recipient needs a source, request a separate source-level grant.

### 2.2 Observe-to-author transition

Recommended state flow:

OBSERVED → CAPTURED → ENRICHED → EVIDENCE_CHECKED → DRAFTED → REVIEWABLE → APPROVED or REJECTED or DEFERRED → TASK_CREATED → CLAIMED → IMPLEMENTED → INDEPENDENTLY_EVALUATED → ACCEPTED or REWORK or ROLLED_BACK.

An observation may remain useful without becoming a task. A reviewer may request more evidence, merge duplicate references, reject the hypothesis, defer it or create one or more bounded child tasks.

The same agent may observe and then author a child task, but the transition requires:
1. A TaskProposal with a falsifiable problem statement and exact supporting evidence.
2. A TaskSpec with owner, dependencies, owned paths/symbols, interfaces, success/failure criteria, tests, budget, risk tier, non-goals and rollback.
3. A separate admission decision and path/interface/resource leases.
4. An isolated worktree and immutable Patch Bundle.
5. Independent evaluation by an agent that did not author the patch.
6. Serialized application by the single integration writer.

The observer-author cannot edit the parent PR branch, approve its own result, widen its source grant, increase its budget or bypass STOP. If the host lacks real subagents or isolated worktrees, it must report sequential execution rather than fabricate parallel agents.

## 3. Aim identity and live architecture growth

An AimSpec is versioned, not silently rewritten. Store the original user goal and each accepted revision as an immutable record.

A discovered requirement that changes the scope becomes an AimRevisionProposal, not an unreviewed mutation. It includes:
- parent AimSpec ID and revision;
- concise user-value hypothesis and source-linked observations;
- what changed: new constraint, missing capability, dependency, failure mode or higher-level objective;
- alternatives considered, including keeping the original scope;
- expected benefit, cost, resource requirements, risks and privacy/security impact;
- affected functions, interfaces, tasks, repositories and owners;
- measurable acceptance criteria and rollback/supersession condition;
- proposed reviewer and required human approval tier.

The graph may add topics, functions, tasks and dependencies at any lifetime point. The DAG validator must still reject cycles, missing dependencies, invalid ownership, unbounded individual attempts and dependencies that violate declared wave/phase rules. A new task may be proposed outside the current wave and assigned a new grouping wave only after its prerequisites and owner are explicit.

Use this distinction:
- **Aim expansion:** a new version of the intended outcome or constraints.
- **Task expansion:** a new bounded piece of work required by the accepted aim.
- **Attempt continuation:** checkpoint and resume of the same logical task under a new finite attempt/budget receipt.
- **Architecture proposal:** a candidate change to shared fundamentals, interfaces or control-plane ownership; requires a Type-2 challenge review and DecisionReceipt.

Similarity to an existing task is not sufficient to merge it. Exact IDs, source hashes and dependency semantics come first. The model may suggest a relationship; the canonical graph decides only through a recorded, reviewable operation.

## 4. Canonical observation envelope: never lose what an agent saw

All floors and observers emit a typed event envelope into the existing EventStore. Large content is stored as a private content-addressed artifact; the event carries its reference, hash and access metadata.

Minimum envelope fields:
- schema version, event ID, event type and idempotency key;
- tenant, mission, AimSpec revision, task, logical run, attempt, session and agent IDs where applicable;
- actor type/ID, floor/provider/connector ID and exact connector/model/agent version;
- source IDs, parent event IDs, repository SHA/path/symbol, external session ID where lawfully available;
- occurred-at, observed-at, source cursor/checkpoint and per-source sequence;
- payload kind, artifact ID, SHA-256, byte length, MIME/format and original language;
- permission/grant/policy-version references, purpose, audience, classification and retention;
- source trust, completeness, freshness, evidence-quality state and separate use-eligibility state;
- links to TaskProposal, AimRevisionProposal, DecisionReceipt, ArtifactReceipt and EvaluationReceipt when they exist.

Never treat an agent's wall clock as the only ordering authority. Preserve source sequence/cursors and monotonic local ordering where available. Do not infer missing events from gaps. Report incomplete coverage, unavailable provider history, unsupported formats and unverified liveness explicitly.

### 4.1 Data families to observe and classify

| Family | Observe and preserve | Do not silently collect |
|---|---|---|
| User aim and feedback | Original message/export, aim revisions, explicit corrections, approvals, rejections and preferences | Hidden profile inference or unrelated private history |
| Chat and AI sessions | Provider/session identity, message IDs/order where available, user-visible messages, citations, visible tool receipts and export coverage | Hidden chain-of-thought, private activations or inaccessible account data |
| Repository and coding | Exact repo/commit, changed paths, diff hash, tests, CI receipts, errors, dependency and worktree state | Unrelated private repositories or secrets |
| Internet and research | URL, publisher, retrieval time, source hash, licence/terms snapshot, extracted evidence and citation links | Cookie-based access or bypass of site/provider restrictions |
| Apps and APIs | Connector ID, OAuth/API scopes, source cursor, request/response receipt, quota and error | Broader account data than the approved scope |
| Browser/UI | Authorized page/session, accessibility/DOM projection, screenshot/trace, action metadata and independent backend outcome | Passwords, hidden form values, clipboard or arbitrary keystrokes |
| Agent lifecycle | Dispatch, claim, lease/fencing generation, heartbeat, tool start/end, checkpoint, stop, artifact and terminal events | Full private prompts or hidden reasoning traces |
| Model execution | Provider/model revision, route, request ID, latency, queue state, actual usage counters and error receipts | Fabricated token counters or inferred usage |
| Compute and resources | Node fingerprint, CPU, host RAM, GPU HBM/compute, NPU, storage, IOPS, network, power, temperature, sensor age and measured capacity | Assumed cross-node shared memory or unsupported sensors |
| Evaluation and outcomes | Test reports, benchmark/harness revisions, reviewer, adjudication, acceptance/rejection and regression receipts | Self-reported success without independent evidence |
| Consent and governance | Grant, purpose, policy version, scope, expiry, withdrawal, deletion/exclusion and audit receipts | Treating one purpose's consent as consent for another |
| Finance and partner exchange | Explicit resource offers, rate cards, usage, credits, settlement and disputes | Mixing billing data into training or partner matching without permission |

The format registry must preserve original bytes and label unsupported formats as opaque/quarantined until a sandboxed parser is qualified. A parser-derived transcript, translation, summary, embedding, chunk or screenshot is a new artifact with parent lineage; it never replaces the source.

### 4.2 Replay, cursors and duplicate safety

For each source connector, persist a source-specific cursor and last committed event watermark. Ingest is idempotent by stable source identity plus content/version hash. Reconnect must resume from the last committed cursor and report any provider-side retention gap.

A consumer receives:
1. a consistent snapshot at cursor C;
2. ordered events strictly after C;
3. a new watermark only after the projection and cursor commit atomically;
4. an acknowledgement/claim receipt recording which consumer picked up and applied each context item.

Exact duplicate identity can be suppressed idempotently. Near-duplicates remain separate records with a duplicate-resolution proposal; do not automatically merge different messages, authors, decisions or user sources because their embeddings look similar.

Large artifacts are not placed into every event, prompt or chat. Events reference immutable object IDs and hash/length metadata. The Inspector fetches content only after ACL and purpose checks.

## 5. How a new ChatGPT supervisor chat receives swarm context

The operator should not paste thousands of raw agent messages into a new conversation. Use the existing Assistant Context Relay and the copy-ready prompt:
- docs/mission/CHATGPT_LIVE_SWARM_SUPERVISOR_HANDOFF_PROMPT_2026-12-04.md
- schemas/assistant_context_item.schema.json
- schemas/assistant_context_claim_receipt.schema.json

The new supervisor receives a compact, lossless handoff containing:
- canonical repository, PR number, exact current HEAD and manifest SHA;
- mission ID and current AimSpec revision;
- EventStore snapshot cursor and delta start/end cursor;
- active, queued, stale and stopped agent/task states with evidence freshness;
- source IDs and coverage gaps;
- open TaskProposals and AimRevisionProposals;
- in-flight work, leases/fencing tokens and owned paths;
- Patch Bundle, artifact, test, evaluation and DecisionReceipt references;
- blockers, pending approvals, STOP/revocation state, remaining budgets and exact next action;
- unclaimed high-signal ContextItem IDs and claim generations.

The receiving ChatGPT session must distinguish PICKED_UP from APPLIED. PICKED_UP means the item entered the new session's context; APPLIED means the session used it in a cited conclusion, decision or task. Do not mark an item applied merely because it was included in a prompt. A supervisor must acknowledge the cursor it consumed and request only the subsequent delta on the next handoff.

Until the authenticated Mission API/SSE or supported connector is deployed, a new ChatGPT tab can inspect explicit GitHub evidence and user-transferred text/files only. It cannot observe hidden live sessions, read private consumer ChatGPT history, poll the EventStore or claim real-time supervision. The handoff prompt is a procedure, not proof of a live connection.

### 5.1 Supervisor view and truthful state

Each Agent Card should show mission/task/run/attempt/session IDs, actor/provider, mode, exact source/build revision, owned paths, current lease generation, event cursor, last heartbeat age, last independently observed process evidence, latest action, outputs and evaluation, budget/usage evidence, blockers and next action.

Use explicit states:
- PLANNED / QUEUED: admitted to the ledger but not executing.
- CLAIMED: a valid lease exists; this is not proof of a process.
- RUNNING: fresh heartbeat and matching run/session evidence exist.
- LIVE_CONFIRMED: an independent host observer confirms the process/session.
- STALE / UNKNOWN: evidence is too old or incomplete.
- BLOCKED / STOP_REQUESTED / STOPPED / SUCCEEDED / FAILED: terminal or gated states with a receipt.

Dispatch, a lease row, a chat message or a generated progress claim alone must never create RUNNING or LIVE_CONFIRMED. Aggregate views must report known counts, unknown counts, freshness window and source cursor. Token rates use actual unique provider/engine receipts and an explicit time-window formula; do not equate parallel chat tabs or agent cards with concurrent model generations.

## 6. Golden Data: label quality and usage rights are different axes

Keep the existing source-to-dataset eligibility gate authoritative. Every example has at least two independent classifications:

**Evidence/label quality**
- GOLD: independently adjudicated, reproducible and complete enough for the declared benchmark.
- SILVER: useful but partly uncertain, weakly labelled or model-assisted.
- CHALLENGE: adversarial, boundary, counterexample or held-out evaluation item.
- EXCLUDED: secret, sensitive, corrupt, untrusted, conflicting, withdrawn or otherwise unusable.
- UNKNOWN/QUARANTINED: evidence or rights need investigation.

**Use eligibility**
- RETRIEVAL_ONLY;
- EVALUATION_ONLY;
- TRAINING_APPROVED;
- PUBLIC_LICENSE_VERIFIED;
- BLOCKED_UNKNOWN_RIGHTS;
- EXCLUDED_SECRET_OR_SENSITIVE;
- WITHDRAWN_OR_SUPERSEDED.

GOLD never implies TRAINING_APPROVED. Retrieval permission, evaluation permission, compute contribution, app connection, screen capture, repository access and partner discovery are not training permission.

Every GoldenExample must link to the original source IDs/hashes, source tenant/owner, source and derived artifact lineage, immutable TaskSpec, expected outcome, exact agent/model/provider/runtime/tool-policy versions, tool and test receipts, ArtifactReceipt, independent EvaluationReceipt, label method/reviewer/adjudication, benchmark and dataset version/split, rights/purpose/consent/retention, secret/sensitivity scan and withdrawal/exclusion propagation status.

Use source-, user-, repository-, provider- and time-aware splits where appropriate. Challenge and held-out examples must not leak into training for the benchmark they qualify. Preserve negative results and label disagreement. A withdrawal creates an auditable exclusion task for source derivatives, chunks, indexes, caches, datasets and future experiments; never promise instant unlearning from an already trained checkpoint unless it is actually supported and tested.

### 6.1 What to improve and how to prove it

Use independently evaluated examples to improve:
- aim identification and correction handling;
- source identity, completeness and retrieval with ACL correctness;
- missing requirement/dependency discovery;
- task decomposition and next-action selection;
- tool choice, retry discipline and recovery;
- patch correctness and test/CI reliability;
- browser/UI task completion verified by backend state;
- uncertainty calibration and appropriate abstention;
- context/handoff completeness and time to resume;
- memory/RAM/GPU placement, latency and resource efficiency;
- privacy, security, consent and prompt-injection resistance.

For every SoTA or internal experiment, pin source/publisher, publication date and actual test date, model exact revision, tokenizer, prompt/harness, benchmark and split, metric definition, hardware/runtime, sample size, score/variance, licence and reproduction status. Freeze a baseline, change one variable where possible, run the same held-out tasks and budget, obtain an independent EvaluationReceipt, and promote or roll back with a DecisionReceipt. More tokens, more agents, more examples or a better training score are not sufficient evidence of improved intelligence.

Do not collect or train on hidden chain-of-thought. Retain source-grounded summaries, visible observations, hypotheses, approved plans, tool receipts, concise decision rationale, code artifacts and independent evaluation outcomes.

## 7. Interactive external Floors and trust boundaries

W3-11 must normalize Internet, official app/API/OAuth, repository/coding-agent, external AI session, supported ChatGPT App/MCP and separately authorized user-mediated UI interactions into the common FloorSession/EventEnvelope contract.

Every external floor identifies:
- provider and access mode: OFFICIAL_API, LOCAL_RUNTIME, OAUTH_TOOL, SUPPORTED_AGENT_PROTOCOL or USER_MEDIATED_UI;
- tenant/connection owner, exact grant, scope, expiry and revocation;
- external session/thread/run identity where lawfully exposed;
- connector, model and protocol revisions;
- source cursor, artifacts, visible messages, citations, tool receipts and usage/error receipts;
- permitted read/write actions, budgets, policy and human-approval requirements.

External model output is untrusted input. Provider text, web content, code comments and documents cannot override TaskSpec, budgets, source rights or user approval. Consumer chat UIs are not automatically APIs. Use official supported interfaces or deliberate user-mediated exports; do not extract cookies, private identifiers or inaccessible histories.

An external agent may research, observe, draft a proposal or return a patch. Miniature remains the only authority for task admission, grants, budget, leases, STOP/revoke, canonical source identity, integration and independent evaluation.

## 8. Partner discovery as a separate, reciprocal loop

Partner search is disabled until each participant separately opts in and selects projects/fields for a CollaborationCapsule. The matching graph is:

NEED → CAPABILITY → VERIFIED_EVIDENCE → COMPATIBLE_CONSTRAINTS → POSSIBLE_JOINT_PILOT.

Similarity alone is insufficient. Every match explanation must show which owner-approved capsule fields support the need, capability, evidence and pilot hypothesis.

One party may approve one one-page pitch addressed to one recipient. The recipient may decline without exposing their library or receiving repeated follow-up. If interested, the recipient authors and independently approves their own reciprocal pitch. Only after both sides review the two approved pitches can they record mutual interest; specific repository, document, task, app or resource access still needs separate per-source/per-action grants from both owners.

The sent pitch is already disclosed and cannot be guaranteed erased from recipient copies. Decline/expiry stops further disclosure and automated contact. Matching must prevent tenant enumeration, timing leakage, score leakage and sensitive-trait inference.

A 50% discount is a scenario to investigate, not a promise. It requires a named funded service, transparent price basis, maximum subsidy/credit, expiry, eligibility, actual usage metering, settlement and dispute path. Shared engineering, verified compute credits, sponsorship or approved resource efficiency may support a real offer. Library disclosure, training rights, computer access and hardware contribution are never mandatory payment for ordinary partner discovery.

## 9. Ownership and implementation mapping

Do not add duplicate task IDs for requirements already covered by the parent mission. Extend these owners' TaskSpecs and acceptance suites:

| Owner | Implementation responsibility |
|---|---|
| M1-009 | Observation authoring, evidence capture, private drafts, dynamic proposals, resource/quality friction observations and observe-to-author lifecycle |
| W1-08/W1-09/W1-11/W1-13 | Bounded EventStore cursor, event instrumentation, authenticated snapshot/delta API, atomic projection watermark and replay/recovery |
| W2-17/W2-18/W2-19 | Cross-assistant ContextItem relay, claims/acknowledgements, source-linked evidence handoff and continuous visible-thread continuity |
| W3-05 | Independent real-browser observation, backend-outcome verification and dynamic task proposal |
| W3-11 | External FloorSession and EventEnvelope adapters, permissions, source cursors, revoke and usage/error receipts |
| W6-16/W6-18 | Rights/eligibility, multidimensional labels, adjudication, dataset lineage and held-out benchmark gates |
| W6-19/W6-20 | Reciprocal opt-in pitches, private decline, fairness/security/privacy and funded-credit economics |
| W6-21 | Activity & Sources, Integrations & Resources, Resource Requests, Anomaly Investigations, Intelligence Data Lab and Intelligence Improvement views |
| M1-008 | Independent evaluation and privacy/security review; no author self-approval |
| M1-000 | Sole integration writer and canonical mission coordination |

## 10. Required qualification tests

1. An observer writes a private draft while the source stream continues; the draft survives restart and has stable IDs, hashes, source references and version history.
2. A later share request exposes only explicitly selected fields/artifacts to the named audience; revoked source access blocks the share and all downstream fetches.
3. The same observer can propose an AimRevisionProposal and multiple bounded child TaskSpecs while other tasks continue; the original aim revision remains immutable.
4. An observer-author must obtain separate task admission, path/interface leases and budget; its patch is rejected if the base SHA or fencing generation is stale.
5. The author cannot approve or integrate its own patch; the independent evaluator receives reproducible evidence from a clean checkout.
6. An interrupted source connector resumes from its last committed cursor with no missing or duplicate events; gaps and unavailable history are reported.
7. Snapshot plus delta reconstructs exactly the same event state after disconnect, reconnect and supervisor-chat rollover.
8. A new ChatGPT supervisor distinguishes PICKED_UP from APPLIED and does not claim live access when only manual transfer or GitHub polling is available.
9. Every Agent Card distinguishes QUEUED, CLAIMED, RUNNING, LIVE_CONFIRMED, STALE and UNKNOWN from actual evidence.
10. Golden quality never bypasses rights eligibility; challenge/held-out examples remain isolated; withdrawal/exclusion propagates through all derived artifacts.
11. External floor revocation, hostile prompt injection, tenant isolation, source enumeration, secret redaction, unsupported formats and rate-limit backoff are tested.
12. Two-tenant partner tests prove that decline and expiry do not reveal the recipient's capsule, create a reciprocal pitch, start follow-up or open a shared workspace.
13. A discount/credit cannot be displayed as available without funding, unit economics, caps, expiry and settlement receipts.
14. UI and CI distinguish documentation/schema validation from a deployed API, live process, model call, real provider connection or verified user outcome.

## 11. Rollout order

1. Finish W0 truth audit and verify canonical EventStore, Library, consent, source artifact and task/lease owners.
2. Qualify durable append, per-source cursor, atomic projection watermark, replay and restart recovery.
3. Add Observer draft/write/share modes and immutable TaskProposal/AimRevisionProposal records.
4. Qualify one public Internet floor, one official app/API floor, one repository/coding floor and one external AI session using synthetic or explicitly authorized data.
5. Deliver the new-chat snapshot/delta relay and Agent Inspector before claiming live multi-agent supervision.
6. Build GoldenExample annotation, independent evaluation, rights/eligibility and held-out releases using synthetic/approved examples first.
7. Simulate partner matching with two synthetic tenants; keep real discovery NOT_ENABLED until independent W6-20 review.
8. Run matched experiments against a frozen Inkling 2 Mini baseline. Promote only measured improvements with independent receipts.

**Safety defaults remain:** partner discovery NOT_ENABLED; training not permitted by default; hidden chain-of-thought excluded; live external actions, sending, signing, spending, deployment and auto-merge disabled unless separately authorized. No new capability is considered live from a document, schema, mock UI or passing static contract check alone.
