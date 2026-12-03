# Krypton Media Engine — параллельные desktop-сессии и AI video generation

**Дата:** 2026-12-02  
**Статус:** PRODUCT / IMPLEMENTATION CONTRACT / NOT_LIVE  
**GitHub issue:** https://github.com/BobIvans/miniature-infrence/issues/23  
**Владелец:** Miniature Inference — existing AgentScheduler, task DAG, workers, budget/evaluator and usage/cost ledger.  
**Потребители:** VS Code / Antigravity desktop shell and Laya creator workspace.

## 1. Product result

Пользователь открывает в VS Code / Antigravity панель Krypton Media и говорит по-русски: «запиши разрешённые сессии агентов, собери короткий ролик, добавь английские субтитры и озвучку». Система должна:

1. показать, какие конкретно окна/браузерные сессии/agent worktrees выбраны;
2. запросить отдельное разрешение на каждую сессию и тип аудио;
3. записать отдельные артефакты с ID, временными метками и SHA-256;
4. создать timeline из выбранных фрагментов;
5. транскрибировать речь, создать перевод и субтитры;
6. сгенерировать дополнительные сцены/B-roll только через разрешённый video model backend;
7. сделать детерминированный монтаж и показать preview;
8. сохранить финальный MP4 и provenance manifest; публикация/отправка всегда требует отдельного подтверждения.

**Видеогенератор не является screen recorder.** Съёмка реальных окон и AI-синтез новых кадров идут разными контурами.

## 2. Recommended engine composition

### 2.1 Capture and timeline

- OBS Studio — локальный capture/compositing engine; source types include window/display/audio; Scenes and Sources let the user compose selected windows; multi-track recording separates audio for editing.
- OBS WebSocket — локальный control adapter for scenes, sources and recording state. It is included in OBS Studio 28+; require password authentication and bind only to loopback by default.
- Playwright video/trace — отдельный вариант для browser-agent sessions where the agent owns the browser context; preserve trace, URL allowlist, task_id and output artifact separately.
- FFmpeg — deterministic assembly: concat, crop, scale, overlay, timestamp, audio mix, subtitles, remux and encode. Model output is never needed for these simple deterministic transforms.
- A session registry maps task_id → worker_id → declared window/browser context → capture grant → file manifest. Do not try to infer sessions by recording every desktop window.

Two output modes:
- COMPOSITE_STORY: one OBS scene shows selected agent windows as a multi-panel layout.
- PER_SESSION_ASSETS: each owned Playwright browser context is recorded independently; desktop app capture stays in explicit OBS scenes. Stitch later in FFmpeg timeline.

OBS scene capture alone is not claimed to give a separate independent output file for every source. If independent files are needed, use separate owned browser recordings or a tested, isolated capture worker per permitted window. Do not spawn unlimited OBS processes.

### 2.2 Generative video backend

Start with a ComfyUI adapter over the documented local API/workflow queue. The app stores an allowlisted workflow JSON template and submits typed input values, then tracks job ID, state, progress, artifact path and exact usage/cost receipt. ComfyUI stays a separate local process/service; it does not become a second task scheduler.

Initial model choices:
- **Wan 2.2 TI2V-5B** — initial permissive model candidate for text/image-to-video and short visual B-roll. The Wan repository publishes generation code and model family; verify checkpoint-specific licence and dependencies before deployment.
- **LTX-2.5** — candidate for short multi-shot video with synchronized generated audio, video-to-video/control and audio-conditioned workflows. Its current weights are governed by the LTX-2.x Community License, separate from the Apache-2.0 repository code. A legal/licence gate is mandatory before commercial use or availability in every target country.
- Other backends must implement the same contract; API providers are disabled unless an exact price snapshot, retention terms, region, quota and operator spend approval are present.

Workflow types:
- T2V — text → video.
- I2V — image/keyframe → video.
- A2V — user-owned audio → video where the model supports it.
- V2V — licensed user-owned source video → controlled transform.
- BROLL — generate synthetic cutaways that do not masquerade as original screen evidence.
- CAPTION_TRANSLATE — STT + translation + subtitle render; does not need video diffusion.
- SCREEN_TUTORIAL_EDIT — compose real session capture with titles, crop and licensed voice-over; deterministic FFmpeg editing first.

### 2.3 Antigravity / VS Code UI

Panel tabs:
1. Sessions — active permitted sessions, owner, capture state, window label, timer, pause/stop.
2. Storyboard — clips by session/timecode, AI chapter suggestions and human-editable shot list.
3. Generate — workflow/model, prompt, source image/video/audio, duration, resolution, seed, current quote and estimated cost.
4. Timeline — multi-track video, Russian source transcript, English translation, subtitles, user-owned music/audio and generated B-roll.
5. Exports — preview, MP4/MKV, subtitle files, manifest, cost and source-rights report.
6. Evidence — exact prompt, workflow/model/checkpoint hashes, seed, timestamps, capture session IDs, source hashes and reviewer approval.

Voice command does not directly start recording or external publication. It prepares a plan. The user sees the plan and grants capture/start separately.

## 3. Per-session security and recording consent

Capture is OFF by default.

Required CaptureGrant:
- grant_id, user_id, task_id, session_id;
- source_type (BROWSER_CONTEXT, WINDOW, DISPLAY, MIC, APP_AUDIO);
- exact source label/ID and permitted region;
- start_at, expires_at, stop_at;
- recording_indicator=true;
- retention policy, output quota, maximum duration;
- consent scope and confirmation receipt.

Controls:
- visible recording indicator in app and tray; on-screen timer;
- pause, resume, stop, revoke, expiry and global emergency halt;
- separate permission for microphone, desktop/application audio, camera and screen/window;
- block password fields, secret managers, payment/card pages and private windows where detectable; user may exclude additional regions;
- no hidden screen recording, keylogging, browser-history capture, cookie extraction, unrestricted disk indexing or remote camera/microphone activation;
- do not capture another person's session unless they have been clearly notified and the necessary legal basis/consent exists;
- preserve only requested artifacts; raw media retention off by default after accepted export, subject to configurable retention and deletion verification.

No general remote desktop agent or residential proxy is needed for local capture.

## 4. Residential network / proxy policy

No proxy fleet is required for video generation, OBS capture, ComfyUI, subtitle translation or local Git automation.

The application must not:
- create or buy a residential proxy pool using other people's home IP addresses without explicit informed participation and a lawful service contract;
- use proxy rotation to bypass API quotas, account restrictions, geoblocking, rate limits, anti-bot controls or sanctions;
- sell raw IP addresses or route unrelated third-party traffic through participating homes;
- install hidden agents, use other users' bandwidth or capture traffic unrelated to the requested task.

Permitted alternative:
- direct first-party egress to named official model/API endpoints, with TLS, domain allowlists, SSRF/DNS-rebinding protection, rate budgets, provider terms and clear user authentication;
- optional opt-in network diagnostics from the user's own device to fixed first-party measurement endpoints, with the exact metrics and retention disclosed. This is not a proxy product.

## 5. Video and media rights

- Record only selected user-owned/authorized screens and source material.
- Full translations/remixes of music or audiovisual works require user ownership or a suitable licence.
- For unlicensed songs, the workflow may create a short summary or metadata and user-authored commentary; it must not reproduce full translated lyrics or build an unauthorized derivative.
- No voice imitation/voice-cloning of a real artist or third party without documented rights/consent.
- Preserve source asset, licence evidence, attribution, model provenance and generated artifact hashes.
- AI B-roll must be labelled as generated where necessary and must not be presented as documentary evidence of a real task.

## 6. Shared compute and concurrency

All media jobs use the existing Miniature scheduler and its single budget controller:
- one shared queue for coding, STT, translation, image and video jobs;
- per-GPU memory reservation and maximum concurrency from measured benchmark, not model marketing;
- distinct priority lanes and fair-share policy;
- hard output duration, frame count, resolution, max attempts, disk bytes and wall-clock TTL;
- cancel/halt stops queued jobs and terminates active subprocess/provider requests when supported;
- video generation does not starve short coding tasks or voice captioning;
- price or actual usage unknown => paid generation is blocked; no assumption of $0.

The user's Dell Latitude 5400 class laptop (16 GB system RAM, Intel CPU) should be treated as the **desktop UI/capture/editor node**, not assumed capable of running large video diffusion models. Full local generation requires a separately verified GPU and tested ROCm/CUDA stack; hosted inference requires a specific user-approved provider and spend cap. No remote GPU is provisioned by this spec.

## 7. Measurable acceptance tests

1. Capture cannot start without an unexpired session-scoped CaptureGrant.
2. Revoke/stop terminates capture and records an exact final timestamp.
3. Two permitted browser sessions create two isolated artifacts with different session IDs and hashes.
4. Capturing one session does not accidentally expose another session's browser context, files or cookies.
5. OBS WebSocket without authentication or outside loopback is rejected.
6. Prompt injection in a transcript/video frame cannot expand capture scope or request a new permission.
7. Deterministic FFmpeg timeline replay creates identical output for fixed inputs/settings where codec determinism permits; otherwise compare normalized frame/audio checksums and record encoder variance.
8. ComfyUI mock backend replays job states and receipts; unknown price/usage/model licence blocks admission.
9. Model registry requires exact workflow hash, checkpoint hash, weight licence, code licence, runtime and hardware profile.
10. Publish/upload requires a second, destination-specific user approval; generation alone cannot publish.
11. Tests use synthetic media and offline fixtures; no real user recording, paid model call or cloud provisioning.

## 8. Suggested implementation sequence

- V0: MediaSession/CaptureGrant models, local UI mock, manifest and FFmpeg montage from user-supplied test clips.
- V1: local OBS WebSocket adapter, authenticated loopback, explicit window scenes, visible recording indicator, pause/stop and two-session test.
- V2: ComfyUI mock + real local installation handshake; Wan 2.2 TI2V-5B smoke-test only when a compatible GPU is explicitly available.
- V3: LTX-2.5 integration after license and hardware/runtime qualification; text/image/video/audio workflow adapters.
- V4: streaming STT, Russian→English captions, approved voiceover and timecoded transcript; source rights metadata.
- V5: bounded multi-session AI editing, storyboard suggestions, montage assembly, export and evidence bundle.

## 9. Sources checked 2026-12-02

- OBS Studio scenes and sources: https://obsproject.com/kb/obs-studio-overview
- OBS Studio source types: https://obsproject.com/kb/sources-guide
- OBS multi-track audio: https://obsproject.com/kb/multiple-audio-track-recording-guide
- OBS WebSocket (included by default in OBS Studio 28+; password protection): https://github.com/obsproject/obs-websocket
- Wan 2.2 official repository: https://github.com/Wan-Video/Wan2.2
- Wan 2.2 code/model licence: https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt
- LTX-2.5 official repository: https://github.com/Lightricks/LTX-2
- LTX-2.5 license: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- ComfyUI workflow templates (including LTX-2.5 and Wan 2.2): https://github.com/Comfy-Org/workflow_templates

**No OBS session was started, no screen/audio was recorded, no model weights were downloaded, no API/GPU spend was initiated, no proxy was provisioned and no media was published by this specification.**


## 10. Official AMD ComfyUI target and hardware qualification

AMD's ComfyUI-on-ROCm documentation (published 2026-07-24) lists MI300X as supported for ComfyUI 0.18.2 on Linux with ROCm 7.2.0 or 7.1.0, Ubuntu 24.04 or 22.04, Python 3.12 and the documented AMD PyTorch build. AMD recommends its prebuilt Docker image or a pinned source installation.

This supports a concrete deployment plan:
- Dell Latitude 5400: Antigravity/VS Code UI, session control, local OBS/FFmpeg and review.
- Separate Linux MI300X node: pinned ComfyUI ROCm service, reachable only through authenticated private/loopback tunnel.
- Same Miniature task scheduler: admit bounded ComfyUI jobs; no additional orchestrator.
- Video service profile: ComfyUI commit, image digest, ROCm/PyTorch versions, exact model/checkpoint hash, custom-node commits, workflow hash, model licence and output manifest are mandatory in every receipt.

Important limits:
- Official ROCm support for ComfyUI does not prove that every custom node or model workflow works on MI300X.
- Run a Wan 2.2 TI2V-5B smoke test first, then LTX-2.5 only after exact dependency/kernel/licence qualification.
- Do not install the general Windows Radeon ComfyUI build on the assumption that it supports server-class MI300X; follow the exact Linux MI300X recipe.
- Current repository campaign records a single MI300X with a $100 AMD Developer Cloud credit and requires explicit owner approval before any cloud launch. The separate AMD AI Startup Program $10,000 credit opportunity is application-based and is not a GPU entitlement or current campaign budget.

Official AMD installation and compatibility references:
- https://rocm.docs.amd.com/projects/comfyui/en/docs-26.04/install/comfyui-install.html
- https://rocm.docs.amd.com/projects/llmextension/en/docs-26.04/about/compatibility-matrix.html
- https://github.com/Comfy-Org/ComfyUI
