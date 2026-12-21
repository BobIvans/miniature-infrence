# Krypton — Multi-Device Capture, Music/Video Studio & AI Assignment Bridge

**Date:** 2026-12-21  
**Status:** PRODUCT / TECHNICAL SPEC — DISCOVERY READY, EXECUTION GATED  
**Parent:** Krypton Personal Media & Intelligence OS  
**Purpose:** unify Phantom, Spotify, TikTok, media storage, synchronized multi-device recording, transcription/translation, English learning, Gemini/Google AI Studio, DeepSeek and GitHub assignments.

## 1. Product outcome

One command center and one media project:

- Connect approved external accounts without collecting their passwords.
- Record selected microphones, cameras and desktop audio from several opted-in devices in one session.
- Preserve each source as its own raw track, align the tracks, then create a professional edit/mix and music-video deliverable.
- Transcribe speech with timestamps, translate it, save both originals and translations, create subtitles and English-learning material.
- Route selected text/audio/video/code tasks to Gemini or DeepSeek under the same bounded assignment contract.
- Import the ChatGPT export, select the last 10 or any chosen conversations, preserve their sources and optionally turn them into bilingual English-learning lessons.
- Store source and generated media in the encrypted Krypton Media Vault.
- Publish approved original/licensed deliverables to TikTok through its approved API path.

**One product layer; separate connector boundaries.** Phantom, Spotify and TikTok do not become one shared authority and their credentials/content are not interchangeable.

## 2. Integrations and what each is allowed to do

| Connector | Allowed product function | Explicit boundary |
|---|---|---|
| Phantom | Connect wallet, read user-approved public address, construct unsigned transaction proposal, request wallet signing | Never ask for seed phrase/private key; agent cannot sign or submit without wallet/user confirmation |
| Spotify | OAuth-scoped metadata, playlist information and permitted playback features/link-outs | Spotify tracks/streams are not source audio for capture, transcription, AI ingestion, remix, video sync or ads; keep Spotify playback separate |
| TikTok | Login Kit + Content Posting API: upload as draft, or Direct Post after app/scope approval; poll status/webhook | Never publish without per-post user review; API audit, scopes, quotas and visibility rules apply |
| Media Vault | Upload, encrypted storage, project versions, previews, exports and share links | Private by default; no public link until explicit share action |
| SoundCloud (later connector) | Separate rights-cleared upload/catalog workflow if supported by current API access | Do not assume its API grants remix, redistribution or commercial sync rights |
| Gemini / Google AI | Server-side Gemini API calls; Google AI Studio Build Mode as human-supervised coding workbench | Model call is not a trusted authority; redact data and keep keys server-side |
| DeepSeek | Server-side API calls for transcript, translation, task decomposition and code proposals | Tool calls only through local policy broker; do not grant unrestricted filesystem/network access |
| ChatGPT export | Import user-requested ZIP/JSON and select individual conversation records | No hidden realtime access to all ChatGPT chats; do not assume there is a public account-history API |

### Spotify isolation

The official Spotify API exposes scoped functions such as playback state, available Connect devices and playlist operations. Its published Developer Policy restricts AI agents/assistants that control Spotify by voice or other gestures, synchronization of Spotify sound recordings with visual media, remixing/overlapping Spotify content, scraping and using Spotify content for AI training/ingestion.

The current policy page reviewed for this specification displays an effective date of **7 January 2027**. Re-check the exact effective policy and approved scopes before release. The product architecture should conservatively keep Spotify outside the recording/mixing/AI-media path even before that date.

References:
- https://developer.spotify.com/policy
- https://developer.spotify.com/business/documentation/web-api/concepts/scopes
- https://developer.spotify.com/business/documentation/web-api/reference/start-a-users-playback

### TikTok publishing

Content Posting API supports:
- Upload to TikTok inbox as a draft for the creator to finish;
- Direct Post with approved `video.publish` scope and user-authorized settings;
- status tracking and webhooks;
- Commercial Music Library track selection for Direct Post, where the app has the relevant scope.

Important distinctions:
- Until the app passes TikTok's Content Posting API audit, Direct Post visibility is restricted to private.
- Draft Upload and Direct Post are different flows.
- The current documentation says CML music is available for Direct Post, not the Upload/draft flow.
- User authorization, creator info, privacy settings, scopes, app review, quotas and content rules must be respected.

References:
- https://developers.tiktok.com/docs/en/content-posting-api-overview
- https://developers.tiktok.com/doc/content-posting-api-get-started
- https://developers.tiktok.com/doc/content-posting-api-reference-music

## 3. Multi-device Studio Capture

### 3.1 Session model

A user creates one `StudioSession` and pairs the devices that should participate:
- Windows/macOS/Linux computer;
- Android/iOS phone or tablet;
- external USB/XLR audio interface;
- camera or another permitted capture source.

Every device joins using a short-lived pairing code and receives a visible session ID. It only records the sources the user explicitly selected on that device.

### 3.2 Per-device tracks

Each capture source is recorded independently:
- microphone 1, microphone 2, audio interface input channels;
- desktop/system playback audio (where the operating system allows capture);
- camera video and its own audio reference;
- phone microphone or external microphone;
- optional instrument / line input.

Do not automatically mix all microphones into one file. Preserve raw stems, source identity, sample rate, channel count, bit depth, input gain and timestamp metadata. The user can later mute, replace, align, process or mix each track.

### 3.3 Capture adapters

- Windows: WASAPI capture endpoints and WASAPI loopback for the selected playback endpoint; pro-audio/exclusive modes only when supported by the device and driver.
- macOS: Core Audio capture adapter.
- iOS: AVAudioEngine / supported AVFoundation capture APIs.
- Android: supported AudioRecord / media capture APIs.
- External audio interfaces: use the supported driver/API and expose each input channel where the driver allows it.

The available simultaneous inputs depend on hardware, drivers, OS permissions, sample-rate compatibility and whether the device exposes separate endpoints. "All microphones" is a user-selected source list, not a promise that every operating system can open every hardware input concurrently.

Windows references:
- https://learn.microsoft.com/en-us/windows/win32/coreaudio/wasapi
- https://learn.microsoft.com/en-us/windows/win32/coreaudio/loopback-recording

### 3.4 Synchronization across devices

Network arrival time is not a reliable audio sample clock. Use:
1. Session start countdown and shared session nonce.
2. Local monotonic clock and audio sample-position timestamps on each device.
3. Repeated clock-offset/round-trip calibration messages.
4. Optional audible/visual sync pulse or clap at start.
5. Periodic drift estimation and post-capture waveform correlation.
6. Resampling/time-stretch correction within a bounded tolerance, preserving the original raw tracks.
7. Gap, dropped-frame and clock-drift receipts.

Each device records locally first to avoid network jitter corrupting the audio. It uploads encrypted chunks in the background, with resumable transfer. Live remote monitoring is optional and separate from the local master recording.

### 3.5 Studio-grade workflow

Target capture profile: uncompressed PCM WAV, ideally 24-bit / 48 kHz where the hardware supports it. Higher sample rates or bit depths are optional and should not be forced when they cause unstable capture or resampling.

Post-production stages:
- track alignment and drift correction;
- gain staging, clipping and phase checks;
- noise reduction and hum removal with original track retained;
- EQ, de-essing, compression, gating and reverb on editable copies;
- voice/music balance, loudness target and true-peak check;
- multitrack mix, stems and final master;
- video multicam sync, scene selection, captions and vertical/horizontal exports.

"Studio quality" depends on microphone capsule, preamp, room acoustics, placement, gain staging, clock stability and post-production. Software cannot turn a poor microphone or noisy room into a professional source without limits. Keep the unprocessed original and make every AI cleanup reversible.

### 3.6 Voice and song creation

- Record the user's own voice and authorized collaborators.
- Create original music or use stems/audio with documented rights.
- Generate arrangement, accompaniment, backing vocals and edits only with models whose licences permit the intended use.
- Voice cloning or imitation of a recognizable real artist requires documented permission and must not imply endorsement.
- Keep generated voice and music labelled in the project provenance.
- Never use Spotify audio as the source for voice, lyrics extraction, remix or video synchronization.

## 4. Capture → transcription → translation → learning

One pipeline:

`StudioSession → encrypted raw tracks → ASR → timestamped transcript → diarization (when consented) → translation → subtitles → English lesson → project assets`

Outputs:
- original-language transcript with word/sentence timestamps;
- optional speaker labels, only when participants have consented;
- translated RU/EN/LV transcript aligned to the original;
- SRT/VTT subtitle files;
- selected vocabulary, phrase examples and pronunciation practice;
- corrected English version that preserves the user's intended meaning;
- searchable transcript segments with source file/timecode references.

For English learning:
- highlight useful phrases from the user's own recordings/chats;
- show original phrase, natural English version and concise explanation;
- create spaced-repetition cards from selected phrases;
- optionally run short role-play or speaking practice;
- separate a faithful translation from a language-learning correction.

Do not train or fine-tune models on recordings by default. Per-project opt-in, rights, provider retention and model-training terms must be reviewed separately.

## 5. Google AI Studio + Gemini + DeepSeek + GitHub assignment flow

### 5.1 One assignment contract

Every task sent to a model or coding environment carries:
- `assignment_id`, parent Goal ID, repo and exact base SHA;
- purpose, allowed files/paths and data classification;
- relevant context pack and source references;
- expected artifact/diff and acceptance tests;
- deadline, token/cost budget and provider/model ID;
- allowed tools and network scope;
- evaluator, status and rollback route.

Do not send a complete repository or full personal memory when a narrow context pack will do.

### 5.2 Google AI Studio

Google AI Studio Build Mode supports importing an existing GitHub repository. Its current documentation also describes two-way GitHub sync: pushing changes generated in AI Studio to GitHub and pulling changes from the repository back to AI Studio.

Recommended role:
- use Build Mode for a human-supervised visual/full-stack prototype and UI iteration;
- use a dedicated branch for the experiment;
- sync only after reviewing the diff;
- do not let AI Studio and another worker write the same files at the same time;
- do not deploy to Cloud Run or incur spend without a separate approved budget.

Official docs: https://aistudio.google.com/docs/aistudio-build-mode

### 5.3 Gemini API and DeepSeek API

Use a provider-neutral gateway:
- Gemini adapter for Google AI models/API;
- DeepSeek adapter for its OpenAI-compatible API and tool calls;
- optional local/offline ASR and summarization lane;
- common typed response, usage and provenance receipt.

API keys stay in server-side secret storage. Never embed them in browser code, extension bundles, mobile apps, repo files, task prompts or transcript exports. A model's function/tool call is a proposal; the local tool broker validates scope, policy and approval before any action.

DeepSeek official docs:
- https://api-docs.deepseek.com/
- https://api-docs.deepseek.com/guides/tool_calls/
- https://api-docs.deepseek.com/api/create-chat-completion/

### 5.4 Repo execution

`Transcript / idea → Task draft → human approval → GitHub Issue/Task Packet → isolated branch → Gemini/DeepSeek worker → tests → independent evaluator → review PR`

The coordinator must not let two agents edit the same path concurrently. AI Studio is a connected coding workbench; it is not the global scheduler, evaluator or merge authority.

## 6. ChatGPT history: previous 10 conversations and English learning

Supported initial path:
1. User requests a ChatGPT data export in account settings or the Privacy Portal.
2. The downloaded ZIP is imported locally into Memory Vault.
3. The user selects "latest 10 conversations" or chooses specific conversations.
4. Importer shows titles, dates, source IDs, participants, attachments and privacy warnings.
5. Secret/credential scrubber flags keys, tokens, wallet recovery phrases and personal data.
6. User previews exactly which text will leave the device.
7. If explicitly approved, selected excerpts are sent to Gemini or DeepSeek for translation, summarization or English learning.
8. Both original and translated versions are saved with source IDs and lineage.

There is no assumed hidden real-time connector to all ChatGPT chats. The official export is user-initiated; it can take up to 7 days, the ZIP contains conversation JSON and the download link expires after 24 hours for the settings export. The export should be stored as sensitive personal data.

Official documentation:
- https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data

## 7. Encrypted media store

Every project gets:
- opaque project ID and source IDs;
- client-side encryption before upload;
- encrypted chunk manifest, checksums and object versioning;
- raw masters, editable copies, transcripts, translations and final exports stored separately;
- role-based share scopes and expiring share links;
- retention, export and deletion controls;
- provenance for each generated derivative and each contributor's rights.

Never put plaintext private audio, transcripts, ChatGPT exports, API keys or wallet secrets on a public blockchain. Hashes or signed receipts may be used for integrity proof; the content stays encrypted off-chain.

## 8. Voice commands

Examples:
- "Start a new studio session and invite my phone."
- "Record microphones 1 and 2, plus desktop audio."
- "Pause all devices."
- "Mark this take as number three."
- "Transcribe this session in Russian and translate it to English."
- "Create subtitles and an English practice lesson."
- "Save the project to my encrypted Media Vault."
- "Create a repo assignment for the selected bug and send it to Gemini and DeepSeek."
- "Prepare a TikTok draft."

Spotify playback should remain a separate manual/UI-controlled connector; do not add a voice agent that controls Spotify. Any recording, multi-person capture, file upload, model-provider transfer, repo mutation or publication has an explicit local permission and visible state.

## 9. Consent, security and failure behavior

- Recording status visible on each participating device; local Start/Pause/Stop.
- A participant can leave/stop their own source without stopping the whole project.
- No silent background recording, microphone enumeration beyond granted permissions, or hidden screen capture.
- Separate permission for microphone, camera, desktop audio, display, selected folders and each connected account.
- Do not use the wallet connection as consent for media/account access.
- If a device disconnects, preserve its local data and show a missing-track indicator; do not invent or synthesize missing audio.
- On provider failure, keep original media and queue retry; never silently send data to another provider.
- On low ASR confidence, mark uncertain words and request correction.
- On sync uncertainty, preserve the original device tracks and flag the alignment for review.
- Public posting, account changes, payments and code merges require an exact action preview and separate user approval.

## 10. MVP build order

### P0 — Local Capture & Vault
- One desktop recorder and one phone recorder.
- Separate mic + desktop-loopback track on desktop; phone mic on phone.
- Local recording, visible consent state, pairing and sync clap.
- Encrypted upload to Media Vault and project manifest.
- Transcribe one session and export source-linked transcript.

### P1 — Studio & Language
- Add multiple audio-interface input channels and extra devices.
- Add drift correction, waveform align, cleanup/mix and multicam video.
- RU/EN translation, subtitles, English-learning cards and voice playback.
- Review/approve a TikTok draft export.

### P2 — AI Assignment Bridge
- Gemini and DeepSeek provider adapters behind one gateway.
- Import ChatGPT export; select latest 10 conversations; redaction and outbound preview.
- GitHub Task Packet generator with exact base SHA, allowed paths and acceptance tests.
- Google AI Studio Build Mode GitHub import/two-way sync on isolated experiment branch.

### P3 — External platforms and scale
- TikTok Content Posting API review and approved publishing flow.
- Phantom wallet connection for separately approved payments/rights receipts.
- Spotify metadata/playlist/link-out connector with strict policy isolation.
- Additional devices, studios and shared project collaboration.

## 11. Acceptance metrics

- capture start success and track completeness by device;
- measured inter-track alignment error and clock drift per hour;
- clipping rate, dropped frames, missing samples and upload retry rate;
- transcript word error rate and translation review score;
- percentage of AI edits accepted by the user;
- export render success and time-to-first-preview;
- cost per accepted AI task and per finished media project;
- permission/consent audit completeness;
- no unapproved publication, account action, repo write or provider transfer in negative tests.

Do not claim "studio-grade" or "perfectly synchronized" until these are measured on the target hardware and across representative sessions.

## 12. Sources reviewed

- Spotify Developer Policy: https://developer.spotify.com/policy
- Spotify Web API scopes: https://developer.spotify.com/business/documentation/web-api/concepts/scopes
- TikTok Content Posting API overview (updated 2026-12-16): https://developers.tiktok.com/docs/en/content-posting-api-overview
- Phantom developer connect and signing docs: https://docs.phantom.com/solana/integrating-phantom
- Windows WASAPI: https://learn.microsoft.com/en-us/windows/win32/coreaudio/wasapi
- Windows loopback capture: https://learn.microsoft.com/en-us/windows/win32/coreaudio/loopback-recording
- Google AI Studio Build Mode / GitHub sync: https://aistudio.google.com/docs/aistudio-build-mode
- DeepSeek API and tool calls: https://api-docs.deepseek.com/
- ChatGPT data export: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data

**Implementation note:** provider terms, API scopes, app review status, data retention rules and supported formats must be rechecked immediately before each connector is enabled.
