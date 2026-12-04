# Historical Parallel Coding Agent Wave 01 — Superseded by Unified Agent System

> **Status correction:** this file is preserved as historical implementation context. Use `docs/mission/UNIFIED_AGENT_SYSTEM_BUILD_CHARTER_2026-12-04.md`, its machine-readable wave manifest and single-trigger prompt as the authoritative dispatch contract for the consolidated one-PR mission. The old branch list and PR #89 integration target below are not evidence that agents are running or that those branches are current. Revalidate every SHA and task branch before reuse.


**Status:** READY FOR PARALLEL CHAT DISPATCH — shared GitHub coordination channel and four isolated remote task branches prepared; no agent sessions or live workers have been started.  
**Integration target:** Miniature Inference PR [#89](https://github.com/BobIvans/miniature-infrence/pull/89), Draft, single integration PR.  
**Target branch:** `feat/krypton-autonomous-coding-loop-2026-12-03`  
**Original branch creation SHA:** `02ddb55b453c5616e5bd4cb5905ff0d053e8acdd`  
**Current task-branch start SHA:** `5db5c4ebaf43173fd3e9b650941038f7b6d7886f` (all four branches fast-forwarded together to the latest PR head before work begins)  
**Shared coordination channel:** PR #89 Conversation — agents publish CLAIM / QUESTION / BLOCKED / HANDOFF messages there.  
**Knowledge source:** the versioned Miniature Inference repository at the dispatch base SHA, plus explicitly pinned source documents/repositories listed below.  
**Parent stack:** PR #89 is stacked on Krypton Control Center PR #87. Do not retarget to `main` or merge it independently of its parent chain.  
**Studious producer reference:** PR [#723](https://github.com/BobIvans/studious-pancake/pull/723), exact reported head `f9b6983e1fe844d7bb07a2c5de0aa0d49f88bd68`; still Draft/unmerged.

## 1. What “parallel” means in this wave

Parallelism is for **independent engineering chats and isolated Git worktrees**. Four implementation agents may inspect, implement and run offline tests at the same time because each owns a disjoint file surface. A fifth agent performs an independent, read-only security review after the patches are ready.

It does **not** change the current runtime contract:

- `AutonomousCodingLoop` remains bounded and sequential; runtime fan-out stays at 1.
- Do not run multiple serving engines or benchmark jobs concurrently on one MI300X. GPU qualification is an exclusive, separately approved experiment.
- One integration owner applies accepted commits from the four agent branches to PR #89 serially, resolves conflicts and runs the complete CI suite.
- Each agent may push commits **only to its own pre-created task branch** listed below. No agent may push to the PR #89 integration branch, create PRs, merge, deploy, provision compute, activate paid providers, expose or use secrets, sign or send transactions, or publish anything.
- Cross-agent communication is asynchronous through the PR #89 Conversation. Chats do not have a private direct-message channel to one another; the PR discussion is the shared message bus.

This wave targets the evidence gaps between the current SIMULATED loop and a safely qualified local coding run. It does not claim that production or unattended coding is already enabled.

## 2. Shared knowledge, communication and artifact transport

### Shared source of truth (read path)

The shared engineering library is the **Git repository**, not hidden chat memory and not a private attachment in one conversation. Every chat must clone/fetch the same repo and read files from the exact integration base SHA. Start with `AGENTS.md`, `README.md`, the linked "Read this first" documents, architecture contracts, existing worker/evaluator code and the task-specific source list. Use GitHub code search or local `rg`/symbol search rather than asking another chat to paste repository content.

For Studious data, read PR #723 and inspect the producer source at the pinned reported SHA `f9b6983e1fe844d7bb07a2c5de0aa0d49f88bd68`. Do not assume it is merged or that a fresh capsule exists. Do not treat ChatGPT Library files as automatically mounted into a coding-agent worktree; a file becomes shared project knowledge only after it is placed in the repository or explicitly uploaded to the handoff branch.

### Shared message bus (agent-to-agent)

Use the **Conversation tab of PR #89** as the shared asynchronous channel: https://github.com/BobIvans/miniature-infrence/pull/89 . Each chat should read the latest comments before starting work and before finalizing a handoff. Post short tagged messages:

- `[WAVE1][A][CLAIM]` — task started, exact base SHA, branch and scope.
- `[WAVE1][A][QUESTION]` — interface question; include file/symbol and proposed choice.
- `[WAVE1][A][BLOCKED]` — blocker, reproduction, and what decision is required.
- `[WAVE1][A][HANDOFF]` — commit SHA, changed files, tests, and limitations.
- `[WAVE1][E][REVIEW]` — findings ranked BLOCKER/HIGH/MEDIUM/LOW.

Replace `A` with `B`, `C`, `D` or `E`. Do not send secrets, full prompts, whole repository dumps or huge logs in comments. Link to files and commits instead. The coordinator answers interface questions in the same PR conversation so every agent sees the decision. A chat cannot silently assume that another chat has seen a message; cite the comment URL or restate the decision in the task handoff.

### Per-agent upload / read branches

Four remote branches were initially created from `02ddb55b453c5616e5bd4cb5905ff0d053e8acdd`, then fast-forwarded together to the current PR head `5db5c4ebaf43173fd3e9b650941038f7b6d7886f` before any agent started. This is the shared task base SHA. Each worker has write access only to its own task branch:

| Worker | Remote branch | Work package |
|---|---|---|
| A | `codex/krypton-wave1-a-worker-isolation` | Worker isolation |
| B | `codex/krypton-wave1-b-docker-qualification` | Docker host qualification |
| C | `codex/krypton-wave1-c-capsule-bridge` | Capsule handoff |
| D | `codex/krypton-wave1-d-hermes-evidence` | Hermes runtime evidence |

From the Miniature Inference clone, each chat fetches **only its own branch** and creates its own worktree:

```powershell
$Repo = (Get-Location).Path
$TaskBranch = "codex/krypton-wave1-a-worker-isolation" # replace with assigned branch
$Folder = "krypton-wave1-a-worker-isolation"          # unique folder for this chat
$Worktree = Join-Path (Split-Path $Repo -Parent) $Folder
git -C $Repo fetch origin $TaskBranch
if ($LASTEXITCODE -ne 0) { throw "Could not fetch task branch" }
git -C $Repo worktree add --track -b $TaskBranch $Worktree "origin/$TaskBranch"
if ($LASTEXITCODE -ne 0) { throw "Could not create isolated task worktree" }
```

At handoff, the agent commits and pushes **only its own branch**, then posts the commit SHA in PR #89 Conversation. This makes its code and handoff files readable to the other agents and integrator. It does not update PR #89. The integration owner fetches and inspects the commit, runs tests, and cherry-picks accepted commits one at a time into the PR #89 branch.

This upload path requires that the coding session has GitHub write permission to the repository. If it has read-only access or cannot push, it must not work around the restriction: return a `.patch` file and SHA-256 as a chat attachment to the coordinator, who can stage it for review. Do not use shared ChatGPT Library as the only source-control channel.

### Handoff package format

Each agent adds `artifacts/krypton-wave-01/<TASK_ID>/HANDOFF.md` on its own branch containing: exact base SHA, task branch, commit SHA, changed paths, implementation summary, exact offline test commands/results, whether any behavior is simulated, known limitations, open interface questions and explicit statement `EXTERNAL_CALLS_OR_SPEND: NONE`. Keep large logs outside Git; include concise excerpts and SHA-256 hashes, never secrets.

## 3. Work packages

### Agent A — Worker isolation boundary

**Task ID:** `KRY-W1-A-WORKER-ISOLATION`  
**Goal:** Design and implement a fail-closed isolation adapter for the Hermes worker process so that a linked Git worktree is no longer misrepresented as an OS sandbox.

**Owned paths (new files only):**
- `src/inference_factory/workers/sandbox/`
- `tests/test_worker_sandbox_policy.py`
- `docs/krypton/WORKER_SANDBOX_QUALIFICATION.md`

**Inspect first:** `workers/base.py`, `workers/hermes_worker.py`, `workers/hermes_runner.py`, the current lease/halt callbacks and existing Docker evaluator policy.

**Required behavior:**
- Define a narrow typed sandbox launch contract: exact task/base SHA, owned paths, workspace, artifact directory, process limits, network policy, timeout and termination policy.
- Fail closed when the requested isolation backend is absent, unverified or configured to permit an unbounded host process.
- Prevent the worker from receiving shell/browser/MCP/signing/payment/transaction capabilities; preserve file-only Hermes tool policy.
- Define process-tree cancellation and cleanup behavior, including halt, lease loss, timeout and worker crash.
- Keep provider access separate from workspace access. Any allowed model endpoint exception must be explicit, narrowly scoped and documented; do not silently enable general outbound network.
- Add offline policy tests for missing backend, invalid scope, symlink/path escape, limit violations, cancellation and cleanup.

**Do not:** modify `hermes_runner.py`, `hermes_worker.py`, `control_plane/swarm.py`, shared contracts or the Chrome UI in this task. Do not claim real OS/container isolation from unit tests. Do not launch Hermes or connect to a model.

**Acceptance:** offline tests pass; the module reports an explicit qualification state such as `UNQUALIFIED` until a host-side isolation receipt exists; docs distinguish policy tests from actual host sandbox evidence.

### Agent B — Real Docker evaluator host-qualification harness

**Task ID:** `KRY-W1-B-DOCKER-QUALIFICATION`  
**Goal:** Add a separate, opt-in host qualification path for the existing `DockerSandboxEvaluator`. The current FakeDocker tests remain useful but are not evidence that a real Docker daemon or image was exercised.

**Owned paths (new files only):**
- `tools/qualification/docker_evaluator_preflight.py`
- `tests/test_docker_evaluator_host_qualification.py`
- `docs/krypton/DOCKER_EVALUATOR_HOST_QUALIFICATION.md`

**Inspect first:** `evaluation/docker_sandbox.py`, its configuration and tests, Docker CLI invocation policy, and the repository test conventions.

**Required behavior:**
- Default invocation is preflight/dry-run only; real container execution requires a second explicit opt-in and a unique operator approval reference.
- Require a locally present image by exact `name@sha256:<digest>`; never pull, build or resolve a floating tag.
- Verify that the Docker endpoint is local (allowed Unix socket or Docker Desktop named pipe); reject remote TCP/SSH contexts.
- Use only a disposable fixture repository and harmless acceptance test. Preserve `network=none`, non-root identity, read-only root/candidate mounts, dropped capabilities, no-new-privileges and CPU/RAM/PID/time/output bounds.
- Emit a machine-readable receipt with daemon/client version, image digest, test target/base SHA, candidate SHA, exit code, duration and bounded log digest. Missing Docker/image must result in `BLOCKED` or `UNQUALIFIED`, never a fake PASS.
- Keep live-host tests opt-in and excluded from normal GitHub CI. Unit tests use a fake runner and prove the default path does not start a container.

**Do not:** modify `evaluation/docker_sandbox.py` or existing evaluator tests in this task. Never pull images, access remote Docker, mount the Docker socket inside a container or run against a user project checkout. Do not execute this qualification from the chat.

**Acceptance:** ordinary CI remains offline; no-Docker path is safe; explicit host path is narrowly gated; docs give a reproducible operator procedure and accurately state what the receipt proves and does not prove.

### Agent C — Studious capsule producer/consumer receipt bridge

**Task ID:** `KRY-W1-C-CAPSULE-BRIDGE`  
**Goal:** Make the existing read-only Studious export and Miniature's explicit local pin interoperable through a verifiable handoff receipt, without creating a second graph or enabling automatic cross-repository writes.

**Owned paths (new files only):**
- `src/inference_factory/repo_intel/capsule_handoff/`
- `tests/test_capsule_handoff_receipt.py`
- `docs/krypton/CAPSULE_PRODUCER_CONSUMER_RUNBOOK.md`

**Inspect first:** `repo_intel/pinned_capsule_resolver.py`, `repo_intel/studious_capsule.py`, the producer PR #723 and its exact exporter implementation/receipt schema at `f9b6983e1fe844d7bb07a2c5de0aa0d49f88bd68`.

**Required behavior:**
- Reuse the current capsule format and `load_capsule` verifier; do not invent a parallel RepoIntel graph, index or context-pack format.
- Define a handoff manifest binding the producer repository identity, exact producer commit SHA, export task/budget, capsule file path, byte length and recomputed `pack_sha256`.
- Treat producer receipt and capsule contents as untrusted input. Verify the digest from the local bytes and verify all source-SHA claims against the operator-supplied pin.
- Import only from an explicit local path. No GitHub polling, implicit download, auto-refresh, branch-following, heuristic capsule selection or producer-repository mutation.
- Include negative tests for digest mismatch, producer SHA mismatch, missing receipt fields, path traversal/symlink and oversized content.
- Keep PR #723 untouched. Do not assume it is merged; the producer remains Draft/unmerged.

**Do not:** modify the existing resolver or shared capsule schema in this task. Do not fetch a capsule over the network, build/refresh the Studious graph, or claim a live producer/consumer run.

**Acceptance:** offline tests prove deterministic local handoff and all negative cases; runbook shows how an operator exports at the exact producer SHA and pins the resulting local artifact; status remains `UNQUALIFIED` until an actual exact-SHA export/import receipt is produced.

### Agent D — Hermes context and provider-limit evidence

**Task ID:** `KRY-W1-D-HERMES-EVIDENCE`  
**Goal:** Strengthen evidence semantics around Hermes context capacity, server-enforced output caps and measured usage without weakening the existing preflight.

**Owned paths (new files only):**
- `src/inference_factory/workers/qualification/`
- `tests/test_hermes_runtime_evidence.py`
- `docs/krypton/HERMES_RUNTIME_QUALIFICATION.md`

**Inspect first:** `workers/hermes_runner.py`, `workers/hermes_worker.py`, `HermesRunConfig`, current run receipts and the configured local inference profile.

**Required behavior:**
- Preserve the existing gates: verified context >= 64,000 tokens, qualified hardware evidence, and a server-enforced output token cap with a separate evidence reference.
- Separate a configured value from a verified value. A config file, model card or user assertion alone must not become a runtime qualification receipt.
- Define an evidence record binding model/revision, tokenizer identity, endpoint identity (redacted; never store secrets), context window, output cap, evidence source and observation time.
- Validate missing, stale, mismatched and contradictory evidence. Treat unknown as unknown, not zero or verified.
- Keep input, cached-input and output tokens separate; code-output tokens remain unavailable unless a tested classifier is implemented.
- Add fixtures and negative unit tests only. No provider API calls or model sessions.

**Do not:** modify `hermes_runner.py`, `hermes_worker.py`, serving profiles or credentials in this task. Do not claim Inkling/MI300X throughput, 30M tokens/hour, Sonnet equivalence or context qualification from synthetic evidence.

**Acceptance:** all offline evidence-policy tests pass; docs identify the exact external evidence still needed; execution remains blocked when any required proof is absent.

## 4. Independent reviewer — read-only security/evidence pass

**Task ID:** `KRY-W1-E-INDEPENDENT-REVIEW`  
**Mode:** read-only; starts after A–D provide commit SHAs or patch artifacts.  
Review the resulting diff and tests without changing implementation files. Check: task/file scope overlap, prompt-injection boundaries, shell and network reachability, credential exposure, path/symlink escape, process-tree cleanup, Docker socket isolation, digest/source pinning, budget semantics, stale receipts and whether tests accidentally label simulated behavior as qualified. Return findings ranked `BLOCKER / HIGH / MEDIUM / LOW`, with file/line references and one minimal reproduction for each blocker. The reviewer must not author the feature it is evaluating.

## 5. Integration sequence and gates

1. Coordinator freezes the exact PR branch SHA and verifies the four worker branches are based on it.
2. A–D read the source repository and PR comments, work in their own worktrees, push only their own task branch and post a HANDOFF comment with the exact commit SHA.
3. Integrator reviews ownership and the independent reviewer findings.
4. Integrator cherry-picks accepted commits **one at a time** into the single PR #89 branch. Resolve shared-interface changes serially.
5. Run formatting/lint, `compileall`, the complete pytest suite and the Python 3.12/3.13 GitHub Actions workflow at the resulting exact head.
6. Re-check PR #89 head, parent #87, Draft state, mergeability and CI. Do not merge.

**Do not start a real worker run until** worker isolation, Docker host qualification, local capsule provenance and Hermes/provider evidence each have their own real receipts and explicit operator approval. GPU runtime benchmarking remains a separate exclusive experiment with its own spend cap and teardown plan.

## 6. Required return format from every implementation chat

```text
TASK_ID:
BASE_SHA:
TASK_BRANCH:
COMMIT_SHA:
CHANGED_FILES:
IMPLEMENTED:
TESTS_RUN:
TEST_RESULTS:
SIMULATED_OR_REAL:
EXTERNAL_CALLS_OR_SPEND: NONE (otherwise explain and stop)
SAFETY_DEFAULTS_CHANGED: NO
KNOWN_LIMITATIONS:
BLOCKERS:
```

A coding chat is not complete because it generated code. It is complete when the exact diff, tests, base SHA, known limitations and independent review are available to the integration owner.

## 7. Copy/paste starter prompt for each parallel chat

Use the relevant Agent A, B, C or D section above as the task charter. Paste this common preamble into each separate coding chat:

> You are one implementation agent in Krypton Parallel Coding Agent Wave 01 for `BobIvans/miniature-infrence`. Read `AGENTS.md` before editing. Read the latest PR #89 Conversation comments before starting and before handoff. Use only your assigned remote task branch and isolated worktree; never use `main` as the base. Read source files from the shared repository and check for recent coordinator decisions. Do not edit shared interfaces or another agent's paths. Keep tests offline and deterministic. Do not run Hermes, call model/provider APIs, start Docker containers, rent GPUs, spend money, access secrets, change live/sign/send defaults, push to any branch except your own pre-created task branch, create PRs, merge or deploy. Do not claim SIMULATED tests are real qualification. Commit and push only your own task branch; post the commit SHA and evidence in PR #89 Conversation. If you lack write permission, stop and return a patch attachment; do not bypass access controls. Return the exact base SHA, commit SHA, changed paths, tests and limitations in the required return format. If the task cannot be completed without violating a boundary, mark it BLOCKED and explain precisely.

---

**Current truth:** PR #89 establishes a CI-tested, simulated bounded coding loop. This dispatch document prepares independent engineering chats to close qualification gaps; it does not start them, does not increase runtime fan-out, and does not make the system production-ready.
