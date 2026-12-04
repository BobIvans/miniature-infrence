# Low-Cost Continuous Command Center, Memory Fabric, and Safe Shared Egress

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature control plane  
**Status:** Cost-aware architecture and implementation contracts; no infrastructure provisioned and no spend authorized.

## 1. Recommended lowest-cost product architecture

Build one cloud-hosted browser product with a stable conversation thread, remote workbench, Internet Research Tab, agent graph, GPU/inference monitor and source-linked project memory.

The cheapest safe design separates workloads:
1. Static web shell on Cloudflare Pages or equivalent. The browser tab is a client, not the backend.
2. Cloudflare Workers for small APIs, webhooks, auth integration and event notifications. Workers Free has CPU/memory/request limits and is not a Python agent host, Chromium host or inference server.
3. One canonical Postgres/EventStore for tenant, task, run, lease, event, context, receipt and outbox metadata. Supabase Free is convenient for the prototype; Neon is a Postgres-only alternative; a small self-managed Postgres VPS can be cheaper for always-on use but Miniature then owns backups, patching, monitoring and restore.
4. Cloudflare R2 for immutable originals and large objects: exported chats, multilingual text, HTML captures, PDFs, logs, screenshots, transcripts, patch bundles and checkpoints.
5. Cloudflare Queues for transient wake-ups/retries, never as the durable source of truth.
6. Embedded Monaco + workspace API as the cheapest first editor. Add code-server as an optional full VS Code-compatible workspace only when language extensions or terminal needs justify its separate CPU/RAM cost.
7. One shared isolated cloud Chromium/Playwright pool. Agents submit fetch/navigation tasks; do not start one browser per logical agent.
8. No GPU is required for the initial product/control plane. Use deterministic tools and approved low-cost model routes for small tasks, local/on-demand GPU when explicitly approved, and an independent evaluator.

### Preferred MVP

Supabase Postgres/Auth (Free for qualification), Cloudflare R2 for private archives, Workers + Queues for lightweight orchestration, one CPU workspace host only when remote terminal/code-server is needed, and the existing approved MI300X campaign only for actual inference qualification.

Do not deploy everything at once. Keep database, object store, queue, browser and inference behind adapters so providers can be replaced without changing stable task/source/context IDs.

## 2. Storage and cost model

**Postgres/EventStore:** mission/task/run/worker/lease identities, small structured events, hashes, source metadata, language tags, ACLs, context indexes, FTS/BM25 hot projections, usage/evaluation/decision receipts and idempotent outbox cursors.

**Private R2/object storage:** original archives and message bytes, normalized full text, web source artifacts, PDF/media/transcript files, large logs, screenshots, diffs, patch bundles, checkpoints and optional embedding shards.

Never store entire archives or large transcripts inside Postgres rows. Raw private exports never go to public GitHub.

### Current published pricing references (verified 2026-12-04)

- Supabase Free: 500 MB database, 1 GB file storage, 5 GB egress plus 5 GB cached egress; Free projects pause after one week of inactivity. Pro starts at $25/month with 8 GB database disk and 100 GB file storage. The Free plan is useful for a prototype, not an always-on production availability promise.
- Cloudflare R2 Standard: 10 GB-month free allowance; beyond included usage $0.015/GB-month, Class A $4.50/million, Class B $0.36/million; Internet egress is free.
- Cloudflare Workers Free: 100,000 requests/day, 10 ms CPU and 128 MB memory per invocation. Good for lightweight control APIs, not heavy agents, browser automation, an IDE host or GPU inference.
- Cloudflare Queues Free: 10,000 operations/day, 24-hour message retention. Use for delivery transport and wake-ups, not the canonical task/event ledger.
- Neon Free: 1 GB Postgres storage and 100 compute-hours per project/month, with compute scaling to zero after inactivity. Viable Postgres alternative; still plan for idle wake-up and quota limits.
- Turso Free: 5 GB storage, 500 million monthly row reads and 10 million monthly row writes. Consider only as a benchmarked edge/read projection; Postgres stays canonical for mission transactions and leases.
- Hetzner's June 15, 2026 schedule lists CX23 at €5.49/month in Germany/Finland, excluding VAT and IPv4. CX23 is a small 2 vCPU/4 GB RAM/40 GB disk class: suitable for one light CPU workspace or pilot control service, not a large browser farm or 1,000 active agents.

Official source links:
- https://supabase.com/pricing
- https://supabase.com/kb/faqs/platform/egress-cost
- https://developers.cloudflare.com/r2/pricing/
- https://developers.cloudflare.com/workers/platform/limits/
- https://developers.cloudflare.com/queues/platform/pricing/
- https://developers.cloudflare.com/queues/platform/limits/
- https://neon.com/pricing
- https://turso.tech/pricing
- https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/

### One-billion-token storage illustration

A planning estimate of 4–8 bytes per text token means 1 billion tokens might occupy around 4–8 GB of raw UTF-8 text before indexes and metadata. Actual multilingual corpora vary by language, encoding, markup and compression. At the listed R2 Standard rate, 4–8 GB would be roughly $0.06–$0.12/month before requests, replicas, object versions and backups; the first 10 GB-month is within the published free allowance.

Do not embed every chunk during ingestion. One billion tokens split into 512-token chunks is about 1.95 million chunks. One 1,536-dimensional float32 vector per chunk would add roughly 12 GB of raw vector values before indexes and database overhead. Embedding compute and index maintenance can cost more than storing raw text.

Start retrieval with exact IDs/hashes, metadata filters, language-aware FTS/BM25 and repository symbol/entity/temporal graphs. Add multilingual embeddings selectively only for high-value chunks or measured recall gaps. Original messages and source IDs remain immutable so all derived indexes can be rebuilt.

## 3. Continuous memory without a visible new-chat reset

Miniature's own browser application must have a stable conversation_thread_id independent of temporary model execution sessions. The user sees one continuous thread, ordered transcript, title and scroll history.

Internally the runtime can rotate execution segments:
- append original user and assistant messages to the same visible thread;
- save a checkpoint and source cursor;
- compile a bounded C0-C3 context from exact records and relevant retrieval;
- start the next internal model execution segment;
- stream the next answer into the same visible thread.

The user must not have to press "new chat" or paste a summary when the internal context budget is reached. The internal handoff is not rendered as a separate user conversation.

Losslessness requirements:
- preserve original message occurrences, language, timestamps, hashes, attachments and source IDs in private storage;
- translations and English normalization are additional derived objects, never replacements;
- summaries and memory capsules are versioned derived artifacts with source refs, tokenizer/model version, retrieval coverage and explicit omissions;
- never delete or overwrite original messages when a summary is regenerated;
- compile each request from the current task, recent turns, exact decisions, repo SHA, active tasks, unresolved questions and retrieved evidence;
- if required evidence is missing, mark UNKNOWN and retrieve the source instead of guessing;
- checkpoint before rotating model sessions and recover from provider timeout/browser refresh/worker restart;
- test source recall and answer quality after repeated rotations against the original unsegmented source corpus.

This gives effectively unbounded archival memory over time, constrained by storage, retention, cost and retrieval quality. It is not infinite model context or infinite network bandwidth. The product-level continuity objective is one visible thread, automatic internal segment rollover, lossless source archive, provenance-bound retrieval and recoverable execution.

### ChatGPT Free boundary

The above behavior can be implemented in Miniature's own UI and an authorized API-backed assistant runtime. It cannot remove ChatGPT's own per-conversation context limits, silently create or control ChatGPT chats, or turn a Free consumer subscription into a model API.

OpenAI says ChatGPT and API billing are separate. Its Help Center explains that Free conversations can reach a context-window-full state and a new-chat summary may omit details. Seamless continuity therefore belongs to Miniature's own conversation UI; a ChatGPT connector can exchange explicit scoped ContextItems/ReviewBundles through supported APIs or manual copy/paste, but must not scrape another tab or claim invisible control of the consumer UI.

Official references:
- https://help.openai.com/en/articles/20001639-why-does-chatgpt-say-context-window-full-or-chat-memory-full
- https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform

## 4. One-tab programmable coding experience

The same authenticated surface contains Mission/Agent Floor, Internet Research, Repository/Function Map, Workbench/VS Code, Memory/Conversation Timeline, Compute/Inference, and Traces/Replay.

Editor progression:
1. Embedded Monaco, workspace file/search/diff APIs, test results and a bounded terminal adapter.
2. Language-specific LSP/DAP and build/test containers only for requested languages.
3. Optional code-server full VS Code-style remote workspace on a separate CPU node when extension compatibility is genuinely required.
4. No dedicated IDE server per agent. A controlled workspace API is shared; coding tasks still use isolated worktrees and one integration writer.

The editor/workspace lives independently of the GPU. A GPU shutdown must not delete files, history or the visible conversation.

## 5. 1,000+ agents: virtual capacity, not 1,000 processes

A thousand logical agents should initially be task/role/session records in the canonical DAG, not 1,000 OS processes, containers, browsers, GPUs or active LLM streams.

Use lazy event-driven admission:
- keep the full backlog in the durable ledger;
- materialize a real worker process only when dependencies, leases, TaskSpec, budget, sandbox, model quota and physical resources all pass;
- count logical tasks, CPU/tool workers, browser sessions, model requests, decode streams, evaluators, integration writers and GPUs separately;
- route parsing, hashing, language detection, FTS, graph traversal and simple RPC reads to CPU services;
- use one shared browser-fetch service instead of a browser per agent;
- route model generations to a measured local GPU or explicitly authorized API provider, respecting route concurrency and token quotas;
- redistribute ready work to a compatible authorized node when capacity exists. If none exists, queue it; a browser tab or powered-off node does not add compute.

Qualify 2, 4, 8, 16, 32, 64, 128 and beyond progressively. The 1,000-logical-agent stress test measures ledger/scheduler memory and event throughput separately from actual active execution. Scale only when accepted goodput improves without quality, queue-tail, reliability or cost regression.

## 6. Protect the user's residential IP and the public Internet

The user's personal residential IP must not be the default exit for research agents. The cloud browser/crawler uses dedicated cloud egress/NAT or an approved search provider. The optional local PC connector must never silently become a swarm proxy.

Implement one shared Web Egress Broker:
- one central adaptive token bucket and concurrency controller per host+API route, shared across every agent, worker and browser session;
- start with a conservative cold-start concurrency, then raise gradually within published API quotas, customer authorization and an approved route ceiling; there is no universal one-request-per-domain ceiling;
- prefer official search/data APIs and feeds for discovery; use a browser for targeted rendering/extraction;
- normalize and cache URLs, share fetch results across agents, use hashes, ETag and If-Modified-Since to avoid repeat downloads;
- respect site Terms/robots policy and published API quotas. RFC 9309 defines crawler rules but says robots.txt is not access authorization;
- on HTTP 429, honor Retry-After, back off with jitter and open a host circuit breaker;
- on HTTP 403, CAPTCHA or clear denial, pause that route; request a visible human checkpoint in the same authorized session where access is allowed, otherwise use an official API/authorized source or mark BLOCKED;
- never rotate proxies, spoof identities or switch residential exits to bypass a 403/429/CAPTCHA or other access refusal; a separately approved customer-owned-site geo-QA session is a different product, not an evasion route;
- enforce per-task, per-host, per-tenant and global request/byte/time budgets;
- keep blockchain RPC/WebSocket traffic in a separate provider-specific pool with its own quotas, cursor and backpressure. General crawling cannot consume the flashloan bot's RPC allowance;
- default local residential egress and contributor residential egress to disabled. Any future residential egress product is limited to verified customer-authorized testing destinations and requires separate legal, ISP, abuse, metering and participant-consent review.

A cloud datacenter IP can still be rate-limited or blocked. Do not evade the restriction; use an official API, licensed provider or stop. No service can guarantee that an IP will never be blocked.

## 7. Multilingual corpus and flashloan data are separate workload classes

For multilingual text preserve original bytes/source language; store per-message and per-chunk BCP-47 tags including mixed-language segments; detect language cheaply on CPU; use tokenizer-specific token counts for the named model/tokenizer; build language-aware FTS and lexical fallback; keep translations/transliterations as separate derived fields; evaluate multilingual embedding recall by language, script and code-switching.

For Studious Pancake flashloan/Web3:
- Studious remains owner of chain-specific market/indexer/RepoIntel evidence and bot strategy code; Miniature routes tasks and displays receipts.
- Use official/on-chain RPC, indexer and DEX data providers with separate provider budgets, caching, slot/block cursors and stale-data detection.
- The multilingual text corpus is an evidence/retrieval workload; flashloan market snapshots and execution decisions are separate typed streams. Large text context is not a substitute for fresh on-chain state.
- Keep live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE. Research and paper simulation only; no real borrowing, signing, transaction sends or capital deployment.

## 8. Cost control and service modes

- LOCAL/NO-SPEND: local fixtures, documentation and existing resources; no cloud provisioning.
- FREE-TIER-QUALIFICATION: provider free tiers within published limits, idle-safe services and strict stop-on-quota. A free-tier pause or quota exhaustion appears as PAUSED/QUOTA_EXHAUSTED.
- OWNER-APPROVED-RUNTIME: exact SKU/provider/model, hourly/monthly ceiling, total budget, expiry, usage alerts and destroy policy. No spend can be inferred from task priority or an agent request.

Use hard budgets for database, storage, object operations, browser requests/bytes, provider tokens, GPU seconds, egress, logs and backups. Stop admission before exceeding the cap; retain durable history and checkpointed work.

## 9. Acceptance tests

1. A user starts one visible thread; after multiple internal context rotations its thread ID and UI transcript remain continuous and no manual new-chat action is requested.
2. Every original message remains resolvable by source ID and SHA after summary regeneration.
3. Missing memory is discoverable by coverage accounting and exact retrieval, not silently lost.
4. Context rollover survives model-provider timeout, browser refresh and worker restart.
5. A 1-billion-token synthetic multilingual corpus is streamed to object storage without loading all content into RAM; per-source hashes and per-language retrieval are benchmarked.
6. A 1,000-logical-agent backlog consumes bounded worker/browser/model slots; overload produces explicit queue/backpressure rather than a process storm.
7. Multiple agents request the same URL concurrently; one shared fetch/cache result is reused and one per-host limiter is enforced.
8. The cloud fetch path does not traverse the user's home/residential IP; an egress audit proves the configured cloud route.
9. HTTP 429 honors Retry-After; 403/CAPTCHA blocks the host route; no proxy rotation or bypass occurs.
10. Flashloan RPC requests use a separate endpoint quota/cursor; crawler load cannot starve the on-chain data reader.
11. Supabase/R2/Queues/Neon adapters are measured for restore, ACL, actual monthly cost, idle behavior and provider limits before production selection.
12. No paid service, GPU or model route is activated without explicit owner approval.

## 10. Explicit non-goals

- No claim of infinite context, infinite storage, infinite bandwidth or unlimited free inference.
- No silent manipulation of ChatGPT's UI or invisible use of ChatGPT Free as an API.
- No auto-embedding of every token/chunk without cost/quality evidence.
- No 1,000 concurrent model streams merely because 1,000 logical agent records exist.
- No crawling through the user's residential IP or contributor IPs.
- No CAPTCHA bypass, proxy rotation to evade denial, identity spoofing or unrestricted crawler.
- No automatic GPU replacement or paid egress.
- No live flashloan borrowing/signing/sending or real capital execution.


## Adaptive egress, shell self-optimization and optional Telegram mirror

The shared limiter is adaptive, not one fixed request per domain. It learns within a published/approved ceiling, raises concurrency only after successful windows, backs off on latency/429 and isolates a blocked host from all unrelated host and CPU-side work. CAPTCHA can pause for an explicit human action in the same authorized session; it is never automated or bypassed.

Agents also emit ResourceFrictionEvents for OOM, storage pressure, WAL/backups, retrieval misses, queue/lease contention, unsupported formats, access denials, GPU idleness, model quota and poor accepted-goodput. M1-009 proposes source-bound OptimizationProposals; an isolated benchmarker and M1-008 evaluate quality/security/cost and rollback before M1-000 integrates. No agent can self-raise its permissions, budgets or production policy.

The optional Telegram private-channel adapter is a secondary encrypted mirror for compact receipts or pointers only. Telegram Bot API currently documents 50 MB bot uploads and 20 MB getFile downloads; Premium user uploads are 4 GB but paid. These limits are not an unlimited-free-storage guarantee. PostgreSQL and private object storage remain canonical.

See [RESOURCE_SELF_OPTIMIZATION_ADAPTIVE_EGRESS_TELEGRAM_AND_FORMATS_2026-12-04.md](RESOURCE_SELF_OPTIMIZATION_ADAPTIVE_EGRESS_TELEGRAM_AND_FORMATS_2026-12-04.md).


## Continuous Memory Fabric and provider-foundation clarification

The expanded contract is [MEMORY_FABRIC_AND_PROVIDER_FOUNDATION_2026-12-04.md](MEMORY_FABRIC_AND_PROVIDER_FOUNDATION_2026-12-04.md).

- The browser product offers one continuous visible conversation with automatic internal model-session/segment rollover, source-linked context packs, immutable original history and a memory audit view. There is no arbitrary application-level lifetime segment count, but model requests, storage, bandwidth, retention and spend remain tied to real provider capacity and limits.
- Storage is tiered: canonical Postgres/EventStore metadata, private content-addressed object storage, independent backup, rebuildable indexes, hot caches, optional BYOS and explicitly opted-in encrypted contributor replicas. Contributor nodes are not the only copy of critical originals.
- W0-08 now owns a read-only Type-2 review of the minimum service stack beyond AMD: web/edge, one Postgres, private object storage, a small always-on CPU control plane, transient queues, observability/secrets, GPU and external-model routes, BYOS, Telegram mirror and restore.
- There is no one-request-per-domain hard cap. W3-07 uses adaptive per-host and per-API-route concurrency, shared deduplication for identical fetches and continued parallel work across independent sources.
- A user may complete an allowed interactive challenge in the same visible authorized session. A denial is not a reason to rotate identity. A dedicated clean/stable egress offer is a separate customer-authorized QA service, not a bypass fallback.
- ChatGPT plan usage is a conditional provider adapter, not an unrestricted token pool: only official supported same-user routes; current eligibility and distribution approval apply. A consumer Free UI session is not an API quota.
- Telegram remains a secondary mirror of compact encrypted receipts and object pointers. It is not the canonical Library or a promise of unlimited free object storage.
