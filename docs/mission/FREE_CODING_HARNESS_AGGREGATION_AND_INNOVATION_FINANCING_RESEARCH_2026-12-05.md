# Free Coding Harness Aggregation, Live Supervisor Interop, Resource Placement and Non-Dilutive Financing Research

**Date:** 2026-12-05  
**Mission:** CC-MASTER-2026-12-04  
**Status:** Future research and implementation contract; no provider entitlement, app approval, user account, resource pool, financing or production runtime is activated by this document.

## 1. Executive decisions

1. ChatGPT Free does include **limited Codex Local** usage. Codex CLI, IDE extension and desktop local workflows can sign in with ChatGPT. Codex Cloud is not included with Free. This is a real path for an individual user to code locally through their own Free account; it is not an unlimited API, transferable token pool or entitlement that Miniature can centrally dispatch to other users.
2. Miniature must support a **user-owned local coding harness** on a paired device. The user's own authenticated Codex CLI runs in an explicitly granted worktree, emits structured JSONL events, and returns source-linked artifacts/evaluation receipts to Miniature. Miniature never receives or stores the user's ChatGPT OAuth credentials.
3. David Ondrej's Cloudroom is a strong design reference for unifying multiple coding harnesses and preserving sessions across local/cloud environments. Its public documentation says its harnesses use the user's own model logins/subscriptions; Cloudroom credits pay for Cloud sandbox compute, while Local threads and model calls are not billed by Cloudroom. This is not a shared free-token bank.
4. Miniature may aggregate **eligible capacity**, not user entitlements: official free API quotas per consenting owner/account, user-owned local harnesses, local open-weight inference, compute credits, node hardware, storage and worker slots must remain distinct typed resources with independent ownership and terms.
5. The existing resource pool and placement tasks already cover CPU, host RAM/bandwidth, GPU VRAM/HBM/compute, NPU, disk capacity/IOPS/throughput, network, codec sessions, power, availability, consent and settlement. Extend the existing allocator; do not create a second scheduler or resource bank.
6. GitHub emoji reactions can become fast visual hints for review/task claims, but they are **not proof** that a chat read a context or that a task is complete. Typed claim/pick-up/review/evaluation receipts remain authoritative.
7. Users need an explicit data-lifecycle agreement and controls for access, export, correction, retrieval, deletion, retention, suspension, recovery and permitted processing. Do not write a blanket waiver of user rights or hide material service-retention and backup limitations.
8. Non-dilutive financing is a future commercial strategy, not free capital. A billion-dollar loan cannot be inferred from a repository or an idea; it requires evidence of repayment capacity, collateral and lender acceptance.

## 2. ChatGPT Free, Codex Local and hosted-app boundaries

### 2.1 Verified OpenAI product distinction (checked 2026-12-05)

- ChatGPT Free includes limited Codex access. The exact quota, model access and reset rules are account/rollout dependent and must be read from the user's current product/usage surface; do not hardcode a guaranteed number.
- Codex Local includes the desktop local workflows, CLI and IDE extension. The official Codex CLI supports Sign in with ChatGPT for subscription access or an API key for separately billed API use.
- Codex Cloud runs on OpenAI-managed computers and is not included with Free/Go according to current availability documentation.
- Everyday Free text messages and Codex are not the same allowance. Free text use can be broadly available subject to safeguards, while coding agent/tool usage has its own limits.
- Sign in with ChatGPT as an identity provider is not the same as using a user's ChatGPT plan for AI requests in a participating third-party app. Current published plan-usage eligibility for those participating apps is Go, Plus, Pro and Business; Free is not listed.
- Current custom MCP server connection/full MCP support in ChatGPT is documented for Business and Enterprise/Edu. Miniature cannot assume that a Free user can attach a private custom MCP server directly to this ChatGPT conversation.
- OpenAI states that the legacy Codex App Server authentication mechanism has never been permitted for commercial or hosted services and directs developers building those use cases to the Sign in with ChatGPT path and partner waitlist. Do not reuse legacy app-server auth for a hosted commercial product before explicit approval.

### 2.2 Supported Miniature route for a Free user

Use this route first for the owner-operated pilot:

1. The user installs or already has the official Codex CLI on their own paired PC and signs in themselves with ChatGPT.
2. Miniature's Local PC Agent is paired by the user, with an explicit workspace path, repository, branch/base SHA, permitted tools, network policy, budget and expiry.
3. Miniature creates a TaskSpec and isolated Git worktree for the exact coding task.
4. The local agent launches Codex CLI as a child process on that device, using a conservative workspace sandbox and human approval mode; the initial adapter may use the documented non-interactive JSONL event output, for example `codex exec --json`, with `--sandbox workspace-write` and `--ask-for-approval on-request`. Managed worktrees can use the documented local `--worktree` option after compatibility testing.
5. The local agent streams only approved operational events (session started, tool action, approval requested, checkpoint, file changed, command exit, final summary, usage counters when exposed) into the canonical Mission/EventStore envelope.
6. Codex's final message, patch, tests and artifacts are hashed and uploaded through the existing ArtifactReceipt/PatchBundle pipeline. The user and independent evaluator review before M1-000 integration.
7. The local account remains the user's own. Miniature never exports the ChatGPT access token, copies cookies, stores browser credentials or serves the user's plan to another tenant.

The local process is the actual Codex client; Miniature is the permissioned task/context/observation layer. It does not create an unofficial ChatGPT endpoint. A task may still stop when the user's Free Codex quota is exhausted; queue it or route it to a separately eligible alternative only if source ACL, provider terms and task budget allow.

### 2.3 Direct supervision from this ChatGPT conversation

There are three honest operating modes:

- **Live supported app/MCP:** Miniature exposes read-only status/context tools and explicitly approved write/STOP tools through an official supported ChatGPT app/connector route after the applicable access and distribution approvals. Tool calls are signed, scoped, idempotent and auditable.
- **Free local coding:** the ChatGPT Free user's local Codex CLI is the coding executor on their PC; Miniature receives its event stream from the paired Local PC Agent. This does not give the present ChatGPT web conversation hidden access to the user's other chats or local EventStore.
- **Free manual supervisor bridge:** Miniature exports a fresh bounded SupervisorBundle/ReviewBundle; the user pastes it into a ChatGPT Free chat and imports the structured reply. The receipt pins the exact cursor, commit, task and packet hash.

Until a supported live app connector is connected and authorized, the current ChatGPT conversation must not claim it can see agent heartbeats, private chat transcripts, GPU state or in-flight results. A live Agent Floor API in Miniature does not automatically connect to this chat.

The supervisor API should expose narrow operations such as `get_mission_snapshot`, `get_event_delta(cursor)`, `get_task_detail`, `get_review_bundle(id)`, `propose_task(spec)`, `request_pause`, `request_stop` and `submit_review_receipt`. Read, propose, pause and destructive/externally visible actions have separate capability scopes. STOP must reach the process supervisor, not merely change a UI badge.

## 3. What David Ondrej's Cloudroom demonstrates

Cloudroom is useful to study because it separates a desktop/cloud workbench from the coding-agent harnesses. Its public documentation says:
- The supported harnesses include Codex, Claude Code, Pi Agent and other agents.
- Each harness uses the user's own provider login/subscription and calls its model provider directly.
- Local threads run on the user's machine.
- Cloud threads run in isolated cloud sandboxes and consume Cloudroom Cloud Credits while active.
- Free Cloudroom plan credits pay for cloud computers, not model tokens; local threads, idle/waiting work and the user's AI-token bills are separate.

Therefore the transferable design lesson is **harness, session, workspace, sandbox and history federation**, not token entitlement pooling.

W3-10 remains the single evaluation task for Cloudroom Core and other workbenches. Extend it to explicitly benchmark:
- Local Codex / Claude Code / Pi / OpenCode / Agent Zero harnesses;
- session history export/import and same-run checkpointing;
- local-to-cloud teleport with exact source/worktree identity;
- cloud credits vs model usage vs local compute as separate cost dimensions;
- per-agent OS user, no-sudo, network restrictions, process-tree STOP and tenant isolation;
- no second mission scheduler, task ledger, permission system or integration writer.

Adoption must remain optional and based on a hash-pinned independent DecisionReceipt.

## 4. Miniature's free-capacity and coding-harness aggregator

### 4.1 Keep resource classes separate

The Resource Bank must expose typed ledgers/projections for:

| Capacity class | Owner/authority | What can be reserved |
|---|---|---|
| Local Codex plan usage | One user's own ChatGPT account | That user's local Codex tasks only; limited and non-transferable |
| Other subscription/OAuth coding harness | Authenticated account owner | Only that owner's permitted work and usage |
| Official free API quota | Provider project/account owner | Dynamic RPM/RPD/TPM/TPD quotas, reset and model eligibility |
| Open/free model endpoint | Provider's published terms | Model/route-specific request and token limits |
| Local open-weight inference | Device owner | CPU/GPU/NPU, RAM/VRAM, power, storage and schedule |
| Cloud sandbox credits | Provider account owner | Compute minutes/credits, not model inference tokens |
| Contributor hardware | Device owner and accepted offer | CPU, RAM, GPU, NPU, NVMe, network and availability caps |
| User-owned storage (BYOS) | User's own account/bucket | Object bytes, file limits, request/egress/retention and restore confidence |
| Miniature-owned storage | Miniature provider account | Product-level quota, marginal cost, SLA/backup and retention |

Do not merge unlike quantities into a single “tokens bank”. Keep model tokens, request quotas, credits, GPU-hours, CPU time, RAM bytes, VRAM bytes, storage, egress, IOPS and worker slots separately dimensioned.

### 4.2 Candidate routes for a continuously refreshed registry

Research and qualify the following as independent providers/harnesses, not permanent promises:
- Codex CLI Local under the user's own ChatGPT login (Free is limited; Codex Cloud not included with Free);
- OpenCode and its time-bounded free model catalog;
- OpenRouter free model variants, which currently publish request-rate and daily limits for free variants;
- Gemini Developer API Free Tier for selected models and account/project quotas, subject to Google's current data-use conditions;
- Groq and other official API providers using the account's live console quota/rate policy;
- Hugging Face Inference Providers where current account-specific credits and the published pricing documentation permit;
- self-hosted open-weight models through supported runtimes (for example llama.cpp, vLLM or Ollama where hardware/model compatibility is proven);
- Cloudroom Core as an optional coding-harness/session runtime, with its compute-credit model treated separately from provider tokens.

The registry must resolve live model availability, quota, price, region, account owner, rate limits, reset window, expiry, provider data-retention/training policy, allowed use, latency and independent quality benchmark. A cached provider page cannot override an account-specific limit. Contradictory or missing quota data is UNKNOWN and blocks admission above the safe floor.

### 4.3 Fair and compliant capacity aggregation

- Every external account belongs to an authenticated user or Miniature-owned provider account. A user may offer only the explicit scope they control.
- Provider entitlements are not transferred across tenants. Do not pool ChatGPT subscriptions, share credentials, rotate accounts, create accounts to multiply quotas, resell included usage or route another user's jobs through a subscriber's allowance.
- Free API capacity can be used for a consenting user's own tasks under that provider's terms. Multi-tenant hosted service use requires checking the provider's commercial, data-use and resale rules; do not infer permission from a free developer key.
- Fail closed on unknown provider policy, sensitive/private source restrictions or missing owner consent. Do not silently fall back to a paid API.
- Admission reserves account-specific RPM/TPM/RPD budgets with per-user fairness and retry-after/circuit-breaker behaviour. A user who runs out of quota does not consume another user's entitlement.
- Every run emits a ModelRouteReceipt with task, actor/tenant, provider/model, endpoint mode, auth owner, policy snapshot, source ACL, reservation, usage, latency, cost/credits, fallback, cancellation and evaluator outcome.
- Measure accepted code tasks/hour, patch pass rate, regression/rework, test success, p50/p95 latency and cost per accepted task. Tokens/sec is diagnostic, never the success metric.

## 5. User code access, VS Code and the first pilot

The browser cannot directly read a user's local filesystem or private repository merely because the user opens a web tab. Miniature must receive an explicit connection through one of these paths:

1. **Local PC Agent:** user pairs their own computer and selects exact workspace directories and repositories. The node agent creates a separate worktree for each task and reports actual process/event/file changes.
2. **GitHub App:** user installs an app on selected repositories with least-privilege scopes. Miniature records owner/repository/branch/commit and uses patch branches plus pull requests.
3. **Explicit upload/import:** user attaches a file or archive with source/consent metadata. This is a limited one-off route, not continuous IDE access.
4. **VS Code integration:** an optional extension or supported protocol adapter links the editor's selected workspace, open files and allowed task context to the same Miniature TaskSpec. It must not silently capture all editor tabs, unrelated repositories, keystrokes or clipboard history.

For the first owner-operated pilot, Local PC Agent + one local Codex CLI worktree is the fastest meaningful route. Monaco is a browser editor and can edit only workspaces served to it by Miniature; it is not a filesystem permission bypass.

## 6. Review coverage board and emoji aliases

Reuse W2-17 Context Relay and W2-21 ReviewAssignment. Ten review tickets may be allocated to four distinct ChatGPT/reviewer sessions. If four assignments are atomically claimed and acknowledged, the other six remain READY and visible. A lease expiry or explicit release returns the unprocessed assignment to READY after reconciliation.

Suggested presentation aliases:

| Symbol | Typed status | Meaning |
|---|---|---|
| ⬜ | READY | Not yet assigned/claimed |
| 👀 | CLAIMED | Reviewer has atomically claimed it; not proof they read it |
| 🧵 | PICKED_UP | Reviewer explicitly acknowledged the exact packet hash |
| 🛠 | PROCESSING | Work/review is in progress with a fresh heartbeat or acknowledged processing event |
| 🧪 | REVIEW_RETURNED / VERIFY | A result exists and awaits receipt/evaluation checks |
| ✅ | VERIFIED / APPLIED | Only after a matching review/evaluation/commit receipt |
| ⚠️ | STALE | Pinned source/head changed; old review no longer applies to current head |
| 🧱 | BLOCKED | Explicit blocker code and evidence |
| ↩️ | RELEASED | Claim released/expired and returned to the queue after lease reconciliation |

Rules:
- Emoji is a UI/reaction shorthand only. The canonical typed status and EventStore cursor remain authoritative.
- A reaction cannot mark content PICKED_UP, VERIFIED or APPLIED. Those states require the matching assignment/receipt.
- GitHub command grammar can include `/miniature claim RA-...`, `/miniature picked-up RA-...`, `/miniature review-return RA-... receipt=...`, `/miniature block RA-... code=...` and `/miniature release RA-...`.
- Every status projection shows assignment/session label, owner, pinned head/file hashes, last event time, lease expiry, artifact/evaluation link and whether evidence is stale.
- A coverage board shows total, READY, claimed, picked-up, processing, returned, verified, blocked, stale and expired counts. It never counts a merely opened chat as a reviewer.

## 7. Data rights, access, retrieval, retention and deletion

Create an understandable platform data agreement plus per-source/purpose schedules. It must clearly state:
- who controls each original, derivative, operational telemetry stream, archive object, model output and training candidate;
- purposes, processing roles, recipients/subprocessors, regions, retention clocks and provider data-use terms;
- how users retrieve, access, export, correct, restrict, object to, withdraw and request erasure/portability;
- how the platform may temporarily restrict access or suspend an integration for security, abuse containment, legal compliance, account compromise or a documented contractual reason;
- how deletion propagates through original objects, text derivatives, chunks, indexes, embeddings, caches, datasets, replicas and restore copies;
- any legally required audit/financial records and the basis/expiry for retaining them;
- backup schedule, restore-point objectives, recovery testing, service availability, object-store and BYOS dependencies, and what happens when a provider/account is disconnected;
- the user's ability to select BYOS and export manifests without being locked into Telegram or a storage provider.

For Latvia/EU users, the legal review must map the actual service roles and data flows to GDPR rights and duties, including access, rectification, erasure, restriction and portability where applicable. These rights are not a blanket right to erase every record in every situation; exceptions and other legal bases must be assessed by qualified counsel. Conversely, platform terms must not pretend that a user waived mandatory rights.

Do not write a deceptive blanket clause that lets Miniature secretly deny retrieval, silently delete data or conceal a material backup/availability limitation. The service may reserve the ability to restrict processing/access for specific lawful and documented purposes, but it must describe retention, restore and material limitations accurately. Keep access restriction, user retrieval/export, deletion and retention as separate actions and receipts.

W1-15 remains the consent authority; W1-02 owns durable originals; W5-04 owns safe format derivatives; W5-05 is user-owned Telegram BYOS; W6-16 owns training eligibility and downstream withdrawal lineage. No second data-rights ledger is allowed.

## 8. Telegram and 100,000-user indexing

Keep two optional Telegram adapters:
- W3-09 Bot API mirror: compact user-selected private-channel receipts and object pointers, not the canonical bulk store.
- W5-05 user-authorized TDLib/MTProto BYOS: the individual user connects their own account and selects the precise private channels/chats that may be archived.

Do not create a single shared channel or central login to hold and search every user's private content. It would collapse tenant boundaries, make the platform dependent on one account and expose unrelated users' content. It is not a sound 100,000-user SaaS storage architecture.

For each selected user's authorized archive:
1. Ingest permitted message/file metadata with source identity, peer/message locator, timestamp, content hash, MIME/signature, user/tenant, workspace, retention and consent.
2. Preserve encrypted originals in the selected BYOS location and/or canonical object store according to the user's explicit storage choice.
3. Extract permitted searchable text and metadata into the existing tenant-scoped Source Library.
4. Search the Miniature index (exact IDs/metadata and FTS/BM25 first; optional symbol/entity/time/vector projections only when benchmarked), not an endless Telegram scroll.
5. Return precise result pointers and ACL decisions. Do not reveal whether another tenant has a matching message.
6. Verify restore and export. Telegram FAQ file-size and cloud behaviour are provider terms, not an aggregate quota or SLA for Miniature.

Chromium automation may remain an optional, visible user-mediated capture/inspection route for an already authorized Telegram session. It is not the scalable indexing backend; a versioned TDLib/MTProto connector plus Miniature's own index is more reliable for selected user-owned sources.

## 9. Multi-resource placement: small jobs in small rooms, large jobs in large pools

Reuse W6-07 node telemetry, W6-08 vector admission, W6-09 distributed inference, W6-10 scale qualification, W6-11 encrypted storage replicas and W6-12 metering/settlement. Extend their existing allocator with explicit workload sizing and placement strategy:

- Derive a resource vector per task: CPU cores/time, host RAM and bandwidth, GPU type/VRAM/HBM/compute, NPU, storage bytes/IOPS/throughput, network throughput/RTT/egress, codec sessions, power, worker slots, provider RPM/TPM and deadline.
- Classify the task's *minimum and preferred* requirements, splittability, memory locality, expected duration, preemption/checkpoint support, data sensitivity and owner/tenant priority.
- Place small jobs on the smallest feasible node or compatible pool first, preserving scarce large-RAM/VRAM/GPU nodes for jobs that genuinely need them.
- Use best-fit/least-fragmenting or locality-aware placement with measured queue age and accepted-goodput costs; benchmark against first-fit, bin-packing and spread strategies.
- Place large indivisible jobs only on a node/device or qualified gang of nodes that meets their exact resource and interconnect requirements. Do not satisfy a large RAM request by merely summing unrelated PCs.
- Split map/reduce, media processing and independent repository tests when the task can be partitioned safely. Keep a single model request or stateful agent on a compatible node/replica unless an exact distributed runtime and fabric are qualified.
- Reservations must be atomic, expiring, tenant-fair and revocable; distinguish requested, offered, available, reserved, consumed, released and verified useful capacity.
- A user may request a smaller/larger compute profile, urgency, deadline or maximum cost. The scheduler explains the cheapest feasible placement, the higher-capacity alternative, queue ETA estimate (only when measured) and blocker if no approved capacity exists.
- User-owned ChatGPT/Codex plan quotas remain account-scoped and cannot be substituted for hardware or pooled with another user.

## 10. SOTA and competing principles for future Type-2 research

W0-09 compares patterns, versions, licenses, security and operational overhead without installing or provisioning them. Candidates:

| Area | Candidates | What to learn | Boundary |
|---|---|---|---|
| Durable execution/recovery | Temporal, Restate, Hatchet, DBOS | Event history, deterministic replay, retries, timers, durable waits, pause/resume and compensation | Keep one canonical workflow/scheduler authority |
| Agent state/graphs | LangGraph, PydanticAI, Mastra, OpenAI Agents SDK | State checkpoints, handoffs, tool boundaries, durable conversations and traces | Adapter/algorithm candidates, not a second mission ledger |
| Agent/user/tool protocols | MCP, A2A, AG-UI, ACP | Tool/resource invocation, agent-to-agent delegation, live UI events, editor/runtime interoperability | Capability-scoped adapters; no inherited authority |
| Observability | OpenTelemetry GenAI/agent spans, Prometheus, event-derived Agent Floor | Token/latency/tool/resource metrics, tracing, cross-service correlation and redaction | EventStore remains business truth; telemetry is a bounded projection |
| Data lineage/catalog | OpenLineage, Marquez, MLflow, DVC, lakeFS, Apache Iceberg | Run/dataset/artifact lineage, evaluation registry, large dataset versioning, promotion and rollback | Do not duplicate source identity/Library |
| Distributed compute | Ray tasks/actors/placement groups, Kubernetes jobs, Slurm | Typed node resources, gang scheduling, locality, replica placement, quotas and backpressure | Benchmark against Miniature's allocator; do not imply shared RAM |
| Coding harness/workbench | Codex CLI/IDE, Cloudroom Core, OpenCode, Pi, BB, code-server | Session lifecycle, CLI/GUI, workspace access, model login ownership, worktrees, streaming events and recovery | Miniature remains the only task/lease/permission/integration authority |
| Storage/search | Postgres FTS/BM25, R2/S3, Parquet/Arrow, DuckDB, vector indexes | Low-cost archive, hot metadata/search, analytical scan and rebuild strategy | One canonical ObjectStore/Library with rebuildable indexes |

Prefer the simplest system that meets a measured requirement. Do not add a framework merely because it has an agent API. Before any adoption, compare the current Miniature baseline against the candidate on the same fixtures, security tests and workload and publish an independent DecisionReceipt.

## 11. Synergy and experiment loop

Reuse W2-15 collective problem solving, W2-20 platform self-optimization, W6-18 Golden Data and W6-19 opt-in partner discovery. Extend experiments across intersections such as:
- model × harness × task decomposition × evaluator;
- local Codex versus another permitted harness on the same repository task;
- role combinations (planner, investigator, implementer, critic, verifier) with the same token/time/compute budget;
- local CPU/GPU vs provider free API route vs cached retrieval-only route;
- context retrieval method × chunk strategy × source coverage;
- one user-selected storage backend vs BYOS plus rebuildable index;
- small-node-first placement vs locality-aware and gang-scheduled placement;
- human review vs independent agent review vs deterministic tests;
- voice/desktop/browser event input × TaskSpec compiler × workflow recovery.

Each experiment declares one material change where possible, a pinned baseline, same source/workload, bounded budget, expected mechanism, held-out tests, security/privacy checks and rollback. Compare accepted goodput, correctness, rework, recovery, p50/p95 latency, resource draw and cost. Preserve negative results and conflicting hypotheses. Cross-user synergy matching remains opt-in on owner-approved CollaborationCapsules; no hidden library matching or unapproved data pooling.

## 12. Non-dilutive capital and financing readiness

The product's long-term commercial objective may prefer non-dilutive capital and retained founder ownership. Research these funding paths separately:
- customer revenue, paid tiers and usage-based service margins;
- enterprise prepayments, annual contracts and contracted capacity reservations;
- grants, public R&D programmes and eligible tax incentives (jurisdiction- and use-specific);
- equipment finance and secured credit over eligible assets;
- receivables/contract-backed facilities;
- venture debt and growth debt;
- loans secured against founder/private-company shares or other marketable collateral.

These are not free money. Debt creates repayment obligations, interest/fees, covenants, security rights and potential default remedies. Venture debt may include warrants or other equity-linked upside for the lender. Private-company shares can be illiquid and subject to transfer restrictions; share-backed loans can involve valuation haircuts, margin calls, forced sales and recourse. Do not treat founder share pledge as risk-free or equivalent to company revenue.

A USD 1 billion facility must not be estimated from the repository, model count, user signup target or speculative company valuation. A defensible scenario requires current verified inputs such as audited revenue/ARR, gross margin, customer concentration, retention, contracted backlog, cash flow/EBITDA, burn/runway, asset and IP ownership, receivables quality, existing liens/debt, cap table, collateral marketability, jurisdiction, lender covenants and downside recovery. Without those inputs the correct result is NOT_ESTIMABLE, not an invented valuation or annual profit.

W6-22 is a no-spend research/modeling task: compare non-dilutive routes, build downside/base/upside unit-economics and debt-service models from owner-supplied evidence, estimate the conditions under which debt might be serviceable, and document dilution, collateral, covenant and default tradeoffs. It must not make a loan application, pledge shares, market securities, promise financing or change cap table.

## 13. Implementation and qualification order

1. W0-09 — no-spend Type-2 ecosystem review across durable execution, agent protocols, observability, data lineage and distributed scheduling.
2. W1-18 — user data rights/access/export/retention/suspension/deletion agreement and testable lifecycle controls.
3. W2-17/W2-21 — real-time typed claim/coverage board, pinned review packet and hash-verified reviewer receipts; emoji aliases remain projections only.
4. W3-10/W3-11 — evaluate Cloudroom Core, live external-floor adapters and supported supervisor bridge without bypassing ChatGPT plan/app approval.
5. W4-11 — implement local Codex Free harness adapter and dynamic eligible-free-capacity registry behind the existing inference router.
6. Extend W6-08 — small-node-first multi-resource placement and cost-aware resource requests; preserve the existing W6-07..W6-12 architecture.
7. W6-22 — non-dilutive financing readiness and evidence-backed scenarios.
8. Build only after existing owner grants, no-spend reviews, independent security evaluation and explicit spend approval where needed.

## 14. Official references checked 2026-12-05

- OpenAI: Using Codex with your ChatGPT plan — https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- OpenAI: Codex CLI quickstart — https://learn.chatgpt.com/docs/cli
- OpenAI: Codex CLI options and `codex exec --json` — https://learn.chatgpt.com/docs/cli/reference
- OpenAI: Codex authentication — https://learn.chatgpt.com/docs/auth?surface=cli
- OpenAI: Codex App Server — https://learn.chatgpt.com/docs/app-server
- OpenAI: Custom MCP servers in ChatGPT — https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- OpenAI: ChatGPT plan usage in participating apps — https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- OpenAI: Free Tier FAQ — https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq
- Cloudroom: Harnesses — https://www.cloudroom.dev/docs/harnesses
- Cloudroom: Cloud Credits — https://www.cloudroom.dev/docs/cloud-credits
- Cloudroom Core source — https://github.com/davidondrej/cloudroom-core
- OpenCode: Free model variants — https://opencode.ai/docs/models/
- OpenRouter free model rate limits — https://openrouter.ai/collections/free-models/
- Gemini Developer API pricing — https://ai.google.dev/gemini-api/docs/pricing
- Groq rate limits — https://console.groq.com/docs/rate-limits
- Hugging Face Inference Provider pricing — https://huggingface.co/docs/inference-providers/pricing
- Temporal durable execution — https://docs.temporal.io/durable-execution
- Restate — https://docs.restate.dev/
- Hatchet — https://docs.hatchet.run/
- Ray resource scheduling — https://docs.ray.io/en/master/ray-core/scheduling/index.html
- AG-UI protocol — https://docs.copilotkit.ai/teams/agentic-protocols/ag-ui
- OpenTelemetry GenAI agent spans — https://github.com/open-telemetry/semantic-conventions-genai
- GDPR Regulation (EU) 2016/679, Articles 15–20 — https://eur-lex.europa.eu/eli/reg/2016/679/oj
- OCC Bulletin 2025-45 on venture lending — https://www.occ.treas.gov/news-issuances/bulletins/2025/bulletin-2025-45.html
- Private share lending and liquidity risks — https://advisor.morganstanley.com/true-north-360-group/documents/field/t/tr/true-north-360-group/Pre-IPO_Liquidity.pdf
- Venture debt term structure and warrants — https://www.cov.com/-/media/files/corporate/publications/2025/05/an-overview-of-debt-and-royalty-financing-structures-for-life-sciences-businesses.pdf

**Truth boundary:** this document adds future tasks and route contracts. It does not activate Codex Local, access the current ChatGPT conversation from Miniature, grant hosted ChatGPT plan usage, pool user subscriptions, connect Telegram, provision provider resources, deploy new services, or establish any company valuation/financing entitlement.

 
## Priority correction — site-first ChatGPT Free workflow (2026-12-05)

The user has clarified that the initial goal is **not** to install or operate Codex CLI locally. The first user pilot must focus on the Miniature browser site: own GitHub connection, in-tab code workspace, Agent Floor, swarm dispatch, results, review and durable context.

The primary ChatGPT integration to investigate is a published **Miniature Apps SDK/MCP app inside ChatGPT** (new task W3-12). In that mode, ChatGPT itself reasons in its normal product surface and invokes authenticated Miniature tools; Miniature performs durable execution. This is different from Miniature trying to consume a ChatGPT Free allowance as a hosted API. Published app availability for Free users and Latvia/EEA remains an explicit distribution/rollout gate, not a guarantee.

The ChatGPT GitHub connector is a separate read-only route. Miniature's own GitHub App separately authorizes repository/workspace reads and controlled writes. Neither connection implies the other.

Local Codex CLI and other local harnesses remain optional later adapters under W4-11. Do not make them the first-pilot dependency. See CHATGPT_FREE_APP_BRIDGE_AND_SECURE_BROWSER_IDE_2026-12-05.md for the exact route boundaries.
