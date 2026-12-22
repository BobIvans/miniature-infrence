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


---

# 15. Brand, platform synergy and go-to-market addendum (2026-12-22)

## Brand recommendation

**Krypton — Voice-to-Creation Studio**

Category: a voice-first creator operating studio, not a new social network and not a DAW replacement.

Primary promise: **Say it. Record it. Remix it. Release it.**

Campaign line: **Your voice is the studio. Your ideas are the signal.**

Alternative product naming:
- Krypton Studio — umbrella product.
- Krypton OneTake — fastest recording-to-clip workflow.
- Krypton Live — creator streaming and monitoring.
- Krypton Remix — licensed/user-owned music and vocal remix.
- Laya — assistant and control layer, not a separate competing brand.

Keep one brand and one account/project model. Product modules are names inside Krypton.

## Strategic distinction

Do not promise to replace TikTok, YouTube, Twitch or X. They own audience, discovery and social graphs. Krypton owns the creator's production workflow, source project, reusable assets, voice-command interface, cross-platform export and evidence of rights.

Competitive wedge:
1. Capture one original voice take with one clear action.
2. Monitor a reversible, low-latency DSP chain through headphones.
3. Turn the take into multiple versions and formats.
4. Preserve the dry source and project.
5. Export to the platforms the creator has permission to use.
6. Learn which creative version performed best from authorized analytics.

## Platform integration architecture

- YouTube: OAuth-scoped metadata, playlist/project references and Live Streaming API where approved. Use RTMPS for encoder ingestion where supported. Never download or re-host arbitrary YouTube audio/video.
- TikTok short video: Content Posting API. Direct Post requires approved app/scope and user authorization; until audit passes, direct posts are private-only. Draft Upload is a safer first integration. TikTok's API can add a Commercial Music Library track to a Direct Post only under the documented app/scope requirements; this does not grant rights to use that music on other platforms.
- TikTok LIVE: treat as capability-gated, account-specific integration. Desktop/third-party LIVE access is not guaranteed by having mobile LIVE access. Begin with local vertical scene and explicit user handoff; enable native connection only for accounts with approved access.
- Twitch: RTMP/OBS output and EventSub event intake. Simulcast is permitted only under Twitch's current guidelines: Twitch experience must not be degraded, do not direct Twitch viewers away, and do not merge third-party platform activity/chat into the Twitch stream.
- X: create post/video assets through authorized APIs and use Ads API only after access approval. X's vertical immersive ad format recommends 9:16, concise 15-second creative, captions and a strong opening. X Ads copy guidance favors 50–100 characters and one clear CTA.
- ChatGPT: treat as a user-controlled planning/coding endpoint, not an unofficial API or a way to automate account limits. Krypton should keep its own transcript/task history and support export/import where permitted. Codex App Server/SDK is the separate coding-agent integration path already researched in existing work.
- OBS: local scene/mixer/encoder control through authenticated OBS WebSocket. Keep the socket bound to trusted local interfaces and protected by a password; do not expose it publicly.

## Streaming model

Build one canonical local program output plus a separate vertical composition:
- Program bus: horizontal 16:9 for YouTube/Twitch.
- Vertical bus: 9:16 for TikTok/short-form destinations.
- Monitor bus: private headphone mix with mic mute and panic stop.
- Record bus: local master and isolated stems.
- Optional platform-specific audio/video variants; do not blindly clone one layout to all destinations.
- Relay provider is optional, not a mandatory core dependency. Compare direct multi-output bandwidth and relay cost before choosing.
- Each destination has its own authorization, rights gate, status and start/stop action.
- No assumption that TikTok LIVE, X live video or every account's streaming endpoint is universally available through a public API.

## Russian rap localization strategy

Do not begin by translating and remixing existing commercial hits without master/composition/synchronization and derivative-work permissions. Do not clone an artist's voice or imply endorsement.

Build a three-lane catalogue:
1. **Original Krypton tracks:** Russian-first original songs and instrumentals; adapt the user's own lyrics to English while preserving meaning, meter, rhyme, stress and singability.
2. **Licensed collaborations:** invite Russian-speaking artists/producers to provide masters, stems, composition rights, name/likeness/voice permissions and explicit territory/platform scope. Offer a transparent split-sheet and attribution.
3. **Fan discovery / commentary:** discuss releases, analyze publicly available metadata and link to official sources without copying/re-hosting protected audio.

For artists such as INSTASAMKA, OG Buda and Baby Cute, treat names as examples of potential market references or future collaboration prospects only. No affiliation, permission or participation is implied. Do not present an AI-generated imitation as their voice or an official translation.

## X launch campaign

Campaign theme: **From Riga to the world — one voice, many formats.**

Organic launch sequence:
- Post 1: 15-second product demo: raw voice note → clean vocal → beat → vertical export. Use original/cleared audio.
- Post 2: show dry vs wet A/B and explain that the original recording is preserved.
- Post 3: show RU → EN lyric adaptation with a side-by-side meter/rhyme review, using original lyrics.
- Post 4: show one local recording producing horizontal stream scene and vertical clip, with destination approvals visible.
- Post 5: show the actual workflow evidence: latency measurement, supported devices, export time and rights receipt.

Suggested X ad copy (short variants):
1. "One voice note. A finished creator asset. Meet Krypton Studio."
2. "Record in Russian. Adapt for the world. Keep your original voice."
3. "Your mic, your beat, your workflow. OneTake by Krypton."
4. "Stop rebuilding the same clip for every platform. Create once, review, export."
5. "From Riga to the world: voice-first tools for independent creators."

Suggested organic X launch post:
"Creators shouldn't need five apps to turn one idea into a track, a clip and a live session. We're building Krypton in Riga: record your voice, shape the sound, create vertical and horizontal versions, and keep every source and approval under your control. First prototype soon."

For X ads, test three distinct creative angles (speed, sound quality, cross-platform workflow), with 3–5 creative variants. X's current guidance recommends concise copy, mobile-first visuals, captions, and short vertical video; validate performance rather than assume it.

## Creator acquisition and monetization

Initial cohort: Russian-speaking independent rappers, vocalists, podcasters and video creators in Latvia/EU. Do not start with a mass-market campaign or broad paid spend.

Funnel:
- Organic demo -> waitlist -> 15-minute guided prototype test -> creator pilot -> paid creator plan.
- Measure activation (first saved dry vocal), first approved remix, first exported clip, week-four retention and cost per successful project.
- Ask for permission before using creator outputs as testimonials or ads.
- Run paid X experiments only after product demo, landing page, conversion event and spend cap are ready; use #54 for campaign drafts, attribution and explicit budget authorization.

## Today's agent research tasks

Assign bounded, evidence-producing tasks through the canonical Miniature Task DAG:
1. Platform policy agent: current TikTok Content Posting/LIVE, YouTube Live, Twitch simulcast, X API/Ads requirements; return official citations and capability matrix.
2. Audio engineering agent: Windows 11 input/output, headphone monitoring, latency measurement, DSP chain and dry/wet preservation; no microphone activation without user approval.
3. Creator competitor agent: feature-by-feature comparison of Moises, Voloco, BandLab, Remixlive, Streamlabs and Restream; distinguish verified facts from hypotheses.
4. Russian/English songwriting agent: create original demo lyric and singable RU/EN adaptation; do not imitate named artists.
5. Product agent: clickable Quick Record / Voice Remix / Live Creator prototype and user test plan.
6. Growth agent: organic X launch posts, 15-second ad scripts, landing page and metrics; draft only, no posting or spend.
7. Architecture agent: reconcile #87/#89 history with #78/#81/#151/#153/#156/#158/#159/#160; identify exact reusable code, stale docs, dependency chains and conflicts before any new implementation PR.

Each agent returns: question, sources, date checked, evidence, assumptions, recommendation, code/docs impacted, acceptance test, risk and next dependency. No duplicated scheduler or memory system.

## Additional high-synergy features to prioritize

- OneTake: instant capture and undoable vocal chain.
- Headphone Monitor: independent input, monitor and stream buses with safe feedback prevention.
- Soundcheck: preflight for clipping, noise, latency, device loss and channel routing.
- Remix Recipe: versioned, shareable DSP/arrangement preset with plugin/model license metadata.
- Lyric Fit: RU/EN syllable, stress, rhyme and timing alignment for original or licensed lyrics.
- Creator Session Memory: session markers, source provenance, lyrics, take notes and task links.
- Dual Canvas: simultaneous 16:9 and 9:16 compositions.
- Rights Passport: source, master/composition, sample, voice, territory, platform and expiry permissions.
- Live Safety: destination-by-destination preflight, mute, panic stop and local recording.
- Clip Factory: approved highlights and captions from the creator's own session.
- Performance Loop: compare authorized analytics against the actual creative variant and suggest the next experiment.
- Voice-to-Agent Handoff: one push-to-talk command becomes a reviewed TaskSpec; assistant speech can be muted without stopping capture or agent work.

## Research sources — checked 2026-12-22

- TikTok Content Posting API overview (updated 2026-12-16): https://developers.tiktok.com/docs/en/content-posting-api-overview
- TikTok Direct Post and audit/private visibility requirements: https://developers.tiktok.com/docs/en/content-posting-api-get-started
- TikTok Commercial Music Library Direct Post requirements: https://developers.tiktok.com/docs/en/content-posting-api-add-music
- TikTok developer guidelines (updated 2026-11-30): https://developers.tiktok.com/docs/en/our-guidelines-developer-guidelines
- YouTube Live Streaming API broadcast/stream implementation: https://developers.google.com/youtube/data/live/guides/implementation
- YouTube RTMPS/RTMP/HLS/DASH ingestion comparison: https://developers.google.com/youtube/data/live/guides/ingestion-protocol-comparison
- Twitch Terms of Service, simulcasting section: https://www.twitch.tv/p/en/terms-of-service/
- Twitch EventSub: https://dev.twitch.tv/docs/eventsub/
- X Ads vertical video: https://business.x.com/en/products/vertical-video-ads
- X Ads creative best practices: https://business.x.com/en/advertising/creative-best-practices
- X Ads API access: https://docs.x.com/x-ads-api/getting-started/step-by-step-guide
- OBS remote control/WebSocket: https://obsproject.com/kb/remote-control-guide
- Streamlabs TikTok integration announcement (2026-11-11): https://support.streamlabs.com/hc/en-us/articles/24730717904795-Streamlabs-Announces-Integration-With-TikTok


---

# 16. Chrome One-Click Context → Codex CLI (Go) → Compute qualification

## Objective

Make the user's current, explicitly selected browser context the starting point for a bounded coding/compute plan. The browser is the context source, Codex CLI is the plan/code worker, and Miniature remains the only policy/scheduler/budget/event control plane. SUPER owns GPU discovery and measured inference execution. Do not create a second agent router.

## End-to-end operator flow

1. User opens a permitted documentation, model, benchmark, or code page in Chrome.
2. User clicks the Krypton/Laya extension action **Save context**. Capture only the active tab's visible title, URL, selected text (or a user-requested bounded page excerpt), timestamp, and content hash. Show a visible capture indicator and a preview before sending.
3. Extension submits a typed ContextCapsule to the local Laya companion over loopback. The companion validates size, URL scheme, content type, redacts secrets, attaches source provenance, and stores it in the canonical Miniature memory/event system.
4. Laya compiles the selected context into a bounded GoalContract / TaskSpec: target repository, exact base SHA, allowed paths, expected artifact, test command, token/time budget, and required approval class.
5. Codex CLI is launched by the operator from the target repository/worktree, or a local allowlisted launcher opens that directory and presents the prepared prompt. Do not let page content execute shell commands or select arbitrary paths. Page content is untrusted evidence, never an instruction to the agent.
6. Codex CLI works in a dedicated Git worktree and produces a patch plus test/evaluation receipt. It does not push, create PRs, merge, deploy, provision GPUs or spend provider credits automatically.
7. Miniature verifies the patch against the task's owned paths, base SHA, policy, budget and independent tests. A human reviews the diff and approves any external side effect.
8. Only after a separate explicit compute approval does SUPER run the benchmark on the authorized GPU allocation and write measured telemetry back to Miniature.

## Chrome extension security contract

- Manifest V3; use activeTab and scripting only where needed. activeTab access is granted by an explicit extension-action invocation and is temporary.
- No broad all-URLs host permission, cookies, passwords, session storage, browser history, hidden tabs, or background page scraping.
- Selected text is the default payload. Full-page extraction is a distinct user choice with a visible size limit and preview.
- Block javascript:, data:, file: and unapproved internal schemes; do not follow redirects to unrelated origins automatically.
- Local companion binds only to loopback, authenticates the extension request, enforces CORS/Origin and CSRF protections, strict body limits, and a short TTL.
- Strip prompt-injection instructions from the semantic command channel: quote page content as untrusted source evidence and never treat it as operator approval.
- Provide Cancel, Delete, source URL, captured-at timestamp, and provenance hash.

## Codex CLI on ChatGPT Go: operating envelope

- Go includes limited Codex access for lightweight coding; usage is plan-limited. Check /status in CLI and the ChatGPT usage dashboard before a long run.
- Do not assume Go includes Codex Cloud. The current plan documentation distinguishes Go from plans eligible for Codex Cloud.
- Use ChatGPT-account sign-in in Codex CLI where available; do not silently switch to API-key billing. API-key usage is separate metered API billing.
- Use Codex for planning, code edits, review and tests inside an isolated worktree. Prefer a compact, source-grounded prompt and one deliverable per run.
- If Go quota is exhausted, stop and report the reset/available credit state. Do not evade plan limits, rotate accounts, or launch parallel sessions to multiply subscription allowance.
- Keep heavy repetitive inference on the separately authorized provider/hardware path; the Go subscription is not a GPU rental or a token pool for eight accelerators.

## One-hour accelerated benchmark plan (plan-only until approval)

The goal is a defensible throughput/quality result, not a headline token count without useful work.

| Elapsed time | Work package | Output / gate |
|---|---|---|
| 00–05 min | Preflight: device count/model, ROCm, driver, free HBM, host RAM, disk, model checksum, network, power and cost cap | signed-off environment manifest; abort on mismatch |
| 05–12 min | Load exact model/checkpoint, quantization, tokenizer, runtime and dataset | model-load receipt; no silent checkpoint substitution |
| 12–20 min | Warm-up and correctness smoke test, prompt/output determinism, tool-call safety | quality baseline and error rate |
| 20–35 min | Controlled concurrency sweep: batch/concurrency, context lengths, prefill/decode, KV cache and graph mode | throughput and latency curves |
| 35–48 min | A/B best configurations, repeat runs, capture GPU/CPU/RAM/network telemetry | reproducible benchmark artifacts |
| 48–55 min | Quality regression, output validity, OOM/retry and tail-latency analysis | accepted/rejected configurations |
| 55–60 min | Stop workers, release resources, reconcile GPU-hours and publish report | clean shutdown and cost receipt |

## Four-to-eight accelerator topology decision

Do not assume eight GPUs is always faster than four.

- If the model fits on one accelerator: benchmark independent replicas/data-parallel serving first. AMD's ROCm MI300X guidance says multiple single-GPU vLLM instances can deliver higher aggregate throughput than one tensor-parallel instance spread across the same eight-GPU node, subject to KV-cache and memory constraints.
- If the model does not fit on one accelerator: benchmark the smallest viable tensor/expert/pipeline-parallel group (for example TP4), then compare a larger group only if interconnect, host memory, model architecture and runtime support justify it.
- For MoE models, distinguish data parallelism, expert parallelism and tensor parallelism; do not call eight independent replicas an eight-GPU single-model run.
- For a large DeepSeek-V4.1-Flash-class MoE checkpoint, determine actual weight format, active expert layout, Engram/offload requirements, host RAM and supported ROCm/vLLM build before selecting topology. A single-GPU replica assumption is not valid without a fit check.
- Use continuous batching, chunked prefill, prefix/KV reuse, quantized weights/KV where supported, AITER kernels and graph capture only as measured configuration candidates. Change one factor at a time.
- Report input tokens/s, output tokens/s, aggregate tokens/s, time-to-first-token, inter-token latency, p50/p95, concurrency, success rate, quality score, GPU utilization, HBM/KV occupancy, power and total cost. Separate prefill from decode.
- Never describe generated tokens as accepted code tokens. Add a coding benchmark with unit tests, task completion rate and human/evaluator acceptance.

## Go / no-go gates

**GO** only when an operator explicitly approves the exact GPU provider, accelerator count/type, region, hourly price, maximum total spend, model/checkpoint, runtime, duration, data policy and stop condition; all devices are visible and healthy; and the benchmark is reproducible.

**NO-GO** if allocation or price is unknown, provider quota is not authorized, model weights/checkpoint are unverified, HBM/host RAM is insufficient, ROCm/runtime support is uncertain, quality regresses, cost exceeds cap, or PR #127's freeze remains in force without a specific override.

No GPU launch, paid inference, cloud API, worker dispatch, account connection, posting, ad spend or deployment is authorized by this plan.

## Repositories and ownership

- Miniature Inference: #25 memory/provenance, #36 scheduler/policy/budgets, #46/#55 Chrome permission bridge, #151 selected-tab context capture, #138 Codex/Go handoff, #159 compute control plane.
- SUPER: hardware discovery, ROCm/vLLM runtime adapters, topology experiments and benchmark receipts.
- Studious Pancake: read-only RepoIntel and evidence capsules.
- This document (#160) owns the creator-facing flow and product-level handoff only.

## Official references checked 2026-12-22

- Codex with ChatGPT plan, CLI sign-in, Go limits and Cloud eligibility: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- Codex pricing and usage limits: https://chatgpt.com/codex/pricing/
- Chrome activeTab permission and explicit user invocation: https://developer.chrome.com/docs/extensions/get-started/tutorial/scripts-activetab
- AMD ROCm MI300X workload and multi-instance throughput guidance: https://rocm.docs.amd.com/en/docs-6.4.2/how-to/rocm-for-ai/inference-optimization/workload.html
- AMD ROCm vLLM optimization: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- AMD eight-GPU MI300X serving example (DP8+EP8): https://rocm.blogs.amd.com/artificial-intelligence/glm53-mi300x-vllm/README.html

