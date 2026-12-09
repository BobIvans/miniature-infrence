# Single-PR Agent Swarm Launch and Concurrency Contract

**Mission ID:** `CC-MASTER-2026-12-04`  
**Canonical repository:** `BobIvans/miniature-infrence`  
**Canonical branch:** this PR's head branch  
**Companion domain owner:** `BobIvans/studious-pancake` (RepoIntel and Web3/flashloan evidence)  
**Browser/desktop legacy owner:** `BobIvans/scaling-chrome-extensions` (optional connector; not required for cloud mode)  
**Language:** all code, schemas, identifiers, logs and agent-facing documents in English; user-facing UI locale is configurable.

## 1. What this PR is

This PR is the single parent mission, architectural contract, task DAG, agent roster, acceptance checklist and audit trail for building the browser AI Command Center.

It is not the running Command Center, not a cloud deployment, and not an agent runtime by itself. A GitHub PR can store and version the mission; it cannot execute coding agents until a deployed Cloud Mission API, authenticated GitHub App webhook, durable scheduler, workers and inference providers exist.

After the trigger path is implemented, one authorized text command or Control Center action can dispatch the declared waves. The mission definition stays in this PR; agent work is integrated back into this PR's head branch by one integrator.

## 2. Canonical trigger grammar

The future GitHub App listens to the `issue_comment` event on this PR and verifies the event's installation, repository, PR number, sender authorization and webhook signature. The command parser accepts only the following allowlisted grammar:

```text
/swarm plan mission=CC-MASTER-2026-12-04
/swarm launch mission=CC-MASTER-2026-12-04 wave=W0 max_workers=5 profile=balanced
/swarm launch mission=CC-MASTER-2026-12-04 wave=W1 max_workers=5 profile=balanced
/swarm status mission=CC-MASTER-2026-12-04
/swarm pause mission=CC-MASTER-2026-12-04
/swarm resume mission=CC-MASTER-2026-12-04
/swarm stop mission=CC-MASTER-2026-12-04
```

- `plan` is read-only and can produce a dry-run graph.
- `launch` requires an authorized actor, an accepted preflight, configured provider credentials, an explicit campaign budget envelope and a permitted worker profile.
- If the budget envelope is absent or zero, spend-bearing tasks remain BLOCKED; the command may still launch read-only audit tasks if their execution profile is genuinely no-spend.
- `status` only reads state.
- `pause` stops new task admission and lets safe in-flight operations checkpoint.
- `resume` requires the same authorization and a fresh preflight.
- `stop` is an immediate out-of-band halt: no new tool calls, worker tasks or GPU admissions. It does not delete history or artifacts.

For the first implementation, commands may be accepted in the PR comment only after the GitHub App webhook is deployed. The authenticated web UI must expose the same operations through buttons and a command input. A plain comment before the webhook exists is just text, not a live trigger.

## 3. Idempotency and command safety

Every trigger becomes a durable `MissionCommand` with:

- command ID and idempotency key derived from repository, PR, comment ID, mission ID and action;
- actor identity and authorization decision;
- exact PR head SHA and manifest SHA;
- parsed command and preflight receipt;
- approved budget profile, model profile and maximum worker slots;
- created/accepted/denied/started/completed timestamps;
- final result and event pointers.

Delivering the same GitHub webhook twice must not launch duplicate waves. A repeated command ID returns the existing result. A new launch of an already-running wave must be rejected or treated as an explicit resume/retry operation.

Reject commands from unauthorized users, edits to old comments that attempt to re-run commands, unknown parameters, unpinned manifests, stale PR heads, over-budget work and commands that request forbidden sign/send/deploy actions.

## 4. How multiple coding agents work on one PR without overwriting each other

**They share one mission PR, not one writable Git branch or working directory.**

Required execution model:

1. M1-000 pins the PR head SHA, manifest hash, exact base SHA and all interface versions.
2. The coordinator expands the mission into task IDs and verifies dependency order.
3. Every coding agent receives an individual Context Capsule, a separate cloud workspace, a separate Git branch and a narrow file/path ownership manifest.
4. Agents may read the shared repository, but only one active writer may own a mutable path/contract at a time.
5. Tasks with disjoint paths can run in parallel. Tasks touching the same file, schema, UI component or migration are serialized behind a lock/lease or split into an explicit owner/reviewer sequence.
6. Each worker returns an immutable Patch Bundle: base SHA, changed paths, patch hash, tests, logs, tool receipts, resource usage and unresolved blockers. Workers do not push directly into the master PR branch.
7. The Integration Agent applies one accepted patch at a time to the master PR branch, verifies the base, runs conflict checks and the relevant test suite, then records an integration commit.
8. The Independent Evaluator checks the integrated candidate from a clean workspace and records an acceptance/rejection receipt.
9. Rejected patches return to their owner with a bounded correction task. If the owner lease expires, the task is fenced before reassignment.
10. The PR stays Draft until all required acceptance gates pass. No automatic merge.

Suggested worker branch format:

`agent/CC-MASTER-2026-12-04/<TASK-ID>/<attempt>`

The PR head branch is written by the Integration Agent only. This prevents lost updates, interleaved file writes and tests that accidentally validate mixed workspaces.

If an implementation task changes Studious or SCE source code, its patch must be returned to that repository's own integration branch/PR because a Miniature PR cannot merge another repository. The master mission PR tracks the cross-repo task and pins the resulting external commit/PR receipt.

## 5. Agent roster

| ID | Role | Responsibility |
|---|---|---|
| M1-000 | Mission Coordinator / Integrator | Owns task DAG, freezes interfaces, assigns path ownership, serializes integration and publishes the mission state |
| M1-001 | History Capture and Recovery | Source manifests, immutable objects, import checkpoints, idempotency and completeness receipts |
| M1-002 | Topic and Idea Registry | TOP/IDEA/DATA/DEC identities, semantic candidates, aliases, temporal relations and non-destructive deduplication |
| M1-003 | Context Retrieval Compiler | Exact-ID, metadata, BM25, entity, graph/vector, temporal retrieval and token-bounded Context Capsules |
| M1-004 | Browser / Device Connector | Cloud browser first; optional selected personal-PC connector, consent, permissions and event capture |
| M1-005 | Command Center UI | Dark/theme-customizable one-tab UI, graph, agent cards, inspector, timeline, remote IDE and settings |
| M1-006 | Repo / Function Intelligence | Studious capsule consumer, exact-SHA function graph, function-to-task mapping and code evidence |
| M1-007 | Inference / GPU Router | Model registry, queue/admission, MI300X lifecycle, performance and cost receipts |
| M1-008 | Independent Evaluator / Security | Clean-room testing, permission/ACL review, conflict checks, source grounding and acceptance receipts |

The role roster is a pool of responsibilities, not a requirement to keep nine models decoding at once. Start with 3–5 actual implementation workers, one coordinator/integrator and one independent evaluator. Read-only auditors can run in parallel within real capacity. Increase worker concurrency only when accepted-task goodput and evaluator/integration capacity support it.

## 6. First task DAG and priority order

### P0 — Make the control plane real and durable

- Audit current main and all relevant open PR ancestry; do not assume any open PR is merged code.
- Build the physical-GPU topology inventory from AMD SMI socket identity and child logical partitions (SPX/DPX/CPX); one physical card must not be counted as multiple cards in CPX.
- Define hosted API, auth/tenant isolation, durable task/run/event contracts and source-of-truth ownership.
- Implement MissionCommand parsing, GitHub App `issue_comment` webhook, signature/actor verification, idempotency and preflight.
- Implement durable scheduler, worker registration, leases, heartbeats, cancellation, pause/stop, budgets and recovery.
- Implement private object storage adapter and artifact receipt contract.
- Prove one real cloud worker end-to-end before advertising a working shell.

### P1 — Prove the multi-agent coding loop

- Two real isolated coding workers, two independent task scopes and separate cloud workspaces.
- Context Capsules bound to exact repo SHA and task path ownership.
- Tool registry and scoped remote shell.
- Patch Bundle handoff to one integration writer.
- Independent evaluator, clean-base tests and durable event/usage receipts.
- Demonstrate no lost updates when two workers finish near-simultaneously.

### P2 — Make the tab operational

- Hosted responsive web UI with dark default and configurable colors.
- Mission Control and clickable Agent Graph/Inspector.
- Real-time events, remote terminal, workspace preview, diffs, tests, pause/stop.
- Repository → commit → module → function → task → patch → evaluator graph.
- Searchable memory with source IDs and exact evidence references.
- Remote VS Code-compatible environment and cloud browser.

### P3 — Connect AI strategists and external chats

- DeepSeek planner adapter and role/model routing.
- Authenticated MCP/API Gateway with tools scoped per user, project, agent and action.
- ChatGPT client/app integration when the account/workspace supports the required permissions.
- Context request/response contract that returns compact source-grounded summaries plus references.
- Conversation handoff: a chat can create a mission or task, inspect state, retrieve graph evidence and review results. It cannot bypass the control plane's authorizations.

### P4 — Inference Factory and chip lifecycle

- CPU/API tasks remain usable with no GPU rented.
- Model/provider registry, task classification, inference queue and batch/backpressure controls.
- Dynamic resource allocation across compute partitions, HBM/KV, prefill/decode, CPU/tokenizer threads, storage/network, queue classes and agent slots; reuse the current scheduler/EventStore/lease/STOP blocks.
- One physical MI300X campaign; exact SKU/account/credit/runtime verification before provisioning.
- Drain → checkpoint → verify durable object hashes → release leases → provider destroy verification.
- Inkling 2 Mini and compatible alternatives are experimental until exact ROCm/MI300X load, correctness and one-hour tests pass.
- 30M delivered coding-task output tokens/hour remains the first strict output-only qualification gate; 100M/hour is the primary delivered coding-task output target (27,777.78 tok/s); 300M/hour (83,333.33 tok/s) is an extreme research stretch, not a forecast.
- Compare SPX baseline, DPX two-partition replicas, then CPX only if each 24 GB partition can fit the exact model/runtime/KV. The optimizer must not reconfigure partition modes; changes require an idle GPU and privileged maintenance, and NPS changes require driver reload.
- Use AMD Hyperloom as a bounded optimization researcher and Octave KV as a gfx942 candidate; do not transfer Qwen or multi-GPU speedups to Inkling without matched tests.

### P5 — Media, voice and full history intelligence

- Explicit selected tab/window/screen and microphone capture.
- User-visible recording state, pause, stop, revoke and deletion.
- Chunked object upload, ASR/video indexing, timestamps, original language preservation and English vocabulary projection.
- Official exports/OAuth for AI chat histories; no hidden scraping or claim of complete account history without source receipts.

### P6 — Web3, flashloan and function self-improvement

- Studious remains owner of Web3/flashloan strategy evidence and RepoIntel graph.
- Read-only research, replay, fork simulation, paper/shadow and exact-state evidence first.
- Function outcome evaluation: reliability, latency, cost, rework, accepted tasks and downstream reuse.
- Agents may propose and test function/skill upgrades; independent evaluator and approved integration are required before promotion.
- Live signing, borrowing, transaction sending, fund spending and deployment remain separate explicitly authorized operations.

## 7. Control Center UI — what the user must see

The first usable one-tab application needs:

1. **Mission Control:** goals, priority, progress, blockers, budget, worker capacity and next decision.
2. **Agent Graph:** M1 IDs, task dependencies, live/paused/blocked status and actual session identifiers.
3. **Agent Inspector:** prompt/task capsule, model/provider, terminal, browser/workspace preview, opened/changed files, tool calls, outputs, diff, tests, tokens, cost and evaluator evidence.
4. **Repository/Function Graph:** clickable source nodes with exact commit SHA, function identity, callers/callees, tests, dependencies and work history.
5. **Memory Explorer:** source → conversation → message → topic → idea → decision → function → task/run links; retrieve originals when authorized.
6. **Inference Factory:** provider routes, model profiles, queue, active decode streams, GPU fingerprint, HBM, utilisation, throughput, latency, price and benchmark receipts.
7. **IDE / Remote Shell:** browser-hosted remote workspace, file tree, editor, terminal, diff and tests.
8. **Media / Voice:** capture permission, selected source, recording indicator, transcript/timecode, original evidence and derived English notes.
9. **Integrations / Skills:** tool schema, version, permission scope, reliability and evaluator status.
10. **Web3 Research:** Studious evidence, market/route/capital checks and paper/simulation state.
11. **History / Replay:** mission/task/run timeline with events and artifacts.
12. **Settings / Safety:** provider credentials via secret manager, role permissions, budgets, data retention and global STOP.

A visible agent must correspond to a real worker session and heartbeat. Simulation-only cards must be labelled SIMULATED.

## 8. ChatGPT, DeepSeek and agent access contract

All AI clients use the same authenticated gateway. Do not give each model direct database credentials or unrestricted GitHub/host access.

Expose purpose-specific tools:

### Read/search
- `system.status`
- `mission.get`, `mission.list`
- `agent.list`, `agent.inspect`
- `task.get`, `task.list`
- `repo.graph`, `repo.function.get`, `repo.function.search`
- `memory.search`, `memory.get_source`, `memory.get_topic`, `memory.get_idea`, `memory.get_decision`
- `context.build`, `context.verify`
- `run.events`, `run.artifact`, `evaluation.get`
- `inference.profile.list`, `inference.benchmark.get`

### Plan/propose
- `mission.plan`
- `task.propose`
- `agent.assign.propose`
- `function.improvement.propose`
- `integration.propose`
- `context.handoff.propose`

### Controlled writes
- `mission.launch`, `mission.pause`, `mission.resume`, `mission.stop`
- `task.create`, `task.cancel`
- `workspace.command`
- `patch.submit`
- `inference.job.submit`
- `gpu.provision.request`, `gpu.drain.request`, `gpu.destroy.request`
- `media.capture.start`, `media.capture.stop`
- `web3.simulation.run`

Every tool is scoped with OAuth identity, tenant, repository, mission, task and permitted action. Read, search, plan, launch, write, spend and sign/send are separate scopes. Destructive, external, spend-bearing and financial actions require exact human authorization. ChatGPT and DeepSeek are clients/strategists; Miniature remains the enforcement and execution authority.

ChatGPT must not be assumed to have direct MCP write access on every plan. The product works through its own web UI and API independently; ChatGPT app/custom-MCP integration is an optional client subject to current OpenAI account/workspace availability. DeepSeek can use its authenticated API adapter.

## 9. Action-to-evidence trace and function priorities

Every user aim must be traceable through:

`AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION`

All identifiers are stable. Original sources and every message occurrence remain immutable. Duplicate ideas can be linked by aliases/relationships; repeated words, distinct function implementations, function versions, usage evidence and decisions are never automatically deleted.

Every run captures visible operational evidence, not hidden model chain-of-thought:
- user/agent actor and permission decision;
- task and Context Capsule hashes;
- tool name, version and structured input/output redacted for secrets;
- command, exit code and workspace identity;
- files opened/changed and patch hash;
- test commands and results;
- screenshots/video frames only when capture was explicitly authorized;
- input/output/cache tokens, latency, cost and provider/model fingerprint;
- final evaluator and acceptance receipt.

Prioritization considers expected value, downstream tasks unlocked, reuse, evidence readiness, urgency, risk, estimated effort and compute cost. Hard dependencies and security gates override numeric scores.

Required portfolio views: total indexed functions/tasks, runnable/eligible tasks, blocked-by-reason, dependency critical path, stale evidence, active workers, active inference requests, accepted tasks/hour, rework, cost/task and performance regressions.

## 10. Persistent state vs ephemeral compute

The Control Center must survive browser closure, worker crash, GPU stop or GPU deletion.

Persistent:
- user mission and priorities;
- task DAG and event ledger;
- source manifests and memory metadata;
- original authorized text/media in private object storage;
- topic/idea/decision/function links;
- patches, commits, tests, receipts and benchmark scorecards;
- model/runtime fingerprints and usage/billing records;
- checkpoints and continuation capsules.

Ephemeral:
- GPU VM and root disk;
- worker container/process;
- inference server process and KV cache;
- temporary worktree and build cache (unless explicitly persisted);
- browser session process.

Before stop/delete: block new admission, drain or checkpoint tasks, persist outputs and metadata, verify hashes, fence expired leases, release GPU lease, then call a provider-supported stop/destroy action and verify the resulting provider state. Never treat "power off" as proof billing ended.

## 11. First operating profile and scale-up

- Wave 0: six read-only audit workstreams.
- Wave 1: eight implementation workstreams with non-overlapping ownership.
- Start 3–5 real coding workers, one coordinator/integrator and one independent evaluator. Do not require all nine roles to run as separate model instances.
- First parallel qualification: two isolated coding workers overlap on independent tasks, return separate Patch Bundles and get integrated serially.
- Expand to 4/8/16/32+ only when queue wait, integration throughput, evaluator capacity, provider quotas, quality and accepted-task goodput show an actual improvement.
- A million logical tasks in the index is a backlog, not a launch command. Only ready, dependency-satisfied, budget-admitted and permission-allowed tasks execute.

## 12. One-PR acceptance sequence

This parent PR is complete only as a **launchable mission definition** when:
- [ ] All source documents and memory contracts are included in this repository.
- [ ] Machine-readable task DAG validates against its schema.
- [ ] Trigger grammar and authorization/idempotency contract are specified.
- [ ] Concurrent worker isolation and single-writer integration rules are specified.
- [ ] Cross-repository owner and external patch receipt contract are explicit.
- [ ] Every priority has acceptance evidence and status fields.
- [ ] No credential or private raw archive is committed.

The product vertical slice is a later runtime milestone, not a documentation-only PR acceptance:
- [ ] Hosted web app deployed and authenticated.
- [ ] GitHub App webhook and Mission API verified.
- [ ] One real cloud worker appears in the live Agent Inspector.
- [ ] Two real workers prove overlapping execution with separate workspaces.
- [ ] Same PR receives sequential, tested integration commits from the integrator.
- [ ] Independent evaluator can reject and request a correction.
- [ ] Pause/stop works and survives restarts.
- [ ] Context retrieval returns exact source/message/function references.
- [ ] User can close and reopen the tab and recover the same mission.
- [ ] Inference and GPU lifecycle evidence is real, not mocked.

## 13. Implementation truth

Creating this PR will not instantly make the tab operational or start agents. It creates one mission the future runtime can execute. A GitHub App webhook, hosted Cloud Mission API, persistent database/object storage, worker supervisor, sandbox provider and an authenticated inference route still need implementation and deployment.

The shortest path is:
1. Implement Mission API + authenticated text trigger + durable task/event state.
2. Implement isolated cloud worker supervisor + patch handoff + single-writer integrator.
3. Connect memory/context retrieval and repository/function graph.
4. Build the first usable one-tab Agent Control Center over real events.
5. Add remote VS Code/shell and stop/recovery.
6. Connect DeepSeek and ChatGPT/MCP clients.
7. Add Inference Factory, MI300X lifecycle and model qualification.
8. Add voice/video/history ingestion and then Web3 expansion/self-improvement.

The UI becomes useful after steps 1–4 with real agents and tasks; all advanced functions do not need to be complete before the tab is useful.
