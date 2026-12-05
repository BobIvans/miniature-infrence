# Live Swarm Observer-Author, Data Provenance and ChatGPT Partner Surface

**Mission:** CC-MASTER-2026-12-04  
**Status:** architecture and implementation contract. No live Mission API, observer runtime, cross-chat stream or ChatGPT app publication is claimed deployed.  
**Canonical owners:** Miniature control plane, EventStore, Agent Floor, Mission DAG and Function Registry.

## 1. Observer is allowed to create and implement new work

Observation is an active contribution role, not a passive read-only dead end.

A Browser Observer or Swarm Observer may do all of the following while a mission is running:

1. Observe workers, browser UI, runtime telemetry, patches, failures, tests, resource nodes and user outcomes through authorized event/artifact references.
2. Emit a typed ObservationRecord immediately with exact source/event IDs, timestamps, build/task/run identities, evidence hashes, confidence/uncertainty, impact and the smallest discriminating check.
3. Propose a new task or expand an existing aim when the observation reveals a foundational gap, missing dependency, architectural limit or newly necessary capability.
4. Save an immutable HypothesisBundle/ReviewBundle and share it with other agents and assistant sessions without waiting for the whole mission to finish.
5. Request an authoring lease on a new child TaskSpec. On admission, the observer can switch to implementation mode on a separate worktree/branch and produce its own PatchBundle in real time.
6. Once it authors that patch, it cannot independently approve it. A different evaluator/observer must perform clean-base verification; deterministic tests remain the first line.

The observer role therefore has two modes: OBSERVE_AND_PROPOSE and AUTHOR_CHILD_TASK. Promotion between them is an explicit task/lease transition, not silent privilege escalation. The source observation remains immutable even if a later implementation proves it incorrect.

A live observation may expand the project beyond the original feature request when the new requirement is a genuine dependency of the user's aim. The new proposal records why the scope grew, which acceptance criterion was previously missing, alternatives, cost/resource implications and rollback. It is not blocked because it was not present in the original manifest.

There is no global lifetime cap on logical agents, agent/task descendants, graph depth or sequential resumptions. The active process/model concurrency is constrained only by actual schedulable worker, compute, provider, memory, fairness and user-approved budget capacity. Do not equate logical agent records with concurrently executing processes. Per-attempt budgets stay finite and extend through new immutable TaskSpec/attempt receipts; no artificial schema maximum should make a legitimate long task impossible. Direct process recursion is not required: agents propose child TaskSpecs to the canonical coordinator, which can continue expanding the DAG without a fixed recursion-depth ceiling.

## 2. Live transfer and resumability across tabs/chats

The transport is event-first and artifact-reference-based:

- **Small frequent data:** typed EventEnvelope/ObservationRecord/UsageSample records append to the canonical EventStore with unique event ID, event time, actor, mission/task/run/session/agent identity, source cursor, schema version and idempotency key.
- **Live operator display:** authenticated snapshot plus cursor, then SSE (or WebSocket adapter if independently justified); reconnect replays from the cursor and deduplicates event IDs.
- **Large outputs:** logs, screenshots, browser traces, audio/video, transcripts, patches, datasets, model outputs and checkpoints are stored as private content-addressed artifacts. The event carries artifact ID, SHA-256, byte length, media type, tenant/ACL and retention/purpose references; it does not inline multi-megabyte bytes.
- **Cross-agent transfer:** use immutable ContextCapsules, ObservationRecords, HypothesisBundles, PatchBundles and EvaluationReceipts. A recipient pulls only the required refs/delta instead of receiving all prior chat text.
- **Cross-chat transfer:** use the canonical Assistant Context Relay and CTX claims/acknowledgements. Each assistant chat has its own context window; no private conversation is magically shared. A new chat receives a fresh compact seed plus changes since the last EventStore/ContextItem cursor.
- **GitHub:** high-signal milestones, PatchBundles, evaluations, decisions and ContextItem acknowledgements only. No commit/comment per heartbeat or per token.

Every handoff has a handoff_id, mission_id, manifest SHA, PR head/base SHA, source-coverage status, latest event cursor, snapshot timestamp, active/stale agent IDs with evidence age, in-flight task/attempt IDs, last verified artifact/evaluation/decision IDs, unresolved blockers, resource/consent state, context omissions and next review actions. If the event cursor cannot be queried, state that live observation is unavailable and fall back to the last verified GitHub snapshot.

## 3. New ChatGPT conversation: fastest supervisor path

The operator opens a fresh ChatGPT conversation and pastes the companion file CHATGPT_LIVE_SWARM_SUPERVISOR_HANDOFF_PROMPT_2026-12-04.md.

The prompt directs the assistant to:
- open PR #94 and fetch the latest manifest, Eye/Context Relay contract and last validation receipt;
- verify the current HEAD SHA and CI before reasoning about status;
- use the connected Mission/MCP observer tools if they are actually installed to fetch the latest snapshot and events after the prior cursor;
- otherwise use GitHub comments, check runs, commits and artifacts as the available evidence, clearly stating that this is not live worker telemetry;
- classify every new finding and artifact without losing its original IDs or author;
- create a compact delta and append new ContextItems to the relay through an authorized connector, or return an export packet for manual insertion;
- avoid rereading/reposting every full agent transcript when a hash-addressed artifact and event range suffice.

The user does not need to copy dozens of agent messages into the new chat. They provide one mission/PR reference, one latest handoff packet or connector access, and only the new delta. Until W1-11/SSE, W1-17, W2-17 and the connected MCP adapter are deployed, ChatGPT can only inspect the GitHub evidence currently available; it cannot continuously observe worker events in the background.

## 4. Complete data-type registry and training lineage

All records must be classified before storage, sharing, retrieval or training. The system should not lose data just because it is not ordinary text.

| Data family | Examples | Canonical record / storage |
|---|---|---|
| Source/user content | Chat exports, messages, PDFs, docs, HTML, code, images, uploads | Immutable source objects + message/artifact identity + ACL |
| Audio/video | Voice, selected tab/system audio, video, screen capture | Original compressed media + timestamped transcript/frame derivatives; source/purpose grant |
| Repository/development | Git commits, files, symbols, AST/SCIP edges, diffs, issues, PRs | Exact repo + SHA + path/symbol + RepoIntel refs |
| Agent operation | Task proposals, claims, leases, tool calls, heartbeats, checkpoints, process state | Typed EventEnvelope / ObservationRecord; no hidden prompt dumps |
| Model execution | Model/provider/revision, route, prompt template hash, usage counters, latency, cache, result artifact | ModelExecution/UsageSample with source and metric provenance |
| Browser/UI | FeatureSpec, DOM/accessibility snapshots, screenshots, Playwright traces, control events, backend outcomes | UIObservation and UIInteractionEvent artifacts; no raw form values by default |
| Evaluation | Unit/integration/security tests, fuzz results, benchmark outputs, accepted/rejected outcomes | EvaluationReceipt and hash-addressed reports |
| Compute/device | CPU/RAM/GPU/NPU, temperature, fan/power, SSD/IOPS, network, availability | NodeTelemetrySnapshot and ResourceUsageSample |
| Research/SoTA | Papers, model cards, datasets, licences, leaderboard rows, benchmark protocols | Dated WebSourceEvidence + exact revision/protocol/licence |
| Human/product feedback | Explicit user feedback, satisfaction, issue report, operator correction | FeedbackRecord with declared source/purpose and retention |
| Finance/marketplace | Resource credits, paid egress session, rate card, settlements, disputes | Separate auditable billing/settlement records; not mixed into model-training data |

Each record carries stable ID, parent/source IDs, content hash, byte size, original language/format, actor/tenant, capture time, parser/recorder version, permission/purpose or legal-basis record, retention/deletion policy, classification, audience, derivation lineage and quality status.

For model training and intelligence improvement, use a separate eligibility status:
- BLOCKED_UNKNOWN_RIGHTS
- RETRIEVAL_ONLY
- EVALUATION_ONLY
- TRAINING_APPROVED
- PUBLIC_LICENSE_VERIFIED
- EXCLUDED_SECRET_OR_SENSITIVE
- WITHDRAWN_OR_SUPERSEDED

Retrieval permission is not training permission. A participant who contributes compute has not thereby donated private chat/code to training. Keep provider outputs, private customer data and cross-user artifacts outside training unless source rights, terms, purpose and permission explicitly allow the intended use.

Candidate training/iteration material should prioritize:
- verified successful tool-use trajectories and accepted patches;
- test-linked code changes, build/CI outcomes and bug-fix pairs;
- independently confirmed browser workflows and UI completions;
- grounded research summaries with source citations and dated model/data cards;
- benchmark examples with exact task, harness, revision, licence and independent reproduction status;
- anonymized/authorized failure cases and counterexamples;
- synthetic tasks whose targets have deterministic or independently reviewed correctness;
- explicit human corrections/preferences where the user granted the intended purpose.

For every agent trajectory, store observations, task plans, public status, tool invocation/exit receipts, source-grounded summaries, hypotheses, patch artifacts, evaluation results, concise decision rationale and accepted/rejected outcome. Do not capture or train on hidden chain-of-thought. A concise rationale is not a dump of internal model activations or private reasoning traces.

A SoTA benchmark record must pin: publisher/source URL, publication date, actual test date if known, model exact revision, tokenizer, prompt/harness, benchmark version/split, metric definition, hardware/runtime, sample size, score/variance, licence and whether the result is publisher-reported or independently reproduced. Compare only like-for-like setups and keep old results as historical evidence.

## 5. ChatGPT app and partner integration product

The Tab's backend remains provider-neutral. Expose one canonical Mission/Function API to its own web UI and optional ChatGPT App/MCP client; do not build a parallel registry/scheduler for each assistant.

The first useful external package may expose:
- read-only mission/agent status and timeline;
- agent and task inspection;
- repository/function search and exact-SHA context retrieval;
- artifact/evaluation/benchmark comparison;
- task proposal and budget-extension request;
- user-approved task launch/pause/STOP controls;
- UI observer reports and product outcome analytics.

Writes use tenant-scoped OAuth, action-level capability, TaskSpec admission and auditable approval. A partner can connect its own workspace/user identity and retrieve only what that identity is authorized to see.

ChatGPT Apps SDK/MCP packaging and app-directory submission are a distribution path to explore. Submission/review approval is not guaranteed. Current Apps SDK materials describe preview, app submission acceptance and privacy/safety review; they also state that monetization details will be shared in the future. Therefore, build the partner integration and independently monetizable Tab/API service without assuming in-ChatGPT payment/revenue share is available now.

## 6. Inkling 2 Mini capability target

The system's primary reasoner is thinkingmachines/Inkling-2-Mini. For this project, the design target is Sonnet 5.5-class capability on the relevant agentic coding, repository, browser-research and long-horizon task suite. This is a target workload-equivalence claim to qualify, not a requirement to call Sonnet or a claim that the two models have identical weights, latency, cost or performance on every task.

Use Inkling 2 Mini as the default reasoning engine wherever its exact model/runtime profile is qualified. The outer swarm, repository graph, web research, function tools, observer/evaluator and dynamic DAG should amplify that model rather than silently replace it with a paid frontier route. A different model may be used only as an explicitly named, optional experiment or independently authorized route.

Official Thinking Machines material positions Inkling 2 Mini as an open-weight agentic coding/research model and reports strong results on selected benchmarks; these are publisher-reported results and must be reproduced on our own task harness. External results on one well-specified task do not establish universal parity. Acceptance is task-suite and evidence based.

## 7. Limits: no arbitrary agent ceiling, finite attempts

- No fixed maximum total agent/task count across mission lifetime.
- No fixed maximum dynamic DAG node count or graph depth.
- No arbitrary fixed system-wide active-agent count such as 5, 10 or 100.
- Active concurrency is derived from actual available worker slots, model decode capacity, CPU/RAM/GPU, evaluator/integrator bandwidth, provider quotas, fairness and budgets.
- Tasks are admitted as resources are available; queued logical agents are not falsely labelled running.
- Every individual execution attempt has a finite wall/time/token/tool/cost envelope. A useful long task can checkpoint and continue under a new authorized attempt/budget receipt; the number of such milestones is not globally capped.
- No-progress/duplicate-action detection protects against loops without treating research, changing architecture or newly discovered dependencies as stagnation.
- Direct recursive tool/process spawning is not a bypass: every new agent is a canonical TaskSpec with task identity, evidence, budget and lease.
