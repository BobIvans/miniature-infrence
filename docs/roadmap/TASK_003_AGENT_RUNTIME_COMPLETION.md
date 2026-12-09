# Task 003 — Real Worker Runtime and Evidence Completion Pack

**Status:** PROPOSED — implementation strategy only; no runtime behavior is implemented by this document.  
**Priority:** P0 local-first completion of the agent shell.  
**Depends on:** Task 001 control-plane contracts and INF-094 provider/context bridge.  
**Can proceed independently of:** MI300X model download, GPU qualification, kernel optimization and paid inference.  
**Canonical control-plane owner:** `miniature-infrence`.  
**Canonical repository-intelligence owner:** `studious-pancake` (read-only adapter; do not duplicate it).

## 1. Mission

Finish the missing operational pieces between the existing mock-tested control plane and a real, recoverable coding-worker run:

```text
validated Goal + Task
  -> durable ChangeIntent admission
  -> real Git worktree at pinned base SHA
  -> supervised provider process
  -> candidate patch + content hash
  -> clean-checkout independent evaluation
  -> evidence-bound integration commit
  -> durable usage / cost / accepted-work receipt
```

This is a targeted completion pack for the existing INF-058..INF-094 architecture. It is not permission to redesign the shell or introduce competing control planes.

The goal is not to add more agent personas. It is to make the existing shell's contracts true at the operating-system, Git, evaluator and accounting boundaries.

## 2. Existing authorities to extend — do not replace

The implementation workers must inspect the exact current PR stack and tests, then extend these owners additively:

| Responsibility | Canonical existing owner | Required extension |
|---|---|---|
| Task identity, DAG, leases and event history | `AgentScheduler` + `EventStore` | Persist/rebuild active ChangeIntent admission and its fencing state |
| Write scope and candidate workspace | `TaskWorktree` / `TaskWorktreeManager` | Real Git worktree/branch backend and immutable patch artifact |
| Admission and integration | `IntentAdmission` + `IntegrationAuthority` | Durable atomic decisions and executable six-stage integration |
| Evaluation | `Evaluator` protocol | Clean-checkout evaluator that runs protected acceptance commands against the exact candidate |
| Halt and budgets | `HaltSupervisor` + `BudgetGovernor` | OS process-tree supervision, revocation and enforced shutdown |
| Usage and goodput | `UsageReport`, `CounterSet`, committed ledger and `GoodputReport` | Real backend usage mapping and cache-aware accepted-task economics |
| Provider execution | Existing `Worker` protocol and INF-094 CLI adapters | Bind process lifecycle, artifacts and usage to task/attempt/lease IDs |

**Do not add** a second database, accounting system, scheduler, task ledger, RepoIntel graph, integration queue, memory authority or provider orchestrator. Keep SQLite WAL + content-addressed artifacts as the initial single-host substrate unless a separate measured ADR proves that it must change.

Existing `mock_implemented` work-package statuses mean the CPU/mock contract is implemented; they do not mean the real Git, external-process or independent-evaluation path is production-qualified.

## 3. Work-package execution order

The backlog entries INF-095..INF-099 are the machine-readable source of truth for dependencies and acceptance. The recommended order is:

1. **INF-095 — Real Git worktree and patch lifecycle.** Establish the real candidate artifact boundary.
2. **INF-096 — Durable ChangeIntent recovery.** Make admission, conflicts and fencing survive restart and concurrent processes.
3. **INF-097 — Clean-checkout independent evaluation and commitment evidence.** Evaluate the exact patch, not merely an artifact's existence or the base commit.
4. **INF-098 — OS-level worker process supervision.** Make cancellation and halt effective without worker cooperation.
5. **INF-099 — Backend usage reconciliation and accepted-task economics.** Fill existing counters from real provider/backend reports and optimize cost per accepted result.

INF-099 may be developed in parallel with INF-095..INF-098 once its existing `UsageReport` and accounting contracts are frozen. Packages that change shared contracts must coordinate through one designated owner and sequential integration.

## 4. INF-095 — Real Git worktree and patch lifecycle

**Scope:** replace the in-memory/scratch-only production path with a real, task-isolated Git worktree while retaining the scratch implementation as a deterministic test adapter.

### Required behavior

- Create a dedicated worktree/branch from the task's exact immutable `base_commit`; record the repository identity, canonical root, worktree path, branch/ref and base SHA.
- Never operate on the caller's primary checkout or protected integration branch from a worker.
- Validate repository root, path containment, symlinks, branch/worktree collisions and cleanup targets before Git operations.
- Enforce ChangeIntent path scope before writes and verify the actual Git diff after execution. Scope expansion requires a new admitted intent version.
- Freeze a candidate as an immutable artifact containing at least: base SHA, changed paths, binary patch (or equivalent Git object reference), patch SHA-256, candidate tree SHA, worker/task/attempt/intent IDs and creation metadata.
- Preserve untracked and generated files only when explicitly allowed by the intent; reject ignored, out-of-scope, unsafe symlink and unexpected submodule changes.
- On worker crash, retain the worktree and receipt as recoverable/quarantinable state. Do not silently delete evidence or reassign a live writer.
- Workers may create candidate artifacts in their own worktree. Only the single integration authority may apply a candidate to the integration checkout or create the integration commit. Workers never push or merge.

### Required acceptance

- Tests create two real temporary Git worktrees from one fixture repository and prove disjoint tasks cannot affect each other's working tree or index.
- Wrong base SHA, stale intent, path traversal, symlink escape, protected path, undeclared file, submodule change and scope expansion are rejected.
- The captured patch applies with `git apply --check` (or an equivalent verified Git-object operation) to a fresh checkout of the exact base and reproduces the recorded candidate tree hash.
- Candidate patch/hash is immutable and idempotently stored; replay after a crash recovers the same artifact identity.
- Worker process has no access to the primary integration checkout; an attempted direct push/merge is denied by the runtime boundary.
- Cleanup only removes a worktree whose task/lease is terminal and whose evidence has been persisted.

## 5. INF-096 — Durable ChangeIntent admission and fencing recovery

**Scope:** make the existing ChangeIntent authority recoverable from the canonical event store; remove reliance on in-memory active-state and a process-local fencing counter as authority.

### Required behavior

- Persist intent submission, version, base SHA, scope, dependency versions, admission decision, conflict IDs, policy version, expiry, lease/fencing generation, release, cancellation, expiry and supersession as append-only ledger events.
- Rebuild the active-intent projection after process restart from the event ledger. The in-memory map may remain a cache only.
- Allocate monotonic fencing generations transactionally in the canonical store. A restarted process, a second process or a stale worker must never reuse or lower a previously issued token for the same protected resource/task.
- Make admission decision + reservation atomic. A race between two overlapping intent submissions must not admit both.
- Treat `ADMITTED_SERIAL` as queued/waiting, not permission to mutate immediately. The task can start only after conflicting reservations are released/expired and a fresh durable admission confirms it.
- Re-check the current base SHA and expected dependency versions before writes and again at integration. Stale state returns `NEEDS_REPLAN`.
- Old workers with stale fencing generations cannot publish, evaluate as current, or integrate a candidate after ownership has moved.
- Preserve fail-closed behavior when the ledger or admission authority is unavailable.

### Required acceptance

- Restart tests reconstruct the exact active reservation set, expiries, conflict graph and next fencing generation from SQLite events alone.
- Multi-connection/concurrent-process tests race overlapping and disjoint ChangeIntents; no two overlapping protected writers are admitted at once.
- A stale worker attempts publish and integrate after expiry/reassignment; both are rejected.
- Duplicate submissions and repeated release/cancel/expiry events are idempotent and auditable.
- A serially admitted task cannot write before its predecessor releases the conflicting scope.
- Bounded-state/model-based tests cover admission races, expiry, restart, duplicate events, revocation and stale commit.

## 6. INF-097 — Real clean-checkout evaluator and exact commitment evidence

**Scope:** replace artifact-existence mock acceptance with a separately supervised evaluator that executes task acceptance against the exact candidate patch.

### Required behavior

- Materialize the candidate in a fresh, disposable checkout pinned to `base_commit`; apply the exact immutable patch and verify its hash/tree identity before tests.
- Obtain tests, evaluator policy and hidden holdouts from evaluator-owned protected sources, not from the worker worktree or candidate branch.
- Run declared acceptance commands as argv arrays (not interpolated shell strings) in a bounded, unprivileged environment with timeout, resource limits, restricted filesystem/network and secret redaction.
- Capture stdout/stderr, exit code, environment/build identity, test-suite SHA, command hash, patch SHA, base SHA, candidate tree SHA and artifact hashes.
- Use explicit `PASS`, `FAIL` and `INCONCLUSIVE` verdicts. Timeout, missing dependencies, evaluator saturation, invalid environment, unavailable tests or identity mismatch must not become PASS.
- Keep generation integrity and code acceptance distinct: a clean generation stream is not a passing patch; a passing test command is not permission to merge.
- Define commitment evidence with distinct fields: `base_commit`, `candidate_patch_sha256`, `candidate_tree_sha` (or candidate commit SHA when a real candidate commit exists), `evaluator_receipt_id`, `evaluator_version` and `integration_commit_sha`.
- Do not compare a field named `candidate_commit` to `intent.base_commit`. The evaluator receipt must identify the exact candidate it tested, and the integration authority must verify that same identity before commit.
- Make the six integration stages executable and separately recorded: base fetched; candidate diff matches intent; dependencies verified; protected tests passed; evaluator evidence matches candidate; integration commit created and verified.

### Required acceptance

- A passing mock artifact with no runnable tests cannot pass the real evaluator.
- A candidate patch is applied to a clean checkout and its resulting tree hash matches the submitted candidate identity.
- Mutating one candidate file after evaluation invalidates the receipt; a receipt for a different base, patch, tree, test suite or evaluator version is rejected.
- Worker-controlled test/config changes cannot weaken the evaluator's protected test suite.
- Timeouts and evaluator saturation produce `INCONCLUSIVE`, never PASS.
- Mutation tests demonstrate detection of wrong-base comparison, skipped test execution, patch substitution, test tampering and self-approval.
- Integration refuses missing, stale, mismatched or non-PASS evidence and records a verified integration commit SHA only after all gates complete.

## 7. INF-098 — Process supervision, capability revocation and out-of-band halt

**Scope:** extend the current durable halt event into an OS-enforced worker supervisor.

### Required behavior

- Register every worker process tree against goal/task/worker/attempt/lease/intent IDs, executable identity, argv hash, working directory, start time and granted capabilities. Do not record secrets or raw credential values.
- Launch with a fixed argv list, minimal allowlisted environment, explicit cwd, bounded stdout/stderr artifacts and task-scoped permissions.
- Enforce deadlines, resource limits, cancellation and lease expiry at the process boundary.
- On halt/revocation: stop new dispatch; reject new tool calls at the tool service; revoke short-lived grants; cancel queued work; signal active process groups/job objects; escalate to forceful termination after a bounded grace period; wait for process-tree exit; detect and report orphaned descendants.
- Implement supported process-tree termination on each target OS (for example POSIX process groups on Linux and Job Objects on Windows). Unsupported enforcement must be explicit and must not be reported as a successful hard stop.
- Persist stop request, actor, reason, policy version, targeted process IDs, signals/actions, exit evidence and final state. A worker cannot resume itself or clear an operator halt.
- Re-check authorization immediately before every side-effecting tool operation. Prompt text, MCP metadata or remote-agent claims are not authorization.
- Be honest about side effects already completed before revocation: termination cannot roll back an external operation. Side-effecting adapters must use idempotency keys/receipts and, where possible, transactional prepare/commit or compensating actions.

### Required acceptance

- Fake non-cooperative workers spawn child/grandchild processes, ignore graceful termination and attempt tool calls after revocation.
- Halt prevents new dispatch/tool calls, terminates the entire process tree within the configured bound and verifies no descendants remain.
- Restart while halted remains halted until explicit operator resume.
- Lease expiry and credential revocation block publication and side effects even when a worker process is still alive.
- Fault injection covers races between halt and dispatch, halt and tool invocation, timeout and process spawn, and operator restart.
- Security tests prove workers cannot edit supervisor policy, revoke their own stop state or mint new capabilities.

## 8. INF-099 — Real usage reports and cache-aware accepted-task economics

**Scope:** fill the existing accounting contracts from actual backend/provider usage; do not create another accounting subsystem.

### Canonical fields to preserve

- `input_tokens`
- `cached_input_tokens`
- `uncached_prefill_tokens`
- `output_tokens`
- `code_output_tokens`
- `reasoning_output_tokens`
- `draft_tokens`
- `accepted_draft_tokens`
- `rejected_draft_tokens`

### Required behavior

- Extend the existing `UsageReport` → `CounterSet` → committed ledger/goodput path. Keep one canonical accounting contract.
- Parse the actual usage payload exposed by each provider/backend and record source, schema/adapter version, request ID, model/provider/runtime identity and measurement status.
- Preserve absent values as `UNAVAILABLE`/null. Never estimate token counts from characters, assume cached tokens, or manufacture usage from a prompt length.
- Keep cached input distinct from uncached prefill. Only derive one from another when the pinned provider's documented usage semantics establish the exact relationship; otherwise preserve both independently or mark unavailable.
- Keep output tokens distinct from input/cache/prefill. Count `output_tokens` once as committed generated output only when the generation integrity rules allow the attempt to commit.
- Keep `accepted_draft_tokens` and `rejected_draft_tokens` as separate subsets/counters. Never add either a second time to `output_tokens`; rejected drafts never count as committed output.
- Keep provider prompt-cache accounting separate from local GPU KV residency/reuse/eviction/recompute. A cached-input counter does not prove a local KV hit.
- Record cache identity, hit/miss and KV residency/eviction/transfer telemetry only when the backend actually exposes it; otherwise mark it unavailable.
- Join usage and runtime cost to task/attempt/worker/goal and evaluator receipt. Report model/tool calls, wall time, queue time, test/evaluation time and outcome.
- Optimize context and routing for cost/time per independently accepted task or patch, not minimum prompt length. A shorter prompt that destroys prefix reuse or causes extra turns may be more expensive.
- Report `cost_per_accepted_task` and `cost_per_accepted_patch` only from actual spend/known tariff and accepted outcomes. Unknown pricing is `UNPRICED`; do not invent dollar values. Keep cached-input billing and self-hosted KV residency as different cost/telemetry layers.
- Compare stable-prefix/dynamic-suffix, full cached context, progressive tool discovery and compaction only through matched tasks/replay with the same model, repository SHA, tool versions, budgets and independent evaluator.

### Required acceptance

- Fake provider fixtures cover cached/fresh usage, absent fields, alternate schema versions, malformed usage and non-zero exits without external calls.
- All nine canonical counters round-trip without field merging or double counting; unavailable measurements stay unavailable.
- Accepted draft tokens are not added twice to committed output; rejected drafts never contribute to committed output.
- Cache billing and GPU KV residency are shown as separate measurements.
- A failed integrity attempt receives no committed-output credit; a passing generation with a rejected patch may retain token-level generation telemetry but does not count as an accepted task/patch.
- Cost per accepted task is unavailable/unpriced when spend or tariff evidence is unavailable.
- Matched replay demonstrates whether context changes reduce total cost/time per accepted task while preserving patch quality; prompt-size reduction alone cannot pass.
- Existing accounting/goodput tests remain green; no second counter schema, ledger or cost database is introduced.

## 9. Cross-package integration gate

A complete Task 003 vertical slice must demonstrate, from a clean process:

1. Submit and deterministically validate one Goal + Task.
2. Admit a versioned ChangeIntent durably and allocate a fencing generation.
3. Create a real Git worktree at the exact base SHA.
4. Launch a fake provider worker through the existing Worker protocol under OS supervision.
5. Capture a patch artifact and exact patch/tree hashes.
6. Restart the shell and recover task, lease, intent, worktree and process outcome without accepting stale results.
7. Run independent tests in a clean checkout against that exact patch.
8. Verify the evaluator receipt and all integration gates, then create one controlled integration commit.
9. Persist exact backend usage counters (or explicit UNAVAILABLE values), time/cost and accepted-task outcome.
10. Replay the evidence chain and verify every receipt refers to the same task, attempt, base, candidate and integration result.

The end-to-end test must include worker crash, stale lease, duplicate event, overlapping scope, candidate substitution, evaluator timeout, non-cooperative child process, halt/restart and unavailable provider usage.

## 10. Operating constraints and non-goals

- Local-first; CPU and fake-provider tests must complete with zero GPU/cloud spend.
- No live provider call, cloud launch, model download, paid API, public deployment or external side effect during offline qualification.
- No production credentials, wallet keys, signer, sender, borrowing or financial execution authority in workers.
- No automatic merge; keep PRs Draft until owner review and explicit merge approval.
- Do not introduce Temporal, Redis, NATS, PostgreSQL, Kafka, Kubernetes, A2A federation or a second framework merely to complete this local slice.
- The existing Studious Pancake graph remains the read-only canonical RepoIntel owner.
- Existing `mock_implemented` packages remain accurately labeled as mock-tested; the new packages qualify the real runtime path rather than retroactively claiming the mocks were production infrastructure.

## 11. Deliverables and reporting

Each implementation PR must include:
- exact base/head SHA and package IDs;
- files/interfaces owned and dependency proof;
- positive, negative, regression, concurrency and crash-recovery tests;
- real Git/evaluator/process/usage receipts as applicable;
- mutation results for the changed control behavior;
- exact limitations and UNAVAILABLE fields;
- rollback instructions and clean-checkout reproduction commands.

The completion report must separate **implemented**, **mock-tested**, **real-local-tested**, **provider-tested** and **hardware-qualified**. A mock receipt is never promoted by renaming its label.

