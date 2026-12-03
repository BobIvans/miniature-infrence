# Krypton Continuous Session Capture & Private Memory (24x7)

## Purpose
Extend the existing Laya voice/video workbench into an always-available, user-controlled capture and retrieval workflow. This is a specification and implementation gate, not a claim that a recorder or remote AMD worker is already running.

## Canonical ownership
- Miniature Inference owns the desktop shell, capture lifecycle, task DAG, scheduler, inference routing, worker admission, budget governor and evidence ledger.
- Reuse the transcript/media pipeline and source provenance already defined by parent PR #32; reuse the single memory/retrieval owner and Studious RepoIntel contracts.
- Do not create a second scheduler, task ledger, memory database, RepoIntel graph, provider router or cost ledger.

## Capture contract
- Capture is OFF by default until the user configures and enables each source.
- Sources are individually selectable: microphone, selected system-audio endpoint, selected application/window, webcam/OBS recording, and user-imported audio/video/SRT/VTT.
- Provide a persistent visible recording indicator, source list, pause/resume, immediate stop, discard, retention controls and an export/delete path.
- 24x7 means an opt-in service that can remain available; it does not mean covert capture, recording other people without a lawful basis, or collecting every application.
- Do not dump RAM, scrape private Telegram channels, capture password fields, browser cookies, tokens, private keys or unrelated application content. Secret redaction runs before remote transfer.
- Meeting/third-party capture requires appropriate notice, permission and lawful basis. Telegram content is accepted only through a supported, authorised user-provided export or explicit bot submission that complies with Telegram terms.

## Data path
1. Local Windows capture adapter records only enabled sources.
2. Segment audio/video into bounded chunks with source ID, timestamps, session ID and SHA-256 provenance.
3. Encrypt at rest locally; queue offline and resume idempotently after network recovery.
4. Run local redaction and policy checks before transfer.
5. Route approved chunks to an authorised inference endpoint (AMD ROCm MI200/MI300X where a qualified endpoint is actually available).
6. Persist original media references, ASR transcript, RU/EN aligned translation, summaries, embeddings and extracted tasks as distinct derived artifacts.
7. Retrieval returns citations to original session, timestamp and content hash; deletion propagates to derived indexes according to retention policy.

## Resource and reliability controls
- Bounded local disk queue, configurable retention, per-session size limits and upload retry budget.
- Separate storage capacity from GPU compute: GPUs process; durable object storage retains.
- No unlimited-memory claim. Report retained bytes, queue depth, transcription minutes, token usage, GPU time and estimated cost with units.
- AMD hardware status must be evidence-backed: distinguish planned, provider-available, allocated, healthy and benchmark-qualified. No assumed MI300X access.

## Agent workflow
- Transcript → user-confirmed task candidates → RepoIntel context capsule → isolated worker/worktree → independent evaluator → Draft PR.
- A transcript or recording never authorises shell commands, external posting, payments, trading, borrowing, signing, deployment or merge.
- Destructive or externally visible actions require a separate scoped approval at execution time.

## Acceptance gates
- Source-specific permissions and visible state survive restart.
- Pause/stop prevents new capture and upload; queued data follows user-selected policy.
- Tests cover offline recovery, duplicate chunks, timestamp integrity, tamper detection, secret redaction, deletion propagation and consent revocation.
- No network upload occurs before redaction and per-source authorisation.
- A reproducible benchmark reports transcription quality, latency, storage growth and cost; no performance target is treated as achieved before measurement.

## Scope and status
- Documentation-only. No runtime recorder, OS service, cloud endpoint, Telegram collector, GPU allocation, external API call, paid resource, or recording was started.
- No tests or hardware qualification are claimed.
- Draft stacked on Laya workbench PR #32; review and validate the full parent chain before merging.
