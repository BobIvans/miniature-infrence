# Krypton Creator & AI Action Studio
## Git-managed production system for voice, music, video, and general AI automation

**Date:** 2026-12-21  
**Status:** PROPOSED / DISCOVERY ONLY  
**Parent:** PR #142 → this proposal  
**Execution:** FROZEN; dispatch disabled; no spend; no GPU launch; no publication; no merge.

---

## 1. Product objective

Build one voice-first workspace that lets a creator:

1. Speak or freestyle naturally while recording vocals and video.
2. Hear their own voice through a local, low-latency audio chain with pitch correction and monitoring.
3. Get rhyme, cadence, word-choice, hook, and writing suggestions without interrupting the performance.
4. Save takes, transcripts, lyrics, stems, project state, and video clips as versioned creative assets.
5. Produce original songs and rights-cleared remixes, edits, visualizers, music videos, and localized versions.
6. Build playlists and discover artists through licensed catalog access, permitted metadata, and user-owned sources.
7. Invoke permitted AI functions by voice: research, code generation, file workflows, summaries, video drafts, subtitles, tests, and other tool actions.
8. Route workloads across local CPU/GPU, supported APIs, and future multi-GPU inference infrastructure.
9. Keep a full provenance trail: what source was used, which rights applied, which model/prompt/tool transformed it, what changed, who approved it, and where the result was published.

**Core interaction:** speak → capture intent → resolve context → plan → select capability → execute in a sandbox → evaluate → save receipt → request approval for consequential actions.

This is a product architecture, not a claim that the application already exists.

## 2. System boundary: one control plane, multiple studios

Miniature Inference remains the single control plane. Creator Studio, Voice Console, Desktop Companion, Android PWA, browser bridge, DAW, OBS, external model APIs, and GPU workers are adapters or execution surfaces—not independent schedulers.

### Planes

| Plane | Responsibility |
|---|---|
| Voice & intent | Push-to-talk / wake action, speech recognition, intent extraction, conversation state |
| Control plane | GoalContract, Task DAG, permissions, policy, budget, leases, stop, approvals |
| Context | Private Vault, project memory, lyrics, source links, rights data, model context compiler |
| Local media | DAW, VST/AU plugins, audio routing, OBS, camera capture, file watcher |
| Creator pipeline | Audio analysis, rhyme coach, arrangement, stems, video, subtitles, localization |
| Music access | Authorized catalog and playlist connectors, own files, licensed libraries |
| AI capability router | ASR, TTS, LLM, audio generation, image/video, code, search, transcription |
| GPU/inference | Model residency, parallelism, queues, KV cache, benchmarking, admission control |
| Evaluation | Audio/video quality checks, code tests, rights checks, metadata validation |
| Distribution | Draft exports, platform connectors, publication receipts, analytics |
| Git production ledger | Source changes, manifests, creative versions, approvals, reproducibility |

## 3. Voice-first recording and live freestyle

### 3.1 Keep the live audio path local

Recommended signal path:

`Microphone → Audio interface → DAW / local DSP → Headphones`

The live path must not wait for a remote LLM or cloud video model. Use local audio processing for:

- pitch correction / Auto-Tune-style tuning;
- EQ, compression, de-essing, gating and noise reduction;
- latency-safe monitoring;
- beat and metronome playback;
- dry and processed recording on separate tracks;
- markers, loop recording and take comping.

The assistant operates on a separate control/coach bus. During a take, its speech output is muted by default. Suggestions can appear as unobtrusive text or be spoken between takes, during a deliberate pause, or when the user explicitly asks.

### 3.2 Freestyle / rhyme coach

Build a coach that supports:

- live or near-live speech-to-text with timestamps;
- phonetic rhyme candidates, multisyllabic rhyme, slant rhyme and internal rhyme;
- syllable count, stress pattern, bar boundary and cadence hints;
- BPM / beat-grid alignment;
- repeated-word detection and vocabulary alternatives;
- hook and verse structure;
- language-aware Russian / English / Spanish rhyme lookup;
- optional translation and localization while preserving meaning, meter and cultural context;
- take comparison and user-rated suggestions.

The coach must not overwrite the artist's words. It should show alternatives, preserve the original line, and mark generated suggestions as suggestions. Do not copy protected lyrics or imitate a living artist's voice without authorization. Use a user's own voice only for a clearly authorized voice model and an explicit consent/rights record.

### 3.3 Session modes

- **RECORD:** audio capture and local DSP; no assistant TTS.
- **FREESTYLE:** record plus non-interruptive transcription and rhyme suggestions.
- **REVIEW:** transcript, markers, take comparison, arrangement notes.
- **PRODUCE:** generate or edit permitted stems, beats, backing parts and effects.
- **VIDEO:** capture cameras/OBS and create a synchronized edit from authorized source audio.
- **BATCH:** transcribe, localize, subtitle, render, QA and package approved assets.

Every recording mode requires a visible armed/recording indicator, an explicit start, and a clear stop. No hidden or unattended recording.

## 4. Rights-aware music and long-form listening

### 4.1 Do not confuse metadata access with playback rights

The app can provide long-form listening only from an authorized playback source:

1. User-owned local audio.
2. Public-domain or properly licensed tracks with terms that allow the intended use.
3. Artist/label-provided streams under an explicit agreement.
4. An official music service SDK where the user has the required subscription and authorizes playback.

There is no legitimate universal trick that converts a short preview into unlimited free full-track access. A creator's paid subscription or licensed catalog access cannot be silently repackaged as a free streaming service.

### 4.2 Provider separation

**Apple MusicKit:** a candidate for authorized full-catalog playback inside the app when the user authorizes the app and has a valid Apple Music subscription. Without valid user authorization/subscription, playback is limited to previews where supported.

**Spotify:** treat as a separate discovery / metadata / hand-off integration unless written permission and a policy-compliant use case are established. Current Spotify Developer Policy prohibits an AI agent/assistant that controls Spotify by voice; it also restricts AI ingestion of Spotify content, synchronization of recordings with visuals, and mixing/remixing Spotify content. Do not build a voice-controlled Spotify player or route Spotify streams into the remix/video engine.

**YouTube:** use official API capabilities for permitted metadata and creator workflows. Do not download, cache, or extract audiovisual content through the API absent written authorization. Use licensed/owned source assets for editing and video generation.

Before launch, check current provider policy, app review requirements, catalog territory, user subscription status, commercial use, attribution, and data retention.

### 4.3 Music Taste Graph

Store only allowed fields and sources:

- artist / release / track identifiers and permitted metadata;
- genre, language, mood, tempo/key where lawfully obtained;
- user-created playlists and explicit likes/dislikes;
- user feedback and manually curated artist links;
- source, timestamp, territory and permission provenance.

Use the graph for discovery, recommendations, playlist assembly and cross-language discovery. Do not use restricted platform content for model training, content analysis, stream extraction or unauthorized listener profiling.

### 4.4 Rights Registry

Every source asset must have a machine-readable record:

- `asset_id`, SHA-256, source URI and owner;
- performer, songwriter, master owner and publisher where known;
- license / contract reference and evidence location;
- permitted territory, audience, platform and term;
- personal vs commercial use;
- derivative / remix / sampling permission;
- synchronization permission for video;
- voice / likeness consent where applicable;
- attribution text and takedown / expiry state.

Missing rights = no remix, no sync, no monetized publication. Keep the original source immutable and create a derived asset with a complete lineage record.

## 5. Industrial Git Remix system

Git should version the **recipe and provenance**, not act as the primary storage for every raw WAV, multitrack session or 4K video.

### 5.1 Repository model

- **Git:** code, schemas, project manifests, prompt templates, arrangement notes, automation graphs, rights metadata, evaluation configs, release notes and small text assets.
- **DVC or Git LFS:** versioned references to large audio/video/model/data artifacts. Choose one canonical large-file mechanism per asset class to avoid double tracking.
- **Object storage / local asset vault:** immutable source and output binaries, content-addressed by SHA-256, with access control and retention policy.
- **TaskReceipt:** links Git commit, asset hashes, source rights, model/version, parameters, evaluation, approval and output URIs.

### 5.2 Remix project structure

```text
creator-project/
  project.yaml
  rights/
    asset-registry.yaml
    grants/
  sources/
    source-manifest.json
  lyrics/
    draft.md
    approved.md
    translations/
  audio/
    session.yaml
    stems-manifest.json
    mix-notes.md
  video/
    storyboard.yaml
    shot-list.yaml
    subtitles/
  pipelines/
    transcription.yaml
    rhyme-coach.yaml
    audio-edit.yaml
    video-render.yaml
    localization.yaml
  prompts/
    music-generation/
    visual-generation/
  evaluations/
    audio-qa.json
    video-qa.json
    rights-check.json
  receipts/
    task-receipts/
  releases/
    release-manifest.yaml
```

Large media is stored outside Git and referenced by content hash / DVC pointer / LFS pointer. Never commit secrets, private chat dumps, raw user identity data, unlicensed source media, or wallet keys.

### 5.3 Branch and release model

- `main`: approved project baseline.
- `work/<project>/<task-id>`: isolated task branch.
- `remix/<project>/<variant>`: separate creative derivative.
- `review/<project>/<release-id>`: QA and rights review.
- `release/<project>/<version>`: approved package manifest; no binary overwrites.

One task = one declared ChangeIntent and one owner. Do not let several agents edit the same DAW session or shared file concurrently. Use immutable inputs, separate outputs and a single integration writer.

### 5.4 Reproducibility

Each transformation records:

- source asset hashes and rights grant IDs;
- exact model identifier, model revision, license and runtime;
- code commit / container digest;
- prompt and structured parameters;
- random seed where available;
- sampling, codec, sample rate, frame rate, resolution and render settings;
- parent asset IDs and transformation DAG;
- automated QA results and human approval;
- output checksums and storage locations.

A remix is not reproducible merely because its prompt was saved. Preserve the actual model/runtime version, source hashes and settings.

## 6. AI Video and visual remix engine

Separate three modes:

1. **Offline generation:** text/image/video-to-video jobs that return clips asynchronously.
2. **Near-real-time editing:** live preview with lower-cost effects, motion graphics, captions, scene selection, reactive visuals and overlays.
3. **Real-time generative rendering:** continuous video-to-video transformation with strict latency / frame-rate budgets.

Do not promise that every modern text-to-video model can generate an entire music video live. Many hosted generation APIs return asynchronous clips and charge per generated duration. Real-time visual transformation is a different engineering workload.

### Research candidate: EdenLive

The upstream EdenLive repository describes real-time reference-video rendering at 24 FPS or above and publishes a 5B single-GPU 720p path. However, its verified deployment stack is Linux x86-64 with NVIDIA/CUDA, and the published model components have mixed licenses; the FLUX.2 [klein] component is marked non-commercial / non-production. Treat it as a research candidate, not a ready AMD/ROCm production dependency. Require a license-by-component review, source-frame rights, local hardware benchmark and an alternative renderer.

### Video functions

- lyric video and karaoke-style word highlighting for owned/authorized lyrics;
- beat-synchronized visualizer for original or licensed audio;
- storyboards and shot lists;
- promptable B-roll and scene transitions;
- captions, speaker labels and translation;
- 9:16 / 16:9 / 1:1 reframing and safe-area checks;
- artist-approved avatar/likeness use;
- color, denoise, stabilization and upscale;
- automated QA for black frames, clipping, subtitle timing, loudness and render failures.

Use only source audio/video and likenesses with the required rights. Never treat a Spotify stream or another provider's playback buffer as an input asset for synchronization, remixing or video generation.

## 7. Universal Voice-to-AI Action Broker

The goal is to make the assistant able to initiate many useful AI workflows—not to grant it unrestricted control of the computer, money, identity or publishing accounts.

### 7.1 Action lifecycle

`VOICE / UI → INTENT → GOAL CONTRACT → POLICY CHECK → PLAN → ACTION BROKER → SANDBOX → EVALUATOR → RECEIPT → APPROVAL / COMPLETE`

Every tool has a typed schema, capability label, allowed data classes, resource budget, timeout, idempotency key and rollback behavior.

### 7.2 Permission classes

| Class | Examples | Default behavior |
|---|---|---|
| A0 Read-only | Search Vault, summarize a selected file, inspect a repo, analyze a take | May run within the user's selected scope |
| A1 Reversible local write | Save transcript draft, create project folder, render a temporary preview | Allowed only in a declared workspace |
| A2 Local capture / resource use | Start microphone/camera/OBS, run local model, use GPU | Explicit session arming and visible indicator |
| A3 External publication / account mutation | Publish post/video, send email, create ad campaign, change public Git refs | Human confirmation with exact target and preview |
| A4 High-impact / irreversible | Spend money, provision paid compute, deploy public service, delete data, sign wallet transaction, execute live trade | Separate strong confirmation; some actions remain manual-only |

A voice phrase alone must not approve A3/A4 actions. Confirm the exact object, account, destination, amount and irreversible consequences. Never provide worker agents unrestricted credentials or wallet signing keys.

### 7.3 Useful command examples

- "Start a freestyle session" → arm DAW/OBS after confirmation; show recording indicator.
- "Mark that line" → timestamp marker and draft transcript segment.
- "Find rhymes for this phrase" → rhyme candidates in the current language.
- "Save this hook and create three variants" → preserve original, create separate drafts.
- "Make a lyric video from this approved track" → rights check, storyboard, render draft.
- "Build subtitles in English and Spanish" → create draft translations and QA.
- "Research this plugin/model" → evidence-linked research brief.
- "Create a branch and implement this tool" → isolated worktree, tests and PR draft.
- "Prepare a campaign" → campaign draft only; no spend or publication.
- "Run a GPU benchmark" → only when a specific hardware manifest and owner-approved budget are active.

## 8. Multi-chip inference and high-stakes optimization lane

This lane belongs to Miniature Inference, not to the DAW's live audio callback.

### 8.1 Workload classes

- **Realtime audio:** local DSP and buffer-safe code; no remote LLM dependency.
- **Interactive creator:** short ASR, rhyme, caption and preview tasks; low-latency queue.
- **Batch media:** audio/video generation and render; throughput-oriented queue.
- **Coding / research:** longer context, test/evaluation and code-agent tasks.
- **High-stakes:** actions affecting money, rights, public accounts, private data, deployments or chain state; stricter evaluator and approval.

### 8.2 Parallel-chip resource scheduler

For each job, record:

- accelerator SKU, count, memory size and interconnect topology;
- model architecture, quantization and per-rank memory estimate;
- TP / PP / expert-parallel layout and required collectives;
- KV cache reservation, block size, dtype and eviction policy;
- prefill / decode profile and expected concurrency;
- CPU DRAM, pinned-memory and NVMe capacity;
- model load / warm-up time and replica residency;
- queue priority, latency SLO, budget, timeout and teardown;
- benchmark dataset, evaluator and fallback route.

Four MI300X cards must be treated as a **four-rank parallel topology**, not as one flat, universally shared 768 GB memory pool. TP4 is only useful when model sharding, collective communication, host topology, runtime kernels and the model's memory profile support it. Audio monitoring remains independent from the multi-GPU serving queue.

### 8.3 Optimization research backlog

Investigate, measure and accept only when task quality is preserved:

1. KV cache tiering: HBM → pinned DRAM → NVMe, with workload-aware placement.
2. Prefix/radix cache reuse and multi-turn context reuse.
3. FP8 / lower-bit KV cache where quality and kernel support are demonstrated.
4. Chunked prefill and continuous batching.
5. Prefill/decode disaggregation where network/host topology justifies it.
6. Speculative decoding and measured acceptance length, not assumed speed-up.
7. MoE expert parallelism and topology-aware all-to-all.
8. Kernel fusion, attention/MoE kernel selection and graph capture.
9. Model residency, warm pools and multi-model GPU partitioning.
10. Adaptive admission control, queue isolation and backpressure.
11. CPU/pinned-memory offload with explicit NUMA placement and bandwidth tests.
12. Cache eviction based on measured reuse frequency (LFU as a candidate, not a universal rule).
13. Fault recovery, deterministic receipts, canary rollout and fallback.
14. Cost per accepted task, TTFT, ITL, quality and failure rate as the optimization score.

Do not optimize only raw tokens/second. The target is independently verified useful output per unit of cost and time.

## 9. Core functions to build first

| Priority | Function | Why it comes first | GPU need |
|---|---|---|---|
| P0 | Voice session controller + visible recording state | Unlocks hands-free workflow while protecting capture privacy | None |
| P0 | Local DAW / DSP bridge | Essential low-latency recording and monitoring | None |
| P0 | Project manifest + asset hashes + rights registry | Prevents loss, confusion and unauthorized remixing | None |
| P0 | Take capture, markers and transcript pipeline | Turns improvisation into searchable assets | CPU/local ASR |
| P1 | Rhyme / cadence / multilingual coach | Immediate creator value; can be async between bars | Small/local or API |
| P1 | Git-managed remix DAG + TaskReceipt | Reproducible, reviewable creative production | None |
| P1 | Subtitle / localization / short-form clip factory | Converts one approved source into multiple deliverables | Optional |
| P1 | Voice action broker with typed tool permissions | Makes the whole app extensible beyond music | None |
| P2 | Rights-cleared music discovery and playlist hand-off | Supports long-form listening without unauthorized stream extraction | None |
| P2 | Original music and authorized stem generation | Enables creation instead of copying catalog recordings | Model-dependent |
| P2 | Batch AI video and visualizer pipeline | High-value before attempting live generative video | API or local GPU |
| P3 | Real-time video-to-video renderer | Technically ambitious; hardware and license constraints | High GPU |
| P3 | Multi-GPU adaptive inference scheduler | Scales coding/research/creator workloads | Approved accelerator cluster |
| P3 | Ads / public publishing automation | External side effects require platform approval and humans | None |

## 10. Proposed delivery waves

- **W3-A — Creator Booth foundation:** DAW/OBS launch profiles, visible capture state, hotkeys, project templates, take markers, dry/wet tracks, local ASR.
- **W3-B — Freestyle Coach:** timestamped transcript, phonetic rhyme service, syllables/cadence, multilingual alternatives, between-take TTS.
- **W3-C — Industrial Remix Ledger:** project schema, asset hashes, rights grants, transformation DAG, DVC/LFS decision, TaskReceipt.
- **W3-D — Creator Batch Factory:** clip selection, captions, translation drafts, audio/video QA, exports.
- **W3-E — Voice Action Broker:** capability registry, policy checks, read-only and reversible tools, sandboxed execution.
- **W3-F — Licensed playback discovery:** MusicKit evaluation, local library, public-domain/CC/artist-authorized streams; Spotify only within its current policy.
- **W3-G — Original music engine:** local/hosted generation experiments using correctly licensed models and user-owned inputs.
- **W3-H — Video generation:** offline and near-real-time first; real-time candidate bench only after hardware/license review.
- **W3-I — Multi-chip inference:** versioned TP/EP/PP manifest, reproducible benchmark, cache tiering and quality evaluator.
- **W3-J — Publication and monetization:** platform audit, rights evidence, human approval, spend caps and analytics.

## 11. Acceptance criteria

A first useful end-to-end demo is complete only when:

1. A user starts a session by a deliberate command and sees an active recording indicator.
2. A take is captured locally with dry/wet tracks and a reproducible project manifest.
3. A timestamped transcript and rhyme suggestions are created without interrupting monitoring.
4. The user can select a suggestion and preserve the original lyric unchanged.
5. The project saves immutable source hashes and rights status.
6. A separate branch produces one authorized clip/lyric-video draft.
7. Audio/video QA and rights checks generate a TaskReceipt.
8. No public post, ad spend, paid GPU, live trade or external account mutation occurs without explicit approval.

## 12. Safety, privacy and legal gates

- No hidden capture or recording. No importing cookies/session stores, private third-party messages or secrets.
- No unauthorized artist voice cloning, likeness synthesis, copyrighted lyric reproduction, stem extraction or derivative remix.
- No full-track playback assembled from preview fragments or scraped streams.
- No platform quota circumvention, fake streams, fake engagement or unapproved posting.
- No public release until source licenses and model/component licenses have been checked for the target territory and use.
- Private histories, health data, credentials and wallet keys never enter the public repository.
- No unrestricted agent access to the filesystem, shell, publishing accounts, payments, production deployment or wallet keys.
- Independent evaluation and human approval remain mandatory for high-impact actions.

## 13. Current freeze

This proposal does not unfreeze Miniature Inference or authorize implementation. The current repository execution profile remains:

- `REPOSITORY_STATE=FROZEN`
- `DISPATCH_ENABLED=false`
- workers = 0
- inference requests = 0
- spend = $0
- paid APIs = off
- GPU launch = off
- public publishing = off
- wallet signing / live financial execution = off

Activation requires a new owner-approved versioned GoalContract and execution manifest. This pull request is documentation only and must remain Draft until reviewed.

## 14. Research references checked 2026-12-21

- Spotify Developer Policy: https://developer.spotify.com/business/documentation/policy
- Spotify Developer Terms: https://developer.spotify.com/business/documentation/terms
- Apple MusicKit: https://developer.apple.com/musickit/
- Apple MusicKit JS user authorization: https://js-cdn.music.apple.com/musickit/v3/docs/iframe.html?id=user-authorization--page
- YouTube API Services Developer Policies: https://developers.google.com/youtube/terms/developer-policies/
- YouTube creator control over third-party AI training: https://support.google.com/youtube/answer/15509945
- EdenLive source repository, benchmarks and per-component licensing: https://github.com/VAST-AI-Research/EdenLive
- Magenta RealTime 2: https://magenta.tensorflow.org/magenta-realtime-2
- OpenAI Realtime API guide: https://developers.openai.com/api/docs/guides/realtime-conversations
- Gemini Live API overview: https://docs.cloud.google.com/gemini/platform/models/live-api
- DVC user guide: https://doc.dvc.org/user-guide
- DVC remote storage: https://doc.dvc.org/user-guide/data-management/remote-storage
- Git LFS: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage

## Final principle

Krypton should feel like one continuous creative and automation workspace, but its internals must remain modular: local audio for performance, rights-aware media pipelines for remixes, authorized catalog playback for listening, a permissioned action broker for automation, and a separately scheduled multi-GPU inference plane for expensive models. Capture the user's ideas quickly; preserve originals; automate reversible work; and put a clear human gate in front of external, financial, legal or irreversible actions.
