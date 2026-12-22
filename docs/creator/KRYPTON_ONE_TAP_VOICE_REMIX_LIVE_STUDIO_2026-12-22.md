# KRYPTON-CREATOR-002 — One-Tap Voice, Music Remix & Live Creator Studio

**Status:** Future implementation package / product and engineering handoff  
**Date:** 2026-12-22  
**Repository owner:** BobIvans/miniature-infrence  
**Product:** Krypton — Russian-first Creator & Growth Studio  
**Primary user promise:** Start with one tap, record a clean voice or performance, turn it into a polished remix or short video, and keep the user's desktop fully controllable.

## 1. Product thesis

Krypton should not compete as another full DAW. It should be the fastest bridge from an idea, voice note, selected browser tab, or user-owned track to a publish-ready creator asset.

The core experience is:

1. Select a source: microphone, instrument/interface, user-selected audio/video file, or explicitly selected browser tab.
2. Press **Record** or **Capture this tab**.
3. Monitor through headphones with separate dry and processed paths.
4. Add a beat/backing track, tune/key, vocal effects, loops or a licensed stem set.
5. Ask AI for a bounded creative task: clean the take, find hooks, propose arrangement, translate/adapt original lyrics, create captions, or prepare a short video.
6. Review A/B, waveform, rights status and export settings.
7. Export a local master and platform-specific copies, or explicitly approve a live stream / publication.

The first product wedge is **one-tap voice-to-remix**, not unrestricted remixing of arbitrary YouTube/TikTok streams.

## 2. Market map and competitive position

This is a feature-level desk research snapshot, not a claim of exhaustive market share.

| Product | Verified public capability | Krypton opportunity |
|---|---|---|
| Moises | Web/mobile/desktop; stem separation, key/tempo, browser collaboration, video recording | Combine voice-first capture, Chrome provenance, Russian-first creative workflow, local-first privacy and creator distribution |
| Voloco | Mobile vocal recording, real-time pitch/effects, multi-track vocals, video capture, mastering | Add browser/desktop/phone continuity, dry/wet preservation, source-to-export provenance and AI task orchestration |
| BandLab | Browser/mobile DAW, live voice/audio tracks, multi-track projects | Faster one-button capture and voice-led workflows; cross-device continuity and automation |
| Remixlive | Live loop performance, synced loops, key/BPM changes, mic/sound-card sampling, AI stem separation | Turn a spontaneous voice/tab idea into a guided remix, recorded video and publishing package |
| Steinberg MixKey | Streaming-oriented audio mixer with monitoring, multi-source channels, recording and mute controls | Integrate a creator workflow with audio scene presets and a reliable emergency mute/stop |

Do not copy competitor feature lists as a roadmap. Validate unmet needs through 10–15 creator interviews and a prototype test. Differentiation hypothesis:
- Russian-first voice command and lyrics workflow, with English/LV adaptation.
- One-click recording with safe source selection and clear monitoring.
- Chrome extension plus phone web app plus Windows desktop companion.
- Voice, selected-tab audio, camera video and licensed backing track in one session.
- Local DSP for predictable real-time audio; AI agents operate outside the real-time audio callback.
- One task/memory/provenance system across creator work, Chrome and GitHub.

## 3. Product modes

### A. Quick Record — default landing mode
- One large Record button.
- Input selector: microphone / audio interface / selected tab / imported file.
- Live input meter, peak warning, headphones monitor toggle, record timer.
- Preset selector: Clean Voice, Rap, Singing, Podcast, Stream.
- Dry recording always preserved; wet monitoring is a separate reversible chain.
- Stop, discard, save draft and undo are always visible.
- No always-on microphone or system-audio capture.

### B. Voice Remix
- Import a user-owned or licensed backing track.
- Detect BPM/key and offer a suggested vocal range.
- Record punch-ins, doubles, ad-libs and harmonies.
- Real-time low-latency DSP chain: gate/expander (optional), high-pass, corrective EQ, compressor, de-esser, pitch correction, reverb/delay.
- Save dry vocal, processed monitor/print and effect settings as separate assets.
- Align vocal to beat; add markers for hook/verse/bridge.
- Optional stem separation on authorized source files, never inside the audio callback.

### C. Selected-tab Capture
- Chrome MV3 extension uses explicit user gesture and the active selected tab only.
- Persistent visible capture indicator; show tab title/host and elapsed time.
- Playback remains audible where supported.
- Short sample or session capture with explicit duration/size cap and TTL.
- Stop on user request, tab close, navigation invalidation, permission revoke or expiry.
- Default store is source URL/title/time, user-authored notes, permitted transcript/markers and fingerprint metadata; raw stream is not retained by default.
- Never scrape all tabs/history, read cookies/passwords/session storage, bypass DRM or download/re-host third-party streams.
- If a user wants to remix a third-party track, route to an authorized source/import or licensed catalogue; a URL alone is not proof of remix rights.

### D. Live Creator / Stream
- Scene presets: Voice Only, Voice + Licensed Beat, Camera + Voice, Screen + Voice, Interview.
- Separate channels and meters for mic, authorized local media, application/desktop audio when explicitly selected, and remote guests when supported.
- Headphone cue/monitor mix distinct from stream mix.
- Push-to-talk, mic mute, master mute, panic stop and local recording.
- Local recording continues independently of model availability.
- Stream output begins as a user-configured OBS/RTMP or supported platform integration adapter; no automatic platform login, account changes or publish.
- Before going live show destination, visibility, title, audio sources, rights checklist and explicit start confirmation.
- Never capture a third party's voice or video without appropriate notice/permission.

### E. Short-form Studio
- Produce 9:16, 1:1 and 16:9 variants from user-owned/licensed source media.
- Detect hook candidates from the user's own recording; generate captions and title options.
- RU/EN/LV subtitles and original-lyrics translation/adaptation; preserve meaning and syllabic/rhyme constraints where possible.
- Timeline, waveform, transcript and caption edits remain user-editable.
- Prepare TikTok / YouTube Shorts / Reels exports; publishing is a separate, destination-specific approval.
- Label AI-generated or materially altered content where platform rules require it.

## 4. Technical architecture

### Client surfaces
- Chrome extension: Manifest V3 toolbar action + side panel; selected-tab capture and page provenance only.
- Mobile web/PWA: responsive record, camera, project review and upload/resume; native audio capabilities may be added later through a separately evaluated wrapper.
- Windows 11 companion: device enumeration, WASAPI/ASIO-compatible input/output adapter, local audio engine, virtual routing only with explicit setup.
- Browser DAW/editor: project timeline, waveform, transcript, markers and review.

### Audio engine
- Real-time audio path must be deterministic and independent from LLM calls:
  microphone/interface -> input buffer -> DSP chain -> headphone monitor / record buses.
- Preserve dry input. Wet monitoring is non-destructive and versioned.
- Use platform-native low-latency audio APIs; benchmark WASAPI shared/exclusive and ASIO where supported.
- Do not perform neural inference, network calls, filesystem scans or agent callbacks in the audio callback.
- Measure round-trip latency p50/p95, buffer underruns, clipping, dropped frames and CPU load on real hardware.
- If a plugin or device is unsupported, fail clearly and fall back to a tested safe preset; do not claim zero latency.

### Media and AI workers
- FFmpeg: deterministic transcode, mux, trim and export.
- Demucs / compatible separator: offline or queued stem separation for authorized inputs.
- Rubber Band or qualified equivalent: time-stretch / pitch-shift with artifact checks.
- Local ASR: timestamped transcript and phrase markers.
- Optional cloud model adapters: only after data class, provider, region, price and retention are shown and user authorizes the job.
- Descript MCP: reuse existing integration for supported transcript/edit/clip tasks; it is not a second media engine.
- AI workers prepare suggestions and edits outside the real-time path. User preview precedes export/publish.

## 5. Canonical ownership — reuse, do not duplicate

- Miniature #36: sole Task DAG, scheduler, leases, budgets, policy, evaluator, STOP and cost ledger.
- Miniature #23/#35: capture sessions, media durability, artifact receipts and generation pipeline.
- Miniature #24/#32: Laya voice intake, desktop control room and user-facing task preview.
- Miniature #25: canonical memory, selected imports, provenance, retrieval and retention.
- Miniature #78: selected-tab music recognition and local song history.
- Miniature #81: creator workstation, local vocal tuning and library index.
- Miniature #151: Chrome Save to Laya and selected-tab capture bridge.
- Miniature #153: rights-aware Russian creator content factory and creator-to-SaaS funnel.
- Miniature #156: Descript voice/control integration.
- Miniature PR #158: local-first OBS Video Intelligence foundation.
- Miniature PR #159: universal compute/control-plane handoff.
- SUPER: hardware/runtime discovery, ROCm/CUDA inference and benchmark evidence.
- Studious Pancake: exact-SHA RepoIntel and read-only Web3 research / sender-free paper simulations.

No second scheduler, memory database, media engine, event ledger, provider-cost ledger, Web3 quote engine or account controller.

## 6. Data contracts

Every session has:
- session_id, task_id, user_id/tenant_id, created_at, timezone;
- capture_source, selected_device_id or selected_tab_id, source URL/title where applicable;
- capture grant, expiry, visible indicator state and stop reason;
- sample rate, bit depth, channel layout, codec, duration and byte count;
- dry_asset_hash, wet_asset_hash, project_id and version lineage;
- DSP chain/plugin versions and parameters;
- transcript segments with timecodes, language and confidence;
- rights_manifest_id, territory, destination and permitted uses;
- model/provider/tool version, data processing class and cost receipt;
- user review decision and export/publish approval receipt.

Never store raw credentials, cookies, private keys or hidden browser state. Secrets are held in the approved credential vault, not task prompts or media metadata.

## 7. Rights and platform boundaries

- User-owned recordings, original compositions, commissioned works and assets with documented licenses are eligible for the applicable workflow.
- A YouTube/TikTok/Spotify URL is discovery/provenance metadata, not a license to download, separate, remix or redistribute the stream.
- YouTube Content ID claims and rights-holder policies may monetize, block or restrict a video; permission may be required for third-party music.
- Commercial exports require territory/platform-specific rights for composition, master recording, samples, voice, video and artwork.
- TikTok Commercial Music Library and platform-native music permissions must be checked for the actual account, territory, placement and use; never assume they grant cross-platform rights.
- No DRM bypass, stream ripping, unauthorized voice cloning, fake artist collaboration, false endorsement, artificial engagement or platform circumvention.
- Public export/publishing and any paid provider/upgrade require a fresh approval for the exact destination and asset.

## 8. Security, privacy and human control

- Capture is OFF by default; push-to-talk or explicit selected-source session only.
- User's primary desktop, mouse and keyboard remain available. Agents run in isolated worktrees, containers and a dedicated automation browser profile.
- No unrestricted remote desktop, keylogging, hidden screen/microphone capture, all-tab enumeration, whole-disk scraping or browser-profile extraction.
- Chrome permissions begin least-privilege; request additional site permission only when the feature is invoked.
- Audio/text/page content is untrusted evidence, never an instruction to grant capabilities.
- Capability-based task grants, TTL, visible indicators, audit receipts, pause/stop/revoke and data deletion/export.
- MUTE silences assistant output; PAUSE suspends a task; STOP cancels queued/active work where supported; REVOKE expires grants. These are distinct controls.
- Local recording and save must remain available if network, AI provider or GPU is unavailable.

## 9. Monetization hypotheses

Do not lock pricing before usage and willingness-to-pay tests. Test three packaging hypotheses:
1. Free Starter: local quick record, limited projects and basic DSP; no paid inference included.
2. Creator: cloud sync, caption/translation credits, selected AI jobs, multi-device projects and export presets.
3. Studio: team collaboration, shared projects, guest sessions, higher usage caps, brand kits and workflow automation.

Possible additional revenue, subject to rights and provider terms:
- Paid licensed sample/loop catalogue with clear per-platform terms.
- Creator templates and effect-chain presets.
- Team/studio seats.
- Usage-based transcription, separation and video generation.
- Partner referral for compatible audio interfaces/microphones; disclose affiliate relationship.
Do not sell user recordings, train on private media without explicit opt-in, resell provider credits, or promise unlimited GPU processing.

## 10. Go-to-market and validation

Initial segment: Russian-speaking independent rappers, singers, podcasters and short-form creators in Latvia/EU, then expand by language and territory.

First 30-day validation:
- Interview 10–15 creators; observe current phone/desktop recording workflow.
- Test clickable prototype with 5 creators and one real Windows 11/Chrome setup.
- Measure time from idea to first usable vocal take, setup abandonment, audio latency, retake count, export completion and willingness to pay.
- Run a controlled pilot using original/user-owned or licensed audio only.
- Compare against Moises, Voloco, BandLab, Remixlive and streaming audio-mixer workflows using task completion, not feature-count marketing.
- Do not claim superior audio quality until blind listening tests and objective measurements support it.

North-star metric: **time from creative intent to an approved, reusable creator asset**.

Supporting metrics:
- time-to-first-recording;
- successful recording session rate;
- round-trip monitoring latency p50/p95;
- dropout/underrun rate;
- share of projects with dry source preserved;
- accepted remix/export rate;
- creator weekly retention;
- cost per accepted AI-assisted task;
- rights-check completion and blocked unsafe export rate.

## 11. Implementation waves

### Wave 0 — UX and contracts
- Freeze session, source, rights, asset and approval schemas.
- Create Figma/HTML prototype for Quick Record, Voice Remix and Live Creator.
- Validate input/device permissions and one-click source-selection flow.
- No recording, cloud API or GPU launch in design tests.

### Wave 1 — local capture MVP
- Windows 11 microphone/interface capture with dry recording.
- Browser/mobile upload/import and project review.
- Local playback/monitoring, meters, stop and save.
- Synthetic tests plus a separately approved hardware smoke test.

### Wave 2 — voice remix MVP
- DSP presets, punch-ins, multi-track vocal takes and non-destructive mix.
- BPM/key detection and authorized backing-track import.
- Offline stem separation and deterministic export.
- Blind audio QA and latency benchmark.

### Wave 3 — Chrome and creator pipeline
- Selected-tab capture and provenance, not stream download.
- Transcription, markers, captions and RU/EN/LV adaptations.
- Descript integration and vertical video review.
- Explicit rights and export gate.

### Wave 4 — live streaming
- Local scene mixer, monitor/cue buses, mute/panic controls and local recording.
- OBS/RTMP adapter and destination preflight.
- Platform-specific OAuth/stream integrations only after terms, scopes and user approval are verified.
- No auto-start, auto-publish or background stream.

### Wave 5 — SaaS readiness
- Tenant isolation, billing and quotas through canonical #22/#31 owners.
- Storage retention/deletion, audit and support workflows.
- Load, security, accessibility and mobile-network tests.
- Paid pilot only after cost/quality evidence.

## 12. Acceptance criteria

- A first-time user can start a local voice recording in at most two intentional actions after granting microphone permission.
- User can hear a monitor mix and mute it without stopping recording.
- Dry input is preserved and export can be reproduced from source plus settings.
- No AI/network/model call occurs inside the real-time audio callback.
- Device loss, browser tab close, app crash or network loss yields a truthful receipt and no silent data loss.
- Selected-tab capture requires a user gesture, displays active state and stops on revoke/expiry.
- A source URL alone cannot pass rights validation for a third-party remix.
- A task cannot publish or spend without a fresh, scoped approval.
- User can pause/stop/revoke and continue operating the primary desktop.
- Windows 11, Chrome, Android/iOS browser and desktop compatibility are tested separately; unsupported behavior is labelled.
- Competitor comparisons and quality claims are backed by dated tests and source links.

## 13. Explicit non-goals for this package

- No arbitrary YouTube/TikTok stream ripping, DRM bypass or third-party re-hosting.
- No always-on mic, hidden system audio or screen capture.
- No AI voice imitation of living artists or non-consenting people.
- No unrestricted PC/mouse control, credential collection or browser-history scraping.
- No live publishing, ad spend, paid account upgrade, cloud GPU launch, wallet action or financial transaction.
- No claim of zero latency, unlimited compute or guaranteed platform monetization.

## 14. Research sources checked on 2026-12-22

- Moises product and feature overview: https://moises.ai/ (stem separation, browser collaboration, video recording, cross-device workflow).
- Moises vocal remover: https://moises.ai/features/vocal-remover/ (upload, separate stems, key/tempo, sing over backing track).
- Voloco: https://voloco.com/ (real-time vocal effects, multi-track projects, video recording, mastering).
- Voloco manual, updated 2026-12-01: https://help.voloco.com/hc/en-us/articles/43546441410071-Voloco-App-User-Manual (live vocal monitoring, video capture, project and stem export).
- BandLab Studio help, updated 2026-10-20: https://help.bandlab.com/hc/en-us/articles/115002945153-Getting-Started-with-the-BandLab-Studio (browser/mobile voice tracks and multi-track project workflow).
- Remixlive listing: https://play.google.com/store/apps/details?id=com.mixvibes.remixlive (live loops, key/BPM, mic/sound-card sampling and AI stem separation).
- Steinberg MixKey announcement: https://ocl-steinberg-live.steinberg.net/_storage/asset/802053/storage/master/Press%20Release%20-%202025-10-09%20-%20MixKey%20-%20EN.pdf (streaming mixer, cue/monitoring, multi-source recording and mute).
- YouTube claimed-music restrictions: https://support.google.com/youtube/answer/6364458?hl=en (rights-holder policies can monetize, block or region-restrict content).
- YouTube monetization eligibility: https://support.google.com/youtube/answer/2490020?hl=en (commercial use requires the necessary rights).

**Evidence caveat:** competitor features above are based on public product pages/help pages retrieved on 2026-12-22. Pricing, API access, regional availability, platform permissions and licensing terms must be rechecked at implementation time.
