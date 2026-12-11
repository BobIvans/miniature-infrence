# Local Operator Companion, Event-Driven Supervision and RAM-Aware Parallel Execution

**Mission:** CC-MASTER-2026-12-04  
**Status:** Implementation contract / Draft — NOT DEPLOYED or device-qualified  
**Parent:** PR #94, exact parent head at branch creation: `866c0d9a0146148fca21a0cfee4703650b028b68`  
**Related:** W2-08 Local PC Agent; W2-09 Loop Governor; W2-13 node-local RAM admission; W2-14 event-driven admission; PR/Issue #123 decision loop; #55 PC/memory orchestration; #87 Control Center; #122 event compression.

## 1. Outcome

Deliver one persistent Windows operator surface that lets the owner observe, approve, pause, revoke and stop explicitly scoped local automation from anywhere on the desktop, while the existing Mission/EventStore/Scheduler supervises a large logical agent fleet.

The same path must:

1. receive typed agent, task, process, evaluator and resource events;
2. make routine control decisions deterministically, without an LLM call;
3. immediately block new work when a permission, safety, lease or resource invariant fails;
4. run fast independent verification in a bounded unprivileged evaluator;
5. admit as many genuinely independent local tasks as the measured safe host capacity supports, without exhausting Windows or disrupting foreground applications;
6. prepare compact, source-linked reasoning packets for ChatGPT only when an ambiguous or strategic decision requires it.

This workstream integrates existing owners. It does not create another PC Agent, task database, scheduler, EventStore, memory archive, GitHub connector, evaluator or resource ledger.

## 2. Existing ownership — extend, do not duplicate

- **W1-01:** authenticated Mission API, device approval/revocation endpoints and canonical command authorization.
- **W1-09 / W1-10:** worker event envelope and independent host-process supervision / process-tree stop.
- **W1-11 / W1-13 / W1-14:** authenticated snapshot/SSE, incremental projection and restart/replay integration tests.
- **W2-07:** ArtifactReceipt, EvaluationReceipt and DecisionReceipt lifecycle.
- **W2-08:** Miniature-owned Windows Local PC Agent, capability grants, UI Automation/CDP adapters, exact-request approval and STOP.
- **W2-09:** finite agent-loop budgets, checkpoint, cancellation and no-progress control.
- **W2-12:** deterministic next-action / DeliveryGuard projection.
- **W2-13:** node-local host-RAM reservations, expiry and atomic task/lease admission.
- **W2-14:** hierarchical event-driven admission and lazy agent scheduling.
- **#122:** deterministic event compression and compact decision packets.
- **#123:** Mission Card, ChatGPT handoff/import, human decision inbox and typed proposal flow.
- **#87:** existing Control Center surfaces; reuse its APIs and layout where available.

Miniature Local PC Agent remains the local execution adapter. This workstream adds a persistent local operator UI and a coherent end-to-end binding to those existing contracts.

## 3. Product topology

```text
Windows floating Operator Panel / tray / global hotkey
                 |
                 | authenticated local session / OS-protected IPC
                 v
        Miniature Local PC Agent (W2-08)
                 |
                 | paired outbound TLS; exact signed grant
                 v
      Mission API + canonical EventStore (W1)
          |             |              |
          |             |              +--> DecisionReceipt / approval queue
          |             +--> Agent Floor projection / SSE
          +--> Event Supervisor + RAM-aware admission
                          |
              +-----------+-----------+
              |           |           |
           Workers    Evaluators   Integration writer
              |
       source-linked evidence / Patch Bundles
              |
       Decision Packet compiler (#122/#123)
              |
       ChatGPT Desktop local MCP (optional) or Free clipboard handoff
```

The desktop panel, Command Center web tab, MCP server and GitHub Mission Card are different presentation/transport surfaces over one canonical state. No surface owns task state or permission truth.

## 4. Persistent transparent Windows Operator Panel

### 4.1 Reachability

Provide a small native Windows companion with:

- a system-tray entry and a configurable global hotkey;
- an optional always-on-top, movable, compact overlay;
- a full decision inbox that can expand from a compact notification card;
- keyboard-accessible controls and readable status labels;
- persistent visible state when local automation is active;
- a quick way to open the full authenticated Command Center;
- user-controlled launch-at-login, placement, opacity and notification settings.

The panel may appear while the user is in a browser, IDE or another selected application. It must not monitor all keystrokes, silently capture screens or infer private activity from background applications. A selected-window inspection is a separate, visible and revocable capability.

The UI technology is selected only after a read-only audit of existing Windows packaging/runtime. Do not introduce a second desktop agent or require a browser extension.

### 4.2 One transparent approval card

Each request displays, before approval:

- device, mission, run, task and requester;
- exact selected app/window/browser profile and target;
- action name, action sequence and plain-language purpose;
- capability names and access category;
- executable/interpreter, exact argv and script/content hash where applicable;
- working directory, allowed paths and files expected to change;
- network destinations and data-egress classification;
- timeout, output cap, retry policy and expiry;
- estimated and reserved CPU/RAM/GPU resources;
- risk level, reversibility, preconditions and rollback/checkpoint;
- the evidence and policy rule that caused the request;
- what happens if the owner denies or does nothing.

The primary button can say **Approve this plan**. It approves only the immutable, displayed plan hash and its explicitly listed bounded steps. The button must never mean “give this agent unrestricted control of my PC”.

Available decisions:

- `DENY`
- `ALLOW_ONCE`
- `ALLOW_FOR_TASK`
- `WORKSPACE_SESSION` — only for a named workspace, exact action-profile version, capability set, allowed paths/targets, maximum action count, resource ceiling and expiry.

A session grant is not a permanent general-purpose trust grant. New commands, changed arguments, changed script bytes, new paths, new network destinations, a new executable, expanded capability or a new TaskSpec hash require a new grant. The owner can revoke from either the panel or authenticated Command Center.

### 4.3 Programmable action registry

Expose typed, versioned action definitions through the existing Function/Skill Registry. Every action definition must declare:

- stable action ID and version;
- input and output JSON schemas;
- required capabilities and risk tier;
- exact target resolver and preconditions;
- idempotency and retry behavior;
- cancellation/checkpoint behavior;
- allowed file, process, UI and network scope;
- expected resource profile and hard time/output limits;
- evidence emitted on success and failure.

Agents may compose approved registered actions into a typed ActionPlan. They may not invent executable handlers, elevate their own capabilities or pass free-form model text to a shell.

For the explicitly opt-in general-command profile already contemplated by W2-08, show the full interpreter/executable, argv, exact script bytes/hash, cwd, filesystem scope, environment allowlist, network destinations, timeout, output limit and expected side effects. Use argument-array process creation (`shell=False`); if PowerShell or another interpreter is explicitly selected, the exact script is previewed and hash-bound. Administrator elevation remains a separate Windows OS confirmation and is not included in an ordinary approval.

### 4.4 Separate capabilities

At minimum keep these permissions distinct:

- `workspace.exec`
- `workspace.fs.read` / `workspace.fs.write`
- `desktop.uia.inspect` / `desktop.uia.invoke`
- `desktop.input` (keyboard/pointer fallback)
- `browser.selected_profile`
- `browser.navigate` / `browser.read` / `browser.interact`
- `screen.capture`, `microphone.capture`, `camera.capture`
- `process.manage` — only for processes created by the granted task.

Approving UI Automation does not grant filesystem access; approving workspace execution does not grant browser cookies, credentials, microphone or camera. Password, authentication, payment, financial confirmation and security-prompt surfaces are denied by default or require their own explicit policy/OS-level confirmation.

The local process runs as the signed-in user without administrator rights by default. Keep the existing W2-08 boundaries: no UAC bypass, unrestricted shell, arbitrary file crawl, hidden capture, cookie extraction or secret-store access.

## 5. Event-driven supervisory pipeline

### 5.1 Canonical event source

Reuse the W1-09 EventEnvelope and W1-13 EventStore projection. Do not create a second event bus or per-agent polling loop.

Every event must retain stable event ID, event type/schema version, occurred/observed time, source, node/device, mission/task/run/worker identity, lease/fencing generation, sequence/cursor, idempotency key and evidence references. Measurements carry units and measurement method. Unknown or stale values remain UNKNOWN, not zero.

Examples:

- `task.created`, `task.ready`, `task.blocked`, `task.completed`
- `agent.run.started`, `agent.heartbeat`, `agent.phase.changed`, `agent.run.finished`
- `tool.action.requested`, `tool.action.denied`, `tool.action.completed`
- `device.capability.granted`, `device.capability.revoked`, `device.action.started`
- `process.started`, `process.exited`, `process.tree_stopped`
- `artifact.created`, `patch.bundle.ready`
- `test.completed`, `evaluation.completed`, `regression.detected`
- `resource.snapshot`, `resource.reservation.created`, `resource.pressure.changed`
- `approval.requested`, `approval.resolved`, `mission.stop.requested`

### 5.2 Deterministic processing and priority

Persist canonical events idempotently, update projections and cursor atomically, then run versioned deterministic policy rules. Deduplicate using stable identities; coalesce repetitive heartbeat/progress updates; preserve source event references and replayability. P0/P1 must not be dropped or delayed by P2/P3 traffic.

Initial priority classes:

| Priority | Examples | Required path |
|---|---|---|
| P0 | local STOP, revoked grant, unauthorized action, security boundary violation, critical memory pressure | synchronous local/control-plane guard; block new dispatch immediately |
| P1 | task regression, failed acceptance gate, new blocker, expired lease, evaluator/security failure | priority queue, cancel or quarantine affected scope, surface decision card |
| P2 | completed task, phase change, new artifact, normal resource update | coalesced state projection and digest |
| P3 | heartbeat, repetitive progress, debug telemetry | bounded sampling/coalescing; raw evidence remains available under retention policy |

P0 actions do not call ChatGPT. Local STOP must work if ChatGPT, GitHub, the cloud API or the model server is unavailable. Remote STOP acknowledgements are not reported as confirmed until the independent supervisor observes the relevant process tree stopped. When disconnected, the local device must still stop its own local actions and reject new remote commands.

### 5.3 Deterministic response rules

Examples of rule outcomes:

- revoked/expired capability → reject queued commands, cancel affected local action, revoke grant, append receipt;
- stale lease/fencing generation → reject worker result and prevent resource renewal;
- critical host-memory pressure → stop new HOST_RAM admission, defer low-priority jobs and checkpoint/pause eligible workers;
- changed base SHA or unexpected changed path → quarantine Patch Bundle and request clean rebase/evaluation;
- test failure → preserve evidence and run the configured independent failure evaluator;
- duplicate heartbeat → coalesce without triggering a model call;
- ambiguous architecture conflict or novel strategy → create a compact decision packet for ChatGPT.

A deterministic policy action must include the matched rule ID/version, input event IDs, target scope, action, reason and outcome receipt.

## 6. RAM-aware maximum-safe parallelism

“Use maximum RAM” means maximize safely allocatable work while preserving Windows, the user's foreground applications, the local control panel and evaluator/recovery headroom. It does **not** mean allocate 100% of physical RAM or rely on pagefile thrashing.

### 6.1 Measure real node-local capacity

Use a trusted local node agent to publish time-stamped measurements:

- physical and OS-available host RAM;
- commit charge/limit and memory-pressure state;
- active reservations and per-worker current/peak private bytes and working set;
- memory pressure / hard-fault indicators where available;
- CPU availability, process count and per-process CPU;
- disk free space, I/O pressure and workspace volume;
- GPU HBM/VRAM separately from host RAM;
- telemetry freshness, node fingerprint and agent health.

Never combine RAM from separate machines into a fictional shared address space. HOST_RAM, GPU_HBM and DISK_BYTES remain distinct ledgers. The pagefile is crash protection, not an admission target for throughput.

### 6.2 Conservative allocatable-memory calculation

For one node, derive safe capacity from both live OS availability and durable logical reservations:

```text
os_headroom = max(0, os_available_bytes - adaptive_os_floor_bytes)
ledger_headroom = max(0, physical_ram_bytes
                         - configured_system_reserve_bytes
                         - active_host_ram_reservations_bytes)
allocatable_ram = min(os_headroom, ledger_headroom)
```

The OS floor and system reserve are configured and adaptive, not one universal hard-coded percentage. They must account for foreground-user responsiveness, Windows services, the companion, control-plane/observer, evaluator/recovery reserve and measured telemetry uncertainty. The minimum safety floor is never consumed by ordinary worker admission.

For a workload class, request at least its known required memory. Where measured history exists, use a conservative peak estimate (for example a calibrated P95 peak plus safety margin). With unknown memory behavior, use a conservative profile and low concurrency; do not pretend the task is zero-cost. Update estimates only from actual process telemetry and verified task class, not model token estimates.

### 6.3 Atomic admission and adaptive scaling

A task is admitted only when all required resources are available:

- host RAM reservation;
- CPU/process budget;
- GPU HBM and qualified model/decode capacity, when used;
- disk and I/O allowance;
- network/egress policy;
- provider request budget;
- worker, evaluator and integration-writer slots;
- valid task dependencies, path/interface lease and owner grant.

Commit the task claim, lease/fencing generation, resource reservation and canonical event atomically. Idempotent retries must not double-reserve. Release capacity only after process exit/termination is independently confirmed or lease-expiry reconciliation proves safe release.

Choose parallelism by a resource-fit plan across independent tasks, not by a fixed agent count. Use priority/deadline/fairness plus deterministic best-fit or equivalent packing. Preserve a reserved evaluator and recovery lane. Recompute admission on resource snapshots, reservation release/expiry, process exit, task completion, node health, pause/revoke and new ready work — not by continuously asking an LLM.

When memory pressure rises:

1. stop admitting new local-memory work;
2. coalesce/flush bounded event buffers and checkpoint eligible tasks;
3. pause/defer the lowest-priority checkpointable tasks;
4. cancel only tasks whose policy allows preemption;
5. preserve the user's foreground workload and control-plane recovery reserve;
6. report measured free/allocatable/reserved/peak memory and the exact admission reason.

Do not kill unrelated user applications or silently reduce the Windows reserve to keep more agents active.

### 6.4 Logical agents are not processes or decode streams

Expose distinct counters:

- logical task/agent records;
- queued tasks;
- active local tool processes;
- active sandbox processes;
- browser sessions (shared worker service, not one Chromium per logical agent);
- concurrent model requests;
- active GPU decode streams;
- evaluator slots;
- integration writers;
- per-node HOST_RAM and GPU_HBM reservations.

A 1,000-task backlog must not spawn 1,000 processes, browser instances or inference streams. The existing W2-14 lazy scheduler controls activation. Shared browser/fetch services and bounded process pools reduce per-agent overhead. Only qualified model servers determine true decode concurrency.

## 7. Fast independent verification

After a worker emits a Patch Bundle:

1. validate exact repository/base SHA, lease generation and changed-path allowlist;
2. verify patch/artifact hashes and provenance;
3. launch a clean, unprivileged evaluator workspace;
4. run the cheapest high-signal checks first: patch integrity, formatting, static checks, lint, type checks, targeted tests and then relevant broader tests;
5. run security/policy checks and task-specific acceptance tests;
6. record time, CPU/RAM peak, exit codes, test output hashes and evaluator version;
7. emit an EvaluationReceipt; the worker cannot author or approve its own verdict;
8. send only ambiguous failures, unexplained regressions or architecture trade-offs to ChatGPT.

Sandboxing must be genuinely qualified for the selected OS/runtime. A process, container or temporary directory alone is not claimed as a security boundary. Evaluator capacity is reserved in the same resource admission model so a swarm cannot consume all RAM and leave no capacity to verify its output.

## 8. ChatGPT reasoning escalation — optional transport

ChatGPT is not on the hot path for routine events. The Decision Packet compiler (#122/#123) sends a bounded, source-linked packet only for:

- unresolved architecture conflicts;
- contradictory evaluator findings;
- a new strategy requiring comparison;
- a high-impact decision that cannot be resolved by deterministic policy;
- a next action with no supported deterministic rule.

ChatGPT Desktop local MCP, where the installed client/account supports it, is an optional tool transport to the same authenticated read/proposal APIs. ChatGPT Free fallback remains copy/export → user paste/send → structured response import. Neither path bypasses approval. ChatGPT output is untrusted proposal data and never directly executes a local action.

## 9. Qualification and acceptance

No live PC automation, background observation, paid API, cloud compute, GPU launch or merge is activated by this specification.

1. The floating panel opens over a selected test application using a global hotkey and can be hidden without stopping the Local PC Agent.
2. The panel displays an active-session indicator, current device/mission/task, pending decisions and measured resource state.
3. Approving a plan executes only the exact displayed action-plan hash; change one argument/path/target/script byte and prove the prior approval is rejected.
4. DENY, ALLOW_ONCE, ALLOW_FOR_TASK and bounded WORKSPACE_SESSION expire, replay-protect and revoke correctly.
5. The general-command profile previews exact executable/interpreter, argv/script hash, cwd, path scope, network scope, time/output limits and side effects.
6. No approved path grants cookies, credentials, unrestricted shell, admin rights, hidden capture or another capability.
7. User foreground takeover yields; conflicting UI writes are serialized; no keystroke logging is present.
8. Local STOP works with network, ChatGPT and GitHub disconnected; the local action process tree is confirmed stopped before STOPPED is recorded.
9. W1-09 events are idempotent and source-linked; P0/P1 delivery survives P2/P3 flood, consumer restart and projection rebuild.
10. Event-triggered policy produces the same decision for the same versioned inputs and policy; all outputs include rule/evidence receipts.
11. RAM admission tests cover stale telemetry, concurrent reservation races, expiry, process crash, memory pressure and revoke; no node overcommit occurs.
12. Stress test the actual target Windows device at its measured RAM capacity. On the currently known 16-GB-class laptop, qualify one worker first and expand only through matched 1/2/4/8-worker trials; do not prescribe a fixed active worker count in advance.
13. Report P50/P95/P99 process RAM, peak host commit, OS available RAM, page-fault/pressure indicators, foreground responsiveness, worker completion rate, evaluator wait, queue latency and accepted tasks/hour.
14. Compare sequential and parallel runs at matched task mix; promote concurrency only where accepted-task goodput improves without memory pressure, quality regression or recovery failure.
15. Verify 1,000 logical task records with bounded process count, memory footprint, queue lag, fairness and restart replay. This does not claim 1,000 active OS workers.
16. The evaluator runs independently and keeps reserved memory/CPU capacity even under worker saturation.
17. ChatGPT escalation is invoked only for configured ambiguity/strategy classes; LLM disabled mode still handles routine dispatch, pause, stop, dedupe and verification.
18. All UI, local API and OS grants are tested with fake/synthetic tasks first. Real-device tests require explicit pairing and task-specific approval.
19. No merge, production deployment, auto-spend, auto-install, arbitrary admin action or unapproved external side effect.

## 10. Delivery path

- **D0 — Reconcile:** audit W1-01, W1-09..14, W2-07..09, W2-12..14, #87 and #123; freeze exact reusable APIs and current implementation truth.
- **D1 — Operator shell:** implement tray/always-on-top overlay/global hotkey, pairing status, event inbox and emergency local STOP; no general automation yet.
- **D2 — Approval bridge:** connect UI cards to existing LocalPcAccessRequest/CapabilityGrant and DecisionReceipt; add typed ActionPlan preview/hash, one-time/task/workspace-session decisions and revocation.
- **D3 — Event supervisor:** wire canonical events, deterministic P0–P3 routing, atomic projections/cursors, process-tree confirmation and restart recovery.
- **D4 — Resource-aware execution:** wire W2-13 reservations to live Windows telemetry and W2-14 admission; add adaptive memory floors, P95 workload memory estimates, fairness, evaluator reserve and overload recovery.
- **D5 — Verification fast path:** clean evaluator execution, Patch Bundle integrity, targeted-test ladder, EvaluationReceipt and bounded verification queue.
- **D6 — Qualification:** 16-GB-class Windows baseline, 1/2/4/8 worker trials, 1,000 logical records, failure injection, owner-responsiveness and accepted-goodput report.
- **D7 — Optional reasoning transport:** local MCP adapter and Free clipboard handoff, sharing the same read/proposal APIs and no privileged direct execution.

Each delivery is independently testable. Keep production-ready-default-off, live_enabled=false, sign_enabled=false, send_enabled=false, execution_authority=NONE and auto_merge=false until separately qualified and owner-approved.

## 11. Non-goals

- No second EventStore, scheduler, task ledger, memory archive or PC Agent.
- No unlimited global “approve all” permission.
- No silent PC observation, keylogging, credential scraping or hidden media capture.
- No using 100% of physical RAM, pagefile thrashing or killing foreground user applications to increase worker count.
- No cross-node RAM pooling.
- No 1,000 permanent worker processes or GPU decode streams just because there are 1,000 logical tasks.
- No LLM call per event/heartbeat.
- No model-generated permission escalation or evaluator self-approval.
- No merge, deployment, paid spend, wallet signing, transaction sending or financial side effect.
