# Continuous Memory Fabric, Federated Storage and Provider Foundation

**Mission:** CC-MASTER-2026-12-04  
**Canonical PR:** BobIvans/miniature-infrence#94  
**Status:** architecture and qualification contract; no new hosting account, storage bucket, worker fleet, GPU, paid provider or external account has been provisioned  
**Owners:** M1-001 storage/history; M1-003 conversation/context relay; M1-007 provider and compute routing; M1-000 mission control; M1-008 independent governance  
**Research snapshot:** 2026-12-04. Provider limits, credits, prices and product eligibility are dynamic and must be refreshed before implementation/admission.

## 1. Product decision: one continuous conversation, many internal context segments

The user-facing product should feel like one persistent conversation and one growing project memory, even when the underlying model context is finite and execution moves between provider sessions.

The product contract is:

- One stable \`conversation_thread_id\`, one visible transcript, one source history and one project identity.
- No arbitrary application-level lifetime cap on the number of messages, internal segments, saved decisions, linked tasks or agent handoffs.
- Automatic internal checkpointing and context rollover before a provider context/usage limit is reached.
- The next internal model session receives a compact, source-linked context pack and continues in the same visible thread without asking the user to open a new chat or paste a summary.
- The UI can expose a Memory / Timeline inspector showing segment history, source coverage, decisions, open work, retrieval receipts and omitted references.
- Each provider model request still has its own finite context, rate, quota, latency and budget limits. The archive is not copied in full into every prompt.

This is **continuous-context UX backed by a durable memory fabric**, not a physically infinite model context window. Do not market infinite model context, infinite bandwidth, unlimited free generation or unlimited free storage as literal provider guarantees.

### 1.1 Automatic context handoff

The source of truth is the existing immutable source/message/event archive plus the current mission/task state. A context pack is a rebuildable projection, not a replacement for the source.

Before an internal model session rotates, persist:
- stable thread ID, segment ID, sequence and previous-segment ID;
- last committed source and EventStore cursors;
- exact source message IDs and content hashes included in the segment;
- current AimSpec revision, user constraints, accepted decisions and concise rationales;
- current repo/branch/HEAD, task DAG changes, active workers, leases and owned paths;
- in-flight work, pending proposals, blockers, verified artifacts, tests and evaluations;
- relevant function/repository/source references, retrieval queries and ACL-filtered citations;
- remaining budgets, provider quotas, consent/grant state, STOP/revoke state;
- omitted-source counts and reasons, stale/unknown coverage and the next required retrieval.

A receiving session must acknowledge the snapshot and consumed delta cursor. Use the existing Assistant Context Relay states: PICKED_UP means received into context; APPLIED requires an evidence-backed use/decision/artifact. A generated summary alone cannot mark work complete.

Context-pack layers:
1. **Turn buffer:** recent user/assistant turns and immediate tool receipts.
2. **Thread memory:** stable user corrections, decisions, unresolved questions and source references.
3. **Aim/project memory:** AimSpec revisions, dependencies, current plans, accepted architecture and rollback history.
4. **Task/run memory:** exact task, run, attempt, checkpoint, patch, test and evaluation receipts.
5. **Function/procedure memory:** reusable verified functions, tool contracts, preconditions, failure modes and code references.
6. **Evidence archive:** original source artifacts, transcripts, research, logs, model/provider usage and raw event history.
7. **Indexes/projections:** lexical, exact-ID/hash, code-symbol, entity/graph, temporal and optional vector retrieval projections.

Summaries and indexes are versioned derivatives. Never silently replace, flatten or delete the original user message, source file, original language, timestamp, attachment or tool receipt. Retrieve missing source evidence before making a claim based only on an incomplete summary.

### 1.2 How this relates to ChatGPT itself

Miniature can provide this seamless experience inside its own browser Command Center. It can also provide an authorized MCP/Apps SDK integration and copy-ready or API-backed handoffs to other assistants.

It cannot silently open, merge, control or extend private consumer ChatGPT conversations or their context windows through unsupported browser scraping. A ChatGPT consumer session is a separate floor/session unless a supported official integration or explicit user-mediated transfer exists.

The current OpenAI documentation describes two distinct routes that must not be conflated:

- **ChatGPT Apps SDK / MCP:** a supported way to build an app that runs inside ChatGPT and connects to an app backend. This is a product integration, not an unrestricted ChatGPT model endpoint.
- **Sign in with ChatGPT plan usage:** eligible participating tools may let an authenticated user choose to use their own ChatGPT plan allowance. Current Help Center documentation names Go, Plus, Pro and Business for supported participating apps; Free is not listed as a plan-usage entitlement. OpenAI's current open-source integration guide describes local open-source/personal projects and says paid or remotely hosted apps must join the waitlist before offering this route. Eligibility, approval and applicable terms must be rechecked at launch.

The usage bridge is not a pool of transferable tokens. The user must authenticate and opt in; usage is charged against that user's own plan limits and app-level controls. Do not pool accounts, share credentials, transfer subscriber allowance between users, sell another person's plan capacity or fulfill cross-user requests from one user's allowance. If the hosted Miniature service has not received the required approval, keep this route unavailable and use other qualified providers.

## 2. Memory Fabric: durable truth, expandable storage, rebuildable indexes

Keep the existing canonical owners. The fabric is a set of storage tiers and adapters around one source identity/provenance graph and one authoritative EventStore—not a new memory database that competes with the current one.

| Layer | Contents | Canonical rule |
|---|---|---|
| Event / transactional ledger | aims, tasks, runs, leases, event cursors, decisions, grants, receipts, budgets, outbox | Existing canonical EventStore/Postgres contract |
| Immutable source archive | chat exports, documents, code snapshots, audio/video, images, browser captures, source payloads | Private content-addressed object storage; originals never overwritten |
| Derived artifact store | transcripts, translations, chunks, screenshots, parsed tables, summaries, evaluation reports | Each artifact links to parent source IDs and hashes |
| Search and retrieval | FTS/BM25, exact hashes/IDs, code graph, entity/temporal indexes, optional vectors | Rebuildable projections; ACL and purpose enforced on every query |
| Working set / hot cache | recent turns, current context packs, model prefixes, build layers, parser outputs | Evictable and reproducible; never sole source of truth |
| Checkpoint and recovery | task checkpoints, workspace snapshots, resumable import manifests, model/session metadata | Versioned and integrity-checked; secret material is handled separately |
| Backup / replica | independent failure-domain copies, encrypted contributor replicas, user-owned backup destinations | Restore-tested; replication and retention are explicit |
| Convenience mirror | Telegram receipts and object-store pointers | Secondary only; loss cannot break canonical restore |

### 2.1 Storage federation and Bring Your Own Storage

Support a pluggable \`ObjectStore\` / \`StorageProvider\` interface behind W1-02. Candidate tiers include:
- Miniature-managed S3-compatible private object storage (Cloudflare R2 is the first low-egress candidate).
- A separately evaluated Supabase Storage adapter for compact deployments.
- A user-selected Bring-Your-Own-Storage bucket or local NAS/device, with explicit account ownership, scope, quota and disconnect behavior.
- Opt-in contributor-node storage for encrypted, reconstructible cache/replica/checkpoint classes under W6-11.
- A separately approved backup destination in a different account/provider/failure domain.

Provider accounts and storage buckets are not automatically additive just because they are all connected. Every tier has actual quota, retention, cost, terms, regional availability, request limits, egress, restore and reliability constraints. Do not create many accounts or rotate accounts to evade a provider's free-tier limits.

A recommended default topology:
1. Postgres/EventStore contains compact metadata, IDs, event/lease/decision state, source pointers, cursors and ACL/consent references.
2. One selected private object-store provider holds immutable original bytes and large derived artifacts.
3. A separately managed backup copy protects critical originals and receipts under a tested restore policy.
4. Local/contributor nodes and extra cloud buckets may add encrypted replicas or caches; they are not silently promoted to the only canonical copy.
5. Search indexes and summaries are rebuildable from source artifacts plus versioned extraction manifests.

A tenant may choose its own bucket as a primary source store only after encryption, credential isolation, access, restore, export, deletion and availability contracts pass. The user can disconnect a provider; Miniature must show which sources become unavailable and provide a safe migration/export path.

### 2.2 What "unlimited memory" may mean as a product

Allowed product language, subject to the actual plan:
- "One continuous conversation with automatic context rollover."
- "Persistent, searchable project memory across internal sessions."
- "No arbitrary lifetime conversation/segment count cap in the application."
- "Expandable storage through supported cloud, local and user-owned storage providers."
- "Bring your own storage and optional encrypted backup/replica tiers."

Do not claim unlimited free archival storage. A credible free-first design may include a defined free allowance, local-first storage, user-owned buckets, deduplicated content-addressed artifacts, cold/archive tiers and optional consented contributor capacity. The app should show current capacity, remaining quota, expected growth, retention, restore status and projected cost. It must pause or ask before exceeding an approved spend/capacity budget.

A marketing term such as "unlimited memory" may describe the continuous conversation experience only if the underlying published storage limits, fair-use rules, retention and price are clearly disclosed. Do not hide finite provider quotas behind a superficially infinite UI.

## 3. Telegram: useful mirror, not a magic infinite disk

Keep W3-09 as an optional, user-selected private-channel mirror:
- Post compact encrypted continuity capsules, checkpoint summaries, ContextItem IDs, hashes and canonical object-store pointers.
- Use bounded chunk manifests only for approved mirror artifacts; store large originals in the canonical object store.
- Persist mirror receipt, message/file locator, checksum, date and completeness state.
- Support pause, revoke, cleanup and restore testing without Telegram.
- Never store API keys, passwords, cookies, signing keys or unredacted secrets in Telegram.

Telegram's FAQ describes cloud-synced file sharing with per-file limits (2 GB, or 4 GB with Premium). The Bot API has separate upload/download constraints; the current Bot FAQ describes 50 MB bot uploads and 20 MB \`getFile\` downloads. These facts make Telegram a useful convenience channel, not an object-storage contract or unlimited-free archive. Recheck the live limits and API terms before every connector release.

## 4. Inference and "free" capacity: aggregate real resources, not entitlements that cannot be pooled

The scheduler should aggregate qualified physical compute and independently authorized provider routes. Keep these pools distinct:

| Capacity source | What may be aggregated | What must remain isolated |
|---|---|---|
| AMD Developer Cloud | Actual MI300X/CPU/RAM/runtime capacity and remaining approved credit | Account credit, expiry, instance state and project budget |
| Paired contributor PCs | Owner-approved CPU, host RAM, GPU/NPU, NVMe, network and availability | Physical node, account, job sandbox, memory/VRAM and owner caps |
| NVIDIA nodes | Qualified compatible GPU replicas and measured capacity | CUDA/driver/model/container compatibility per node |
| Local/open-weight inference | Actual model replicas and inference service health | Model licence, data policy, model version and local resource budget |
| Free API tiers / promotions | Only documented, currently available quotas for eligible data classes | Per-provider identity, expiry, use terms, rate limits and data-use policy |
| User's ChatGPT plan via supported integration | Requests by that authenticated user through an approved route and current plan/app controls | The subscriber's own allowance; no cross-user pooling or resale |
| Paid burst inference (candidate) | Explicitly approved serverless or dedicated GPU time | No automatic purchase; price cap, region, data policy and task budget |

An aggregate pool can deliver a **free-first** route when an authorized free resource is actually available. "Free" means that the cost is covered by an approved promotion, free tier, contributor credit or local capacity—not that resource consumption is physically costless. Compute still consumes power, hardware life, storage, network and operator time.

The scheduler may maintain a long queue and an open-ended task graph, but admission is bounded by verified worker slots, provider/model quotas, evaluator/integrator throughput, task budgets and owner grants. It should queue, checkpoint, resume or choose an eligible alternative rather than invent capacity or silently buy more.

### 4.1 Provider-specific rules

- AMD AI Developer Program material currently describes a $100 complimentary AMD Developer Cloud credit for approved developers, with expiry generally 30 days after account creation/login through the supplied link unless the credit confirmation says otherwise. Treat it as a time-limited campaign balance, not recurring free GPU capacity.
- Modal's current Starter plan shows $30/month of included compute and included volume/network allowances; these are finite compute credits. Its Model APIs are billed per token from the first request and are not covered by the compute allowance. Evaluate it as an optional CPU/GPU job runner, not as free model-token supply.
- Runpod documents pay-as-you-go Pods, Serverless and Clusters. It is an optional paid burst/replica candidate, not an assumed free provider.
- Cloudflare Workers are suitable for lightweight edge APIs, webhooks and admission helpers—not persistent Python workers, Chromium sessions or GPU inference. The current Free plan limits include 100,000 requests/day, 10 ms CPU/request and 128 MB memory; recheck current plan limits before selecting a deployment.
- Keep the existing provider-neutral registry/router (W4-01/W4-06) authoritative. A route is eligible only when model capability, provider terms, user consent, source ACL, data-use policy, region, budget and quota all match.

### 4.2 Minimal server foundation beyond AMD

Evaluate services by role. Do not sign up for every candidate or deploy the full matrix at once.

| Role | Primary candidate / alternative | Fit and boundary |
|---|---|---|
| Web UI / CDN / DNS / WAF | Cloudflare Pages + DNS/CDN | Static front end, TLS, caching and delivery; no durable task authority |
| Thin edge API / webhook | Cloudflare Workers | Auth callback, webhook, signed URL helper and lightweight admission; not a long-running worker host |
| Always-on CPU control plane | One EU VPS (Hetzner Cloud or DigitalOcean Droplet) | Durable API, Python control plane, lightweight worker/supervisor, scheduled maintenance; Miniature owns patching, backups, firewall and recovery |
| Canonical relational state | One Postgres deployment: Supabase or Neon; alternatively self-managed Postgres on a VPS after operations review | Choose one canonical EventStore/metadata database, not two competing ledgers |
| Private blob / object archive | Cloudflare R2 first candidate; S3-compatible provider or user-owned bucket adapter | Large immutable source files, media and artifacts; Postgres stores pointers/hashes, not blob bytes |
| Transient wake-up queue | Cloudflare Queues or a bounded queue adapter | Delivers event IDs / object pointers; DB outbox + EventStore remain the durable record |
| Durable task control | Existing Miniature DAG, leases, reservations, EventStore and scheduler | Do not add a competing orchestrator; evaluate Temporal only behind an ADR if measured recovery gaps justify it |
| GPU inference / training | AMD MI300X credit + qualified contributor/local nodes; optional Modal/Runpod burst | Provider-neutral adapter, exact model/runtime pins, spend gate and independent quality measurement |
| Identity / access / secrets | One OIDC identity authority + canonical consent/grant registry + secret broker | Never put service keys in browser code, model context, Git or ordinary logs |
| Observability | OpenTelemetry-compatible traces/metrics/logs plus existing Agent Floor | Instrument actual processes and providers; no synthetic "live" counters |
| Chat / productivity integrations | Official app APIs/OAuth, MCP/ACP/A2A adapters and explicit user-mediated import | Connector session is distinct from a local worker and cannot inherit unrelated authority |
| Secondary continuity mirror | Optional Telegram private channel | Receipts and pointers only; never sole storage or EventStore |

The first low-cost implementation candidate is a thin Cloudflare web edge + a single Postgres choice + private S3-compatible object storage + one small EU CPU control-plane host + the existing AMD-credit inference lane. Add a queue only as a transport adapter when the durable outbox requires it. Do not operate both Supabase and Neon as separate sources of truth.

Selection criteria for every server/provider:
- current price, billing granularity, free credits, expiration, quotas and spend caps;
- EU region and data residency, tenant isolation, encryption, key custody and subprocessor terms;
- CPU/RAM/disk/network limits, worker duration, cold starts, concurrency and process supervision;
- object size, request limits, retention, egress, backup/restore and portability;
- SLA/availability, account suspension, rate limits and outage/failover behavior;
- ability to export and restore all source IDs, hashes, cursors, leases and artifacts;
- provider API, terms, licence and current data-use restrictions;
- operational burden and cost per accepted task / restored GB / verified model output.

### 4.3 Candidate economics snapshot (not a deployment decision)

Official pricing pages change. The following is an architecture comparison snapshot, not an endorsement or a guarantee of continued free allowances:

- Cloudflare R2 currently lists 10 GB-month Standard Storage, 1 million Class A operations and 10 million Class B operations in its Free allowance; paid Standard storage is shown at $0.015/GB-month and R2 advertises no egress fees. Operation and other product charges still matter.
- Supabase Free currently lists 5 GB of egress plus 5 GB of cached egress per month; Free projects can pause after inactivity and the plan has finite database/storage limits.
- Neon Free currently lists 100 CU-hours per project/month, 1 GB Postgres storage per project (up to 20 GB across projects) and scale-to-zero after five minutes idle. Free compute can suspend when its quota is exhausted.
- Cloudflare Queues Free retention is 24 hours; paid retention can be configured up to 14 days. Queue message size is 128 KB. Do not treat this as archival storage.
- Modal Starter currently includes $30/month compute credit and 1 TiB/month included egress; Model API tokens are billed separately.
- Hetzner publishes EU Cloud locations in Falkenstein, Nuremberg and Helsinki; it is a candidate for an always-on CPU control plane. DigitalOcean Droplets are another candidate with published per-second billing and monthly caps.

A provider's free allowance is a finite promotional/service quota, not an entitlement to multiply accounts, evade fair-use controls or promise customers free unlimited service.

## 5. High-parallelism web research without one-request-per-domain throttling

The swarm must not be artificially forced to one request per domain. W3-07 already defines adaptive per-host **and per-API-route** budgets. Make the contract explicit:

- No universal one-request-per-domain global hard cap.
- The controller uses published quota headers, documented API limits, customer authorization, host policy, latency, error rate and Retry-After to determine safe adaptive concurrency.
- Different URLs, API routes and work items can proceed in parallel when the site/provider permits it.
- Coalesce identical simultaneous requests for the same canonical URL/version where the same source response satisfies multiple agents. One verified fetch can feed many independent downstream parsing, evaluation, comparison and summarization jobs.
- Keep per-tenant/task fairness, per-host in-flight limits, per-route rate buckets, byte limits, caching, conditional requests and circuit breakers.
- On 429 or overload, back off according to the host/provider's guidance. A host failure must not stop unrelated hosts, offline code work, cache analysis or independent agent tasks.

### 5.1 Human challenge and egress identity

A visible user may complete an interactive challenge normally when the site permits that user's authorized session. The agent/browser pauses, shows the challenge and waits for the user's explicit action in the same authorized session; it resumes only when the challenge succeeds and the site's access policy permits continuing. Do not automate CAPTCHA solving.

An explicit 403, access denial, or challenge that is not completed/authorized means stop that route and retain its denial receipt. Do not rotate identity or proxy to evade the denial, change residential exits or spoof identity.

A future **clean egress / residential QA product** may provide a stable, separately metered egress identity for a customer-owned or explicitly authorized destination—for example, geographic rendering QA, a client's own availability test or controlled ad/price verification. This requires destination proof, customer authorization, contributor opt-in, dedicated sessions, usage caps, IP/abuse monitoring, complaint handling, retention and independent W6-17 review. "Clean" means documented, controlled reputation and authorized use; it does not mean bypassing a block, CAPTCHA, paywall or access policy. Never market it as a general-purpose unblock/proxy rotation service.

## 6. Unexpected data types: preserve first, classify second, parse in quarantine

W5-02/W5-04 must use a versioned registry that detects by magic bytes/signature, MIME, structural validation and trusted source metadata—not by filename extension alone. New and unknown formats must not be dropped or fed directly into the host runtime.

Extend the existing registry to watch these families:

| Family | Examples to preserve and identify | Special handling |
|---|---|---|
| Chat / agent / assistant | ChatGPT/Gemini/Grok/DeepSeek exports, JSON/JSONL/NDJSON, MCP JSON-RPC, A2A Task/Message/artifacts, SSE/WebSocket event captures | Preserve original language, message ordering, actor/session IDs and source cursors; remove authorization secrets |
| Browser / web | WARC/WACZ, MHTML, HAR, Playwright trace ZIP, DOM/accessibility snapshots, screenshots, page source, downloads | HAR, traces and DOM may contain cookies or personal data; encrypted restricted originals and redacted derivatives only |
| Code / build / package | Git bundle, patch/diff, submodules, Git LFS pointers/objects, OCI image/layers, SBOM, wheel/npm/pnpm/yarn/Cargo/Go caches, lockfiles, build logs | Pin repository/commit/digest/licence; never treat an image layer or build cache as authoritative source code |
| Data / analytics | CSV/TSV, JSON, Parquet, Arrow IPC, ORC, DuckDB DB/WAL, SQLite DB/WAL/SHM, Postgres dump/WAL metadata, Avro/Protobuf/CBOR/MessagePack | Distinguish database snapshot, WAL segment, logical dump and derived table; each has different restore semantics |
| Office / knowledge | PDF/EPUB, DOCX/XLSX/PPTX, ODT/ODS/ODP, Markdown, HTML, Notion export, EML/MBOX/PST, ICS calendar | Quarantine macros, embedded objects and external links; preserve attachments, sheet names, page/slide and offsets |
| Model / inference | Safetensors, GGUF/GGML, ONNX, TensorRT/OpenVINO/ROCm artifacts, PyTorch checkpoints, LoRA/adapters, tokenizer vocab/merges, chat templates, quantization metadata, optimizer/training state | Verify provenance, licence, exact revision and runtime compatibility; never unpickle untrusted checkpoints on a host |
| Retrieval / cache | FAISS/HNSW/vector indexes, embedding manifests, RAG chunk maps, prompt/prefix cache manifests, KV-cache metadata, model response cache | Cache is disposable and rebuildable; bind to exact model/tokenizer/context and source hashes; protect embeddings as derived sensitive data |
| Audio / video / image | WAV/FLAC/MP3/AAC/Opus, MP4/MKV/WebM, H.264/H.265/AV1, SRT/VTT, diarization JSON, JPEG/PNG/WebP/HEIC/RAW | Preserve source bytes, timestamps, codec, frame/sample rate and consent; no all-frame extraction by default |
| Telemetry / performance | OTLP protobuf/JSON, trace/span, metric, log, pprof, flamegraph, perf, ETW, syslog/journald, Prometheus blocks | Record clock, host, schema, retention and sensitive fields; distinguish sampled data from complete event history |
| Compression / encryption | ZIP/TAR/GZIP/ZSTD/7z, split archives, encrypted containers, multipart uploads, checksums/manifests | Enforce archive nesting, decompression ratio, entry count, size and path limits; encrypted unknowns remain opaque until authorized |
| Resource / hardware | Node capability, reservation, usage meter, firmware/driver, temperature/power samples, network measurement and benchmark receipts | Store units, sensor age, device fingerprint and measured-vs-self-reported evidence |

A file with an unknown extension or signature becomes \`OPAQUE_PRESERVED\` / \`QUARANTINED\`. Record source, tenant, hash, byte length, observed MIME/signature, capture method, policy, timestamps, owner, retention and parser status; create a review/proposal for a new adapter. Run a parser only after it has a version, licence review, sandbox profile, resource caps, malware/archive-bomb tests and independent fixture validation.

Never ingest browser cookies, credentials, signing keys, private keys or provider tokens as memory. Secrets go to the secret broker only. A raw WAL fragment, KV cache, vector index, screenshot, HAR or encrypted archive is not automatically a valid backup or complete conversation export.

## 7. Privacy, security, trust and user control

- One canonical tenant/source ACL and consent/purpose registry governs import, retrieval, model routing, object storage, partner sharing, training and deletion.
- Retrieval-only permission is not training permission. Compute contribution does not donate private data.
- Object keys are tenant-scoped; private objects use authenticated short-lived access and content hashes. Avoid cross-tenant deduplication existence side channels.
- Contributor nodes store ciphertext or reconstructible caches by default; source plaintext, keys and tenant secrets are not exposed to the node owner.
- Every data tier has retention, expiry, withdrawal, deletion propagation, backup and restore receipts.
- External model/provider outputs remain untrusted. No provider receives private source data unless its connection and data policy permit that purpose.
- The user can inspect sources and storage placements, select BYOS destinations, export, pause sync, revoke connectors and request deletion.
- A provider outage, exhausted free tier or disconnected storage node becomes STALE/BLOCKED/UNKNOWN. Do not claim successful archive completeness when sources are unavailable.

## 8. Implementation mapping and execution order

Reuse existing mission tasks; do not build a parallel memory stack.

| Existing task | Clarified responsibility |
|---|---|
| W0-08 (new) | Read-only Type-2 review of the minimum hosting/storage/queue/worker/inference/provider portfolio and dated cost/quota matrix |
| W1-02 | Canonical Postgres/EventStore + private object store adapters, resumable ingestion, storage placement, provider caps and restore |
| W1-15 | Purpose-specific grants for archive import, BYOS, provider routing, model training and optional contributor storage |
| W2-17 | Assistant context relay, cursor snapshot/delta and PICKED_UP/APPLIED receipts |
| W2-19 | Single visible thread, internal segment rollover, lossless archive and automatic context-pack reconstruction |
| W2-20 | Observe storage/memory friction and propose measurable optimizations with independent evaluation/rollback |
| W3-07 | Adaptive high-parallelism web egress, deduplicated fetch cache, same-session human challenge and authorized egress QA separation |
| W3-09 | Telegram secondary mirror of compact encrypted receipts and object pointers |
| W4-01/W4-06 | Provider registry, capability/data-policy routing and same-user supported ChatGPT plan route where eligible |
| W5-02/W5-04 | All-source resumable ingestion, emerging-format discovery and opaque quarantine |
| W6-05/W6-07/W6-08 | Opt-in hardware/storage offers, Node Agent, capacity snapshots and per-node resource admission |
| W6-09/W6-10 | Heterogeneous inference and measured concurrency qualification |
| W6-11 | Encrypted contributor cache/storage replica tiers; canonical object store remains the source |
| W6-15/W6-17 | Separately approved customer-authorized egress QA product and independent safety gate |
| W6-18 | Provenance, Golden Data labels and held-out datasets |
| W6-21 | Command Center views for sources, memory continuity, integrations, resources and data quality |

### 8.1 Qualification gates

1. **Storage truth:** import a multi-source test archive, verify exact hashes, resumable cursors, MIME/signature detection, object ACL, source counts and restore from backup.
2. **Continuous conversation:** run a long synthetic thread through multiple internal sessions; compare answers/retrieval against the unsegmented source corpus; prove stable thread ID, source coverage, no missing turns and transparent rotation.
3. **BYOS / tiers:** disconnect one provider and one contributor node; demonstrate graceful STALE state, retrieval from canonical replica, migration/export and no cross-tenant object access.
4. **Queue recovery:** expire all queue messages deliberately; rebuild tasks from the durable EventStore/outbox and prove no task/event loss.
5. **Provider economics:** measure storage GB-month, object operations, egress, DB compute/GB, queue operations, backup/restore, worker hours, model tokens and accepted task cost on one controlled workload.
6. **ChatGPT route:** test only on a user-controlled supported local integration or an approved hosted route, with the correct plan eligibility, user consent, app limits and no account pooling.
7. **Web scale:** test multiple independent host/API routes at concurrent loads, one cached URL requested by many agents, quota backoff, human challenge pause/resume and unrelated-host progress.
8. **Format evolution:** feed valid, malformed, encrypted, nested, unknown and malicious fixtures; verify originals are preserved, parsers remain sandboxed and unknown types create review tasks.
9. **Human recovery:** disconnect Telegram, Postgres read replica, object tier, GPU node and provider API in turn; confirm that each component has a documented degraded mode and STOP/revoke remains available.
10. **Launch:** W0-08 DecisionReceipt approves the minimal vendor stack and cost envelope; W1/W2/W3/W4/W5 runtime receipts qualify each role before paid scale.

## 9. Official research references

Recheck each URL and exact terms during implementation. Limits below are time-sensitive.

- OpenAI, [Using your ChatGPT plan in other apps and sites](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites) — participating app model, plan eligibility, per-app usage limits and no separate allowance.
- OpenAI, [Sign in with ChatGPT in an open-source app](https://developers.openai.com/cookbook/articles/sign-in-with-chatgpt) — local open-source/personal integration and hosted-app waitlist boundary.
- OpenAI, [Apps SDK](https://developers.openai.com/apps-sdk) — app UI/backend integration using MCP.
- OpenAI, [ChatGPT and API billing separation](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) — subscriptions/API credits are separate.
- AMD, [AI Developer Program resources](https://developer.amd.com/resources/) and [AMD Developer Cloud](https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html) — credit activation/expiry terms.
- Cloudflare, [R2 pricing](https://www.cloudflare.com/plans/) — storage and operation quotas.
- Cloudflare, [Workers limits](https://developers.cloudflare.com/workers/platform/limits/) — edge runtime limits.
- Cloudflare, [Queues limits](https://developers.cloudflare.com/queues/platform/limits/) — queue message/retention limits.
- Supabase, [egress quota](https://supabase.com/kb/faqs/platform/egress-cost) and [billing](https://supabase.com/docs/guides/platform/billing-on-supabase) — project, DB and egress limits.
- Neon, [Free-plan limits](https://github.com/neondatabase/website/blob/main/content/faqs/free-plan-limits-and-quotas.md) — compute, storage and scale-to-zero limits.
- Telegram, [FAQ](https://telegram.org/faq) and [Bot API FAQ](https://core.telegram.org/bots/faq) — cloud file sharing and separate bot transfer limits.
- Modal, [Pricing](https://modal.com/pricing) — finite compute credits and separate model API billing.
- Runpod, [Pricing](https://www.runpod.io/pricing) — metered GPU Pods, Serverless and Clusters.
- Hetzner, [Cloud locations](https://docs.hetzner.com/cloud/general/locations/) and [2026 price adjustment](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/) — EU VPS candidate and dated pricing.
- DigitalOcean, [Droplet pricing](https://www.digitalocean.com/pricing/droplets) — CPU control-plane VM alternative.

**Final rule:** give the user one seamless memory/conversation experience, but keep the storage, compute, model usage, provider account, network and rights boundaries visible and measurable. Aggregate permitted hardware and storage capacity; do not aggregate or resell entitlements that providers have not made transferable.
