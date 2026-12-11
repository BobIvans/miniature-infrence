# Free ChatGPT Bridge, Pinned Review Assignments, Typed Context Revisions and Telegram BYOS

**Date:** 2026-12-04  
**Mission:** CC-MASTER-2026-12-04  
**Status:** Architecture contract and implementation tasks; not a deployed service.

## 1. Decision summary

Miniature owns durable agent execution, context, review assignment, resource accounting and UI. A ChatGPT Free account is a human-mediated review/command surface, not a shared inference API, worker pool or transferable token balance.

Reuse the canonical EventStore/Mission API, Source Library/provenance graph, W2-17 Context Relay, W2-18 GitHub evidence relay, existing ArtifactReceipt/EvaluationReceipt/DecisionReceipt, scheduler, lease authority, model router, consent registry, task DAG and M1-000 integration writer. Do not introduce duplicate ledgers or control planes.

## 2. ChatGPT Free bridge

### Supported operating mode

ChatGPT Free participates as USER_MEDIATED_UI:
1. Miniature compiles a bounded, source-linked ReviewBundle or command packet.
2. The user opens a ChatGPT Free conversation and pastes/attaches that exact packet.
3. The reviewer returns a structured response containing assignment ID, bundle hash, pinned source revision, verdict and findings.
4. The user imports the response into Miniature, or a separately approved official app/MCP integration submits the same receipt.
5. Miniature verifies the receipt against the stored assignment.

Every ChatGPT conversation has a caller-supplied label. Miniature does not read hidden ChatGPT tabs, scrape private conversation IDs, extract account cookies or assume that separate chats share context. Each session sees only the packet explicitly assigned to it.

### Entitlement and route truth

- ChatGPT Free is not an eligible ChatGPT-plan-usage allowance for backend inference under the currently published eligibility. Do not create a fake Free ChatGPT API route.
- The ChatGPT website can be used manually within its product limits. That use is not an API quota Miniature can count, reserve, pool or dispatch to 1,000 agents.
- OpenAI API billing is separate from ChatGPT plan access. Eligible plan-usage integrations are tied to the authenticated user's own entitlement and application/distribution requirements. No account pooling, cookie sharing, quota evasion, resale, gifting or cross-user fulfilment.
- A supported ChatGPT app/MCP surface is an integration channel, not an entitlement bypass or access to hidden private chat history.
- If an official app connector is not available, manual ReviewBundle import/export remains functional.

Every route is typed as OFFICIAL_API, LOCAL_RUNTIME, OAUTH_TOOL or USER_MEDIATED_UI. Route receipts record provider/model/version, user/account scope, policy snapshot, source ACL, quota/usage evidence, cost if any, latency and fallback reason. Unknown quota is UNKNOWN, not unlimited.

## 3. Immutable pinned ReviewAssignments

A reviewer must not be told merely to review the latest branch or latest file. The assignment service reads a source snapshot once and pins exactly what the reviewer is expected to inspect.

### Assignment fields

Each ReviewAssignment contains:
- review_assignment_id, mission_id, task_id and reviewer_session_label;
- repository owner/name, PR number, base SHA, head SHA, merge-base SHA and snapshot timestamp;
- canonical diff SHA-256 and ordered changed-file manifest;
- for every reviewed file: repository path, blob SHA, content SHA-256, byte length and optional line range;
- exact ArtifactReceipt IDs and content hashes for test reports, screenshots, logs and external documents;
- review objective, requested dimensions, exclusions, severity rubric and required output format;
- source ACL/consent decision, packet hash, creator, expiry and assignment state.

The generated ReviewBundle carries the exact selected file contents or bounded excerpts, not a mutable URL alone. A reviewer may open the pinned GitHub commit for independent inspection, but the packet remains the review baseline.

### Four-chat example

For four separate ChatGPT conversations reviewing four of ten candidate documents:
1. Rank the ten candidates by changed status, risk, dependency impact and decision scope.
2. Create four distinct assignment IDs, each with a separate reviewer label and exactly pinned document/file hashes.
3. Give each chat only its own packet, relevant task context and a bounded common mission summary.
4. Require the response to echo assignment ID, packet SHA-256, repository, PR, head SHA and reviewed artifact hashes.
5. Accept the receipt only when those values match the stored assignment. “I reviewed GitHub” without matching source evidence is not sufficient.
6. Join the four verdicts by assignment ID and source revision; do not merge opinions into one untraceable summary.

When a reviewer actually fetches GitHub content, store the exact connector/tool receipt or commit/file references. When the packet is manually pasted, record that the reviewer evaluated the broker-generated pinned packet, not that it independently fetched GitHub. The broker proves where the content came from; the reviewer proves which packet it evaluated.

### States and stale handling

Use append-only transitions such as CREATED, READY, CLAIMED, PACKET_EXPORTED, PICKED_UP, REVIEW_RETURNED, VERIFIED, ACCEPTED, REJECTED, NEEDS_EVIDENCE, BLOCKED, EXPIRED and SUPERSEDED.

- Reviews are bound to exact packet hashes and source SHAs.
- If the PR head changes, preserve the old review as a valid review of its old revision and set applicability to STALE_FOR_CURRENT_HEAD.
- Do not silently rewrite an assignment to the new head. Create a linked new assignment or explicit re-review.
- Multiple read-only reviewers may inspect the same snapshot. Implementation remains separately leased and exclusive under the existing task/path ownership contract.
- Critical or contradictory findings require independent M1-008 review and/or human adjudication. A reviewer verdict never merges code or changes permissions.

A review receipt contains assignment_id, packet_sha256, reviewed_source_shas, verdict (APPROVE, REQUEST_CHANGES, NEEDS_EVIDENCE, BLOCKED or NO_OPINION), findings with exact file/line/artifact anchors, severity, evidence references, concise rationale, suggested tests, conflicts and reviewer/session label. Do not request or store hidden chain-of-thought.

## 4. Typed ContextRevisionProposal and GitHub update workflow

A chat message, agent observation, document or model output is evidence or a proposal; it is not automatically canonical truth.

### Proposal contract

Use one typed append-only proposal contract over the existing Context Relay, source graph and DecisionReceipt system. Required fields:
- proposal_id and idempotency_key;
- target_type, target_id, canonical repository/path or registry key;
- expected_base_revision, expected_head_sha and expected_content_hash;
- change_kind: CREATE, UPDATE, DEPRECATE, CORRECT or CONFLICT;
- semantic_type: AIM, GOAL, FACT, REQUIREMENT, CONSTRAINT, POLICY, DECISION, HYPOTHESIS, PREFERENCE, STATUS or OPEN_QUESTION;
- proposed_value or patch reference and its content hash;
- source evidence IDs with exact source hash, author/session, timestamp, page/line/timecode or event range;
- confidence method, supporting and contradicting evidence, known conflicts and omitted-source coverage;
- impact scope, reversibility, consequence severity, data sensitivity and affected tasks/functions;
- proposer, required reviewer, owner approval and linked EvaluationReceipt/DecisionReceipt IDs.

### Approval and write path

Proposed state machine:
DRAFT → SUBMITTED → EVIDENCE_CHECKED → REVIEW_REQUIRED → ACCEPTED / REJECTED / NEEDS_MORE_EVIDENCE / CONFLICTED → PATCH_READY → CI_VERIFIED → INTEGRATED.

The state machine is append-only events in the existing EventStore, not a second decision ledger.

- Low-risk descriptive metadata may be auto-triaged but does not become an authoritative aim, policy or decision just because a model is confident.
- Changes to aims, requirements, policies, budgets, retention, privacy, access, security or provider routes require owner approval and independent review appropriate to consequence.
- A conflict creates a new proposal and preserves both source statements. Never silently overwrite or delete the original.
- Accepted repository changes generate an exact-SHA Patch Bundle against its pinned base.
- Existing CI and independent evaluation run before M1-000 applies the patch to the canonical branch using expected-head compare-and-swap.
- W2-18 publishes a compact GitHub check/comment or linked artifact from the outbox only after a canonical event/receipt exists. It does not write every intermediate token, heartbeat or raw prompt to GitHub.
- GitHub and Markdown docs are projections of accepted, source-linked decisions; the canonical event/decision record remains the source of truth.

Every context pack records source cursor, mission manifest hash, repository base/head SHAs, included ContextItem IDs, decision IDs, artifact IDs, omissions and retrieval policy version. When a pinned dependency changes, mark affected packs stale and rebuild only the required delta.

## 5. GitHub repository and artifact policy

Keep one canonical code repository per product boundary. Miniature remains the canonical parent mission PR. Studious Pancake and Scaling Chrome Extensions receive changes in their own canonical repositories and link back by exact commit/PR/evaluation receipts.

Do not create a second repository just to store swarm notes or every generated text file.

Keep in Git: reviewed architecture and product contracts; durable decisions, schemas, validators, migrations and source-controlled code; small sanitized fixtures and reproducible test definitions; concise evaluation summaries with ArtifactReceipt pointers.

Keep outside Git in the private content-addressed archive: high-volume agent events, token telemetry, browser traces, screenshots, videos, raw chat exports, generated corpora, model weights, training shards and large experiment outputs.

Workers use isolated task worktrees/branches and return immutable Patch Bundles. They do not all push to the shared parent branch. M1-000 alone integrates accepted patches. Large binary artifacts are not committed as ordinary Git blobs; use content-addressed object storage and manifests, with DVC/lakeFS-style data versioning only if a measured workflow justifies it.

## 6. Telegram: Bot API mirror versus user-owned BYOS

### Existing Bot API mirror (W3-09)

Keep W3-09 for compact user-selected private-channel receipts, encrypted continuity capsules and object-store pointers. The Bot API has tighter file-transfer constraints than the normal Telegram user app/API; current official documentation lists 50 MB bot uploads and 20 MB downloads. It is not the bulk archive adapter and does not provide a user's general chat-history search.

### New user-authorized Telegram cloud archive (W5-05)

Evaluate a separate user-owned BYOS adapter using the official Telegram client API through TDLib or MTProto, with the user's explicit account authorization and narrowly selected private channel/chat scope. Telegram's published FAQ currently describes cloud storage as unlimited in number of files and allows files up to 2 GB each for ordinary accounts (up to 4 GB with Premium). This is useful personal storage, not a contractual unlimited-free SaaS object-store SLA or an assurance of a specific aggregate quota.

Recommended flow:
1. User explicitly connects their own Telegram account and selects the exact private channel/chat scope.
2. Store the user-session secret only in the existing secret broker; never in Git, browser storage, logs, prompts, event payloads or mirror messages.
3. Encrypt original objects client-side with a user/workspace-scoped key held outside Telegram.
4. Split large objects into bounded chunks (initial default 512 MiB) with sequence, byte range, content hash and encryption metadata.
5. Upload chunks as channel documents; store channel/message locators and a signed manifest in the canonical object store and Source Library.
6. Verify reassembly, byte count and hash after restore. Mark complete only after every chunk and manifest verifies.
7. Keep an independent second copy for irreplaceable data. Telegram deletion, account lock, revoked session or policy change must not destroy the only copy.
8. Support export, restore, revoke, retention expiry and disconnect. No background upload of unrelated chats.

This is BYOS: each user owns and authorizes their own storage account. Do not create one giant shared channel for 100,000 users, pool users' accounts or let one tenant search another tenant's archive. Telegram user-account authorization is not the same as a Bot API bot token.

### Search without scrolling

Do not make Telegram's chat UI the product search interface.

- During ingest, create a manifest for every object/chunk with tenant_id, user_id, workspace_id, source_id, artifact_id, content_hash, original filename, MIME/signature, author/source identity where known, timestamps, channel/message locator, rights/consent, encryption key reference and retention.
- Index permitted metadata and extracted text in the existing tenant-scoped Source Library using exact IDs/metadata plus PostgreSQL FTS/BM25; add symbol/entity/temporal/vector indexes only where existing retrieval benchmarks support them.
- Query filters by authenticated tenant and ACL before search, then returns precise source locators, not an endless Telegram scroll.
- Telegram client search can be an auxiliary fallback for a selected user's joined chats/channels. Its search API is paginated and scope-bound; it is not a substitute for Miniature's own cross-artifact index.
- A “find data from user X” query must establish whether X means the authenticated archive owner, a source author, a Telegram sender or a workspace member. Search only authorized scopes and fields; do not enumerate users or cross tenant boundaries.
- Indexes are rebuildable projections. Encrypted original bytes and their manifests remain authoritative.

## 7. Storage decision and capacity

Use a tiered memory fabric:
1. Canonical metadata, EventStore, ACL, task state and indexes: one selected Postgres deployment.
2. Application-owned objects: private R2/S3-compatible content-addressed storage, hash verification, versioned manifests and independent backup.
3. Personal free storage: optional user-owned Telegram BYOS or an approved user-connected Drive provider.
4. Local devices and contributor nodes: encrypted, revocable replicas/cache by default, not the only copy and not a shared memory address space.
5. GitHub: code, schemas and durable authored decisions; not a high-volume archive.

Provider snapshot reviewed 2026-12-04; verify dynamically before implementation or spend:
- Telegram: user cloud currently advertises unlimited number of stored files, with 2 GB per file on free accounts; Premium allows 4 GB per file. No application SLA or guaranteed 100 GB aggregate quota is implied.
- Cloudflare R2 Standard: current free allowance is 10 GB-month plus request allowances; Standard storage is currently listed at $0.015 per GB-month with no egress charge. Roughly 100 GB total means about 90 GB billable, approximately $1.35/month for storage before request/other charges. 10 PB of application-owned storage would be approximately $150,000/month for storage alone. This is why per-user BYOS and transparent quotas matter.
- Supabase Free Storage is 1 GB and its database quota is separate; it is not a 100 GB object archive.
- Google accounts currently include 15 GB shared across Drive, Gmail and Photos, not 100 GB.
- Dropbox Basic currently includes 2 GB.
- GitHub Actions artifact storage is for CI outputs, not the canonical source archive.

No provider is “unlimited free” for a 100,000-user hosted product. Display storage used, available quota, source completeness, expiry/retention, estimated marginal cost, restore confidence and BYOS contribution separately. Never silently fall back to paid storage.

## 8. Model runtime, token bank and resource bank

### Inference plane

Reuse the existing provider-neutral router and register:
- LOCAL_RUNTIME: qualified serving on AMD ROCm, NVIDIA CUDA or CPU. vLLM is a strong server candidate for supported GPU deployments; llama.cpp is a portable GGUF/CPU-oriented and mixed CPU/GPU option. Exact model, runtime, kernel and hardware compatibility must be proven per profile.
- OFFICIAL_API: Gemini, Groq, OpenRouter free-model endpoints, Cloudflare Workers AI and other official providers when current free quotas, data-use terms, regions and model capabilities fit the task.
- OAUTH_TOOL: authorized user-owned integrations with explicit scopes; not an implied API allowance.
- USER_MEDIATED_UI: ChatGPT Free manual review, never a hidden model endpoint.

Free inference routes are opportunistic capacity, not a 1,000-agent availability guarantee. Quotas, model lists and terms are dynamic; route receipts pin the live model/policy snapshot and observed account limits. Google Gemini Free Tier may use submitted content to improve Google products; do not route confidential/private source data there unless current terms and the user's data policy permit it. Groq/OpenRouter/Workers AI limits are model- and account-dependent; resolve them at runtime.

### Resource bank semantics

Track separate ledgers/projections for:
- provider API tokens/requests and subscription allowances;
- provider credits, grants and expiry;
- local CPU/GPU/NPU time and model serving capacity;
- node-local RAM, VRAM/HBM, NVMe and IOPS;
- storage bytes, object operations, egress and backup;
- browser sessions, host+route request budgets and worker slots.

A bank records actual owner, eligibility, quota, reservation, usage, reset/expiry, costs and revocation. It never creates capacity. ChatGPT Free consumer allowances are not transferable or poolable. Physical RAM across machines is aggregate capacity, not one shared address space; place each workload on a node that can satisfy its local RAM/VRAM requirement and checkpoint to durable storage.

For 1,000 logical agents, lazily queue task/session records and progressively qualify actual workers at measured concurrency. Do not create 1,000 model streams or processes merely because 1,000 tasks exist. Preserve W6-10's real active-concurrency and accepted-goodput gates.

### Golden Data

Build labeled datasets only from authorized source artifacts and observable outcomes. Preserve RAW_IMMUTABLE originals, derived labels, reviewer adjudication, evaluator receipts, holdout split and source-to-dataset rights. GOLD_ADJUDICATED means evidence quality, not training permission. Exclude hidden chain-of-thought, secrets, unknown-rights content and unapproved third-party data. Keep negative examples and corrections, test contamination, and measure incremental held-out task quality rather than dataset size.

## 9. Established systems to borrow from, not duplicate

| System/pattern | Borrow | Do not add as a second control plane |
|---|---|---|
| Temporal | Durable workflow execution, retries, timers, replay and recovery semantics | A second scheduler/task ledger beside Miniature |
| LangGraph | Explicit state/checkpoint and thread-oriented agent graphs | A second canonical memory/decision store |
| OpenLineage | Job/run/dataset lineage vocabulary and cross-system identifiers | A parallel provenance graph |
| MLflow | Experiment/model/artifact evaluation receipts and comparison UI patterns | A second experiment authority if current receipts already cover it |
| DVC / lakeFS | Content hashes, dataset version pins and Git-like data promotion/rollback | Large raw objects inside Git or a duplicate source Library |
| Continue / VS Code Agent surfaces | Plan/Agent/Chat UX, MCP tools, scoped permissions and human approval controls | A second editor/control plane that owns task execution independently |
| vLLM / llama.cpp | Proven local inference serving and hardware-specific execution profiles | A universal runtime claim across incompatible GPU architectures |

## 10. CI and qualification gates

Add implementation tests for schema strictness/migrations; exact review packet hash and stale-head invalidation; reviewer assignment races/idempotency and cross-tenant isolation; manual ChatGPT receipt round-trip and unsupported-route rejection; context proposal conflict/approval/patch/rollback; GitHub outbox replay/idempotency and no heartbeat spam; Telegram account revoke, chunk retry/restore, hash mismatch, missing/deleted message and backup recovery; tenant-filtered search and no cross-tenant leakage; storage quota/retention/delete lineage; provider quota reset, terms mismatch, circuit breaker and no hidden spend; 1,000 logical-task load independent of actually active processes; independent evaluator separation and real STOP/restart recovery.

CI success on JSON/Markdown lint is only contract validation. Runtime, restore, provider, multi-tenant and concurrency claims require measured receipts.

## 11. Implementation order

1. W2-21: pinned multi-review assignments and verified reviewer receipts.
2. W2-22: typed ContextRevisionProposal, approval lifecycle and safe GitHub projection.
3. W5-05: user-owned Telegram cloud BYOS adapter and indexed source retrieval.
4. Reuse W2-17/W2-18/W2-19/W2-20/W3-09/W4-01/W5-03/W5-04/W6-10/W6-18/W6-21.
5. Only after no-spend research and security review, request explicit approval before enabling Telegram user-account connectivity, external provider credentials, paid storage or hosted infrastructure.

## 12. Official references checked 2026-12-04

- OpenAI, using a ChatGPT plan in other apps and sites: https://help.openai.com/en/articles/11487775-using-your-chatgpt-plan-in-other-apps-and-sites
- OpenAI, Sign in with ChatGPT / plan usage: https://platform.openai.com/docs/guides/sign-in-with-chatgpt
- Telegram FAQ: https://telegram.org/faq
- Telegram Bot API: https://core.telegram.org/bots/api
- Telegram TDLib: https://core.telegram.org/tdlib/docs/
- Telegram MTProto messages.search / messages.searchGlobal: https://core.telegram.org/method/messages.search and https://core.telegram.org/method/messages.searchGlobal
- Cloudflare R2 pricing: https://developers.cloudflare.com/r2/pricing/
- Supabase pricing: https://supabase.com/pricing
- Google account storage: https://one.google.com/about
- GitHub Actions usage limits: https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions
- Gemini API pricing and free-tier terms: https://ai.google.dev/gemini-api/docs/pricing
- Groq rate limits: https://console.groq.com/docs/rate-limits
- OpenRouter free models: https://openrouter.ai/docs/guides/routing/model-variants/free
- Cloudflare Workers AI pricing: https://developers.cloudflare.com/workers-ai/platform/pricing/
- Temporal: https://docs.temporal.io/
- LangGraph persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- OpenLineage: https://openlineage.io/docs/
- MLflow Tracking: https://mlflow.org/docs/latest/ml/tracking/
- DVC: https://dvc.org/doc
- lakeFS: https://docs.lakefs.io/
- Continue: https://docs.continue.dev/
- vLLM: https://docs.vllm.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp

**Truth boundary:** this document adds architecture decisions and implementation requirements. It does not establish that the Free account has an API allowance, Telegram has been connected, a storage bucket or inference server exists, or a 1,000-agent runtime is deployed.


## Correction and expansion — ChatGPT Free Codex Local (2026-12-05)
The previous section correctly distinguished Free from external hosted-app plan allowance, but it was incomplete about official local coding.

OpenAI's current documentation states that **Codex is included across ChatGPT plans, including Free**, with usage limits varying by plan. Codex Local covers the CLI, IDE extension and desktop local workflows; Codex Cloud is not included with Free or Go. Codex CLI supports Sign in with ChatGPT for subscription access and a separate API-key mode with API billing.

This creates a supported design candidate for W4-11:
- Run the official Codex CLI locally on the user's own paired PC and selected worktree.
- Miniature sends a bounded TaskSpec and collects only approved operational JSONL events, final output, patch/test artifacts and available usage counters.
- The user's login and account quota remain on the device. Miniature never stores or forwards OAuth tokens, cookies or plan credentials.
- Free Codex remains limited; it is not an unlimited API, hosted Codex Cloud, an allowance transfer or a multi-tenant token pool.
- The official external-app ChatGPT plan-usage route remains separately subject to Go/Plus/Pro/Business eligibility and app approval. Do not equate it with local Codex.

OpenAI also documents that legacy Codex App Server authentication has never been permitted for commercial or hosted services; the new Sign in with ChatGPT route has its own partner approval/waitlist requirements. Custom MCP server connections in ChatGPT are currently documented for Business and Enterprise/Edu. A Free user therefore needs the local Codex harness or manual SupervisorBundle bridge unless an officially supported app surface becomes available.

Cloudroom's model calls also remain user-owned: Cloud Credits pay for cloud sandbox compute, not a transferable model-token pool. This is now detailed in FREE_CODING_HARNESS_AGGREGATION_AND_INNOVATION_FINANCING_RESEARCH_2026-12-05.md.

Official references checked 2026-12-05:
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- https://learn.chatgpt.com/docs/cli/reference
- https://learn.chatgpt.com/docs/auth?surface=cli
- https://learn.chatgpt.com/docs/app-server
- https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- https://www.cloudroom.dev/docs/harnesses
- https://www.cloudroom.dev/docs/cloud-credits

**Truth boundary:** this correction does not make ChatGPT Free unlimited, does not grant Codex Cloud to Free, does not connect this chat to Miniature's EventStore and does not authorize a hosted app to use a Free plan allowance.
