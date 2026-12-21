# Krypton — Mobile Command Center, публичные сайты, музыка, реклама и AI swarm (RU)

> Дата: 21 декабря 2026 года. Статус: концепция и план MVP, не реализованная функция.
> База: portfolio branch docs/unified-side-project-blocker-review-2026-12-21 / PR #131.
> Связанные документы: PR #136 handoff, PR #137 Persistent Agent Factory, PR #138 DeepSeek/Gemini/Codex/AMD/Voice.
> Режим: documentation-only. Не запускать PC actions, запись, GPU, платную рекламу, публикацию, wallet actions или mainnet execution без явного пользовательского действия/approval.

---

## 1. Product vision

**Krypton Mobile Command Center** — шесть старых Android-телефонов как шесть лёгких мобильных пультов управления одной центральной AMD/ROCm machine и набором публичных media/content sites.

Цель:
- управлять coding/inference jobs на AMD MI300X;
- запускать/останавливать PC recording через OBS;
- видеть состояние голосового ввода, транскрипции и TTS;
- просматривать generated music/video/ad drafts;
- управлять контент-календарём и публикационными очередями;
- мониторить Web3 research/security/flashloan simulations;
- подтверждать рискованные действия;
- быстро остановить агентов и media jobs.

**Android телефоны — control surfaces, а не бесплатный GPU-кластер.** Не рассчитывать, что шесть старых телефонов объединят свою RAM/CPU и ускорят MI300X inference. Тяжёлые модели запускаются на AMD/cloud GPU или API; мобильные PWA получают metadata, preview, status и отправляют контролируемые команды.

## 2. Схема компонентов

Android phones (Chrome/PWA)  
→ private authenticated Krypton Mobile Console  
→ Miniature Inference Control Plane  
→ Desktop Companion / OBS / Voice / Browser Bridge / AMD node  
→ Agent runtimes (DeepSeek Harness, Hermes, Cloudroom adapters)  
→ Creator Studio / Web3 Factory / Library  
→ Public sites and approved publishing APIs.

Публичные сайты не должны напрямую иметь доступ к:
- AMD node admin endpoints;
- OBS websocket;
- local shell;
- Chrome debugging port;
- model provider API keys;
- GitHub write credentials;
- private user vault;
- wallet signing keys.

Публичная витрина и приватный management plane — разные origins, authentication, cookies, roles and network policies.

---

## 3. Шесть Android-пультов

Все шесть устройств открывают одну installable PWA. UI подстраивается по роли устройства, а состояние хранится на сервере. Телефоны могут быть закреплены на зарядке как операторские панели, но должны иметь понятный screen timeout, battery/thermal monitoring и remote revoke.

| Телефон | Экран/роль | Действия |
|---|---|---|
| Phone 1 — Command | Overview | Agent queue, GPU utilization, cost, jobs, approve/reject, emergency STOP |
| Phone 2 — PC Studio | Capture/OBS | Start/Pause/Stop recording, scenes, camera/mic selection, upload status |
| Phone 3 — Voice Console | Audio | Push-to-talk/record thought, transcript draft, Send, mute TTS, music volume |
| Phone 4 — Music Studio | Music | Track library, rights/provenance, waveform, stems, versions, preview |
| Phone 5 — Ads & Media | Campaigns | Ad scripts, render previews, approval, content calendar, performance summaries |
| Phone 6 — Web3 / QA | Read-only research | Contract reports, test results, simulation summaries, alerts, risk review |

Любое устройство может открыть любой экран после авторизации; role presets — это быстрые рабочие layouts, не отдельные права. Permissions всё равно проверяются на server/control-plane.

### Android design constraints

- Лёгкая PWA, не исполняющая модели и сборки на мобильном телефоне.
- Работает через HTTPS и responsive layout.
- Крупные кнопки, читаемая карта задач и низкий расход памяти.
- IndexedDB только для небольших офлайн-настроек/очереди; большие записи сразу идут в remote object storage.
- Service worker для cache/offline shell, но не для гарантированного длительного background execution.
- Не полагаться на то, что Chrome будет непрерывно держать камеру, микрофон, WebSocket или screen capture при сворачивании приложения/блокировке телефона.
- Для камеры/микрофона — явное разрешение и понятная индикация.
- Критичные команды повторно подтверждаются, особенно публикация, платеж, удаление, deployment, wallet operation.

PWA installability: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable

---

## 4. Безопасное удалённое управление AMD PC

### 4.1 Командный маршрут

Phone PWA → HTTPS API → Auth + RBAC + policy check → Miniature Inference → Desktop Companion → narrowly scoped tool adapter.

Не давать JavaScript в публичной веб-странице прямое соединение с OBS websocket или произвольным shell. Desktop Companion принимает только schema-validated commands от доверенного control plane.

### 4.2 Инструменты

- OBS Studio для записи экрана/окон/камеры/аудио.
- OBS WebSocket (встроен с OBS 28+) для start/stop/scene switching/status.
- Desktop Companion для локального управления OBS, файловыми операциями и разрешёнными PC actions.
- Rust/Tauri кандидат для cross-platform companion.
- Chrome Native Messaging как контролируемый bridge от extension к local companion.
- Playwright isolated browser profile для разрешённых browser automations.
- Miniature Inference как единственный scheduler, budget owner и approval authority.

OBS remote-control docs:
- https://obsproject.com/kb/remote-control-guide
- https://github.com/obsproject/obs-websocket

OBS WebSocket обязательно защищать authentication password; не публиковать endpoint в интернете. Доступ извне — только через собственный private network/tunnel и ограниченные устройства.

### 4.3 Доступ из отеля / Риги / поездок

Рекомендуемая схема:
Android/PC → Tailscale/WireGuard private tunnel → собственный authorized endpoint → Krypton API → локальный AMD/OBS control agent.

- Каждый телефон регистрируется как отдельное доверенное устройство.
- MFA/device approval, revoke при потере.
- Не открывать AMD admin/OBS/API ports на публичный интернет.
- Hotel Wi-Fi используется как обычный доступ к интернету, а не как proxy pool.
- Собственный Dubai VPS/exit node допустим для защищённого удалённого доступа, но не подменяет фактическое местонахождение/налоговое резидентство и не используется для обхода сервисных ограничений.
- Tailscale на Android позволяет использовать exit nodes; телефон как постоянно работающий subnet router может существенно расходовать батарею, поэтому лучше не делать его основным gateway.
- На публичном Wi-Fi не разрешать ненужный LAN access.

Sources:
- https://tailscale.com/docs/features/exit-nodes?tab=android
- https://tailscale.com/docs/features/subnet-routers/how-to/setup?tab=android

---

## 5. Public websites: content distribution vs private operations

Создать публичный media/content hub и отдельный private command center.

### 5.1 Рекомендуемая структура доменов

| Origin (пример) | Публичный продукт |
|---|---|
| krypton.<domain> | Главная витрина, value proposition, pricing, changelog, early access |
| studio.krypton.<domain> | Video, music, creator services и demo gallery |
| music.krypton.<domain> | English-language Russian music discovery, artist profiles, licensed releases |
| web3.krypton.<domain> | Web3 development, smart-contract security, technical reports |
| developers.krypton.<domain> | API docs, plugin/recipe marketplace, SDK examples |
| media.krypton.<domain> | Public clips, tutorials, research explainers, campaign assets |
| status.krypton.<domain> | Public service status and incident history |
| app.krypton.<domain> | Private authenticated dashboard, NOT a public CMS |

Subdomains являются примером, не утверждёнными адресами. Сначала можно реализовать единый website с отдельными секциями; разделять на независимые сайты только если это помогает SEO, брендам или операционной аналитике.

### 5.2 Public content types

- Product pages и honest feature documentation.
- Demo videos и tutorials.
- Release notes и technical explainers.
- AI coding examples с репозиториями и тестами.
- Web3 security educational reports.
- Artist/music pages с правами и credits.
- English translations/adaptations только при наличии соответствующих прав.
- Ads creatives и landing page variations.
- Case studies с разрешением клиента и anonymization.
- Research articles с источниками, датой и human editorial review.

### 5.3 Admin boundary

Public site может показывать preview или публиковать заранее одобренные assets. Он не должен запускать произвольный shell code или управлять AMD/OBS напрямую. Для private console — отдельная authentication, RBAC, CSRF/origin protection, signed action requests, audit trail и STOP.

---

## 6. English-language Russian music initiative

Цель формулируется как **представление русскоязычных артистов и музыки англоязычной аудитории**, а не автоматическое присвоение чужого каталога.

### 6.1 Artist onboarding and rights registry

Для каждого артиста/релиза:
- artist identity and contact;
- songwriter/composer/lyricist credits;
- master recording owner/label;
- publishing rights and territories;
- distribution rights;
- synchronization rights for video/ads;
- remix/cover/derivative permissions;
- translation/adaptation permission;
- voice/image/likeness consent;
- AI-generated components and disclosure requirements;
- release dates, territories, takedown/contact process.

Не переводить/адаптировать защищённые lyrics, не генерировать cover/voice imitation и не загружать чужой master в AI audio workflow без соответствующего разрешения. YouTube поясняет, что translation является derivative work и права правообладателя распространяются на производные произведения:
https://support.google.com/youtube/answer/2797466

### 6.2 Music Localization Factory

Для каждого разрешённого трека автоматизировать:
1. Ingest master/stems + metadata + rights evidence.
2. Transcription/lyrics ingest only where authorized.
3. English translation/adaptation draft.
4. Human approval by rights holder/artist/editor.
5. Native-level English localization (bio, artist story, song description, captions, subtitles).
6. Optional approved English-language vocal version.
7. Artwork and short-form video assets.
8. Metadata/credits/localized release package.
9. QA: lyric rights, master rights, credits, audio quality, explicit content, AI disclosures.
10. Distribution handoff to chosen licensed distributor/label; actual release only after approval.

### 6.3 Content outputs per song

- English artist intro (15–30 sec).
- Track story / meaning explainer.
- Subtitled performance clip.
- Vertical teaser 9:16.
- Full music video or visualizer.
- Short interview / voiceover.
- Lyrics explanation where permission exists.
- Album/EP landing page.
- EPK (Electronic Press Kit).
- Press release and media pitch.
- Ad creative versions.
- Creator/influencer brief (with rights and paid partnership disclosure).
- English-language playlist pitch package.

### 6.4 AI music transparency

YouTube asks music partners to disclose Gen AI use in content metadata through DDEX ERN 4.3.2+ or CSV delivery where applicable; Studio uploads can disclose in video attributes. Partners can indicate fully/partly/no Gen AI. Verify the then-current YouTube and distributor policies for every release.

Source:
https://support.google.com/youtube/answer/17124251?hl=en

---

## 7. Automated advertising studio

### 7.1 Campaign pipeline

Brief → audience and channel plan → rights/claims check → script variants → storyboard → voice/visual production → edit/render → subtitle/localization → QA → human approval → scheduled/published campaign → performance ingestion → experiment report.

Agent roles:
- Marketing Researcher: factual market/source research.
- Brand Strategist: positioning and audience.
- Scriptwriter: hooks, scripts and CTAs.
- Localization Editor: English/Russian adaptation.
- Rights/Claims Checker: claims, asset rights and disclosures.
- Video Editor: composition and render.
- Voice/Audio Worker: authorized voiceover, music mix and captions.
- QA/Evaluator: factual accuracy, audio/video, brand and policy check.
- Campaign Analyst: campaign metrics and cohort learning.
- Publisher: uploads only after human approval.

### 7.2 First ad pack

Create three small campaigns to validate the product:
1. **Krypton One Click Context** — browser memory and conversation search.
2. **Krypton Creator Studio** — PC recording to transcripts, clips and English localization.
3. **Krypton AI Coding / Web3 Security** — reusable code recipes, isolated agents, test/evidence and safe Web3 research.

Each campaign:
- 1 main demo video (30–60 sec);
- 3 hook/intro variants;
- 2 CTA variants;
- 9:16 and 16:9 edit;
- captions in English and Russian;
- 1 screenshot carousel;
- landing page;
- UTM links;
- tracked approval and publish status.

Advertising budget is not automatically spent. The agent can prepare campaign drafts, creatives and tracking; a person approves audience, spend cap, dates and publishing.

### 7.3 Advertising claims policy

Avoid "infinite AI memory", "unlimited free GPU", "guaranteed flashloan profit", "unhackable", "trillion tokens/hour" or "fully autonomous everything" unless genuinely evidenced. Public content must label planned features as planned, not launched.

---

## 8. AI swarm: sensible roles and parallelism

A first production-like workflow can use 8–10 **logical roles**, not necessarily 8–10 simultaneously running agents.

### Shared orchestration
Miniature Inference:
- task authority and DAG;
- event ledger;
- scheduler;
- model router;
- usage/budget governor;
- permission policy;
- independent evaluator;
- integration writer;
- emergency STOP.

### Creator/music/ad swarm
1. Researcher.
2. Rights/metadata analyst.
3. Creative director.
4. English localization editor.
5. Script/copy agent.
6. Audio/music worker.
7. Video edit/render worker.
8. QA/evidence evaluator.
9. Campaign analyst.
10. Human approver/publisher.

Parallelize only independent tasks (e.g. metadata research and first script draft). Translation, publishing, licensing and release require rights-aware sequential gates.

### Web3 swarm
- Contract reader/researcher.
- Static analyzer.
- Test/fuzzing worker.
- Fork simulation worker.
- Independent reviewer.
- Report/PR writer.

Only read-only, local/testnet and paper/shadow operations in initial release. No custody, client funds, automated mainnet execution or signing key access.

---

## 9. Interactive user interface

PWA should provide:
- Device selector and online/last-seen state.
- Role layout presets for the six phones.
- Agent queue with state, runtime, model and budget.
- Start/Pause/Stop PC recording.
- Audio input/output device and mute controls.
- Voice transcript draft and explicit Send.
- Music player controls separate from assistant TTS.
- GPU metrics (telemetry only; admin actions gated).
- Render queue and media preview.
- Rights status on every music asset.
- Ad campaign drafts, spend caps and approvals.
- Web3 simulation reports and read-only alerts.
- Audit log and STOP button.

For voice:
- Do not interrupt the user during RECORDING.
- Transcript is a draft until explicit Send.
- Music and assistant TTS are separate audio buses.
- A quiet/mute state must remain available.
- Do not assume the user has finished based on a short pause.

For phone cameras:
- Explicit start, visible camera indicator and selected target.
- Each stream has user consent and purpose.
- Do not record other people covertly.
- Prefer local/short-lived streams and only persist the clip after user request.

---

## 10. MVP build order

### P0 — Mobile console foundation
- [ ] Installable responsive PWA.
- [ ] Six device registration and revocation.
- [ ] Authentication/MFA and roles.
- [ ] Private network access from Android to own PC/server.
- [ ] Read-only health/status view.
- [ ] Global STOP.

### P1 — AMD/PC control
- [ ] Desktop Companion receives bounded commands.
- [ ] OBS discovery and authenticated WebSocket.
- [ ] Recording start/stop and status.
- [ ] Safe upload to Universal Library.
- [ ] MI300X job queue/health metrics display.
- [ ] No public admin ports.

### P2 — Voice/audio
- [ ] Record Thought mode.
- [ ] Transcript draft, edit and Send.
- [ ] Independent mic, system audio, music and TTS controls.
- [ ] No TTS during user recording.
- [ ] Visible camera/mic consent indicators.

### P3 — Creator and English music
- [ ] Artist/rights registry.
- [ ] Music metadata and localization workflow.
- [ ] Rights-approved source assets.
- [ ] First three ad campaign packs.
- [ ] Preview, QA, approval and scheduled publishing connectors.

### P4 — Web3 and advanced swarm
- [ ] Read-only research.
- [ ] Contract security testing.
- [ ] Testnet/fork simulations.
- [ ] Independent evidence reports.
- [ ] No mainnet/customer-fund automation.

### P5 — Commercial public sites
- [ ] Krypton homepage and feature pages.
- [ ] Studio/Music and Web3 pages.
- [ ] Developer documentation/app catalog.
- [ ] Content library and SEO metadata.
- [ ] Analytics/UTM and conversion events.
- [ ] Honest public roadmap/status.

---

## 11. Acceptance criteria

Mobile control:
- all six devices can authenticate separately;
- revoked phone cannot send commands;
- no direct public connection to OBS/admin shell;
- offline PWA state cannot replay stale dangerous commands;
- STOP interrupts queued/active tasks under the defined contract.

PC capture:
- user-visible recording status;
- OBS authentication enabled;
- successful stop/finalize/hash/upload;
- media artifact visible in Library;
- no duplicate upload after retry.

Voice:
- no assistant TTS during user recording;
- no automatic send without explicit completion;
- music can play with assistant muted;
- transcript can be corrected before execution.

Music:
- rights/permission evidence present before translation, cover, remix, sync or distribution;
- credits and contributors traceable;
- AI use disclosures completed where required.

Ads:
- draft creative and claims check completed;
- human approved spend cap and target audience;
- campaign results traceable to approved assets.

Web3:
- every initial action read-only or testnet/fork;
- reproducible transaction simulation and evidence;
- no key custody or automatic customer transaction.

---

## 12. Public source references

- OBS remote control and WebSocket authentication: https://obsproject.com/kb/remote-control-guide
- OBS WebSocket GitHub: https://github.com/obsproject/obs-websocket
- Tailscale Android exit nodes: https://tailscale.com/docs/features/exit-nodes?tab=android
- Tailscale Android subnet router note (battery): https://tailscale.com/docs/features/subnet-routers/how-to/setup?tab=android
- PWA installation: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable
- YouTube music Gen AI disclosure: https://support.google.com/youtube/answer/17124251?hl=en
- YouTube copyright / derivative works: https://support.google.com/youtube/answer/2797466
- Current vLLM DeepSeek V4.1 Flash recipe (MI300X marked verified; recheck exact version/flags and image before deployment): https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml

---

## 13. Final product thesis

**Six Android phones are six views into one secure operating system, not six compute nodes.**

Krypton Mobile Command Center controls the AMD machine through a private authenticated API. Public content sites display videos, music, ads, tutorials, Web3 reports and product pages. Miniature Inference orchestrates bounded agents. Rights-aware Creator Studio localizes Russian music for English-speaking audiences, prepares ads and media drafts, and publishes only after approval. The same agent infrastructure supports coding, PC recording and read-only Web3 research.
