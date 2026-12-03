# KRYPTON-UI-01 — Adaptive Chrome Control Center

**Status:** implementation candidate, Draft PR stacked on Laya Desk #32.  
**Repository:** Miniature Inference.  
**Base:** `feat/laya-chrome-agent-workbench-2026-12-03` at `050ce425a884ef84d578750b9033b6fca9eef9c9`.  
**Entry point:** `http://127.0.0.1:8765/krypton.html`.  
**Canonical control plane:** existing Miniature Laya Desk, TaskGraph, AgentScheduler and EventStore.

## Goal

Add a navigable Chrome control center above the existing Laya Desk. It gives the operator one transparent view of:

- Miniature Inference: local task planner, function catalogue, task ledger and compute policy.
- Studious Pancake: read-only RepoIntel and Market Fabric producer links.
- Universal Memory: the existing Miniature Knowledge Studio and SHA-bound capsule boundary.
- AI Music Studio: local source audition, music pipeline status and future creator workflows.
- Observability: available task/function state versus telemetry that is not yet connected.

This is a UI/control-surface slice. It is not a second scheduler, memory database, function runtime, GPU manager or music-generation backend.

## Runtime integration

The page is served by the existing loopback-only Laya Desk HTTP server. The server allowlist adds only these static assets:

- `/krypton.html`
- `/krypton.js`
- `/krypton.css`

The page reads only existing same-origin read APIs:

- `GET /api/state`
- `GET /api/functions`
- `GET /api/tasks`

It does not add a new POST endpoint. Every visible coding task link returns the user to the existing Laya planner, where transcript, plan, exact SHA, owned paths, tests and budget are reviewed before queueing.

### Truthful status mapping

- Miniature state, clean/dirty checkout, pinned SHA and queue setting are read from `/api/state`.
- Functions are rendered from `/api/functions`; source links point to the exact returned repository SHA and path.
- Tasks are rendered from `/api/tasks` and labelled as ledger records, not proof of running workers.
- GPU metrics, HBM bandwidth, committed output tokens/sec, accepted-code goodput and full OpenTelemetry traces are explicitly shown as not connected because the existing Laya API does not expose them.
- Studious is linked as the canonical external read-only producer. The page does not claim live capsule freshness or runtime availability from the existence of GitHub links.

All remote GitHub references are ordinary links opened by the operator. This page does not call GitHub APIs from the browser and does not request credentials.

## AI Music Studio preview

The first Music Studio slice is a local-only two-file preview for user-selected studio and concert audio:

- Files are selected through the browser file picker and decoded in tab memory using the Web Audio API.
- SHA-256, duration, decoded sample rate and channel count are displayed for provenance and diagnostics.
- The bytes are not uploaded, written to EventStore, persisted to disk by this page or sent to an AI model.
- A/B is the default mode and plays exactly one selected deck at a time. This avoids accidental double playback.
- Overlay requires both files and a fresh confirmation. Both sources use one AudioContext clock and a user-entered relative start offset. Overlay can still cause echo, comb filtering or phase cancellation when the recordings differ; this preview does not auto-align, phase-correct or perform stem separation.
- Individual gain controls are provided. Stop halts all active sources.
- Browser-reported base/output latency is displayed when available. It is not a measured microphone-to-speaker round-trip latency and is never represented as zero.
- The UI does not claim to generate, mix down, master, export or publish a remix.

### Target production pipeline (future implementation)

1. Record rights/provenance and preserve source masters unchanged.
2. Run offline analysis for beat grid, tempo, key, vocal/transient landmarks and alignment candidates.
3. Allow the user to approve an alignment candidate; do not infer sample-accurate phase alignment from song metadata alone.
4. Run stem separation and any AI transformation as bounded offline jobs, never inside the live playback callback.
5. Use deterministic local DSP / DAW engine for live monitoring and playback. AI agents may prepare session templates and offline assets but must not be called for each audio buffer.
6. Render a lossless intermediate/master where source and model permit; verify true peak, loudness, clipping, silence, dropout, phase correlation, channel layout, sample rate and subjective quality.
7. Keep the original and remix as separate versioned assets; provide blind A/B audition and human approval before export or publishing.

There is no general guarantee that a remix can be “twice the studio quality”. Quality must be evaluated against the reference source, source degradation, model artefacts and independent listening tests. Low latency is a measured property of the device, browser, audio interface, buffer size and DSP chain; zero latency is not promised.


## Podcast Voice Booth and creator platform surfaces

The Chrome UI includes a local Podcast Voice Booth:

- Microphone permission is requested only after the user presses Start.
- A single Web Audio monitor path routes the selected mic to the browser's default output; the user is instructed to select headphones and disable hardware Direct Monitor to avoid hearing the same input twice.
- Mic gain is controlled in one GainNode. No second parallel monitor route is created by the page.
- A separate explicit Record action uses MediaRecorder on the same mic stream; the take remains in browser memory until the user downloads it.
- Stop turns off the capture tracks and monitor graph. No background or always-on recording is used.
- Browser-reported playback latency is not round-trip latency. This is not a certified zero-latency podcast rig; Windows audio interface/driver/DAW qualification remains necessary.

A separate visible screen-capture action uses the browser's native display picker:

- Only a user-selected screen/window/tab is captured after a button press.
- Video only; screen audio is not captured in this slice.
- The system capture indicator and browser Stop control remain available.
- The result is downloaded locally as WebM; it is not uploaded or placed in the task ledger. Recording is capped at 5 minutes or 300 MB.

The Voice panel truthfully reports that streaming RU↔EN translation, TTS dubbing and a live Auto-Tune/VST3 adapter are not connected. The intended speech pipeline is streaming ASR → translation → TTS → timestamp alignment → monitor/separate dubbed track. It must not be described as real-time until buffering, latency, interruption handling and quality are measured end-to-end. Real-time pitch correction belongs in a local DSP/VST3/DAW path, not an LLM callback.

The Creator Platform view adds two local manifest tools:

- Playlist builder hashes user-selected audio files and exports an M3U manifest containing filenames and source digests. It does not copy files, scrape streaming services or rehost music.
- Video creator selects one local source video, reads metadata and SHA-256, then exports a `krypton.creator-draft.v1` JSON manifest. It records `DRAFT_ONLY`, AI transforms as `NOT_RUN`, and publishing as `NOT_PUBLISHED`.
- Both exports require a checkbox where the user asserts rights/authorization. This is a user declaration, not independent legal verification.
- No AI-generated audio, stem separation, pitch correction, translation, subtitles, crop/render, public feed, social graph, monetization, upload or publishing is implemented.

The long-term creator platform can compete on a focused workflow—original/licensed music, versions, playlists, localized clips, creator agents, analytics and export—before attempting a full TikTok-scale social network, recommendation engine, moderation stack and distribution platform.

## AMD / NVIDIA operator boundary

The Compute view displays AMD ROCm and NVIDIA CUDA as separate adapter-readiness rows. Both remain `Not connected` until a real node-discovery/attestation adapter and a pinned runtime are verified. No driver installation, BIOS/firmware, overclock, reset, kernel module, arbitrary shell or cross-tenant device control is exposed. Use the existing compute scheduler and issue #79; voice is intent input, not authorization.

## Coding swarm boundary

The page may inspect the existing function index and task ledger. It cannot dynamically import or invoke a repository function. An agent action must still be represented as a typed task with:

- accountable owner and exact repository/base SHA;
- selected evidence/context references and source hashes;
- non-overlapping owned paths;
- allowlisted acceptance commands;
- task and provider budgets;
- scoped worker capability and lease/fencing identity;
- independent evaluator and immutable result receipt.

Function cards are navigation/evidence references only. The page has no shell, arbitrary browser automation, Git write, commit/push, PR creation, merge, deploy, signer, wallet, payment, exchange or trading capability.

## Repository ownership

| Capability | Canonical owner | UI-01 behavior |
|---|---|---|
| Laya tasks, task DAG, scheduler, EventStore | Miniature | Read existing APIs; link to existing planner |
| Function catalogue | Miniature | Read-only cards and exact-SHA source links |
| Conversation/video/document library | Miniature Knowledge Studio | Link to existing PR #82; no second store |
| Code graph and Market Fabric | Studious | Read-only repository/PR links; no copied graph |
| Inference serving and GPU scheduler | Miniature | Display reported qualification; no invented metrics |
| Audio preview | Browser-local Music Studio page | Local A/B and optional overlay only |
| AI stem separation, remix render/master | Future Miniature media worker | Not implemented by UI-01 |

## Relevant existing work

- Laya Desk base: PR #32.
- Knowledge Studio: PR #82.
- Music/TikTok creator product contract: PR #67.
- Voice and selected-tab music recognition contract: PR #74 and issue #78.
- Compute voice console: issue #79.
- Local creator desk and low-token audio workflow: issue #81.
- Krypton integration map: PR #85.
- Studious RepoIntel exporter: PR #723 (must be revalidated for exact-head CI and runtime freshness).
- Studious Market Fabric: PR #728 (separate producer contract).

## Validation plan

Run on a clean Windows 11 / Python 3.13 checkout after the parent #32 stack is available:

```powershell
$PY = ".\.venv\Scripts\python.exe"
& $PY -m pytest -q tests/test_krypton_control_ui.py tests/test_laya_desk.py
```

Manual checks:

1. Start Laya Desk on loopback and open `/krypton.html`.
2. Verify state/functions/tasks refresh against the current repo SHA.
3. Change the function search and open a source card; the URL must contain the same SHA returned by the API.
4. Verify unavailable GPU and trace metrics remain unavailable.
5. Select two authorised local audio files; verify A/B plays only one deck and Stop halts it.
6. Switch to Overlay, confirm, adjust offset/gains and check phase/echo by listening; verify no source upload or raw file persistence.
7. Close/reopen the page; no audio selection or raw source is retained.\n8. Confirm voice and screen capture stop at their size/time bounds and that the browser permission indicators disappear on Stop.

## Known limitations and non-claims

- No worker spawn, agent execution, automatic code changes, GPU provisioning or benchmark is triggered.
- No live MI300X or GPU metrics are claimed.
- No live Studious capsule fetch or cross-repository task execution is claimed.
- No AI-generated audio, stem separation, pitch/time transformation, automatic beat alignment, mastering, export or TikTok publication is implemented.
- Browser preview latency is not a certified low-latency DAW path. A Windows DAW/audio interface/VST3 or native audio engine qualification is a later work package.
- No tests, Windows audio-device checks, hardware benchmark or CI result are claimed by creating this PR.

## Safety defaults

Keep `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false` and `execution_authority=NONE`. No merge is requested.
