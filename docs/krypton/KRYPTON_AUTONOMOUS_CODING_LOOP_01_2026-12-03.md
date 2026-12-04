# KRYPTON-CODE-LOOP-01 — bounded autonomous coding loop

**Status:** implementation candidate, Draft PR stacked on Krypton Control Center #87.  
**Repository:** Miniature Inference.  
**Base SHA:** `01a468d8045ad4e14782a4e5732d44b5455d01be`.  
**Canonical owners:** Miniature owns TaskGraph, AgentScheduler, EventStore, budgets, halt and evaluator contracts. Studious owns RepoIntel graph and read-only capsule production.

## What this change implements

- Adds a bounded sequential dispatcher over the existing DAG and canonical task ledger.
- Keeps plan-only as the default. Worker execution requires `execute=True` and a unique operator approval reference.
- Checks the exact scheduler/repository SHA, goal ownership, non-empty owned paths, worker capability and distinct evaluator identity.
- Executes one task at a time. Dependencies become ready only when their predecessor has an ACCEPTED evaluator verdict.
- Records run start, task dispatch and run finish in EventStore. The raw approval reference is never stored; only its SHA-256 digest is recorded.
- Stops on halt, worker interruption, failed/retryable candidate or evaluator rejection. No automatic retry is performed.
- Limits a run to 32 task attempts and uses concurrency fan-out one.
- Never commits, pushes, creates a PR, merges, deploys, signs or sends transactions.
- Labels MockWorker/MockEvaluator outcomes as SIMULATED. A non-mock adapter is not automatically labelled production-qualified.

## Lease lifecycle correction

The existing single-task runtime now:
- returns RUNNING tasks to READY and releases the lease when halt is observed after claim but before worker start;
- releases the lease after a worker returns a retryable non-accepted candidate;
- records retryable state and releases the lease if evaluator invocation fails;
- retains the lease on a worker crash so expiry/recovery can advance the fencing token;
- continues to rely on the scheduler's fenced submit and independent evaluation transitions.

## Hierarchical task-budget enforcement

- A task governor is the intersection of the requested task envelope and the parent worker/goal envelope.
- The effective child limit is the stricter value for each token, output, tool-call, model-call, runtime, fan-out, depth and cost dimension.
- Task usage propagates into the worker and goal governors. A task cannot widen a parent limit.
- Reserved goal tokens are not passed into the task child envelope.
- The Hermes adapter still records and charges its measured session after the model run; this is accounting/admission evidence, not a provider-side streaming kill switch.


## Independent Docker evaluator and pinned RepoIntel resolver

The same Draft branch now also adds two runtime adapters:

### DockerSandboxEvaluator

- Rebuilds a clean candidate checkout from the exact base SHA using local Git object transfer only.
- Loads exactly one content-addressed patch artifact for the task; checks patch SHA and base SHA.
- Checks every changed path against task owned paths and rejects changes to evaluator policy files, including `tests/**`, `conftest.py`, `pytest.ini`, `pyproject.toml`, `tox.ini`, `setup.cfg`, `sitecustomize.py` and `usercustomize.py`.
- Verifies acceptance test targets exist at the immutable base SHA before applying the candidate patch.
- Accepts only a narrow pytest or compileall command grammar; no shell, arbitrary Python, command chaining, arbitrary plugin options or paths outside `tests/`.
- Requires an exact `name@sha256:<digest>` image already present locally; it never pulls images.
- Uses only an explicitly allowed local Docker Unix socket or Docker Desktop named pipe; remote TCP/SSH Docker contexts are denied.
- Runs as UID/GID 65532, with `--network=none`, read-only root filesystem, read-only candidate bind mount, dropped Linux capabilities, no-new-privileges, bounded memory/CPU/PIDs and a small writable tmpfs.
- Uses a temporary empty Docker CLI config, does not forward host credentials/environment, does not mount Docker socket, and runs Python isolated mode before adding only `/workspace` to import path.
- Bounds captured output, applies a wall-clock timeout, and removes a still-running container by CID after timeout.
- Creates an ephemeral local candidate commit and stores bounded logs plus a receipt containing base SHA, candidate SHA, patch SHA, image digest, exit code, duration and log digest.

This is a defense-in-depth local Docker evaluator, not a proof against kernel/container escape or a substitute for a dedicated isolated VM runner. The host Docker daemon and pinned evaluator image remain trusted infrastructure. The Docker engine itself has not been exercised by this GitHub CI; tests use a fake Docker CLI and real local Git.

### PinnedStudiousCapsuleResolver

- Requires an explicit operator pin per task ID: relative local file path, exact external Studious repo SHA and exact capsule pack SHA-256.
- Revalidates the capsule through Miniature's existing `load_capsule` consumer, with file/content byte limits.
- Rejects missing task pins, wrong SHA/digest, duplicate path pins, symlink traversal, non-canonical paths and paths outside the designated capsule root.
- Never calls GitHub, never refreshes/builds RepoIntel, never copies the graph and never picks a capsule heuristically.

The operator must still export a fresh capsule from a reviewed/accepted Studious exact SHA and place it in the local capsule directory with an explicit pin. The producer #723 is CI-green but remains Draft/unmerged; no live cross-repository task execution is claimed.

## Explicit non-claims and remaining gates

This is a bounded orchestration and evaluator implementation candidate, not yet an unattended production coding system.

1. **Worker isolation:** Hermes #18 still runs in a linked Git worktree on the host; it is not itself inside the Docker evaluator container. Before unattended operation against private workspaces, qualify a worker sandbox/VM with filesystem, network, process-tree and resource isolation plus cleanup.
2. **Evaluator:** `DockerSandboxEvaluator` is implemented. It rebuilds an exact-base candidate, verifies patch SHA and owned paths, protects test policy files, allows only narrow pytest/compileall commands, requires a locally present digest-pinned image and uses a local Docker socket, `network=none`, read-only mounts/root, non-root UID, dropped capabilities and resource limits. CI uses a FakeDocker adapter; the real Docker daemon and pinned image have not been qualified on a host. The old `MockEvaluator` remains artifact-existence-only.
3. **Producer/consumer:** Studious #723 is CI-green at exact head `f9b6983e1fe844d7bb07a2c5de0aa0d49f88bd68`, but remains Draft/unmerged. Miniature now has `PinnedStudiousCapsuleResolver` for explicit per-task local path + exact repo SHA + capsule pack SHA pins. A fresh export from a reviewed/accepted producer SHA must still be placed and pinned before live two-repository execution is claimed.
4. **Context compatibility:** Hermes requires 64K+ verified context; the current 33,280-token Inkling profile does not satisfy this. A separate verified 64K+ profile is needed.
5. **Inference/budget enforcement:** Hermes currently charges measured usage after the session; this is not a provider-side streaming aggregate spend kill switch.
6. **Real runtime:** the new end-to-end test uses a FakeHermes model invocation and FakeDocker CLI. It proves deterministic adapter/orchestration wiring only; no real model call, Docker container, GPU, MI300X or cloud resource was used. Keep all outcomes labelled SIMULATED / UNQUALIFIED until those runtime gates pass.

## Validation to require

- plan-only leaves READY tasks unchanged and writes no execution event;
- missing approval and reused approval references are denied;
- sequential dependent DAG executes in order in SIMULATED tests;
- halt before dispatch creates no worker dispatch;
- retryable worker failure releases the lease and pauses the run;
- duplicate evaluator/worker identities are rejected;
- lease expiry, crash recovery and stale fencing regression suite remains green;
- clean-checkout, sandboxed command evaluator and capsule producer/consumer integration are separately verified before promoting to unattended mode.

## Safety defaults

Keep `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, and `execution_authority=NONE`. No merge is requested.
