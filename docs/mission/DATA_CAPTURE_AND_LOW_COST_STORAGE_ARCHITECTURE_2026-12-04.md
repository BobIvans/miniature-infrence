# Multimodal Capture, Activity Ledger and Low-Cost Storage Architecture

**Mission:** \`CC-MASTER-2026-12-04\`  
**Owners:** M1-001 history/storage, M1-003 retrieval, M1-004 capture/device, M1-008 privacy/security  
**Status:** implementation contract; no deployed recording or storage service is implied  
**Pricing snapshot:** official provider pages checked 2026-12-04

## 1. Product requirement

The Command Center must build a searchable, source-grounded memory of user-authorised conversations, files, code, browser research, voice, audio, video, screen sessions and agent work.

Capture must be automatic **within a source and purpose the user has explicitly selected and authorised**. The user must not have to approve every keystroke or every tool event after granting a bounded session/task policy. The UI shows what collection is active, its purpose, audience, destination, retention, and pause/stop/revoke controls.

Host-side instrumentation records agent lifecycle, model route, tool invocation, command, file change, tests, patch and evaluation events out of band. Agents do not need to spend generation tokens narrating telemetry. Do not collect hidden model chain-of-thought. Screen/video/audio recording is a separate capture mode and must have a clear active indicator and explicit permission; do not secretly video-record people or hide collection from users.

The platform must distinguish:
- **operational telemetry:** typed runtime events needed to control, debug and evaluate the system;
- **user content:** messages, files, recordings and browser content that the user chose to import/capture;
- **derived records:** transcripts, chunks, summaries, embeddings, tags and normalized English projections;
- **training/evaluation contributions:** separately opted-in material with independent rights, lineage and withdrawal controls.

A user can authorise persistent capture for a selected repository, selected app/source, or named project policy. Grants are scoped and revocable; this avoids repetitive consent dialogs without silent global recording.

## 2. Capture and evidence pipeline

\`Select source + purpose → Consent/ACL grant → Capture/import → Immutable original → Hash/type verification → Format-aware extraction → Derived records → Retrieval indexes → Task Context Capsule → Patch/Artifact → Evaluation receipt\`

Every source event carries tenant, actor, device/source and purpose IDs; exact source locator and timestamps; immutable original-object SHA-256 and byte length; original language/format and parser/recorder version; consent/permission grant ID and policy version; extraction status, confidence and omissions; parent/child artifact lineage; retention/deletion and training-use eligibility state.

A failed or partial capture remains visible as a coverage gap. No inferred transcript or screenshot may be presented as complete source history.

## 3. Source formats and cheap ingestion

| Source type | Cheapest first-pass action | Expensive/optional derivation |
|---|---|---|
| AI chat exports | Parse JSON/HTML deterministically; preserve every message occurrence and order | Semantic topic/intent extraction only after indexing |
| Notion/GitHub/other official integrations | OAuth page/repository scopes; incremental cursor sync | Semantic summaries only on changed content |
| Text/Markdown/HTML | UTF-8 bytes, format-aware structure and zstd archive | Embeddings only for selected chunks |
| PDF/Office/Slides | Extract embedded text/tables first and retain page/slide locators | OCR/vision only for image-only or ambiguous pages |
| Source code | Hash exact Git blobs; parse AST/symbols/tests; retain repo SHA | LLM explanations only on demand |
| Logs/CI/events | JSONL/columnar records, deterministic field projection | Summaries only for incident/portfolio review |
| Images/screenshots | Keep source bytes and metadata | Vision/OCR only when needed and authorised |
| Audio/voice | Keep original compressed media; ASR in batches, preserve timestamps/language | Diarisation/translation only if required |
| Video/screen recording | Keep original media; extract audio transcript and sparse task-relevant frames | Dense frame analysis only for a selected investigation |
| Agent activity | Host event hooks, process/tool receipts, file diffs and tests | Render video-like replay from authorised frames/events; no per-heartbeat LLM call |

The original language is immutable. English is a separate derived field for retrieval. Do not replace Russian, English or any other original user text with a translation.

## 4. Data storage split

### 4.1 Supabase Postgres — control plane and searchable index

Use one canonical Postgres-backed control/event database where supported by the existing EventStore contract. Supabase is a deployment adapter, not a second scheduler or ledger.

Store compact records: tenants/users/device IDs and policy/consent references; source/object metadata, SHA-256, MIME type, size, timestamps and private object key; message/record IDs, ordering, conversation/source links and bounded searchable text; task/run/event/lease/decision/evaluation metadata and cursors; extracted structure, source spans, language and coverage; lexical/full-text search columns and selected compact embeddings only after benchmark; retention/deletion/tombstone state and dataset/training lineage references.

Do not store raw video/audio binaries, large export ZIPs, whole repository snapshots or giant event payloads in Postgres rows. Store large payloads in private object storage and put only hashes, ACLs and object locators in Postgres/EventStore.

### 4.2 Cloudflare R2 — immutable private originals and bulk media

R2 is the current low-cost candidate for private S3-compatible object storage:
- official pricing page checked 2026-12-04: Standard storage $0.015/GB-month;
- 10 GB-month free usage is documented in Cloudflare's Workers/R2 included-usage table;
- internet egress has no R2 egress fee;
- operations are billed separately (published rates: Class A $4.50/million, Class B $0.36/million for Standard);
- Infrequent Access has data retrieval fees and a 30-day minimum storage duration.

Use Standard for active archives and frequently read artifacts. Consider Infrequent Access only when access patterns and retrieval costs justify it. Keep bucket private; issue short-lived signed URLs after tenant ACL checks. Use server-side encryption, tenant-scoped object-key namespace, lifecycle and legal-hold policy.

### 4.3 Supabase Storage — simplest integrated alternative

Supabase Storage is reasonable for small MVPs and where tight Postgres RLS integration outweighs cost:
- current Free quota: 1 GB file storage;
- current Pro quota: 100 GB, then $0.0213/GB-month;
- private buckets use Postgres Row Level Security and signed URLs.

Do not assume the whole archive should stay in Supabase Storage at scale. Keep an ObjectStore interface so the backend can use R2 or Supabase Storage without changing message/source identity.

### 4.4 Current price comparison (USD; check again before provisioning)

| Item | Published allowance / price | Appropriate use |
|---|---:|---|
| Supabase Free Postgres | 500 MB DB; Nano/Free compute | Prototype metadata, task state and small lexical corpus |
| Supabase Free Storage | 1 GB | Small files / first prototype |
| Supabase Pro | from $25/month; 8 GB DB included; compute charged per instance | Hosted control plane and larger metadata DB |
| Supabase Pro Storage | 100 GB included, then $0.0213/GB-month | Integrated bucket where RLS integration is useful |
| Cloudflare R2 Standard | first 10 GB-month free; then $0.015/GB-month | Large private originals, archives, audio/video and patch artifacts |
| Cloudflare R2 egress | no egress fee | Serving/downloads without object-store egress charges |

Official sources:
- Supabase pricing: https://supabase.com/pricing
- Supabase billing/quotas: https://supabase.com/docs/guides/platform/billing-on-supabase
- Supabase Storage pricing: https://supabase.com/docs/guides/storage/pricing
- Supabase Storage RLS: https://supabase.com/docs/guides/storage/security/access-control
- Cloudflare R2 pricing: https://developers.cloudflare.com/r2/pricing/
- Cloudflare R2 S3-compatible access: https://developers.cloudflare.com/r2/get-started/

Prices and allowances are a dated snapshot, not a promise. Supabase Free projects pause after one week of inactivity; Pro compute is billed separately and per project. Usage quotas are organisation-scoped where stated. Model actual monthly usage (DB size, storage GB-month, requests, egress, compute, backups, logs) before launch.

## 5. Data efficiency rules

1. **Hash before parsing:** SHA-256 exact bytes; skip reprocessing identical source versions.
2. **Preserve occurrences:** stable IDs for every message occurrence; repeated text links to a concept but never deletes a distinct message or code function.
3. **Compress originals:** zstd for textual exports/JSONL where useful; retain exact source bytes or a verifiable immutable compressed package with a manifest and source hashes.
4. **Separate object payload from relational metadata:** large blobs never go into the event ledger.
5. **Use format-aware extraction:** AST for code, record boundaries for JSON/CSV/Parquet, page/heading for documents, message boundaries for chat, timecodes for media.
6. **Build cheap indexes first:** IDs/metadata, Postgres FTS/BM25, aliases/entity and symbol indexes. Do not embed every message by default.
7. **Selective embeddings:** embed only chunks for which paired retrieval evaluation demonstrates better recall/precision or useful multi-hop retrieval; cache by content hash + embedding model/version.
8. **Incremental processing:** use cursors/checkpoints, only process changed sources and re-index affected children/callers.
9. **Bounded event ledger:** metadata/events only; archive detailed logs/traces/screens as hashed artifacts with ACL and retention.
10. **Tenant isolation:** never reveal cross-tenant duplicate existence; physical deduplication is tenant-scoped or uses a privacy-preserving indirection.
11. **Retention/withdrawal:** delete or tombstone by source ID and propagate to derivatives, indexes and eligible datasets; retain only records legally required and disclose limits.
12. **No automatic full-history claim:** every importer returns source coverage, expected counts, missing attachments, unsupported formats and extraction failures.

## 6. Observation without prompt-token waste

The worker host records typed events such as agent/run/task start and finish; model/provider route, latency and token/cost receipt; tool request, exact approved action, exit status and bounded output hash; file read/write path metadata, patch hash and test receipt; browser navigation/click where explicitly authorised; checkpoint, pause, budget extension, human approval and STOP; artifact/evaluation/decision references.

The host writes events directly to the canonical EventStore. It does not ask the model to narrate them. The Agent Floor derives live status from actual process and event evidence. A screen/video replay is generated only for sessions where the required screen/window capture permission exists and is visibly active. No covert recording, hidden keylogging or secret collection of unrelated personal activity.

## 7. Definition of done

- Supabase metadata schema, RLS policy tests and EventStore adapter pass.
- Private object store supports R2/Supabase adapters with streaming upload, SHA verification, resumable multipart and short-lived signed retrieval.
- One million synthetic text message records can be imported and indexed incrementally with measured bytes/message, ingest throughput, retrieval latency, index size and monthly cost estimate; no claim of actual user-history import is inferred from this benchmark.
- Reimport is idempotent and hash-based; changed messages only reprocess affected structures.
- FTS baseline is compared against selective embeddings using the same relevance set.
- Audio/video originals stay outside Postgres; transcript/frame derivatives retain exact timecode/source references.
- Tenant ACL, consent, deletion, retention, export, and RLS/object access tests pass.
- The capture UI displays active source and purpose, and pause/stop/revoke work.
- Out-of-band agent telemetry is present without prompt narration; all screen/audio/video capture remains explicitly visible and authorised.
