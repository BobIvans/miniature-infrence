# INF-094 — Portable Context Capsule and External Coding-Agent CLI Bridge

**Status:** PROPOSED — implementation task, not implemented by this document  
**Priority:** P0 after PR #10's control-plane/worker contracts and the existing RepoIntel adapter; this task must not wait for GPU kernel or KV-cache qualification. Start with one provider worker and one admitted task, then measure before enabling parallel fan-out.  
**Parent:** PR #10 control-plane implementation branch  
**Target repository:** `BobIvans/miniature-infrence`  
**Canonical repository-intelligence owner:** `BobIvans/studious-pancake`  
**Execution constraint:** local-first; no GPU rental, model download, paid inference call, public endpoint or provider spend during offline implementation and tests.

## 1. Mission

Complete the missing operator path between the existing `infctl` shell and real, authenticated coding-agent command-line workers.

The operator must be able to:

1. Recover a compact, evidence-backed context capsule for a project.
2. Build that capsule from the canonical Studious Pancake RepoIntel/context-pack interface, existing task/evidence records and user-supplied conversation exports.
3. Produce a short portable handoff prompt that can be pasted into a new ChatGPT/Gemini/Grok conversation or supplied to a coding agent.
4. Discover available coding-agent CLIs and verify their capabilities/authentication without printing secrets.
5. Launch a selected coding agent from the existing shell against one isolated task worktree with a bounded task, context, budget and permission grant.
6. Capture structured output, usage, exit status, artifacts and task receipts in the existing canonical ledger.
7. Resume, inspect or cancel the task through the existing operator control surface.

This is an adapter and context-bridge task. It must not create another orchestrator, task ledger, RepoIntel graph, memory authority, merge queue or independent permission system.

## 2. Existing implementation to extend

The PR #10 branch already contains the following components (their status remains whatever the PR's test receipts establish):

- `infctl` CLI and local self-test path.
- Versioned GoalContract, TaskGraph, worker capability and ChangeIntent contracts.
- Canonical task/decision ledger and budget governor.
- Worker protocol and MockWorker.
- Bounded PLAN → EXPLORE → DRAFT → REVIEW → TEST → REFINE → ACCEPT flow.
- Worktree/mutation admission boundary.
- Independent evaluator boundary.
- `RepoIntelligenceProvider` interface and `StudiousPancakeProvider` adapter.
- Hash-bound `ContextPackBuilder` and context budget components.
- Separate agent-task scheduling and inference-admission scheduling.

Do not reimplement these components. First inspect their exact contracts at the PR base SHA and extend them additively.

## 3. Canonical Studious Pancake integration — use its CLI, not a copied graph

The current Studious Pancake repository exposes the offline intelligence CLI in `src/intelligence/cli.py`:

- `repo scan --repo <path> --ref <ref>`
- `repo status`
- `repo coverage`
- `repo export --mode <mode> --goal <goal> --budget-bytes <n> --out <directory>`
- `repo delta --from <pinned-sha>`

The export writes `CONTEXT.json` in the requested output directory and returns a snapshot ID, exact repo SHA, proof information and a continuation cursor when more content remains.

### Required adapter behavior

Implement a subprocess-based, read-only `StudiousPancakeCliProvider` (or an equivalent adapter behind the existing provider protocol).

- Configure the Studious Pancake checkout, its Python 3.13 interpreter/virtual environment and its persistent `--state-root` explicitly.
- Invoke the canonical CLI using an argv array (never shell string interpolation).
- Pin every scan/export to the exact requested repository commit SHA.
- Namespace persistent state by canonical repository identity as well as repo SHA.
- Reuse an existing verified snapshot when it matches the requested SHA; do not rescan unchanged repositories unnecessarily.
- Support bounded resumable exports and continuation tokens.
- Verify the output schema, snapshot ID, repo SHA, content hashes, coverage and continuation state before adding any block to a context capsule.
- Preserve explicit `COMPLETE`, `PARTIAL`, `UNSUPPORTED_LANGUAGE`, `STALE` and `UNAVAILABLE` states.
- Never reinterpret missing or unsupported content as complete coverage.
- Keep the integration read-only. It must not edit the Studious Pancake repository or run target-repository code.
- Record the Studious Pancake commit/SHA used by the adapter and the exact CLI invocation in the context receipt.

Use the existing RepoIntel snapshot, manifest, parser, SCC grouping, history, coverage and context-pack owners. Do not copy `src/intelligence`, build a second import graph, create a second code graph or create another context archive.

### Context modes

Use the modes already supported by the canonical CLI, after verifying them at the pinned version:

- `WHOLE_REPO_INDEXED` only for bounded inventory/recovery.
- `INTERCONNECTED_FILES` for a selected seed and connected dependencies.
- `RUNTIME_PATH` for a specific runtime path.
- `TEST_IMPACT` for related test scope.
- `TECH_DEBT` for scoped debt discovery.
- `DELTA` for changes between pinned snapshots.

Prefer goal- and task-specific packs. Never send a complete repository dump to every agent.

## 4. Portable Context Capsule — continuity across new chats

Create a versioned, deterministic context-capsule schema. It should contain references and compact facts, not an unbounded copy of all history.

Minimum fields:

- capsule schema/version and deterministic capsule ID;
- creation time and expiry/freshness metadata;
- project ID and canonical repository URL/name;
- exact repository base SHA(s);
- parent goal/task IDs;
- concise objective and current next action;
- current architecture and protected constraints;
- relevant function/capability IDs and their evidence status;
- open PR numbers, titles, states, base/head SHAs and dependency relationships;
- relevant task/experiment IDs and latest verified receipts;
- relevant Studious Pancake snapshot ID, index version, coverage and source hashes;
- selected source references and compact excerpts;
- unresolved questions and blocked dependencies;
- token/byte budget and truncation metadata;
- provenance and hashes for every included block.

Generate at least two outputs:

1. A machine-readable capsule for the shell/agents.
2. A short Markdown/text handoff prompt for a new ChatGPT or other AI conversation.

The short handoff must state the exact repo and branch/commit, the current verified status, the task to execute, the required source files to read and the command to retrieve more context.

### Cross-chat limitation and privacy contract

A new ChatGPT conversation does not automatically gain access to all old private chats, Telegram history, Gemini or Grok sessions. The shell may ingest only:
- files the user exports or supplies;
- connected sources for which explicit authorization exists;
- repository artifacts accessible through the connected GitHub account.

Do not claim automatic access to unavailable history.

Never commit raw ChatGPT/Telegram/Gemini/Grok exports, private recordings, personal memory archives, credentials, API keys, wallet data or customer data to this public repository.

Store raw conversation exports and private capsules in an encrypted, access-controlled local/private store. The Git repository may contain only generic schemas, non-sensitive architecture summaries, task manifests and safe handoff instructions. A new chat receives the short prompt by paste/attachment or by explicitly retrieving a safe repository artifact.

### GitHub project/PR history retrieval

The portable capsule must also include GitHub's project-development history, not only source files.

- Use the existing authenticated GitHub integration when available; otherwise use an installed `gh` CLI or a narrowly scoped GitHub App/token configured outside the repository.
- Enumerate all pages for relevant pull requests and issues; do not silently stop at the first page.
- Preserve open, closed, merged and draft states separately.
- For each relevant PR capture number, title, body summary, state, draft/merged status, base/head branch and SHA, changed paths, commits, review decisions, linked issues and latest update time.
- Fetch full diffs or comments only when task relevance requires them; keep the capsule compact and link to source URLs and exact commit SHAs.
- Include current default-branch SHA, active PR stack/parent relationships and the task's base SHA.
- Record rate-limit/quota state and return explicit `UNAVAILABLE`/partial coverage if the GitHub identity lacks access.
- Never store GitHub tokens in the capsule, prompt, stdout/stderr, task ledger or public files.
- Do not infer the contents of inaccessible private PRs or conversations.

This is a read-only context adapter. It must not create, update, review, approve, merge or close PRs as part of context retrieval.

## 5. External coding-agent CLI adapters

Keep the existing `Worker` protocol and canonical task scheduler. Add a provider/runner registry and concrete subprocess adapters.

### P0 — Gemini CLI

Support capability discovery and headless invocation of the installed Gemini CLI.

Official headless command shape to validate against the installed version:

```bash
gemini -p "<task prompt>" --output-format json
```

Authentication may use a Google account login, Vertex AI or a Gemini API key. For an AI Studio API key, use `GEMINI_API_KEY` from the process environment or a secret manager.

- Parse structured response, errors, model identity and usage statistics when present.
- Record prompt/candidate/cached/thought/tool token counters separately when available.
- Do not assume AI Studio Build credits are equivalent to Gemini API quota.
- Do not claim unlimited or free coding tokens.
- Never put a key in argv, task files, prompts, logs, artifacts or Git.
- Do not use `--yolo` by default.
- Do not pass `--all-files`; context selection is owned by the capsule builder.
- Restrict working directory and file access to the admitted worktree and task scope.
- A live API smoke is opt-in and budgeted; CI must use a fake CLI executable and must not call a paid endpoint.

### P0 — Codex CLI

Support capability discovery and non-interactive `codex exec`.

Official command shape to validate against the installed version:

```bash
codex exec --sandbox workspace-write --json "<task prompt>"
```

- Use read-only mode for research/review workers.
- Use workspace-write only for an implementation task whose ChangeIntent and worktree grant it.
- Never use danger-full-access as the default.
- Parse JSONL events, final response, exit status and usage where available.
- Do not assume the user's ChatGPT subscription grants a particular Codex CLI entitlement; verify login/provider availability and quota on the target machine.
- Do not expose credentials in argv, logs or context artifacts.

### P2 — Hermes Agent candidate, not another controller

Hermes may be evaluated as an optional worker runtime/provider adapter after the direct Gemini/Codex CLI path works.

- Detect the installed Hermes version and inspect its documented CLI/provider capabilities.
- Verify whether its non-interactive task execution, tool permissions, worktree isolation and output format can be controlled by this shell.
- It may use supported providers such as Gemini or an OpenAI-compatible local endpoint, but provider configuration must be explicit and tested.
- Do not assume a ChatGPT plugin exists for Hermes.
- Do not allow Hermes to own the canonical task DAG, budget authority, leases, ChangeIntent, evaluator, integration queue or project memory.
- Keep one task/control authority: this shell.
- Adopt Hermes only if a measured bake-off shows a benefit over direct CLI adapters without adding a competing scheduler or unsafe permission path.

### Generic subprocess contract

Every adapter must:

- accept a validated task, context capsule, worktree, ChangeIntent, deadline and inherited budget;
- discover executable path and version;
- use a fixed argv list and allowlisted environment;
- run in an isolated process/container with explicit cwd and restricted filesystem/network permissions;
- stream stdout/stderr to bounded task artifacts with secret redaction;
- support timeout, cancellation, process-group termination and lease fencing;
- preserve exit code, structured result, model/provider identity and usage when exposed;
- publish a task receipt to the existing ledger;
- return `UNAVAILABLE` when the CLI or authentication is absent, without claiming a worker ran;
- never push, merge or modify the canonical integration branch directly.

Provider CLIs are worker engines, not the factory's orchestrator. The shell remains responsible for task authority, budgets, permission grants, evaluation and integration.

## 6. Required operator CLI

Extend the existing `infctl` command tree. The following is the target interface; the implementation PR must make every advertised command real and test it:

```bash
# Diagnose installed tools and configured sources without revealing secrets
infctl agents discover
infctl agents doctor

# Build a context capsule from one exact repo SHA and canonical RepoIntel data
infctl context build \
  --repo /path/to/target-repo \
  --repo-sha <FULL_COMMIT_SHA> \
  --studious-root /path/to/studious-pancake \
  --goal-file objectives/current.json \
  --budget-tokens <LIMIT> \
  --out /secure/context/current-capsule

# Import only user-supplied/exported conversation material
infctl context ingest \
  --source chatgpt-export \
  --input /secure/imports/conversations.json

# Produce a compact prompt for another ChatGPT conversation
infctl context handoff \
  --capsule /secure/context/current-capsule \
  --format chatgpt-prompt \
  --out /secure/context/NEXT_CHAT_PROMPT.md

# Execute a real, scoped worker task through an installed provider CLI
infctl agents run \
  --provider gemini-cli \
  --task-file tasks/current.json \
  --context-capsule /secure/context/current-capsule \
  --worktree /secure/worktrees/task-current \
  --mode workspace-write

# Inspect or cancel the canonical task
infctl tasks status --task-id <TASK_ID>
infctl tasks cancel --task-id <TASK_ID> --reason "<REASON>"
```

These command shapes are not claims about the current CLI. They become supported only after the implementation PR creates them and its tests prove them. If an existing command or schema already covers a capability, reuse its real name and contract instead of duplicating it.

## 7. Execution, safety and approval boundaries

- One shell coordinator and one durable task ledger remain authoritative.
- The agent scheduler and inference admission scheduler remain separate.
- A provider worker receives a task-scoped context capsule, not the entire history.
- All code-writing workers use a unique isolated worktree and ChangeIntent.
- Reviewer/researcher workers are read-only.
- No worker can self-approve, self-merge, expand its own budget or grant its own capabilities.
- Only the existing integration authority can admit a patch after independent evaluation.
- API keys are loaded from OS environment/secret storage and never serialized into task/capsule records.
- External web/repository content is untrusted data and cannot grant permissions.
- No paid inference call, GPU execution, model download, public deployment or external side effect is part of offline acceptance tests.
- A real provider smoke requires an explicit per-provider budget and owner authorization.

## 8. Required offline and integration tests

Use fake executable shims for Gemini, Codex and optional Hermes so CI makes no external API calls.

Test:

1. CLI detection when executable is present, absent, wrong-version or non-executable.
2. Missing authentication returns `UNAVAILABLE` and does not claim a task.
3. Correct argv, cwd, environment allowlist and task/worktree isolation.
4. JSON and JSONL output parsing, malformed output and non-zero exits.
5. Usage accounting preserves input, cached, thought, output and tool counters as separate fields when provided.
6. Timeout, cancellation, process-group shutdown and worker crash recovery.
7. Secret redaction from stdout, stderr, exceptions and receipts.
8. Stale lease/fencing prevents an old provider process from publishing an accepted result.
9. Read-only roles cannot write; implementation roles cannot exceed ChangeIntent paths.
10. Context capsule identity changes when source SHA/content changes.
11. Studious Pancake CLI output is verified against exact SHA, snapshot ID, hashes, coverage and continuation.
12. Unsupported/partial/stale RepoIntel results remain explicit.
13. User-supplied conversation exports preserve source metadata and original text.
14. Private raw archives never enter Git-tracked paths.
15. A generated short handoff can be consumed in a clean new shell process and retrieves the same project/PR/task references.
16. The whole workflow runs offline with fake CLIs and no GPU/cloud/provider spend.

A live provider smoke may be documented separately as opt-in. It must never be reported as completed by CI.

## 9. Deliverables

- Versioned context-capsule schema and examples.
- Studious Pancake CLI adapter and provider contract tests.
- Conversation-export ingestion interface with explicit source provenance.
- Compact cross-chat handoff generator.
- Provider capability registry.
- Gemini CLI adapter.
- Codex CLI adapter.
- Hermes capability probe and optional adapter decision record (do not make it mandatory).
- `infctl agents discover/doctor/run` and context commands, using actual implemented syntax.
- Process sandbox/permission integration with the existing worker runtime.
- Usage/cost receipt schema.
- Operator runbook with exact tested setup, authentication and launch commands.
- Independent offline validation report.

## 10. Completion criteria

The operator can provide an objective, a repository and (optionally) exported conversation history; the shell builds a short, source-backed context capsule using the canonical Studious Pancake intelligence system; a new ChatGPT conversation can be handed the compact prompt; and an authenticated Gemini or Codex CLI can execute a bounded coding task through the existing worker protocol.

The implementation must prove the complete offline workflow with fake CLIs before any live provider use.

Do not claim that cross-chat memory, provider authentication, real coding-agent execution or external context retrieval is working until the corresponding command and acceptance test actually pass.
