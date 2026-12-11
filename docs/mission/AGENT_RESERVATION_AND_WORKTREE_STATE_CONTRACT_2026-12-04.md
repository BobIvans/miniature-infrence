# Agent Reservation, Worktree Isolation and Previous-State Recovery Contract

**Mission:** `CC-MASTER-2026-12-04`  
**Canonical parent PR:** Miniature #94  
**Owner:** Miniature scheduler and durable task/event ledger  
**Status:** Contract; no live claim service or active agent reservations are currently qualified.

## 1. Decision: one truth ledger, multiple isolated worktrees

Use one canonical mission/task/run/event ledger and one current-state projection. Every agent and the Control Center reads the same authoritative reservation state.

Do not use one shared writable checkout for concurrent coding. Use one separate Git worktree and task branch per implementation task. Git worktrees share the repository object database while providing separate working directories and indexes, reducing duplicate repository storage without allowing agents to overwrite each other's working files.

This means:

- **Single tree for truth:** one authoritative mission, task, reservation and evidence ledger.
- **Multiple worktrees for execution:** one isolated branch/worktree per concurrently editing task.
- **One integration tree:** only M1-000/the designated integrator updates the single parent PR branch.
- **Multiple retrieval projections:** exact/FTS/vector/RepoIntel/temporal indexes are rebuildable views, not independent sources of truth.

Separate agent chats do not guarantee file isolation. If they share the same checkout/worktree, they can edit the same file even when their chat histories are independent. Use a new worktree for independent tasks. Reference: https://code.visualstudio.com/docs/agents/run/worktrees.

## 2. Task claim and lease lifecycle

A task may transition:

`PROPOSED → RESEARCHED → READY → CLAIMED → IMPLEMENTING → REVIEW → EVALUATING → ACCEPTED / REJECTED / BLOCKED`

A claim is an atomic durable reservation, not a branch name and not a chat message alone.

Each claim must contain:

| Field | Meaning |
|---|---|
| `mission_id` | Parent mission ID |
| `task_id` | Stable task ID |
| `claim_id` | Unique claim/attempt identity |
| `agent_id` | Registered agent identity |
| `run_id` | Actual execution session ID |
| `repository` | Canonical code owner |
| `base_sha` | Immutable commit from which the task began |
| `branch` | Task-specific branch |
| `worktree_id` | Isolated workspace identity |
| `owned_paths` | Explicit path/prefix ownership |
| `owned_interfaces` | Schema/API/interface identifiers reserved by the task |
| `lease_id` | Unique renewable lease |
| `fencing_token` | Monotonic integer; stale workers cannot publish after reassignment |
| `status` | CLAIMED/IMPLEMENTING/PAUSED/REVIEW/BLOCKED/EXPIRED/RELEASED |
| `lease_expires_at` | Server-side expiry |
| `last_heartbeat_at` | Last accepted heartbeat |
| `checkpoint_id` | Durable resume checkpoint |
| `last_event_seq` | Event-ledger position |
| `budget_reservation_id` | Bound token/cost/runtime envelope |

A path reservation key is normalized by repository and path prefix. A claim for `src/control_plane/` conflicts with claims for descendants such as `src/control_plane/scheduler.py`. Interface/schema reservations are separate keys because two changes in different files may still conflict at the API boundary.

## 3. Atomic claim and fencing

- The coordinator asks the durable ledger to claim a READY task.
- The claim transaction verifies dependencies, owner, exact base SHA, budget, permissions and path/interface conflicts.
- A task has at most one live implementation claim for the same attempt generation.
- Conflicting path/interface write claims cannot both be active.
- A monotonically increasing fencing token is issued on each new claim generation.
- Every heartbeat, artifact handoff and integration request includes the current fencing token.
- A worker with an expired/replaced token may not publish a result or mutate the integration branch.
- Duplicate claim requests are idempotent and return the existing active claim rather than create a second worker.

For a managed PostgreSQL deployment, use one database transaction with row locks/unique active-claim constraints (and SKIP LOCKED where appropriate) for task admission. A single-process prototype may implement the same contract with its existing transactional EventStore; do not create a second ledger or let local cache become authoritative. The cloud deployment remains the source of truth.

## 4. Worktree and branch protocol

Branch convention:

`agent/<MISSION_ID>/<TASK_ID>/<ATTEMPT>`

Workspace convention:

`/workspaces/<MISSION_ID>/<TASK_ID>/<ATTEMPT>`

Every worker receives:

- exact repository and base SHA;
- unique branch and worktree ID;
- explicit owned file paths and interfaces;
- read-only paths and forbidden paths;
- dependency/parent artifact references;
- Context Capsule hash;
- resource budget, timeout and allowed tool scopes;
- evaluator commands and expected outputs.

Workers may read shared repository objects and immutable artifacts. They may not write to the parent PR branch or edit another task's reserved paths.

Use sparse checkout or task-scoped source mounting for large repositories when compatible with the required tests. Share immutable dependency/build caches only when cache fingerprints match. A shared mutable build output or test database must not be used by concurrent workers.

## 5. Patch Bundle and single-writer integration

Every coding worker returns an immutable Patch Bundle:

- mission/task/claim/run IDs;
- base SHA, branch and fencing token;
- changed paths and interface IDs;
- patch/commit hashes;
- test commands and raw result artifact IDs;
- logs and resource receipts;
- unresolved blockers and limitations.

Integration:

1. Verify the claim is still valid and the base SHA matches the task contract.
2. Verify changed paths are within the task's ownership manifest.
3. Reject stale fencing tokens and out-of-scope changes.
4. Apply one accepted patch at a time to the parent PR branch.
5. Use expected-head SHA compare-and-swap before updating the branch; on mismatch, refresh and re-evaluate rather than overwrite.
6. Run conflict checks, targeted tests and then relevant integration CI.
7. Require an independent evaluator to check the integrated candidate from a clean workspace.
8. Record ACCEPTED/REJECTED and the resulting commit/evidence receipt.

A worker can finish at the same instant as another worker without race conditions because worker branches are separate and only one integrator writes the parent branch.

Cross-repository changes must be integrated by the owner repository's own workflow; the Miniature parent mission records the external commit/PR receipt.

## 6. Previous-state and resume protocol

At session start, an agent must call/read the canonical mission snapshot and task claim state. It must not infer ownership from a branch name alone.

The snapshot includes:
- parent PR head SHA and manifest hash;
- tasks in READY/CLAIMED/IMPLEMENTING/PAUSED/REVIEW/EVALUATING states;
- active claims, owners, lease expiries and fencing tokens;
- worktree/branch/base SHA and changed-path manifest;
- latest checkpoint and event sequence;
- pending Patch Bundles and evaluator receipts;
- last known CI state and unresolved blockers.

Before claiming a task:
1. Check for an unexpired claim and live heartbeat. If present, another agent owns it; attach as read-only reviewer or choose a different task.
2. If claim is expired, inspect its branch, commits, patch artifacts and latest checkpoint.
3. Fence the old generation before any reassignment.
4. Resume from a verified checkpoint if possible; otherwise reassign with a new attempt ID while preserving old evidence.
5. Never delete or overwrite the prior agent's branch/worktree/artifacts as part of reclaim.

A UI status is `RUNNING` only when a live run ID and valid lease/heartbeat exist. Branch existence alone means only that a branch exists. A comment saying CLAIM is a notification, not authoritative reservation state.

## 7. Agent / user observability

The Agent Inspector should expose:

- active task and mission;
- agent/run/workspace IDs;
- branch, base SHA and fencing token;
- reserved paths/interfaces;
- claim time, lease expiry and last heartbeat;
- last checkpoint and event sequence;
- files read/changed, patch hash and test receipts;
- model/provider and inference request queue state;
- actual usage/cost and budget remaining;
- blocked reason, next permitted action and stop/pause status.

Provide `mission.snapshot`, `agent.reservations.list`, `task.claim`, `task.heartbeat`, `task.checkpoint`, `task.release` and `patch.submit` as authenticated API/MCP operations. Read visibility is broader than write permission; agent clients receive only their authorized task/tenant scopes.

## 8. Current repository evidence (checked 2026-12-04)

- Miniature PR #94 is the canonical one-parent mission PR; it is currently a documentation/contract PR, not the live worker service.
- PR #89 has a bounded sequential runner and a draft Wave 01 handoff guide. The guide explicitly says no agent sessions or live workers have started.
- Four branches named `codex/krypton-wave1-a-worker-isolation`, `...b-docker-qualification`, `...c-capsule-bridge`, and `...d-hermes-evidence` exist. On the audit date all four point to the same head commit `4db8362807d31c930b06f9d66db4a898cb8dc2f1`; each compares identically with main (196 commits ahead, same file set). They are prepared task-branch names, not four independently completed implementations.
- PR #89's coordination thread contains the initial launch/base announcement, but no A/B/C/D CLAIM or HANDOFF evidence was present during this audit.
- Main's `docs/roadmap/WORK_PACKAGE_BACKLOG.json` contained 25 work packages, all status `proposed`; no active claims were recorded there.
- PR #94 head had no GitHub Actions workflow runs at the time checked; CI has not yet qualified the parent mission branch.

These observations are point-in-time. Every mission start must refresh branches, PRs, claims, leases, CI and exact base SHAs. An external agent session with uncommitted edits cannot be observed from GitHub until it reports a reservation/checkpoint or pushes evidence; do not claim perfect visibility before the runtime exists.

## 9. Required tests

- Simultaneous claim race for one task: exactly one valid owner.
- Two tasks with overlapping path prefixes: one blocked/serialized.
- Two tasks on disjoint paths: both can be claimed concurrently.
- Duplicate webhook/claim retry: same claim ID, no duplicate worker.
- Expired lease: fencing increments; stale worker cannot publish.
- Reassignment: prior branch/checkpoint remains intact and reviewable.
- Two workers finishing simultaneously: one integration writer serializes commits; no lost updates.
- Expected-head SHA mismatch: compare-and-swap fails closed.
- Parent PR restart/reopen: reservations and event sequence recover.
- UI does not show RUNNING without live heartbeat and valid lease.
- Patch outside owned paths or with wrong source SHA is rejected.
