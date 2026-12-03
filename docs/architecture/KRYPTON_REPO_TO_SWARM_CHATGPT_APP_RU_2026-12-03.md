# Krypton Repo → Agent Swarm — приложение ChatGPT и автоматизация репозитория

**Дата:** 2026-12-03  
**Owner:** Miniature Inference issue #56  
**Draft integration PR:** stacked on Krypton master PR #38  
**Cross-repo RepoIntel producer:** BobIvans/studious-pancake PR #723 (Draft/unmerged at review)  
**Product:** owner-controlled GitHub repo → isolated coding swarm → independently evaluated patches → Draft PR

## 1. Product promise

Пользователь подключает **свой** GitHub repository, нажимает "Plan Swarm" и поручает Krypton выполнять проверяемые задачи параллельными coding/research/test agents.

Krypton умеет:
1. принять выбранную цель в ChatGPT, Laya или web app;
2. получить точный контекст репозитория и открытых PR/issues;
3. извлечь подтверждённые source references из Studious RepoIntel;
4. построить DAG с независимыми задачами, owners, dependencies, accepted criteria и бюджетом;
5. создать отдельный Git worktree/branch на каждый implementation task;
6. запустить ограниченное число workers через выбранный inference/coding provider;
7. проверить настоящий diff против ChangeIntent;
8. провести независимую оценку и тесты;
9. предложить owner-reviewed Draft PR.

**Продажа:** SaaS продаёт защищённый рабочий процесс и управляемую оркестрацию над кодом клиента. Не продаёт копию чужого приватного репозитория и не обещает "неограниченное число агентов".

## 2. Главная архитектура: один контрольный центр

Miniature Inference остаётся продуктовым control plane:
- одна версия Task/Goal API и один Task DAG;
- один scheduler, durable ledger, claim/lease/fencing authority;
- один ChangeIntent admission и проверка actual diff;
- одна интеграционная очередь;
- один independent evaluator;
- один inference/provider gateway;
- один usage/cost ledger #22 и spend policy #31.

Studious Pancake остаётся producer repository intelligence:
- immutable repo snapshots and manifests;
- source parser/symbol/import graph;
- SCC grouping, coverage, history/delta and impact retrieval;
- SHA-bound, budget-limited context packs.

Krypton обращается к Studious через тонкий read-only adapter и получает capsule с evidence. Нельзя копировать Studious src/intelligence, создавать новый graph/index, другой evidence ledger или второй task scheduler.

### 2.1 Текущий cross-repo pin

| Item | Exact ref / status |
|---|---|
| Miniature master architecture parent | PR #38, branch docs/krypton-google-first-us-saas-dag-2026-12-03 |
| Miniature exact branch parent at PR creation | 873a44c0461bdd35290f1b124a5fec6a72d1d615 |
| Studious RepoIntel producer | PR #723, Draft/open/unmerged |
| Studious producer head observed | 577038d63bfe2b015ab680b686f921bf9d77051f |
| Studious base | 5195ad4233c324bb7010b7c497be5c9d0b6180f1 |
| Studious producer contract | python -m src.intelligence.universal_data_plane.export_cli |

Studious PR #723 is a **candidate dependency**, not accepted runtime evidence yet. Its own branch ancestry, tests, CI and merge must be verified independently. The consumer must pin the final accepted producer commit, not assume the current Draft head is production-ready.

**GitHub cannot merge two repositories through a single PR.** Delivery is one Miniature umbrella/consumer PR plus the linked Studious producer PR and an integration manifest pinning its exact accepted SHA.

## 3. User connects their own repository

### 3.1 Connect Repo UX

1. User clicks **Connect GitHub**.
2. OAuth/GitHub App installation uses only repositories explicitly selected by the owner.
3. Default first mode is read-only: repository metadata, selected ref, source tree, issues/PRs if the user grants those endpoints.
4. App stores an installation/account identity and permission receipt, not a long-lived PAT in task context.
5. Krypton records repository owner/name, provider installation, default branch, selected ref, exact HEAD SHA, visibility/license metadata where available, permission set and connection timestamp.
6. User can revoke repo access. Revocation blocks new reads/writes, cancels dependent jobs and expires derived workspace credentials.

Write permissions (create branch / open Draft PR) are an explicit separate capability. Merge permission is not requested by V1.

### 3.2 Clone, snapshot and isolate

- Clone only the repository owner selected and authorized.
- Preserve upstream origin, repository license and commit history.
- Create an immutable source snapshot bound to exact source SHA and hash manifest.
- Each worker gets its own unique worktree, branch, task ID and ChangeIntent.
- Workers do not share a writable directory and do not write directly to main.
- A task can be resumed after failure only after lease, base SHA and existing partial branch are verified.
- Repository content and tool output are untrusted; prompt injection in README, issue or code comments cannot change worker permissions.
- Customer source files and artifacts remain tenant-isolated and are deleted according to the chosen retention contract.

## 4. ChatGPT App — one task intake across many conversations

### 4.1 Official integration route

Build a ChatGPT application using the OpenAI Apps SDK and Model Context Protocol (MCP):
- MCP server exposes narrow tools and structured schemas.
- Optional UI component shows projects, agent/task cards, budget, approvals, artifacts and PR status inside ChatGPT.
- Server authenticates the connected user and checks authorization for every call.
- App calls the existing Krypton backend; it is not a new task scheduler, memory database or provider gateway.
- Use current official Apps SDK / MCP developer documentation and re-pin exact SDK release and examples at implementation time.

### 4.2 Tools exposed to ChatGPT

Read-only:
- list_projects
- list_connected_repositories
- inspect_repository
- get_repo_context
- list_tasks
- get_task_status
- get_run_receipt
- search_approved_memory

Explicitly mutating, approval-gated:
- create_task_from_current_chat
- plan_swarm
- approve_task_plan
- start_run
- pause_run
- cancel_run
- create_branch_and_draft_pr
- export_project_handoff

Do not expose direct shell, arbitrary filesystem, unrestricted browser or main-branch write tools.

### 4.3 Multiple chats — what is actually possible

Each ChatGPT conversation that explicitly invokes Krypton can submit a task to the same backend project. The shared Task DAG then coordinates:
- Chat A submits "audit the auth boundary";
- Chat B submits "write regression tests";
- Chat C submits "update repository documentation";
- Krypton sees all three **submitted task records**, resolves dependencies and serializes overlapping file ownership;
- users can reopen any of those chats and retrieve the shared run receipt.

The app does **not** silently enumerate or read every private ChatGPT conversation, nor pull attachments from other chats without a user action.

For all-history search, user requests a ChatGPT data export and selects the relevant conversations.json or numbered conversation files; alternatively the user connects supported sources. The selected export is ingested through canonical Memory #25 with source ID, timestamp, hash, redaction and deletion controls.

Thus: **parallel work across chats is supported by shared Krypton task state, while conversation content crosses into the project only when explicitly submitted or imported.**

## 5. Bounded swarm and efficient inference

### Default 3-role swarm

- **Coordinator / planner:** inspect repository, retrieve exact context, decompose tasks and enforce DAG constraints. It does not own all code writes.
- **Implementation worker:** receives one scoped task, one worktree and one ChangeIntent.
- **Independent evaluator/reviewer:** reads the candidate patch in clean checkout, runs tests and returns ACCEPT / REJECT / BLOCKED. It cannot change the implementation.

Split into more workers only when tasks are independent and inference/CI capacity justify it. Existing repository playbook says start with 3–5 active workers and expand only from measured throughput; the first product default should be 3 active workers and bounded queue depth.

### Resource policy

Every root GoalContract defines:
- active worker max;
- maximum DAG fan-out and depth;
- token input/output and per-provider request limits;
- tool calls, runtime, CPU/RAM/disk and GPU-seconds;
- inference concurrency and evaluator reserve;
- aggregate USD ceiling, per-task ceiling and expiry;
- network domains, bytes and rate;
- retry limit, cancellation and kill-switch behavior.

Do not equate 10 logical workers with 10 simultaneous model generations on one GPU. Scheduler tracks worker/task concurrency independently from inference server capacity.

### Model routing

- Retrieve context first; do not resend whole repositories to every agent.
- Route repetitive extraction/summarization and tests to qualified low-cost models.
- Route difficult coding/reasoning to stronger APIs only when evaluator/quality gates justify the escalation.
- Support local OpenAI-compatible inference where the exact model/GPU profile is qualified.
- Unqualified model/runtime means BLOCKED or an explicitly named alternate profile; never silently substitute.
- Store provider/model, input/output token usage, cache usage, latency, retries and final landed cost per accepted task.
- Compare swarms against solo baseline on matched tasks. Optimize accepted patch quality per dollar, not number of agents or raw token counts.

## 6. Studious RepoIntel adapter contract

Request:
- consumer_task_id
- exact repository_url
- repo_sha
- repo_intel_producer_sha
- context_goal
- context_mode
- budget_tokens
- must_include_refs[] and exclude_refs[]

Response:
- schema_version
- repository_url, repo_sha, producer_sha
- snapshot_id, pack_sha256
- freshness, coverage, unsupported_languages[]
- selected_refs[] with paths, source ranges/symbol IDs and exact hash anchors
- context_status, budget_used, created_at
- read-only label and evidence receipt

Consumer MUST recompute pack_sha256, check exact repository SHA, verify producer identity and reference bounds, ensure the graph is FRESH, and reject unsafe/unknown paths. No implicit graph build or refresh from the consumer path. Missing or stale capsule means BLOCKED or fixture-only fallback.

## 7. Repository mutation and review

Every write task includes a versioned ChangeIntent:
- goal/task ID;
- repo URL and exact base SHA;
- branch/worktree;
- owned paths and symbols;
- dependencies and expected API contracts;
- allowed operation types;
- acceptance commands and independent reviewer;
- budget and expiry.

Before integration:
1. inspect actual changed paths/symbols and dependency changes;
2. compare against ChangeIntent;
3. reject or quarantine out-of-scope writes;
4. run positive/negative/security/regression tests in clean checkout;
5. require independent evaluator verdict;
6. open owner-reviewed Draft PR;
7. merge only through explicit repo owner approval.

One task owner per path/interface. Overlapping tasks are serialized, partitioned or denied before code is written.

## 8. Sellable SaaS package

### Product value
"Connect your repo. Describe a goal in ChatGPT. Krypton retrieves the right code context, runs a bounded coding swarm in isolated workspaces, verifies its output, and opens a reviewable Draft PR."

### Commercial packaging (prices NOT set here)

- **Free / trial:** one connected repository, read-only inspect, plan-only or a small number of mock/local task runs; strict quota and no funded cloud promise.
- **Developer:** one/few private repos, limited active workers, BYOK or bounded inference credits, run history, Draft PR generation.
- **Team:** multiple repositories, workspace members/roles, approval workflow, shared project task DAG, audit logs, configurable retention and usage reporting.
- **Enterprise:** tenant-managed GitHub App, private cloud/network, provider allowlists, data residency and security controls after qualification.

Billable dimensions may include active runs, accepted tasks, provider inference usage, compute runtime/storage, seats and repository/workspace features. Use #22/#31 and the approved SaaS billing adapter; do not invent unlimited AI token plans or assume ChatGPT subscription includes external API usage.

Customer code is not an advertising asset and not a training dataset by default. Any provider route must disclose data destination, retention and training policy; sensitive repository tasks stay on approved local/private routes unless the owner explicitly enables external processing.

### Marketplace posture

- Ship first as a usable web SaaS with a private ChatGPT App/MCP connection.
- ChatGPT app directory submission and monetization approval are a separate OpenAI process; do not make directory listing, instant checkout or a guaranteed directory audience part of V1.
- The ChatGPT App is an entry point and workflow UI. Krypton backend remains the system of record.

## 9. Two-repository release DAG

| Stage | Owner | Output | Gate |
|---|---|---|---|
| D0 | Miniature | Contracts, threat model, GitHub scopes, ChatGPT MCP tool schemas | Security review |
| D1 | Studious | Existing RepoIntel producer #723 accepted and pinned | Its own base/CI/review/merge |
| D2 | Miniature | Read-only Repo connect + RepoIntel consumer adapter | Capsule hash/SHA tests |
| D3 | Miniature | Task intake from one ChatGPT conversation | MCP auth and task fixture |
| D4 | Miniature | Three-worker mock swarm/worktrees | Overlap, lease/fencing, budget tests |
| D5 | Miniature | Multiple chat sessions share one project DAG | Explicit task submission, no chat scraping |
| D6 | Miniature | Patch evaluator + Draft PR creation | Clean-checkout independent test |
| D7 | Miniature | SaaS tenancy, billing, audit and public app review | Security/privacy/economics signoff |

Each repo uses its own branch/CI/PR and owner approval. Do not copy/merge both repository trees or try to create one GitHub PR across two repositories.

## 10. Acceptance tests

1. GitHub App mock installation selects one repository; unrelated repositories are inaccessible.
2. Read-only grant cannot create branches/PRs; branch/PR grant cannot merge or access secrets.
3. Repository snapshot is bound to an exact origin/ref/SHA and has an immutable manifest.
4. Three active workers get isolated worktrees and cannot write each other's owned paths.
5. Two or more MCP/ChatGPT sessions submit independent tasks to the same project and can read their own/shared project task status.
6. No content from another ChatGPT conversation enters the task unless explicitly sent by that conversation or selected from a user export.
7. Invalid/stale Studious capsule hash, source SHA, producer SHA or graph freshness is rejected.
8. Scheduler enforces fan-out, depth, active agents, tokens, tool calls, runtime, bytes and USD budget server-side.
9. Stale lease/fencing token cannot commit artifacts after ownership expires.
10. Out-of-scope diff is quarantined and cannot enter integration queue.
11. Independent evaluator runs clean-checkout tests and cannot approve its own worker.
12. Provider outage/quota exhaustion pauses/queues tasks; no hidden switch to another account, key or paid route.
13. Owner revocation cancels child jobs and blocks subsequent source reads/writes.
14. Draft PR includes branch base SHA, changed files, test receipts, evaluator verdict and rollback.
15. Mock CI performs no real GitHub clone/write, OAuth, provider call, cloud spend or merge.

## 11. Status and non-goals

This document defines the first integration contract and delivery sequence. It is not proof of an implemented GitHub App, ChatGPT App, multi-chat memory, production swarm, public SaaS or real inference throughput.

No repo connected, source cloned, agent started, API called, cloud GPU rented, payment, campaign, deployment or merge is performed by this document.

Protected defaults remain:
- production-ready-default-off
- live_enabled=false
- sign_enabled=false
- send_enabled=false
- execution_authority=NONE
- capture off by default
- no main-branch writes or auto-merge

## 12. Official product references reviewed 2026-12-03

- OpenAI Apps SDK overview: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- OpenAI MCP server and UI quickstart: https://developers.openai.com/plugins/build/app-quickstart
- OpenAI MCP server security/auth: https://developers.openai.com/plugins/build/mcp-server
- Codex Cloud repositories and per-task workspaces: https://learn.chatgpt.com/docs/cloud
- Codex Cloud environments and repo access: https://learn.chatgpt.com/docs/environments/cloud-environments
- ChatGPT data export and selected conversation import: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
- ChatGPT connected app context and permissions: https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt

**Status:** architecture / integration contract only. No runtime tests claimed. No user GitHub App installation, ChatGPT app connection, repo clone, provider key, cloud model, task run, purchase, or merge is active.
