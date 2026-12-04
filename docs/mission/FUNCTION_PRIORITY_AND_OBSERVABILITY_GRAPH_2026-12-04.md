# Function, Topic and Outcome Priority Graph

**Mission:** `CC-MASTER-2026-12-04`  
**Owner:** Miniature control plane  
**Status:** Initial priority proposal; the coordinator must validate source freshness and current code coverage before dispatch.

## 1. Canonical object chain

`AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVIDENCE → EVALUATION → DECISION`

Each relation is versioned and source-linked. Topic/idea similarity is not function identity. Functions are identified by repository, exact commit SHA, path, qualified symbol and signature. A function may have multiple implementations and version records.

## 2. Priority bands

| Priority | Topic family | Objective | Dependency / exit evidence |
|---|---|---|---|
| P0 | TOP-SEC-001 / TOP-STATE-001 | Auth, permissions, STOP, durable state, event ledger, object receipts, restart recovery | Security tests; restart/recovery receipt; no data loss |
| P0 | TOP-SWARM-001 | One authenticated mission trigger and idempotent task DAG | Dry-run/launch/status/pause/stop; duplicate webhook cannot double-launch |
| P1 | TOP-AGENT-001 | Isolated cloud workers, leases, path ownership and serialized integration | Two overlapping real workers; no lost updates; independent evaluator |
| P1 | TOP-MEM-001 / TOP-CHAT-001 | Source capture, memory graph, exact retrieval and authenticated AI gateway | Retrieve exact message/topic/function with provenance and ACL |
| P1 | TOP-REPO-001 | Repository/function graph and SHA-bound task contracts | Function lookup maps to source, callers, tests and accepted patches |
| P1 | TOP-UI-001 | One-tab dark Command Center and Agent Inspector | Real live state; click agent → session/evidence; stop works |
| P2 | TOP-IDE-001 | Remote VS Code-compatible workspace and shell | Isolated remote workspace accessible without local installation |
| P2 | TOP-INF-001 | Provider routing, queues, batching, token/cost accounting | Comparable scorecards and cost per accepted task |
| P2 | TOP-GPU-001 | MI300X lifecycle and model qualification | Real device/runtime fingerprint, drain/checkpoint/destroy receipt |
| P3 | TOP-MEDIA-001 | Selected-tab, voice, video and transcript intelligence | User-approved capture, preserved original, transcript/timecodes |
| P3 | TOP-HISTORY-001 | Full authorized history imports and multi-terabyte scalable object archive | Source completeness receipt, recoverable original objects and indexed English projection |
| P4 | TOP-WEB3-001 | Studious flashloan/Web3 research, replay and simulation | Source/state/quote/capital evidence; paper/simulation, no live signing |
| P5 | TOP-SELF-001 | Function and agent self-improvement, skills and collaboration | Evaluated improvement with lower rework/cost and higher accepted-task goodput |

## 3. Initial portfolio scoring

A ranking hint may use:

`PriorityHint = (ExpectedValue × DownstreamUnlock × Reuse × EvidenceReadiness × Urgency) / (Effort × Risk × ComputeCost)`

Score components must be explainable and versioned. Hard blockers, security, explicit user priorities and critical-path dependencies override the numeric hint. Missing evidence reduces readiness; it must not be interpreted as positive evidence.

## 4. Evidence dashboard

For each TOP/IDEA/FUNC/TASK show:
- stable ID, canonical English label and original-language aliases;
- status and owner repository;
- source occurrences and evidence freshness;
- exact source SHA / function identity;
- dependencies and downstream nodes unlocked;
- priority, score components and reason;
- expected cost/effort and actual cost/effort;
- current run, worker and model profile;
- tests, evaluator receipt and acceptance decision;
- regressions, reopen/rework and next recommended action.

Mission-level metrics:
- eligible / ready / blocked task counts;
- P0/P1 critical path and blockers;
- active workers vs active model decode streams;
- accepted tasks/hour and accepted tasks/$;
- cost/accepted change and GPU seconds/accepted change;
- output tokens/sec separate from accepted coding goodput;
- source-grounded retrieval accuracy, false merges/splits and tokens/query;
- recovery success and data durability;
- unresolved security and privacy exceptions.

## 5. Steering cadence

- Event-driven: state transitions, task results, worker failure, budget threshold, new evidence, PR/CI, STOP and permission changes.
- Fast deterministic loop: heartbeat/lease checks and queue admission; no LLM call per heartbeat.
- Strategic replan: completed wave, material failure, dependency/quality/cost change or user instruction.
- Portfolio review: daily or campaign boundary.
- Every planning run records the portfolio snapshot hash and resulting decisions.

## 6. Non-destructive memory rules

- Preserve all source occurrences and repeated vocabulary evidence.
- Link semantic duplicates by alias/relationship; never erase source messages.
- Keep old and new decisions with supersession/conflict links.
- Never merge function implementations based on name or embedding similarity.
- Preserve retired or unused functions as historical records with status, not deletion.
