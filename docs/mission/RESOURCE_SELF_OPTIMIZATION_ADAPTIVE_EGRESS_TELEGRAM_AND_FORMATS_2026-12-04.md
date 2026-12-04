# Resource Self-Optimization, Adaptive Egress, Data-Format Registry, and Telegram Mirror

**Mission:** CC-MASTER-2026-12-04  
**Source:** User requirements captured 2026-12-04; source occurrences remain in the conversation/archive and this document is a derived engineering contract.  
**Status:** Planned architecture. No proxy pool, Telegram bot, storage provider, node, model route or paid resource is activated.

## 1. Preserve the user's actual requirements

This document records the unresolved requirements rather than silently dropping them:

1. Agents must continuously observe the shell, scheduler, workers, GPUs, memory, object storage, network and tool/data access. When they see inefficiency, resource contention, storage bloat, context loss, a denied capability or a new file type, they must propose an evidence-backed improvement to the same canonical task graph.
2. A 1,000-agent campaign must not be reduced to one universal rate limit or one browser request per domain. The system should perform useful parallel work across many independent hosts and adapt concurrency per host/API/endpoint using published quotas, explicit authorization, observed latency and server response signals.
3. Repeated fetches of the same immutable URL/version should share a cached source artifact, but agents must continue downstream work independently: parse, compare, translate, test claims, extract code, index, review and generate tasks without being blocked by another agent's analysis.
4. Captcha challenges should be surfaced as an interactive user checkpoint in the same authorized browser session. The user may solve a challenge manually where access is allowed. No automated CAPTCHA bypass, solver farm, stealth fingerprinting or switching IPs to evade a challenge.
5. The user's ordinary home/residential IP must remain outside the research swarm and must not be silently offered as a proxy. A separately paired contributor node is a separate explicit opt-in and separate network offer.
6. A future residential-e­gress product may serve legitimate, pre-authorized customer-owned or customer-authorized testing (for example geographic QA, availability checks or ad/price rendering validation on approved properties). It must not be marketed as a way to evade bans, CAPTCHAs, rate limits, access controls or platform terms. Customers do not buy a clean-IP guarantee or ownership of an ISP address.
7. Memory must support many source formats and preserve the original source objects. Telegram private-channel mirroring may be offered as a user-controlled secondary copy/receipt stream, but it is not the canonical memory store and cannot honestly be marketed as unlimited free storage.
8. The platform should identify the minimum useful foundational server applications beyond AMD compute, keep the first deployment small and introduce distributed serving/orchestration only when measurements justify it.

## 2. Continuous agent-driven shell improvement

Use an event-driven self-optimization loop, not an LLM constantly polling every worker:

Resource/Access/Friction event  
→ deterministic severity classifier and existing Agent Floor projection  
→ M1-009 Swarm Observer creates a source-bound OptimizationProposal  
→ complementary agents investigate (storage, scheduler, browser/egress, inference, security, cost)  
→ benchmarker runs a reproducible isolated experiment  
→ independent M1-008 evaluator checks correctness, security, privacy, cost and rollback  
→ M1-000 integrates accepted patch through the existing single-writer path  
→ approved config/policy change is released under the normal owner approval gate.

### Trigger events

- OOM, host RAM pressure, NUMA mismatch, GPU HBM pressure, KV-cache thrash, GPU idle time or thermal throttling;
- storage quota, object-store operation spike, duplicate archive growth, database bloat, WAL backlog, backup lag, restore failure or low replica diversity;
- slow context retrieval, source coverage gaps, tokenizer mismatch, repeated segment rollover failures or summary-vs-source disagreement;
- queue age, lease contention, expired worker, scheduler starvation, evaluator bottleneck, integration writer backlog or repeated retry;
- HTTP 429, 403, CAPTCHA challenge, increased latency, DNS error, egress exhaustion, host circuit breaker, credential/scope denial or provider quota;
- unsupported MIME/container, parser crash, corrupted archive, new structured/log/media format or extraction confidence drop;
- poor accepted-goodput, rising rework, failed patch, model quality regression or cost per accepted task increasing.

### Rules for the optimization agents

- Every proposal cites the exact event IDs, source IDs, commit/runtime hashes and measured baseline.
- A proposal states the suspected root cause, alternative explanations, one-variable experiment, expected gain, quality/security risk, budget ceiling and rollback plan.
- Run a matched A/B or before/after benchmark using the same corpus/workload and evaluator. Report p50/p95 latency, throughput, memory/IOPS/bytes, failure/retry/rework, accepted goodput and cost per accepted result.
- Keep original data and deterministic baselines; an optimization cannot delete source objects or rewrite history to make its metric look better.
- If a change improves raw tokens/sec but lowers accepted-goodput, worsens retrieval recall, loses data, weakens isolation or increases cost per accepted task, reject it.
- Agents may propose and implement an isolated code patch under a task lease. They may not expand permissions, raise their own token/worker/network budgets, disable safety controls, switch to unauthorized nodes/providers, or approve their own changes.
- Resource limits are multidimensional and adaptive. A policy can raise or lower parallelism when evidence permits, but the hard limits are owner-approved ceilings, provider terms, physical capacity, data sensitivity and network authorization.
- LLM analysis runs on material friction events, scheduled low-frequency reviews or user requests; counters and deterministic rules operate continuously without consuming model tokens.

## 3. Adaptive web concurrency, not one request per domain forever

The previous "one active request per host" was an intentionally conservative cold-start guard, not a universal concurrency rule. Replace it with a shared Adaptive Host Budget Manager.

Each host+API route maintains:
- explicit authorized maximum request rate/concurrency from the provider's published API quota or owner-approved service contract;
- current concurrency, token-bucket rate, in-flight count, p50/p95 latency, response status mix and last Retry-After;
- separate budgets for search API, metadata, ordinary pages, downloads and authenticated customer-owned test targets;
- shared across all agents, browser sessions and retry processes so concurrency is never multiplied by agent count.

Adaptive control:
1. If an API publishes quota headers, use them as the hard ceiling. If owner authorization or site policy defines a lower ceiling, use the lower value.
2. Cold-start within a conservative configured baseline; increase gradually only after sustained successful windows, low latency and no policy/abuse signal, never beyond the authorized ceiling.
3. Decrease quickly on latency growth, 429, 503 or timeouts; honor Retry-After, add jitter, and open a host/route circuit breaker when needed.
4. A 403, explicit denial or CAPTCHA is not a request to choose a different IP. Pause that task/host route and surface the allowed user checkpoint or request an official/authorized API route.
5. After a user manually solves an allowed challenge, continue in the same authorized session and egress identity; record only a challenge-resolution receipt, not the CAPTCHA contents.
6. Other domains and cached-source analysis keep running. A blocked host must not pause unrelated hosts, CPU tasks, source analysis, code tests or other agent missions.
7. Cache one exact source fetch per canonical URL/version/ETag, but fan the immutable artifact out to independent downstream analyses. Cache deduplication is not task deduplication.

This permits many concurrent agents across many sites and multiple concurrent requests to a specific API where its published/authorized quotas permit it. It does not permit proxy rotation, identity spoofing, CAPTCHA bypass or using alternate residential exits to get around a site's refusal.

RFC 9309 says robots rules are crawler guidance, not access authorization. Follow applicable site terms and API limits as well as robots policy; robots.txt alone never grants permission.

## 4. Controlled egress marketplace and IP health

Keep three distinct network products:

1. **Cloud research egress:** normal research/browser agents use cloud datacenter routes or authorized search APIs, under adaptive quotas.
2. **Personal device connection:** optional device pairing and user-selected browser actions; it is not a proxy pool. The user's residential IP is never a default swarm route.
3. **Future paid residential-egress QA service:** only separately opted-in contributor nodes and only customer-authorized destination scopes.

The future QA service must:
- require verified customer identity, documented purpose and destination authorization (customer-owned domain proof, signed authorization or an approved test engagement);
- restrict destinations and methods to the authorized test scope; deny generic anonymous proxy, scraping bypass, account creation at scale, credential stuffing, ticket/checkout abuse and access-control evasion;
- provide a temporary session token, byte/time/rate caps, concurrent-session cap, audit and immediate customer/contributor revoke;
- check coarse IP reputation and abuse signals before and during a session, but do not claim that an IP is permanently "clean" or never blocked;
- quarantine exits after complaints, abuse reports, unusual traffic, blocklist signals or ISP/owner changes; enforce cooldown and requalification before reuse;
- not rotate exits after 403/429/CAPTCHA or other access refusal. A session is ended or paused, not silently moved to another IP;
- avoid inspection of unrelated payloads or browsing history. Keep minimal security/billing metadata with purpose-limited retention;
- preserve contributor consent, ISP-contract review, privacy and Latvia/EU legal approval as launch gates.

The user asked for fresh residential IPs that would not become dirty. The implementable promise is measured health and abuse prevention, not "unblocked IPs". External sites decide their own access policy and can block any address. Do not sell a guaranteed bypass or a "clean IP" that promises access to a third-party service.

## 5. Telegram private-channel mirror: convenience, not canonical unlimited memory

Add an optional Telegram Bot API adapter through the existing integration registry:
- user creates/chooses a private channel and explicitly adds the bot with only the required posting permissions;
- the bot posts compact ContextItem receipts, checkpoint summaries, source hashes and private object-store pointers;
- larger eligible artifacts may be split into bounded chunks and posted with a manifest/checksum, or stay in R2 and only have a Telegram pointer;
- encrypt sensitive capsules client-side before sending; never post passwords, API keys, session cookies, raw secrets, unredacted private conversations or unrestricted source archives by default;
- record Telegram chat/message/file IDs as a secondary mirror locator; canonical object bytes and hashes remain in the approved ObjectStore;
- mirror is best-effort and can be disabled, rate-limited, deleted or unavailable without losing the canonical memory; restore tests must prove the R2/Postgres copy works without Telegram.

Current official Bot API FAQ says bots can send files up to 50 MB, getFile downloads up to 20 MB and file_id values can be treated as persistent. Telegram Premium's user upload limit is 4 GB, but Premium is paid. Those documented limits are not an unlimited free storage contract. Telegram may be useful for human-visible receipts and secondary copies, but it is not a transactional object store, append-only evidence ledger, tenant ACL system or durable backup SLA.

Source references:
- https://core.telegram.org/bots/faq
- https://core.telegram.org/bots/api
- https://telegram.org/faq_premium

## 6. Data types and unexpected storage formats to handle

Use one versioned Format Adapter Registry. Detect by file signature/MIME/container and content sniffing, not filename extension alone. Store the original bytes first, then process in a sandbox with time, memory, byte, recursion and decompression-ratio limits. Unknown formats remain preserved as opaque source artifacts and create a review task; never discard because no parser exists.

Priority format families:

| Family | Examples | Canonical treatment |
|---|---|---|
| Conversation/chat | JSON, JSONL, NDJSON, HTML exports, Markdown, SQLite exports | Preserve message order, role, timestamp, IDs and attachment links |
| Relational/event DB | PostgreSQL logical dump, schema migrations, WAL/archive metadata, SQLite DB/WAL/SHM | Export/backup receipts; never treat live WAL fragments as standalone restored DBs |
| Columnar/analytics | Parquet, Arrow IPC/Feather, CSV, TSV, ORC | Schema version, row-group/partition manifest and queryable projection |
| Event/schema | Protobuf, Avro, MessagePack, CBOR, JSON Schema, OpenAPI | Preserve schema/version/registry reference and exact event bytes |
| Web/archive | HTML, WARC/WACZ, MHTML, PDF, EPUB, XML | URL/source provenance, timestamps, canonical links and content hashes |
| Office/docs | DOCX, XLSX, PPTX, ODT, ODS, ODP, RTF | Preserve source, sheets/slides/tables, formulas, comments and extracted spans |
| Code/build | Git bundle, packfiles, patches, diffs, source archives, lockfiles, OCI images/layers, SBOM | Pin repo/base SHA, paths, binary layers and build provenance |
| AI model | Safetensors shards, GGUF, ONNX, TensorRT engines, tokenizer vocab/merges, processor configs, LoRA/QLoRA adapters | Pin model revision, every shard hash, tokenizer/renderer, quantization and runtime compatibility |
| Vector/retrieval | Embedding matrices, FAISS indexes, HNSW graphs, Lance/Parquet, Qdrant snapshots | Rebuildable derived index, source refs, model/dimension/version; never sole source |
| Audio/voice | WAV, FLAC, MP3, AAC, Opus, WebM, SRT/VTT, diarization JSON | Original media + time-coded transcript and language/speaker provenance |
| Video/images | MP4, MKV, MOV, WebM, JPEG, PNG, WebP, HEIC, TIFF, AVIF | Original media + selected frames/regions, timecodes and transforms |
| Telemetry/logs | OTLP, JSONL, OpenTelemetry traces, Prometheus snapshots, pcap metadata | Bounded retention, redaction, clock/trace IDs, no secrets |
| Archives/binary | ZIP, TAR, Zstandard, gzip, 7z, encrypted archive | Quarantine, inspect nesting/ratio, preserve original; never unpack unsafely |
| Secrets/identity | OAuth tokens, API keys, SSH keys, cookies, signing keys | Secret vault only; never archive into conversation memory, Telegram or Git |
| Checkpoints/cache | Worker checkpoint, model KV cache, build cache, browser state | Typed portability flag, encryption/ACL/expiry; cache is disposable unless verified |

For each format adapter record: detector/parser version, source SHA-256, extracted artifact hashes, schema/version, language, offsets/timecodes, ACL, consent/purpose ID, retention/deletion lineage, error/unsupported status, resource cost and reproducibility. Use Parquet/Arrow for analytical derivatives, not as the only copy of originals. Keep secrets in a secret broker rather than a memory archive.

## 7. Foundational server applications beyond AMD compute

Do not start with Kubernetes, Ray and ten paid providers. The minimum useful deployment is:

| Service | First candidate | Why it exists |
|---|---|---|
| DNS/TLS/WAF/static UI | Cloudflare DNS/Pages | Domain, browser UI, TLS, basic edge protection |
| Auth + canonical metadata | Supabase Auth/Postgres or Neon Postgres | Users, tenants, missions, leases, event ledger, source indexes |
| Private object storage | Cloudflare R2 | Large immutable source objects, checkpoints, patch bundles and archives |
| Lightweight event delivery | Cloudflare Workers + Queues | Webhooks, wake-up hints and idempotent delivery retries; not task truth |
| CPU orchestration/workers | One small CPU VPS + Docker Compose | API, scheduler, CPU agents, parsers and first browser worker |
| Isolated execution | Rootless containers initially; stronger per-task microVM/sandbox after threat-model qualification | Prevent repository code and untrusted pages from reaching host secrets |
| Browser pool | Shared isolated Chromium/Playwright worker | Research tab and authorized UI tests |
| Remote editor | Monaco first; code-server optional | Same tab programming experience, separate from GPU |
| Secrets | Provider secret store initially; dedicated Vault/Infisical only when multiple operators/services justify it | API credentials and signing secrets never in browser or agent prompts |
| Metrics/logs | OpenTelemetry + Prometheus/Grafana or managed equivalent | Agent, node, DB, queue, browser and inference observation |
| Secure node networking | Tailscale/Headscale evaluation | Private admin/control plane access to authorized nodes; never an unapproved public egress proxy |
| CI/build artifacts | GitHub Actions + GHCR | Tests, signed/pinned worker images, SBOM and reproducible deployment |
| GPU inference | Existing AMD MI300X campaign; later compatible NVIDIA/other nodes | Model generation only; not a substitute for the control-plane services |

For a one-node pilot, Docker Compose is adequate and Docker documents production use on a single server. Add Kueue/Kubernetes only when real multi-node admission and isolation needs justify operating them. Ray Serve LLM is a candidate for multi-node/multi-model GPU serving when the measured workload needs tensor/pipeline/data parallelism; it is not required for the first two-worker coding swarm. Keep Miniature's canonical Task DAG and event/lease authority; do not install a second competing scheduler.

For secure private node connectivity, Tailscale's Personal plan currently permits up to six users and unlimited user devices but is described as non-commercial personal use; use an appropriately licensed option for a commercial compute marketplace. Do not treat free personal networking as a commercial production entitlement.

## 8. Voice/text control, not hidden mind reading

The user-facing command bar may support typed requests, push-to-talk, opt-in wake-word, local speech-to-text, command confirmation and visible execution history. The system cannot infer thoughts. Any future BCI input is a separate explicit hardware and consent integration, never a hidden requirement or automatic permission grant.

## 9. Required implementation task mapping

- W2-20: continuous event-driven platform self-optimization observer and experiment proposal flow.
- W3-07: shared adaptive host budgets and interactive human challenge handling.
- W3-08: optional Telegram private-channel mirror adapter.
- W5-04: format adapter registry and safe unknown-format quarantine.
- W6-15: controlled customer-authorized residential egress product with non-evasion policy.
- Existing W1-02 remains canonical metadata/object store adapter owner; W1-15 remains purpose/consent registry; W2-14 remains the only task admission owner; W6-08 remains resource pool/admission owner.

## 10. Acceptance tests

1. Inject OOM, storage pressure, retrieval miss, 429, CAPTCHA, parser error, GPU idle and quota-exhaustion events; the observer creates deduplicated evidence-linked proposals without per-event LLM polling.
2. A candidate changes one variable, runs a matched baseline, records accepted-goodput/quality/cost and rollback, and cannot approve itself.
3. Two hundred agents across many independent hosts can fetch/parse concurrently within global/per-host/tenant budgets; same-host concurrency adapts within the authorized ceiling rather than remaining fixed at one.
4. On 429, host concurrency backs off and observes Retry-After; on CAPTCHA, a task pauses for a visible same-session user checkpoint; unrelated hosts and local analysis continue.
5. A user manually solves an allowed CAPTCHA in the same authorized browser session; the session resumes without changing exit identity or sharing challenge material.
6. No request after 403/429/CAPTCHA is moved to another residential IP to bypass the denial.
7. A customer egress session rejects missing destination authorization; allowlisted property tests can be measured and revoked; complaints trigger quarantine/cooldown and settlement hold.
8. The user's home IP is absent from swarm egress logs and is never admitted without a distinct explicit contributor offer.
9. Import each listed format family from a fixture, verify original hash and extracted manifests; unknown formats remain stored and create a triage task.
10. A malformed archive/parser payload cannot escape the ingestion sandbox or exhaust host memory through decompression/nesting.
11. Telegram mirror outage, message deletion or revoked bot access does not lose canonical artifacts; Bot API file limits and rate limits are enforced.
12. The system boots the minimal pilot using only selected control-plane services; optional Ray/Kubernetes/marketplace services stay disabled until a benchmark or product gate requires them.

## 11. Explicit non-goals

- No infinite free storage/inference or guarantee that third-party IPs remain unblocked.
- No proxy rotation, identity spoofing, CAPTCHA automation/bypass or access-control evasion.
- No default traffic through the user's residential IP or contributor nodes.
- No one-request-per-domain global hard cap; adapt within authorized host/API limits.
- No Telegram-as-canonical-store, no public Telegram channel for private source data and no claim that Bot API file quotas are unlimited.
- No 1,000 OS processes/browsers/model generations merely because 1,000 logical agent records exist.
- No LLM permission to rewrite budgets, consent, policies or security boundaries.
- No unapproved paid server/GPU/model/egress provisioning.
