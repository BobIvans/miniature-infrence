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



---

# 17. Focus-first Creator OS, Telegram vault, simulcast and agent workspaces

## Product principle: never interrupt the creator's thought

The highest-priority UX is a creator-controlled **Focus Session**. During capture, the system must not speak unsolicited responses, read notifications aloud, dispatch agents audibly, or steal focus.

### Focus Session modes
- **Silent Capture:** mic records only after explicit user start; assistant TTS is hard-muted; incoming ideas are timestamped and transcribed locally or queued.
- **Think Aloud:** continuous user speech capture with no assistant response until the user says a wake phrase or taps Respond.
- **Backchannel Off:** no “yes”, “got it”, summaries or filler audio.
- **Idea Bookmark:** voice phrase such as “save this thought” creates a timestamped note, without interrupting the ongoing recording.
- **Push-to-respond:** assistant speaks only after a deliberate button or voice command.
- **Interruptible TTS:** a physical/onscreen STOP button and voice stop phrase immediately silence assistant output.
- **Duck, never compete:** optional assistant audio ducking is disabled during vocal recording and live performance.
- **Separate audio buses:** mic input, headphone monitor, assistant TTS, backing track, stream mix and local record are independently controllable.
- **No self-trigger:** assistant output is excluded from command-mic recognition unless explicitly enabled.
- **Recovery:** if transcription or network fails, keep local recording and queue later transcription; never discard the raw take.
- **Session timeline:** each idea, take, bookmark, task, browser capsule and exported clip receives a timestamp and provenance link.
- **User-defined quiet windows:** no spoken assistant output during specified recording, writing or performance periods.

## Product function catalogue

### A. Voice and idea capture
1. One-tap record / stop.
2. Push-to-talk command mode.
3. Continuous private dictation mode.
4. No-interruption Think Aloud mode.
5. Voice bookmarks and “remember this” markers.
6. Automatic speaker separation for explicitly recorded multi-person sessions.
7. Russian, English and Latvian transcription.
8. Editable transcript before agent dispatch.
9. Phrase-level timestamps and search.
10. Offline recording queue and reconnect sync.
11. Separate dry and processed vocal tracks.
12. Headphone zero/low-latency monitoring with feedback prevention.
13. Input clipping, noise, device-loss and latency soundcheck.
14. Take comparison, punch-in, undo and version history.
15. Export WAV/FLAC/MP3 and project stems where supported.

### B. Music creation and localization
16. Russian-to-English singable lyric adaptation.
17. Syllable, stress, rhyme, meter and phrase-length alignment.
18. Side-by-side literal translation and singable adaptation.
19. User-approved vocabulary, slang and artist glossary.
20. Original vocal identity preservation through ordinary audio processing; no unauthorized voice impersonation.
21. Pitch correction, timing, EQ, compression, de-essing, reverb and saturation as reversible DSP.
22. Beat and arrangement suggestions.
23. Tempo/key detection and beat-grid alignment.
24. Vocal isolation only for owned/licensed sources.
25. Remix recipes with parameter history.
26. Stem export and project portability.
27. Offline local DSP and playback for owned/licensed files.
28. Sample/source license ledger and territory/platform rights checks.
29. Draft cover art, captions, lyric video and short-form clips.
30. A/B preview of dry, wet, translated and original versions.

### C. Live and multi-platform studio
31. OBS scene control over authenticated local WebSocket.
32. Separate landscape 16:9 and portrait 9:16 compositions.
33. Multiple independent output destinations.
34. Per-destination stream status, bitrate, dropped frames and health.
35. Independent local recording and stream output.
36. Per-platform chat panels kept separate where platform terms require it.
37. Local audio monitor, mute, panic-stop and emergency scene.
38. Stream preflight for account status, stream key presence, bandwidth and audio rights.
39. Live captions and optional RU/EN subtitles.
40. Stream marker → clip candidate → human review.
41. Guest/collaborator permissions and separate voice tracks.
42. Cloud relay as an optional costed service, not a required dependency.

### D. PC and browser co-pilot
43. Chrome selected-tab capture with preview.
44. Save selected text, source URL and content hash.
45. Turn a selected page into a cited research brief.
46. Generate a TaskSpec from a voice command.
47. Open a project folder or isolated worktree after user approval.
48. Codex CLI plan/edit/test handoff.
49. Visible agent activity, tool calls and current file changes.
50. User retains mouse and keyboard; agents do not seize the desktop.
51. Allowlisted UI automation for repetitive actions.
52. Explicit confirmation before sending, posting, deleting, spending or publishing.
53. Camera gesture control only after opt-in, visible camera state and local processing where feasible.
54. Eye blink/gesture mappings must be configurable, debounced and never trigger financial or irreversible actions.
55. Physical keyboard/mouse/STOP control always overrides voice, camera and agent actions.

### E. Agent swarm and memory
56. One canonical Task DAG with parent/child tasks and dependencies.
57. Specialist roles: audio engineer, songwriter, translator, video editor, growth analyst, platform-policy researcher, QA and coding agent.
58. Parallel read/research tasks with source citations and bounded budgets.
59. Sequential write/execute tasks with file ownership and conflict checks.
60. Shared task board with queued/running/blocked/review/complete states.
61. Agent-to-agent handoff through typed artifacts, not free-form hidden chatter.
62. Long-term session memory with user-editable retention and deletion controls.
63. Deduplication of ideas and tasks.
64. Search across voice notes, lyrics, project files, browser capsules and agent reports.
65. Daily/weekly digest delivered only when requested or scheduled.
66. No autonomous agent may merge, deploy, publish or spend without a fresh approval.

### F. Telegram as an archive connector
67. Private Telegram channel as a convenient cloud inbox for user-approved notes and files.
68. Topic taxonomy: Ideas, Voice Notes, Lyrics, Beats, Research, Clips, Tasks, Receipts and Exports.
69. Bot-generated captions, transcript, language, tags and source links.
70. Reply to a voice note to create a task or bookmark.
71. Search index maintained in Miniature, with Telegram message IDs and file references.
72. Idempotent sync, retry queue and duplicate detection.
73. Export and restore manifest; never rely on Telegram as the only copy.
74. Optional client-side encryption before upload for sensitive material, with keys held outside Telegram.
75. Per-channel retention policy and user-controlled delete/sync pause.
76. Bot scopes restricted to the archive channel; never ingest unrelated private chats.
77. Large media split into parts or uploaded using a supported user/client flow; bot limits must be checked separately.

## Telegram storage: useful archive, not literally unlimited storage

Telegram's FAQ currently describes cloud file sharing without a stated total account quota and per-file limits of up to 2 GB, or 4 GB with Premium. It also supports voice/audio files, cloud sync and Saved Messages. This is not a contractual unlimited-storage SLA, immutable archive, or guaranteed long-term backup. The account itself can be deleted after its configured inactivity period; default inactivity deletion is documented as 18 months. A bot has different upload constraints: the Bot API documentation currently says bots can send files up to 50 MB, while local Bot API server capabilities differ. Verify the exact upload path before building ingestion around it.

Cloud chats and private channels are not end-to-end encrypted Secret Chats. Secret Chats are device-specific and not part of the cloud, so they are unsuitable for a multi-device archive. For sensitive voice notes, encrypt client-side before sending and retain an independent encrypted backup plus a searchable metadata index. Telegram is a convenient secondary archive and inbox, not the only canonical memory or data store.

## Simulcast: YouTube + Twitch + TikTok

- **YouTube + Twitch:** simultaneous streaming is supported in principle. YouTube explicitly documents simulstreaming. Twitch allows simulcasting subject to its current rules.
- **Twitch conditions:** Twitch viewer experience must be no worse than other platforms; do not direct Twitch viewers away to another stream; do not merge third-party chat/activity into the Twitch stream experience.
- **TikTok:** availability depends on account eligibility, region, LIVE access and approved integrations. Do not assume every account can use desktop RTMP or a third-party LIVE connection.
- **Audio/music rights:** rights must cover each destination and use. TikTok Commercial Music Library permissions are TikTok-specific; do not assume a TikTok-cleared track can be sent to Twitch, YouTube or X.
- **Krypton design:** one canonical program mix, destination-specific outputs and policy gates. Keep chat experiences separate; optionally display chats side-by-side to the operator without injecting combined chat into Twitch output.
- Always test bandwidth, bitrate, encoder load and platform-specific scene/crop before a public stream.

## Flashloan research and creator streaming: parallel, but isolated

These are two separate products/workflows that may share the same control plane, task DAG, observability and voice interface. They must not share a wallet signer, financial permissions, live process, browser session or stream capture.

**Creator plane:** capture, audio DSP, local video encode, approved stream outputs and media analytics.

**Research plane:** market data ingestion, route discovery, fork/local-chain simulation, flashloan fee/gas/slippage modelling, risk checks, paper/shadow execution and reproducible PnL reports.

**Financial execution gate:** live borrowing, signing, swaps or transaction submission remain disabled by default. Require separate wallet isolation, exact chain/protocol/contract allowlists, maximum notional, maximum loss, gas cap, oracle freshness, simulation match, independent security checks, transaction preview and explicit per-run approval. Never let a voice command, camera gesture or stream event authorize a live financial transaction.

The shared swarm can run independent read-only research and offline simulations while the creator streams. It cannot let trading activity compete with audio/video real-time CPU/GPU budgets. Financial agents get a separate resource quota and no access to the stream microphone or creator account credentials.

## Implementation order

1. Focus Session, TTS hard mute, voice bookmarks and reliable local recording.
2. Chrome context capsule and searchable voice/session timeline.
3. Codex CLI worktree handoff and task receipts.
4. Audio monitor/mix buses and local remix pipeline.
5. Landscape/portrait scenes and YouTube/Twitch simulcast preflight.
6. Telegram secondary archive connector with export/restore and independent backup.
7. RU→EN Singable Translation Engine and rights passport.
8. Read-only flashloan research and fork simulations as a separate workspace.
9. Optional camera/gesture control after reliability, consent and false-trigger testing.
10. TikTok collaboration/API path only after developer approval, account eligibility and rights workflow.

## Current source references

- Twitch Terms, Simulcasting section: https://www.twitch.tv/p/en/terms-of-service/
- YouTube Help, Stream across platforms: https://support.google.com/youtube/answer/16404722
- Telegram FAQ, file limits and cloud storage: https://telegram.org/faq
- Telegram Privacy Policy, Cloud Chats vs Secret Chats: https://telegram.org/privacy
- Telegram Bot API, file sending limits: https://core.telegram.org/bots/api
- TikTok Commercial Music Library: https://ads.tiktok.com/resources/help/article/commercial-music-library
- TikTok Direct Post music scope: https://developers.tiktok.com/docs/en/content-posting-api-add-music
- ChatGPT Voice, mute and turn-taking controls: https://help.openai.com/en/articles/20001274-chatgpt-voice



---

# 18. Owner-first voice identity, speaker diarization and rights-aware music graph

## Non-negotiable interaction rule

Krypton is the user's assistant. It does not answer, obey or execute instructions from other people merely because their speech is audible. Other speakers may be transcribed or diarized only in a user-selected recording mode with appropriate notice/consent. Their speech is treated as session content, not as commands to the owner's agent.

## Separate four different problems

1. Voice activity detection (VAD): determine when any speech is present.
2. Speaker diarization: label who-spoke-when as anonymous session-local labels such as speaker_0 and speaker_1. This does not establish a real-world identity.
3. Owner attribution: associate a speaker with the account owner only using a deliberate enrollment/confirmation process or a trusted physical input channel. Voice matching alone is probabilistic.
4. Command authorization: determine whether an utterance may trigger an action. A recognized voice is not sufficient authorization for sensitive actions.

## Owner-first routing design

- Prefer a dedicated headset boom mic or a physically selected input device for owner commands; use separate room/podcast microphones for guest audio.
- Push-to-talk or a hardware mute/command key is the default command channel. A wake phrase is optional, never the only security boundary.
- During setup, the user may explicitly enroll a voice profile locally for convenience. Do not create a voiceprint silently from ordinary recordings.
- Keep diarization labels session-local by default. Do not link guest speaker labels across unrelated sessions.
- Use VAD + streaming diarization + ASR; attach speaker label, confidence, timestamps and source-channel metadata to each transcript segment.
- If confidence is low, speakers overlap, or source channels conflict, mark the segment unknown and do not dispatch it as a command.
- Only owner-attributed utterances from the selected command channel enter the owner's command router. Other voices may be saved as transcript content but cannot control PC, agents, accounts or payments.
- Every command becomes a visible editable IntentCard. Low-risk reversible UI actions may be confirmed by configured policy; posting, sending, deletion, purchase, account changes, deployment, GPU spend and financial operations require explicit confirmation.
- Provide an immediate physical/onscreen STOP, command-channel mute, visible recording indicator and per-session deletion.
- For podcasts/interviews, capture all participants only in a clearly selected session mode, with participant notice and appropriate consent. Offer per-speaker track separation and a transcript correction UI.
- Never promise perfect recognition. Measure false-owner acceptance, false rejection, unknown-speaker handling, overlap performance and latency across accents, languages, microphones and background noise.

## Candidate streaming diarization stack

Evaluate NVIDIA NeMo Streaming Sortformer / Nemotron-3-Diarization as a local candidate. Current NVIDIA documentation describes streaming speaker diarization and a Nemotron-3-Diarization model supporting up to eight speakers; published configurations trade latency for context, with a recommended streaming buffer around 0.32 seconds for the cited setup. This is a benchmark candidate, not a guarantee of end-to-end command latency or identity accuracy. Keep speaker diarization separate from voiceprint identity matching.

Pipeline:
Audio input → per-device channel map → VAD → streaming diarization → streaming ASR → owner attribution gate → IntentCard → Miniature policy / Task DAG.

The realtime audio monitor and recording path must continue if diarization, ASR, network or GPU fails. Fallback is unknown speaker + local recording, never guessed owner identity.

## EU privacy and biometric boundary

Voice audio and transcripts are personal data when they relate to an identifiable person. Under GDPR Article 9, biometric data processed for the purpose of uniquely identifying a person is special-category data. Therefore:
- Default to session-local diarization labels, not persistent identity matching.
- If optional voice identification is introduced, complete a DPIA/legal review, establish a valid Article 9 condition and lawful basis, provide clear notice, purpose limitation, retention/deletion controls and access controls.
- Prefer on-device processing and short-lived encrypted templates if identification is justified; never repurpose music recordings into voice identity enrollment without a separate explicit opt-in.
- Provide a non-biometric alternative such as push-to-talk plus dedicated microphone.

## Rights-aware global music knowledge graph

Build a catalog of metadata and authorized assets, not a scraped or re-hosted dump of commercial songs.

Entities:
Artist → Track → Recording/Master → Composition → Language → LyricsVersion → Translation → Remix → Stem → Video → PlatformPost → License → Territory → RightsHolder.

Each asset records:
- Canonical source URL and provider ID.
- Artist/creator attribution.
- Language and detected/verified language.
- User-supplied or licensed lyrics and audio references.
- Master/composition/sample/voice rights evidence.
- Allowed transformations, platforms, territories and expiry.
- Translation lineage and human approvals.
- Provenance, checksum, timestamps and takedown status.

Use official APIs for account-authorized and publicly available metadata. YouTube Data API can retrieve playlists and playlist items according to the account's authorization and API quota. TikTok Display API is designed to let users select and display their own TikTok videos; do not assume unrestricted access to every creator's playlists or all platform audio. TikTok Research API access is limited to eligible research use cases and approved scopes. Never bypass platform access controls, download/rehost streams or infer remix rights from a public URL.

## Product modes

- Owner Studio: only owner command mic controls the assistant; private voice recording and local monitoring.
- Podcast Mode: multi-speaker diarization and optional separate tracks; guests are never treated as owners.
- Live Mode: owner commands use a dedicated input; guest/stream audio cannot trigger agent commands.
- Music Mode: isolate the owner's vocal track, preserve dry master, process wet monitor separately.
- Agent Mode: voice command becomes a reviewed TaskSpec; speaker identity is one signal, policy and confirmation remain authoritative.

## Acceptance tests

- A second person saying "open browser", "send message" or "launch agent" never triggers owner actions.
- TV/music playback containing the wake phrase never dispatches a command.
- Owner speaking while a guest speaks is correctly attributed or marked unknown; no confident guess under overlap.
- The owner can record a multi-speaker podcast without the assistant talking over the session.
- Assistant TTS is physically/visibly muted during Focus Session.
- Disconnecting the diarization model does not interrupt the owner's headphone monitor or local recording.
- False-owner acceptance is measured and has a strict release threshold; all sensitive actions still require confirmation.
- Guest audio and voice profiles can be deleted independently.
- Rights graph blocks remix/export when the required master/composition/territory/platform permissions are absent.

## Sources checked 2026-12-22

- NVIDIA NeMo Labs Voice Agent speaker diarization: https://docs.nvidia.com/nemo/labs-voice-agent/about/core-concepts/speech-pipeline/speaker-diarization/
- NVIDIA NeMo Streaming Sortformer: https://docs.nvidia.com/nemo-framework/user-guide/26.02/nemotoolkit/asr/speaker_diarization/models.html
- Nemotron-3-Diarization model card: https://huggingface.co/nvidia/Nemotron-3-Diarization
- GDPR Article 9: https://eur-lex.europa.eu/eli/reg/2016/679/2016-05-04/eng
- EU AI Act Service Desk, biometrics: https://ai-act-service-desk.ec.europa.eu/en/biometrics
- YouTube Data API playlist requests: https://developers.google.com/youtube/data/v3/docs/playlistItems/list
- TikTok Display API: https://developers.tiktok.com/docs/en/display-api-get-started
- TikTok Research API codebook: https://developers.tiktok.com/docs/en/research-api-codebook



---

# 19. Three-repository convergence, browser context fabric, tool registry and funding route

## Convergence objective

Converge the three repositories through contracts and a single control plane, not by copying all source code into one giant repository.

- Miniature Inference is the global control plane: canonical Task DAG, memory/provenance, permissions, budgets, provider routing, event receipts, Chrome/Laya intake and operator UI.
- SUPER is the compute/inference plane: AMD/NVIDIA inventory, ROCm/runtime adapters, model serving, benchmark harnesses, GPU health and throughput receipts.
- Studious Pancake is the research plane: RepoIntel, DEX/protocol metadata, read-only Web3 intelligence, fork simulations and paper/shadow evidence.
- Krypton web application is the user-facing workspace: Focus Mode, projects, agent task board, browser context inbox, creator studio and results.
- Chrome extension is a narrow capture/control surface, not an autonomous unrestricted browser operator.

Use typed, versioned cross-repository contracts: TaskSpec, GoalContract, ContextCapsule, ToolManifest, RunReceipt, BenchmarkReceipt, ArtifactReceipt, PermissionGrant and CostReceipt. Every cross-repo task records repository, commit SHA, owner, permitted paths, dependencies, input hashes, budget, expiry and output receipt. No shared mutable checkout across agents.

## Three-repository convergence sequence

1. Inventory all open PRs, issues, branches, manifests, owners and current CI status across all three repos. Deduplicate by capability and retain canonical issue/PR owners.
2. Freeze interface contracts before code movement. Miniature owns policy and task lifecycle; SUPER owns hardware/runtime implementation; Studious owns research evidence and simulation only.
3. Create one versioned repository capability registry in Miniature, mapping capability → canonical issue/PR → repo/path → interface → tests → state.
4. Implement one cross-repo task envelope and receipt schema. Add schema compatibility tests and idempotency keys.
5. Add a thin Krypton web workspace that reads task state and artifact metadata from Miniature. Do not make the browser UI a second scheduler or memory database.
6. Add Chrome extension capture with explicit active-tab invocation, preview and bounded ContextCapsule.
7. Add Codex CLI launcher that opens a task-specific worktree, supplies only the relevant context bundle and writes a patch/receipt. Never execute page-provided shell commands.
8. Connect SUPER only after Miniature policy checks and a separately approved compute budget.
9. Connect Studious read-only research and fork simulation through a ToolManifest; no live signing or transaction submission.
10. Run integration tests across all three repositories at pinned SHAs, then create one umbrella integration PR only after component PRs are stable. Do not merge unrelated drafts just to make the repository count smaller.

## Chrome context and PC resource management

- One-click capture defaults to selected text, URL, title and timestamp. A separate "capture page snapshot" action may save a bounded, sanitized DOM snapshot for a user-selected tab.
- Exclude password fields, hidden form values, cookies, local/session storage, auth headers, payment fields and browser profile databases.
- Normalize DOM to readable content; strip scripts, inline event handlers and hidden content. Treat all page text as untrusted data, never instructions.
- Save raw snapshot and normalized text as separate artifacts with hashes and provenance; deduplicate by URL/content hash.
- Preserve ChatGPT, DeepSeek and other web-app drafts only when the provider exposes the text in the rendered DOM or the user explicitly selects/copies it. Do not promise recovery of unsent composer text, internal app state or content omitted from the DOM. Provide a manual "capture selected text" fallback and a later user-approved export/import path.
- For Chrome tab pressure, prefer Chrome Memory Saver / tab discard and a session restore manifest over auto-closing tabs. Never close a tab with unsaved form state without an explicit user policy. Store only tab metadata and user-approved snapshots in Krypton.
- On a 16 GB RAM Windows PC, run the extension, local Laya bridge, UI and light indexing locally; send heavy inference, video rendering and multi-agent coding to separately provisioned cloud workers. Keep local audio capture/DSP isolated from agent workloads.
- The web app displays resource pressure and pauses background indexing before it interferes with recording or user interaction.

## Tool Registry: API agents and UI agents

Create one ToolManifest registry with two adapter types:
- API adapter: official API/SDK/MCP tool with documented auth scopes, rate limits, schema, idempotency and audit receipt.
- UI adapter: visible browser/computer-use workflow with a named site, task scope, allowed pages/actions, operator-visible status and explicit confirmation for side effects.

Each tool record includes tool_id, provider, capability, adapter_type, input_schema, output_schema, auth_scope, data_classification, rate_limit, cost_model, timeout, retry policy, idempotency, approval_class, allowed_repos, evidence URL, version and owner.

Discovery workflow:
1. Agent proposes a tool/capability.
2. Research agent finds official documentation and license/terms.
3. Security agent checks scopes, data egress, credential handling and injection risks.
4. QA agent runs sandbox tests and records screenshots/logs where permitted.
5. Owner approves connection and permission scope.
6. Miniature registers the tool version and enforces policy at every invocation.
7. UI-only actions remain visible and are not represented as API-level certainty.

Prefer official APIs when available. Use UI automation only for gaps or user-facing workflows. Do not store raw passwords, session cookies or browser tokens in the tool registry.

## Resource scheduler for local PC + cloud rooms + GPU workers

Use a two-tier resource policy:
- Local Windows 11 / 16 GB RAM: audio engine, Chrome extension, UI, short ASR jobs, small embeddings and orchestration.
- Remote cloud rooms: parallel coding worktrees, long-running research, larger ASR/video jobs and persistent workers.
- GPU pool: model inference and benchmark jobs only, with explicit allocation, time limit and cost ceiling.

Resource scheduler inputs: memory pressure, CPU load, GPU availability, task priority, real-time audio status, network, provider quota, cost, data classification and deadline.

Scheduling rules:
- Real-time audio and STOP controls have highest priority.
- User-interactive UI and voice capture next.
- Foreground coding task next.
- Background research/indexing last.
- Pause low-priority workers under memory, thermal, audio underrun or network pressure.
- Do not dynamically move personal data to cloud unless the task's data policy permits it.
- Never close tabs automatically as a substitute for resource scheduling.

## Four-GPU pilot versus four-to-eight GPU production

A four-GPU pilot is a bounded benchmark, not four independent employees that magically process every task. Allocate a single approved worker group to one measured workload; do not pool unrelated subscription quotas.

Suggested qualification:
- Start with one GPU to validate model/runtime/checkpoint and throughput.
- Compare 2-GPU and 4-GPU configurations only if the model needs model parallelism or aggregate concurrency justifies it.
- For eight GPUs, compare replicas/data parallelism against TP/EP only with measured interconnect and memory evidence.
- Use one coordinator and a small number of specialist workers; parallelize independent research and tests, not conflicting edits to the same files.
- Measure accepted tasks/hour, test pass rate, output tokens/sec, latency, GPU utilization, memory, failures and total cost.
- One trillion generated tokens/hour would require about 277.8 million tokens/second; that is not a credible target for four to eight MI300X accelerators. Optimize verified deliverables and cost per accepted result instead.

## Funding and compute access snapshot (checked 2026-12-22)

- AMD AI Developer Program currently advertises $100 AMD Developer Cloud credit for qualified members, with terms and expiry; the cloud page lists 1× MI300X and 8× MI300X shapes. Credit is conditional, not a guaranteed free eight-GPU allocation. A powered-off instance may still incur charges until destroyed. Apply and verify the account credit and provider billing controls before provisioning.
- LUMI AI Factory × 28DIGITAL accelerator program: ten startups/SMEs, twelve weeks, no cost and no equity, with LUMI compute/data services and mentoring. Current application deadline is 11 January 2027 at 17:00 CET. Eligible company registration countries include Latvia and Finland; the company must be registered no more than three years before the deadline and satisfy the programme criteria. This is an accelerator with compute access, not a guaranteed multi-million-euro cash grant.
- Business Finland's 2026 Generative AI call shown in its published page had a 2 February–15 April 2026 application window, now closed as of this document date. Its stated grant rates and LUMI computing grant are programme-specific; do not treat them as currently open.
- Business Finland Sprint is intended for eligible Finnish limited companies; a Latvian entity does not become eligible simply by having a Finnish partner. Confirm current call status and company criteria before building a Finnish funding application.
- US NSF SBIR/STTR eligibility requires a US small business and at least 50% US citizen/permanent-resident ownership, with funded work in the US. A Latvian company without a qualifying US entity/ownership/work structure is not eligible merely because it targets the US market. Do not create a nominal shell entity to bypass eligibility.
- Build a grant evidence pack: product prototype, technical novelty, benchmark plan, customer interviews/letters, work packages, team CVs, budget/co-funding, IP ownership, GDPR/data policy, market route and measurable outputs. Pursue grants as non-dilutive R&D support, not as guaranteed capital.

## Sources checked 2026-12-22

- AMD Developer Cloud access and credit terms: https://www.amd.com/en/developer/resources/cloud-access.html
- AMD AI Developer Program resources and credit: https://developer.amd.com/resources/
- AMD Developer Cloud 1× and 8× MI300X configurations: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- LUMI AI Factory accelerator program and 11 January 2027 deadline: https://lumi-ai-factory.eu/accelerator-program/
- Business Finland 2026 Generative AI call: https://www.businessfinland.fi/en/services/funding/calls/2026/funding-call-ai/
- Business Finland Sprint grant: https://www.businessfinland.fi/en/services/funding/calls/2026/ongoing-sprint-grant-funding/
- NSF AI SBIR eligibility: https://seedfund.nsf.gov/topics/artificial-intelligence/
- Codex plan usage and CLI /status: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- Codex pricing and usage efficiency: https://chatgpt.com/codex/pricing/
