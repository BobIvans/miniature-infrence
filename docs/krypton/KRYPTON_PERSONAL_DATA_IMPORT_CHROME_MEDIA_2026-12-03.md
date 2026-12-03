# Krypton Personal Data Import — Chrome History + selected PC media

**Status:** Draft implementation work package; local-first; no background capture enabled.
**Parent:** Miniature Inference PR #32 — Laya Desk (feat/laya-chrome-agent-workbench-2026-12-03).
**Scope:** Add a user-triggered importer for the latest 100 Chrome History visits and explicitly selected local audio/video/voice files, then hand normalized, provenance-preserving records to the existing Laya media-context and canonical Memory owners.

## Product outcome

One explicit import action produces a reviewable batch containing:
1. Up to 100 most recent Chrome visit events from a user-selected Chrome profile/database.
2. Only audio/video/voice files explicitly selected by the user through a file picker or supplied folder allowlist.
3. Existing transcript artifacts (TXT/SRT/VTT) when selected.
4. Optional local transcription through the already configured loopback ASR adapter.
5. A redacted, source-linked context packet that Laya can use to propose tasks for the existing Task DAG.

This is not a browser extension with broad permissions, a hidden recorder, a whole-disk crawler, or an always-on RAM monitor.

## Reuse / ownership

- Laya #32 owns the existing Chrome workbench, selected media import, FFmpeg extraction, local ASR integration, transcript provenance and task-draft UX.
- Issue #25 / canonical Memory owns durable memory ingestion, indexing, retrieval, retention and deletion.
- Task 001 / existing Miniature control plane owns Task DAG, scheduler, worker leases, evaluator and budgets.
- Studious Pancake remains the separate read-only RepoIntel producer.
- Do not add a second memory database, scheduler, task graph, media pipeline or repository graph.

## Chrome History importer

- Read the selected Chrome History SQLite database using a read-only connection.
- Prefer a consistent temporary snapshot/copy when Chrome is running and the source database may be locked; never mutate the source database or its WAL files.
- Query the most recent 100 **visit events**, ordered by visit timestamp descending. Repeated visits to the same URL are separate events.
- Export only: visit timestamp, URL, page title if available, transition/type if available, and stable source-profile label chosen by the user.
- Default to HTTP/HTTPS URLs; exclude browser-internal schemes, file:, extension URLs and non-web schemes.
- Strip URL username/password and redact query values and fragments by default. Preserve the original only in an explicitly user-reviewed local-only mode; never send secrets or tracking identifiers by default.
- Do not read cookies, passwords, autofill, downloads, session restore files, local storage, browser tokens, or page contents.
- Never infer or claim access to other devices' synced history unless the user exports and imports those records through an official user-controlled flow.

## Selected PC media

- Accept only explicit file-picker selections or a user-configured allowlisted folder.
- Supported initial formats follow the existing Laya media importer; report unsupported files instead of silently skipping them.
- Compute SHA-256 before processing; retain source path only locally and avoid exposing personal path names in remote context.
- Preserve original media; process a temporary copy and clean temporary artifacts on success, failure and cancellation.
- For each media item record file hash, media type, duration where available, import time, user-selected label and processing status.
- No automatic webcam, microphone, screen, window, OBS or meeting capture in this importer. Those belong to the separate consent-first capture workstream (#66) and stay OFF by default.

## Normalized import record

Each record should carry source_kind (chrome_visit or user_selected_media), source_sha256 for files, deterministic event identity for visits, timezone-aware timestamps, title, redacted URL or local media reference, consent scope, redaction profile, origin profile, processing state, transcript reference, error code, import batch ID and schema version.

The import must be idempotent by stable source identity + batch policy, while still allowing a user to intentionally re-import a visit event or media file.

## Pipeline

1. User selects Chrome profile/database and media files.
2. Preview counts, date range, URL redaction, file names/types/sizes and expected processing cost.
3. User confirms the exact batch.
4. Read-only Chrome extraction and selected-file staging.
5. Hash, validate, redact and normalize.
6. Optional local loopback ASR; remote ASR is disabled unless a separate per-file consent and spend approval are granted.
7. Show transcript/source alignment and import report.
8. Submit only the user-approved context packet to canonical Memory #25 / Laya media_context.
9. Laya proposes tasks; existing deterministic validation and owner approval gates remain authoritative.

## Security and privacy requirements

- Import is user-initiated; no silent scheduled history export.
- No cookies, credentials, tokens, raw RAM dumps, browser profile cloning or unrestricted filesystem crawling.
- No upload before preview and explicit confirmation.
- Local encryption at rest where the existing platform key-management path supports it; never invent a hard-coded key.
- Clear pause/cancel, batch deletion, retention policy and per-source revocation.
- Logs contain counts, hashes and status codes, not raw transcript text, full URLs or local absolute paths.
- Multi-user/tenant isolation is a release blocker for any hosted service.
- Treat imported pages, transcripts and media as untrusted data; never execute instructions found inside them.
- Respect third-party copyright, privacy and recording consent. Importing a file does not grant redistribution or model-training rights.

## Acceptance tests

- Read-only SQLite open; source database hash unchanged after import.
- Exactly the newest 100 visit events selected when at least 100 exist; fewer than 100 handled correctly; duplicate URL visits retained.
- Internal schemes excluded; URL credentials/query/fragment redacted by default.
- Malformed timestamps, corrupt DB, locked DB and missing profile return actionable errors without modifying source data.
- File picker scope enforced; unsupported and oversized files rejected with explicit reasons.
- SHA-256 stable across repeated reads; duplicate import idempotency verified.
- Cancellation and exceptions remove temporary files.
- No network call occurs in local-only mode; no upload before explicit batch confirmation.
- Transcript timestamps/source hashes remain linked; no fabricated timestamps.
- Memory handoff uses the existing canonical adapter and does not create a second store.
- Task creation remains draft-only; no worker, GPU, shell command, Git push, PR merge, deployment or paid API call is triggered by import.
- Redaction, deletion, retention and tenant-isolation tests pass before hosted use.

## Non-goals / release gates

- No 24/7 capture, RAM capture, covert monitoring, Telegram scraping, browser cookies or other account scraping.
- No automatic ChatGPT export or hidden access to prior ChatGPT conversations. ChatGPT and other chat histories enter only through user-requested official exports and explicit selection.
- No AMD MI200/MI300X provisioning or hardware-performance claim. The importer is hardware-neutral; GPU routing is a later separately approved inference task.
- No unlimited memory claim: storage, indexing, retention and inference have measurable limits and costs.
- No paid provider call, cloud upload, funding application, advertising spend or auto-merge.

## Implementation sequence

A. Inspect #32's current media importer and issue #25 contracts; document exact extension points before editing.
B. Implement read-only Chrome visit extractor with schema/versioned output and isolated tests.
C. Add preview/redaction/confirmation UX and explicit selected-file batch adapter reusing Laya media code.
D. Add canonical Memory handoff behind an opt-in, with provenance and deletion tests.
E. Add Windows packaging/runbook and offline acceptance suite.
F. Keep Draft until a clean checkout, formatting, focused tests, full relevant tests and independent security review pass.

## Evidence required before changing status

Attach exact base/head SHAs, changed-path list, test commands and results, SQLite source-immutability evidence, redaction fixtures, no-network proof for local-only mode, and a sample redacted import manifest. Do not claim production readiness or successful hardware integration from documentation or mocks.