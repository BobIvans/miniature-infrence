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


## 5.1 Low-friction, user-triggered capture surfaces

The capture interaction must feel like a small save gesture, not a surveillance layer. Use the least powerful supported permission for the chosen source. The UI may be compact and visually quiet, but collection must never be invisible: show the active source, purpose and destination, and make pause/revoke immediately reachable.

### Desktop browser

Provide three equivalent explicit triggers:

1. A toolbar action: “Save to Miniature”.
2. A page-selection context-menu action and configurable keyboard shortcut.
3. An optional small selection chip, shown only after the user selects text on a site they explicitly enabled. Anchor it beside the selection or to a non-obstructive page edge; hide it when there is no selection, when focus is in a password/payment/security field, or when the site is not enabled. It must not follow the cursor, cover editable controls, intercept typing or continuously inspect pointer movement.

Prefer the browser active-tab permission for one-shot capture after the user invokes the action. If the user chooses persistent capture for a specific site, request optional host permission for that exact origin and show the grant in the source-control panel. Do not request all-sites access by default. Cross-origin frames, protected browser pages and unsupported DOM surfaces must return an explicit unsupported/partial receipt rather than silently expanding permissions.

A selection capture stores only the selected text and the minimum page context chosen by policy: canonical URL, title, origin, capture timestamp, selection locator/offsets when available, source adapter version and grant ID. Capturing the whole page is a separate action and separate scope. No keystroke stream, unsent draft, form contents, password, cookie, clipboard history or unrelated page content is collected.

For a third-party AI site, do not infer that a prompt was submitted by watching every key event. A site-specific adapter may capture a submitted prompt only where the platform exposes an approved integration or explicitly supported transfer mechanism and the user has enabled that source/purpose. Otherwise use the visible Save action, selected-content share, official connector or official export. Adapter breakage must disable that capture route and report the gap; it must not fall back to DOM scraping, cookie access or hidden input monitoring.

### Miniature Prompt Manager

The first-party Prompt Manager is the reliable cross-provider capture surface. Text composed inside Miniature can be saved on submit as a user-authored prompt occurrence, with draft autosave only when the user explicitly enables it. A prompt sent to an external provider creates separate linked events: the user-authored prompt, the provider-route receipt and any returned response that the provider integration is authorised to return. Do not make a provider response appear as if it were user-authored.

### Clipboard and desktop

Do not install a global clipboard watcher. Offer “Save clipboard now” as a one-shot user action where the OS/browser grants access, or let the user paste directly into the Prompt Manager. Do not retain clipboard history or capture every copy operation. Browser page access, desktop UI Automation, keyboard/pointer injection, filesystem access and media capture remain separate capabilities.

### Phone and tablet

Do not make the mobile path depend on a desktop Chrome extension: standard Chrome mobile does not provide the desktop extension installation model. Use a responsive Miniature web/PWA surface first, with native share targets as the next route: Android Sharesheet / ACTION_SEND for user-selected text, URLs and files, and the iOS share sheet / UIActivityViewController or a Share Extension where a native companion is justified. The OS share action itself is the user's capture gesture. An official chat export or user-selected share is the route for app conversations; no global mobile keystroke or clipboard monitor is permitted.

### ChatGPT-specific boundary

As checked on 2026-12-05, the OpenAI Terms of Use effective 2026-01-01 prohibit automatically or programmatically extracting data or Output from OpenAI Services. Therefore do not scrape the ChatGPT DOM, watch its input field, automate account-history extraction, read ChatGPT cookies or proxy the consumer session. Supported routes are a user-requested official ChatGPT data export, text/content the user explicitly selects and shares or supplies, or an official supported app/context-transfer integration. The official export instructions are documented at https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data. Re-check the current terms and product documentation at implementation time; this statement is a dated integration constraint, not a claim that every future integration route is prohibited.

### Capture receipt

Each accepted gesture emits an immutable source occurrence before any novelty model runs. The receipt binds tenant/user, device, source origin/type, purpose, trigger mode, grant/policy version, source locator, timestamp and timestamp precision, original language/format, byte length, SHA-256, adapter version, extraction status, and retention/deletion lineage. The source payload remains private and ACL-protected. Public Git may contain only sanitized schemas, implementation notes and non-sensitive receipts.

## 5.2 Novelty filtering as a non-destructive delta compiler

Never decide whether to save the original by first asking an LLM whether the text is novel. The order is:

1. Validate source, purpose, rights, target scope and active grant.
2. Persist the original selected/submitted/shared occurrence or official import artifact, with its receipt and hash.
3. Deterministically segment it into source-linked message, sentence, paragraph, code-symbol or media-time spans.
4. Extract bounded candidate atoms: aim, request, idea, requirement, constraint, target, metric, question, evidence, decision, blocker and candidate function.
5. Resolve exact IDs/hashes and deterministic lexical/entity/function matches before optional multilingual semantic retrieval.
6. Compare structured fields, not just embedding cosine: subject, action, object, constraints, desired outcome, scope, time horizon and evidence requirements.
7. Emit an immutable delta/relation record, then update the existing idea/function/task projections.

Use the existing W2-26 intent-identity and temporal-evolution contract. Its relation vocabulary distinguishes exact/normalised/near duplicates, related extensions, conflicts, supersession, reopened ideas and unrelated material. A new constraint, target, metric, success criterion, evidence source or changed assumption is a material delta even when most of the sentence repeats an earlier idea.

Every source occurrence survives, including exact repeats. A duplicate can increment an occurrence/frequency projection and link to a canonical idea; it cannot erase the original message or its source locator. A changed idea creates a new version/edge. Conflicts remain visible until reviewed. Ambiguous semantic matches are review candidates, never automatic destructive merges.

The working-context optimiser may omit repeated wording and carry only the new delta plus exact source references. It must still be possible to rehydrate every authorised original. Keep word/character offsets or source spans for traceability; do not create a permanent database row for every repeated word. The raw source is the lossless archive; token/phrase indexes are rebuildable projections.

The novelty score is a ranking signal, not a data-retention gate. Keep its dimensions separate:
- semantic delta: genuinely new idea or relation;
- constraint delta: changed scope, target, numbers, negation, assumptions or restrictions;
- evidence delta: new source, experiment, failure, citation or implementation proof;
- temporal delta: revival, supersession, changed validity or new iteration;
- implementation delta: newly found function, code path, test, task or dependency;
- actionability/impact: whether the change should alter the task DAG or current decision.

Repeated statements may increase salience or priority, but must not be counted as new ideas. A one-number or negation change must not be normalised away. "Similar words" is not proof of "same requirement".

## 5.3 Acceptance tests and efficiency metrics

The capture and novelty path is not qualified until tests prove all of the following:

- Permission OFF means zero source-content capture; revoked, expired or out-of-scope grants fail closed.
- The one-shot browser action captures only the selected text and approved metadata; it does not collect keystrokes, unsent drafts, unrelated tabs or clipboard history.
- The optional selection chip appears only on a user-enabled origin and never covers or intercepts an editable control; the toolbar/context-menu/shortcut path remains available if an overlay is unsupported.
- Mobile share ingestion records exactly the shared item and the originating OS/share action, not unrelated app or device activity.
- Every accepted source occurrence is persisted before semantic classification; process restart/retry is idempotent and does not lose or duplicate message occurrences.
- Repeating an identical message preserves each occurrence while linking the same canonical idea.
- Russian/English paraphrases can link as aliases without erasing their original wording; new constraints, changed numbers, negations, targets or success criteria produce explicit evolution/conflict deltas.
- Two different functions, decisions or requirements with similar names/embeddings are not merged without evidence.
- Every extracted atom and delta points to exact source/message/span IDs and hashes.
- Missing archives, inaccessible chats, unsupported frames, parsing failures and revoked sources remain visible in coverage receipts; none can be represented as COMPLETE.
- No new library, graph, task ledger, scheduler or permission authority is introduced: reuse W1-15, W2-02, W2-10, W2-12, W2-26 and W7-05.

Benchmark against a human-adjudicated Russian/English corpus and a held-out chronological slice. Report capture completeness, source-span traceability, novel-delta recall, false-merge and false-split rates, contradiction detection, retrieval recall, context tokens, p50/p95 latency, cost per correctly reconciled idea, cost per accepted task and downstream rework. Compare full-history prompting, exact/FTS, hybrid retrieval and delta-only context on identical examples. Do not claim token or accuracy improvements until measured on this corpus. The hard invariants are zero destructive source loss, zero capture outside the grant, and no COMPLETE claim under incomplete source coverage.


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
