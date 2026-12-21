# Krypton — единый execution blueprint, агрегированная inference-фабрика и PR Waves

> Дата среза: 21 декабря 2026 года (Europe/Riga).
> Статус: DESIGN / DOCUMENTATION ONLY. Это не разрешение на dispatch, GPU launch, paid API, запись, публикацию или финансовые операции.
> Родительский портфель: PR #131, branch docs/unified-side-project-blocker-review-2026-12-21.
> Этот документ агрегирует требования и архитектурные решения PR #130–#139 и последние обсуждения в один будущий execution path.
> Текущий execution freeze из PR #127 сохраняется.

---

## 0. Executive decision

Krypton строится как единая AI-операционная и продуктовая платформа с одним control plane и общими сервисами, а не как набор несвязанных swarm-систем.

**Одна цель → один Task DAG → один event/decision ledger → один scheduler → один model/compute router → изолированные worker runtimes → независимый evaluator → один integration writer → один агрегированный PR на завершённую wave.**

Четыре физических MI300X рассматриваются как один потенциальный 4-GPU узел для проверенной TP4 inference replica. Это не четыре произвольно объединяемых GPU и не плоская общая HBM. Мобильные устройства, аудио, PC recording, playlists, file indexing и social publishing не должны требовать занятости четырёх GPU.

### Главные решения

1. **Miniature Inference** — единственный владелец Goal, Task DAG, scheduling, budget, authorization, event ledger, model routing, evaluator, integration и STOP.
2. **RepoIntel** — канонический индекс кода; второй code graph не создаётся.
3. **Universal Context Vault** — отдельное хранилище пользовательских файлов, разговоров, доказательств, медиа и воспроизводимых recipes; публичный GitHub не является личным Vault.
4. **One Click Context + Desktop Companion + Android PWA** — каналы ввода, захвата выбранного контекста и управления, но не второй control plane.
5. **Inference plane** отделён от agent execution plane и media rendering. У каждого собственный admission control.
6. **4× MI300X TP4** — baseline-кандидат для одной большой DeepSeek V4.1 Flash replica на одном узле. Deployment разрешается только после версии/топологии/benchmark manifest и owner approval.
7. **Creator-to-Business Engine** — первый product workflow: voice/PC → capture → transcript/context → music/video/ad draft → QA → approved publishing → analytics.
8. **Web3, stablecoins, DEX liquidity, flashloans, commerce, health-related services** — отдельные вертикали с собственными security, legal, funds и operational boundaries.
9. **PR aggregation** — маленькие TaskReceipts внутри bounded waves, один integration branch и один финальный reviewable PR на законченный workstream/wave. Не создавать PR на каждую мелочь и не сливать PR автоматически.

---

## 1. Источники и как не потерять прежние решения

| Источник | Содержимое, которое сохраняем |
|---|---|
| PR #127 | FROZEN state, четыре accelerator scope, zero dispatch, owner approval, parked backlog |
| PR #130 | Music Waves: Remix Studio first, discovery feed second, licensed streaming catalogue later |
| PR #131 | Единственный Krypton portfolio и разделение бизнес-направлений |
| PR #132 | Гибридные execution adapters: local containers/worktrees, Cloudroom candidate, CI jobs, managed sandboxes |
| PR #133 | Isolated PR Factory, ChangeIntent, event-driven lifecycle, независимый evaluator, один integrator |
| PR #134 | Adaptive Model Router, capability registry, task profiles, budgets, retry/fallback/circuit breaker, evaluation |
| PR #135 | Business model, pricing, tax, security and commercial boundaries |
| PR #136 | Conversation handoff, cross-chat continuity and source-preserving context |
| PR #137 | Persistent Agent Factory, Recipe Engine, persistent memory layers, IP/network/ads model |
| PR #138 | DeepSeek/Gemini/Codex/AMD, context compilation, MI300X TP4 and voice/PC workflow |
| PR #139 | Six Android PWA control surfaces, private PC control, public sites, Russian music localization and ads |

Не переписывать и не удалять источник, если он содержит полезное решение. Этот blueprint связывает источники и фиксирует выбранные интерфейсы; прежние PR остаются audit trail.

### Разделение статусов

- CONFIRMED — подтверждено кодом, воспроизводимым тестом или согласованным архитектурным решением.
- PROPOSED — выбранный кандидат, который требует прототипа.
- RESEARCH — внешнее утверждение, которое нуждается в обновлении источников.
- PARKED — полезно, но не входит в текущую wave.
- REJECTED — отклонено с явной причиной и ссылкой на альтернативу.
- REPLACED — историческая реализация заменена новой; оригинал сохраняется в истории.

Не превращать «обсуждали» в «реализовано», «upstream recipe verified» в «наш benchmark passed» или «public API exists» в «наш access approved».

---

## 2. Единая целевая архитектура

```mermaid
flowchart TD
  U[Owner: voice / phone / PC / browser] --> UX[Android PWA + Desktop Companion + Chrome Bridge]
  UX --> CP[Miniature Inference: Goal Authority + Task DAG]
  CP --> EV[Event / Decision Ledger + Budget + Policy + STOP]
  CP --> CR[Context Compiler + RepoIntel + Universal Context Vault]
  CP --> MR[Model / Harness / Compute Router]
  MR --> WR[Isolated Worker Runtimes]
  WR --> ART[Immutable Artifacts + Task Receipts]
  ART --> QA[Independent Evaluator]
  QA --> INT[Single Integration Writer]
  INT --> PR[One Aggregated Workstream PR]
  PR --> HUMAN[Human Review / Merge Approval]
  MR --> GPU[4x MI300X TP4 Inference Node]
  WR --> PC[Local CPU / PC / Browser / OBS / DAW]
  WR --> MEDIA[Creator / Music / Video / Ads]
  WR --> WEB3[Web3 Research / Testnet / Fork]
  MEDIA --> PUB[Approved Public Platforms / Own Sites]
  WEB3 --> PUB
```

### Planes and ownership

| Plane | Canonical owner | Responsibility |
|---|---|---|
| Goal/control | Miniature Inference | GoalContract, Task DAG, state transitions, scheduling, STOP |
| Evidence/context | Context Vault + RepoIntel | Search, provenance, source ranges, project/code graph, memory |
| Model/inference | Model Router | Capabilities, eligible providers, route, latency/cost, inference admission |
| Agent execution | Worker adapters | Process/session lifecycle, worktree/container, tool execution |
| PC/device | Desktop Companion | Local approved actions, OBS, DAW, file watcher, device status |
| Media | Creator Studio | Asset rights, audio/video jobs, timeline, exports, versions |
| Distribution | Platform connectors | Approved TikTok/X/YouTube and owned-site publishing |
| Evaluation | Independent evaluator | Tests, security checks, quality, benchmark receipts |
| Integration | One writer | Accepted patches only, conflict resolution, aggregate PR |

No harness (Codex, DeepSeek Harness, Hermes, Cloudroom or future runtime) may own a second task ledger, permission engine, durable memory, scheduler, budget policy or STOP mechanism.

---

## 3. Workloads and product surfaces

### 3.1 Control and personal knowledge

- Six old Android devices become six role-based views of one responsive PWA, not six compute nodes.
- Device registration, MFA, revocation and separate audit identity per device.
- Voice and transcript draft, command inbox, task queue, approval, status, STOP.
- PC companion for selected folders, OBS, DAW, browser bridge and notifications.
- Personal data ingestion into encrypted Universal Context Vault with provenance and access rules.
- Search across chat exports, code, docs, notes, audio transcripts, saved links and generated artifacts.
- Knowledge graph: AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION.
- Preserve raw originals; summaries, decisions, recipes and embeddings are derived artifacts with source pointers.

### 3.2 Voice, headphones, podcast and live music

Audio has a deterministic low-latency local path, independent of LLM inference:

- Mic → audio interface → DAW/plugin chain → headphone monitoring.
- Real-time pitch correction / Auto-Tune, EQ, compressor, noise gate and effects run locally in DAW/plugin DSP.
- Record dry and wet tracks separately; store project, settings, markers and final render.
- OBS handles screen/video/camera recording only after explicit user start and visible indicator.
- Voice AI is a separate command/response bus; it cannot be in the real-time pitch-correction loop.
- Separate mic, system audio, music and assistant TTS buses; independent mute/ducking.
- While RECORDING, assistant TTS is muted; speech remains a draft until explicit Send or a configured, user-approved command.
- Wake-word/push-to-talk command detection must not steal or rewrite the podcast/music recording.
- Headphone monitoring latency is measured end-to-end with the chosen audio interface, sample rate, buffer and plugins. No cloud round-trip for performer monitoring.

Voice state machine:
```text
IDLE → RECORDING → TRANSCRIBING → READY_TO_SEND
     → PROCESSING → RESULT_READY → PLAYBACK
```

### 3.3 Universal PC Data Harvester

The Harvester watches only owner-approved paths and connectors.

Pipeline:
1. File event / explicit import.
2. File type and size validation.
3. SHA-256 hash, size, modified time, source path and import ID.
4. Deduplication and immutable original storage.
5. Safe parser / code parser / metadata extraction / transcription.
6. Classification: public, project-internal, private, confidential, regulated, secret.
7. Entity and topic extraction with evidence ranges.
8. Links to project, task, conversation, run and artifact.
9. Search index / vector index only after policy permits.
10. Backup, retention, deletion request and restore validation.

Exclude by default: browser cookies/session databases, password stores, SSH/API secrets, wallet seed/private keys, tokens and credentials. Do not copy entire app profiles or scrape hidden session state. Secret scanning/redaction must run before indexing or external model routing.

Data classes and egress:
- Public: may use approved public providers.
- Internal: only allowlisted providers and workspaces.
- Private: local/encrypted Vault by default; external model use needs explicit policy.
- Confidential/regulated: deny external routing unless a reviewed legal/security policy explicitly allows a specific provider and region.
- Secrets: never enter prompts, source files, task artifacts or embeddings.

The Vault is private and user-controlled. Public product telemetry and GitHub docs must not include private conversation contents, recordings, personal files or credentials.

### 3.4 Music Taste Graph and own catalogue

Three distinct collections:

1. LICENSED_REAL_MUSIC — catalogue with master, composition, publishing, territory, term and usage rights.
2. ORIGINAL_AI_ASSISTED_MUSIC — original material with contributor, generation, model/tool and rights provenance.
3. AUTHORIZED_REMIXES — remixes/derivatives created only from source material and stems with the appropriate derivative, sync and distribution rights.

Music Taste Graph can derive recommendations from user-provided playlists, saved track identifiers, explicit likes/dislikes, artists, genres, tempo, mood and listening feedback. Import only through official APIs/authorized exports and user consent. Do not scrape platform databases, bypass DRM, or claim to have extracted a hidden recommendation algorithm.

MVP sequence from Music Waves:
- Stage A: Creator Remix Studio using user-owned/licensed tracks or stems.
- Stage B: Opt-in discovery feed / music graph.
- Stage C: Independent catalogue/streaming service after licensing, royalty, rights and distributor model is ready.

Outputs: track metadata, BPM/key/sections, stems where permitted, remix versions, cover art, lyric/caption package, original audio, video visualizer, 9:16 clips and credits.

AI-assisted lyric translation, voice conversion, artist likeness, covers, remixes, synchronization and commercial distribution each require the relevant rights and consent. Track AI disclosures where required by distributor/platform policy.

### 3.5 Creator, TikTok, YouTube, X and Ads

Common content graph:
```text
SOURCE_ASSET
  → RIGHTS_RECORD
  → CREATIVE_BRIEF
  → SCRIPT / STORYBOARD
  → AUDIO / VIDEO EDIT
  → SUBTITLES / LOCALIZATION
  → QA / CLAIMS REVIEW
  → HUMAN APPROVAL
  → PLATFORM_ADAPTER
  → PUBLISH_RECEIPT
  → ANALYTICS
  → NEXT_EXPERIMENT
```

Capabilities:
- Long podcast → transcript → chapters → highlight candidates → clips.
- Music → original visualizer / approved remix → vertical/landscape edits.
- Russian artist → approved English bio, captions, interview localization and promo package.
- One campaign → several hook/CTA/edit variants.
- TikTok/X/YouTube: official authorized connectors, upload preview, publish state, analytics and retry receipts.
- X discovery feed: query available public data using permitted API access; do not promise hidden For You ranking or unrestricted feed extraction.
- X Ads: campaign drafts, creative, audience proposal, UTM, budget proposal and analytics. Spending, audience targeting and live activation require separate human approval and explicit cap.
- TikTok: use official app/API and applicable posting review/permission requirements; Draft/approval is the default until app access is approved.
- Public-site publishing is separated from device/GPU/PC admin origins.

Do not promise virality or automate spam, fake engagement, mass account creation, artificial views or evasion of platform limits. Optimize based on retention, completion, saves, shares, conversion, audience quality and content rights—not raw post count.

### 3.6 SaaS / AI App Factory

- Research problem, demand and competitors.
- Draft product spec, UX, pricing assumptions and risk review.
- Generate code in isolated worktree.
- Run lint, unit, integration, security and accessibility checks.
- Independent evaluator.
- Preview deployment only after an approved bounded environment.
- Human release approval.
- Instrument product usage, retention, support and unit economics.
- Promote a repeatable recipe only after multiple independently accepted replays.

### 3.7 Commerce and services

Separate provider integrations and operations for:
- Dropshipping and supplier/catalogue sync.
- Hotel-room delivery and local concierge.
- Water filtration and household products.
- Pillows, sleep and wellness goods.
- Spa and local services.
- Logistics, inventory, refund, tax, quality and service-level tracking.

Health tests, diagnostics and medicines are not ordinary dropshipping. Treat them as a separate regulated vertical with qualified and authorized providers, clinical governance, prescription controls where required, privacy controls and human oversight.

### 3.8 Web3 and financial technology

Separate modules:
- Wallet UX and transaction simulation.
- Stablecoin/payment provider integrations.
- DEX discovery, liquidity analytics and routing research.
- Flashloan simulations and fork-based tests.
- Smart-contract audit, fuzzing and monitoring.
- Compute marketplace / competitions / rewards.

Keep compute credits and financial liquidity in distinct ledgers and contracts. First versions are read-only, local/testnet/fork and paper/shadow. No custody, client funds, automated mainnet trading, private-key exposure or wallet signing by workers. Stablecoin issuance, financial intermediation, DEX operation and custody require separate legal, licensing, security and reserve/consumer-risk gates.

---

## 4. Four-MI300X aggregated inference design

### 4.1 Correct interpretation of “aggregate four GPUs”

The four MI300X cards are separate devices with separate local HBM. TP4 distributes the model across four ranks and communicates across the machine interconnect. The sum of per-card HBM is not a single flat pool with single-card latency. A high-bandwidth intra-node topology and a supported ROCm stack are prerequisites.

For the known DeepSeek-V4.1-Flash candidate:
- One node with four supported MI300X accelerators.
- One TP4 vLLM replica as the verified upstream starting lane.
- Pinned host RAM offload for Engram as specified by the current recipe.
- AITER MoE backend as specified by the upstream AMD row.
- MI300X/gfx942 graph-capture workaround from the MI300X-specific recipe section.
- Exact image/wheel, package versions, commits, model revision, tokenizer, runtime flags and host topology pinned in the benchmark manifest.
- Do not use the global AMD defaults if the MI300X-specific override says otherwise.
- Do not change quantization, kernel or model checkpoint without recording it as a different benchmark lane.

Current upstream reference, checked 2026-12-21:
https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml

The recipe currently states vLLM 0.31.0+, marks MI300X verified, defaults MI300X to TP4 with Engram pinned-host offload, and gives MI300X-specific gfx942 constraints. It records roughly 81 GiB resident weights per TP4 rank. This is a verified upstream launch configuration, not a measured benchmark for Krypton's own workload or a throughput guarantee.

Recipe-specific items to preserve when creating a pinned deployment profile:
- TP4 on MI300X, not TP2.
- Explicit Engram CPU offload.
- AITER MoE settings from the AMD recipe row.
- MI300X graph-capture override and full-decode-only capture behavior.
- ROCm 10.0 nightly image or a separately verified/pinned compatible wheel.
- Current host RAM / pinned-memory requirement must be measured for the chosen workload.
- Save the exact upstream YAML commit SHA and container digest; never pin a moving nightly tag alone for reproducible production.

### 4.2 Routing topology

```text
PHONE / PC / API CLIENT
       |
KRYPTON API + AUTH + POLICY
       |
MINIATURE INFERENCE
  |       |        |
TASK    MODEL    BUDGET / STOP
DAG     ROUTER   / AUDIT
          |
INFERENCE ADMISSION
          |
4 x MI300X SINGLE-NODE TP4 REPLICA
          |
OpenAI-compatible internal endpoint
          |
Coding workers / research workers / tool workflows
```

- TP4 is one large-model replica across all four GPUs.
- Do not assume one GPU per independent model process while the model occupies all four cards.
- Multi-replica scaling requires more eligible GPUs or a smaller model lane; it is not obtained by splitting four cards into several full TP4 replicas.
- Do not combine GPUs over arbitrary public WAN as if they were one local TP4 node.
- Use additional independent TP4 nodes behind a request router only after capacity and cost measurements.
- Prefill/decode disaggregation, remote KV, RDMA and distributed expert parallelism are future benchmark lanes, not day-one dependencies.

### 4.3 Model and compute queues

Use one queue manager with separate resource classes:
- CODING: large reasoning/coding model, tool calling, repository context and tests.
- RESEARCH: web/document retrieval, source comparison and synthesis.
- CREATOR: audio/video/image generation or transformation, media analysis and batch rendering.
- UTILITY: smaller classification, metadata, routing, transcription and summarization jobs.
- REALTIME_AUDIO: local audio DSP/DAW, not the shared LLM GPU queue.
- CPU_IO: file scanning, parsing, hashing, upload, download, encoding and indexing.

A queue is not an entitlement to GPU capacity. The admission controller reserves memory, compute, concurrency and budget; it rejects or queues work when capacity is unavailable. Realtime audio gets local CPU/DSP resources and must not wait behind LLM/video inference.

### 4.4 Performance optimization sequence

Do not blindly enable every optimization. Apply one candidate at a time and preserve an exact baseline.

1. Hardware fingerprint: SKU, firmware, ROCm, kernel, CPU, NUMA, RAM, PCIe/xGMI topology, NIC and storage.
2. Official recipe baseline: exact checkpoint/tokenizer, vLLM version, container digest, flags and model quality tests.
3. Workload corpus: representative coding tasks, tool calls, contexts, concurrency and output lengths.
4. Correct memory placement: weights, pinned Engram host memory, KV cache, runtime buffers and headroom.
5. AITER/MoE kernel verification and profiling; use compatible attention/sparse kernels only where the current build and gfx942 support them.
6. Continuous batching and bounded concurrency tuned to observed latency and memory.
7. Prefix/prompt caching with exact prefix identity and invalidation.
8. Chunked prefill / prefill-decode scheduling based on mixed task traces.
9. Speculative decoding / DSpark only after acceptance-quality and latency A/B tests.
10. Quantization or alternate checkpoints only as separate quality-controlled lanes.
11. CPU/NUMA/pinned-memory and I/O profiling; measure transfer stalls and host pressure.
12. Multi-node/RDMA/disaggregated cache only after a stable single-node baseline.

### 4.5 Benchmark contract

For every lane record:
- exact model/checkpoint/tokenizer/license and model hash;
- exact runtime, source commit, container digest, ROCm version and environment flags;
- GPU SKU/count, topology, clocks, power/thermal state;
- host CPU, RAM, NUMA, pinned-memory limit and storage;
- task corpus version and seed;
- concurrency, request sizes, input/output lengths and cache state;
- TTFT p50/p95/p99;
- inter-token latency p50/p95/p99;
- output tokens/s per request and total output tokens/s (separately);
- request throughput, queue time and end-to-end latency;
- GPU utilization, HBM use, KV use, host RAM, link utilization and failures;
- code correctness / task acceptance / evaluator score;
- cost per accepted task and energy per accepted task;
- cold-start, crash recovery and cancellation results.

Primary KPI: independently accepted useful work per unit cost/time. Raw tokens/s is a diagnostic metric, not the product goal.

No public benchmark claim until reproduced on the exact hardware and pinned software.

---

## 5. Control-plane and execution contracts

Canonical contracts (reuse existing schemas before creating new ones):
- GoalContract
- Task / TaskDependency
- WorkerCapability
- BudgetEnvelope
- Lease / FencingToken
- ChangeIntent
- TaskEvent
- ArtifactReceipt
- EvaluationReceipt
- ApprovalReceipt
- PublishReceipt
- ModelRunReceipt
- ComputeBenchmarkReceipt

Each TaskReceipt records:
- aggregation_id and goal_id;
- task_id, parent/dependency IDs, owner and worker/harness;
- exact base SHA and branch/worktree;
- ChangeIntent version and allowed paths;
- model/runtime/checkpoint IDs and context/source references;
- time, token, tool and compute budget;
- test commands and evaluator version;
- changed files, artifact hashes and result;
- cost/usage/timings and unresolved risks;
- approval requirements and expiry.

Event lifecycle:
```text
PROPOSED → RESEARCHED → READY → CLAIMED → IMPLEMENTING
         → REVIEW → EVALUATING → ACCEPTED / REJECTED / BLOCKED
```

Events must be typed, append-only, idempotent and attributable. Model outputs and fetched content are untrusted data; they cannot change system policy, permissions, budgets or GoalContract.

One serialized integration writer owns canonical edits. Worker self-approval and self-merge are prohibited.

---

## 6. PR aggregation protocol — one final PR per wave

### 6.1 Why

The repository has many useful Draft design PRs. Creating another PR for every small implementation task will produce review overhead, branch drift and duplicate changes. However, combining unrelated or untested changes into one giant diff is also unsafe.

The target is **one final aggregate PR per coherent workstream/wave**, supported by TaskReceipts and independently tested component branches.

### 6.2 Wave identity and branch model

Every wave has:
- stable aggregation_id, e.g. KRYPTON-WAVE-001;
- parent_goal_id;
- canonical base SHA;
- scope and non-goals;
- component task IDs and dependency DAG;
- one integration branch;
- one aggregate Draft PR;
- one independent evaluator report;
- one human merge approval.

Recommended branch pattern:
```text
work/krypton/<aggregation-id>/<task-id>        # isolated contributor branch
integration/krypton/<aggregation-id>            # single integrator-owned branch
docs/krypton/<aggregation-id>-aggregate          # docs-only wave, when appropriate
```

Workflow:
1. Coordinator creates one GoalContract and wave manifest.
2. Work is divided into small tasks with non-overlapping file ownership.
3. Each task produces an artifact and TaskReceipt; not every task needs its own PR.
4. Independent evaluator accepts/rejects each component.
5. Integrator applies accepted artifacts to one integration branch and resolves interfaces serially.
6. Run cross-component tests, security checks, migration/replay and full acceptance suite.
7. Create or update one aggregate Draft PR for the completed wave.
8. Human reviews summary, changed paths, tests, benchmark evidence, risks and rollback.
9. Only explicit human approval permits merge.
10. Close or link superseded child PRs without deleting branches, commits or source history.

### 6.3 When a separate PR is justified

Create a separate PR only if a change:
- has an independently reviewable API/schema or security boundary;
- changes deployment, licensing or data policy independently;
- has a separate owner/release cadence;
- is too large to safely review as part of the wave;
- needs an external upstream contribution or isolated public release.

Otherwise capture work as a TaskReceipt and aggregate it into the wave.

Do not force unrelated finance/health/Web3/commercial changes into the inference PR merely to lower the PR count. A single final aggregate is for a coherent vertical release, not a monolithic everything-PR.

### 6.4 Aggregate PR content requirements

- Wave ID and parent GoalContract.
- Base/head SHA.
- What is included and intentionally excluded.
- Architecture decisions and superseded alternatives.
- Components/files and interface ownership.
- Task receipts and artifact links.
- Tests, evaluator, benchmark and reproducibility instructions.
- Security, privacy, licensing and compliance review.
- Resource use and actual costs.
- Migration/rollback plan.
- Explicitly unimplemented or unverified items.
- Human approval checklist.

### 6.5 Reusable PR template

The companion file .github/PULL_REQUEST_TEMPLATE/AGGREGATED_WORKSTREAM.md is added in this PR. It requires aggregation ID, scope, task receipts, test evidence, security, budget and approvals.

---

## 7. Recommended implementation waves

All waves below are future scope. Under the current freeze, they are not dispatchable until the owner approves a new versioned execution manifest.

| Wave | Scope | Deliverable | GPU need |
|---|---|---|---|
| W0 | Architecture inventory, decisions, dependency graph, PR consolidation plan | One approved execution manifest and one canonical roadmap | None |
| W1 | Core ledger, events, policy, budget, leases, ChangeIntent, STOP, evaluator | Offline deterministic control-plane tests | None |
| W2 | RepoIntel/Context Vault contracts, local allowlisted Harvester, secrets exclusion, provenance | Local indexed sample corpus and restore test | None / optional small model |
| W3 | Model capability registry, context compiler, provider adapters and queue simulator | Deterministic offline routing replay | None |
| W4 | Audio/voice/PC companion, OBS, DAW control, record markers and transcript workflow | Local podcast recording + transcript + task handoff | No MI300X required for DAW DSP |
| W5 | MI300X hardware manifest and single-node TP4 acceptance benchmark | Reproducible benchmark receipt and Go/No-Go | 4× MI300X, only after approval |
| W6 | Creator Remix Studio, Music Taste Graph, original/licensed music assets | One rights-cleared original/authorized remix workflow | GPU only for selected generation jobs |
| W7 | TikTok/X/YouTube connectors, public sites, X Ads drafts and analytics | Approved multi-platform draft/publishing flow | Usually no MI300X |
| W8 | AI SaaS Factory, isolated development/test/preview workflow | One complete app from task to tested preview | Inference capacity as measured |
| W9 | Commerce partner automation | One bounded product/service pilot | No MI300X required |
| W10 | Web3 read-only analytics, testnet/fork DEX and flashloan simulation, security | Reproducible non-custodial test report | Optional |
| W11 | Licensed stablecoin/payment or other regulated finance integrations | Separately approved compliance/security release | No inference dependency |

### First coherent vertical slice after W0/W1

**Voice-to-Verified-Creator-Artifact**:
1. User starts a recording and speaks a thought.
2. Desktop Companion records only selected local sources and shows a visible indicator.
3. Audio is saved with a checksum; transcript is draft.
4. User explicitly submits transcript as a Goal.
5. Context Compiler retrieves relevant project files/decisions.
6. One worker produces a podcast outline or short-video edit plan.
7. Evaluator checks source, rights, metadata and output.
8. User approves the artifact.
9. Creator Studio exports a draft; no automatic public publication.

This vertical slice proves the PC, voice, Vault, scheduler, model routing, evaluator and creator handoff without requiring TikTok virality or a live financial product.

---

## 8. Go/No-Go conditions to leave FROZEN

The current active profile remains:
- lifecycle = FROZEN;
- dispatch_enabled = false;
- exact accelerator SKU/topology = TBD;
- model/checkpoint = null;
- runtime = null;
- max active workers = 0;
- max active inference requests = 0;
- max cloud spend = $0;
- paid API disabled;
- GPU launch disabled.

Before any inference or worker run, owner must approve a new signed/versioned manifest containing:
1. Exact four accelerator SKUs and topology.
2. CPU, RAM, NUMA, NVMe, network and host OS.
3. Provider/region, price, quota, credits and spend cap.
4. Model/checkpoint/tokenizer/license.
5. ROCm/runtime/container/kernel versions and image digest.
6. Workload, task corpus, concurrency and quality floor.
7. Benchmark duration, stop conditions and teardown policy.
8. Maximum workers, model requests and GPU jobs.
9. Data policy and provider allowlist.
10. Independent evaluator, rollback and out-of-band STOP.

Only after all fields are filled and approval is recorded may a bounded acceptance test be scheduled. A PR merge is not permission to spend money or launch compute.

---

## 9. Required acceptance criteria for the aggregate platform

### Core
- One Goal authority, one Task DAG, one event/decision ledger and one integration writer.
- Duplicate event replay does not duplicate work.
- Stale lease/fencing token cannot commit.
- Child task cannot exceed parent budget or capabilities.
- Revoked grants cannot authorize a later side effect.
- STOP blocks new dispatch independently of model cooperation.
- Worker diff must match ChangeIntent.

### Vault and desktop
- Only allowlisted paths are indexed.
- Source hash and provenance are preserved.
- Secrets are excluded/redacted before external routing.
- Re-ingesting same file is idempotent.
- Restore and retention tests pass.
- Recording has visible state and explicit start/stop.
- Assistant does not speak over active user recording.

### Creator
- Every audio/video asset has source and rights record.
- Originals are immutable; edits are versioned.
- AI transformation and voice/likeness permissions are recorded.
- Human approval required for publishing and paid promotion.
- Platform failures and retries are idempotent and auditable.

### Inference
- Exact vLLM/ROCm/model profile is reproducible.
- Output quality remains above acceptance threshold.
- TTFT, ITL, throughput, queue time, HBM, host RAM and cost recorded.
- No claimed performance uplift without same-workload baseline.
- Cost per accepted task beats the approved comparison route or has a documented reason to retain the local route.

### PR factory
- One aggregate PR references the wave manifest and all TaskReceipts.
- Independent evaluator did not implement the changes it accepts.
- Aggregate diff has no unapproved paths or secrets.
- Cross-component tests and rollback instructions are available.
- No automatic merge.

---

## 10. Deferred and preserved research

Keep these ideas in the future register, linked to evidence and reason for deferment:
- Dynamic knowledge graph and event-driven cognition.
- Adaptive Context Compiler, retrieval quality and memory tiering.
- Verified recipe engine and replayable skills.
- Model capability routing, tool discovery and context-aware provider choice.
- KV-cache placement: HBM → host DRAM → NVMe; locality and reuse policy.
- Prefill/decode disaggregation and distributed KV, only with supported high-speed transport.
- Speculative decoding, DSpark and adaptive speculation, quality-verified.
- AITER, FlashInfer, ROCm-specific kernels and graph-capture experiments.
- Multi-node serving and independent TP4 replicas.
- Live Browser Observation Bridge with consent and page-context boundaries.
- Content fingerprinting, rights ledger and AI disclosure.
- Compute competitions and verifiable compute credits.
- Web3 DePIN/DEX/RWA/stablecoin research and separate licensing gate.
- Local commerce, hotel delivery, sleep/water/wellness services.
- Future multimodal interfaces and hardware.

Archive is append-only at the decision level: a replaced idea is marked REPLACED with reason and replacement reference, not silently deleted.

---

## 11. Sources and implementation references

### Repository source documents
- PR #127 — frozen four-accelerator scope.
- PR #130 — Music Waves Creator Platform MVP.
- PR #131 — consolidated Krypton portfolio.
- PR #132 — Hybrid Agent Execution Fabric.
- PR #133 — Isolated PR Factory Arena.
- PR #134 — Adaptive Model Router and Evaluation.
- PR #135 — 2027 business model, pricing, tax and security.
- PR #136 — conversation handoff.
- PR #137 — Persistent Agent Factory, pricing, IP and ads.
- PR #138 — DeepSeek/Gemini/Codex/AMD/Voice.
- PR #139 — six-phone Mobile Command Center, Music and Ads.

### Upstream
- vLLM current DeepSeek V4.1 Flash recipe (verify and pin exact commit before deployment):
  https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml
- vLLM recipes index:
  https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash
- OBS remote control:
  https://obsproject.com/kb/remote-control-guide
- OBS WebSocket:
  https://github.com/obsproject/obs-websocket
- PWA installation:
  https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable
- TikTok developer portal / Content Posting API:
  https://developers.tiktok.com/doc/content-posting-api-get-started
- X API:
  https://developer.x.com/en/docs/x-api
- X Ads API:
  https://developer.x.com/en/docs/x-ads-api
- YouTube Data API:
  https://developers.google.com/youtube/v3
- YouTube Music / Google Takeout:
  https://support.google.com/youtubemusic/answer/9716522

---

## 12. Final operating principle

Krypton should turn one user command into a bounded, reviewable, reproducible chain of work:

**capture → understand → plan → route → execute → evaluate → integrate → approve → publish → measure → improve.**

The four-card inference node accelerates eligible model workloads; it does not replace the operating system, local audio path, storage, permissions, integrations or evaluation. The best system is the one that completes more independently accepted useful work at lower total cost and latency, without losing the user's data, rights, security or control.


## 13. Wave 008 — unified real-time runtime extension

The detailed product and execution extension is maintained in the same umbrella PR:

- [Wave 008 orchestration specification](KRYPTON_WAVE_008_REALTIME_FACTORY_ORCHESTRATION_RU.md)
- [Wave 008 machine-readable manifest](KRYPTON_WAVE_008_REALTIME_FACTORY.json)

Wave 008 connects 1,000 logical task records, dynamic source-linked memory, consent-bound observations, Codex workers, the separate Miniature one-card and SUPER four-card inference lanes, asynchronous Wan 3.0 video jobs, draft-first TikTok/X distribution, zero-spend ad approvals, verified air-filter and luxury-vehicle workflows, measured low-EMF evidence, a deny-by-default medicine policy, and local real-time Auto-Tune/DSP.

It does not activate workers, GPU jobs, media-provider calls, recording, browser capture, social publishing, advertising spend, commerce orders or financial actions. All remain disabled pending the corresponding owner approvals and acceptance tests.


### Wave 008 extension — two music-video pilots and service adapters

The Wave 008 specification now includes two original Russian-rap vertical-video treatments (“Флирт / ночной город” and “Неон / pop-rap energy”), with generation prompts, character continuity, licensed-audio gates and draft-first distribution.

It also adds a replaceable service registry for Solana read-only observations, encrypted private storage and secret handling, vLLM/ROCm inference, Runway/Wan media jobs, local REAPER/Auto-Tune DSP, TikTok/X official APIs and ordinary-commerce adapters. See the dedicated Wave 008 specification and JSON manifest for ownership, limits, acceptance tests and disabled defaults.


### Wave 008 extension — Creator Super App, live streaming and Auto-Tune

The same Wave 008 spec and machine-readable manifest now define the Creator Super App layer:
- OBS-centered Live Control Room with online recording, scenes, markers, stream reliability and separate platform connectors.
- AI live copilots for production, audio telemetry, chat moderation suggestions, clipping, subtitles, translation, rights and campaign analytics.
- Iterative local Auto-Tune workflow with per-song profiles, A/B presets, dry/wet recording, latency measurement and safe bypass.
- Song/album release workflow and rights-aware film/music-video production.
- Twitch EventSub/chat, YouTube Live API, Instagram live_comments webhook and TikTok Content Posting capability contracts, with manual fallbacks where APIs do not expose LIVE controls.
- Spotify policy boundary: use permitted attributed links/metadata only; do not use Spotify playback/content as the Creator OS broadcast, mixing, remix, video, advertising, or AI-training source.
- Multi-platform ads/sponsorship hub for music, films, live events, creator clips, AI/inference products and permitted commerce; campaigns remain drafts with $0 spend until separately approved.
- Read-only Web3 provenance, rights receipts and inference-usage accounting; no autonomous signing or funds movement.

The machine-readable capability states distinguish SUPPORTED, SUPPORTED_WITH_REVIEW, MANUAL_ONLY, NOT_SUPPORTED and UNKNOWN. Do not infer platform capabilities from another platform's API.


### Three-repository PR catalogue

The dated GitHub snapshot of all currently open pull requests across the three canonical repositories is maintained here:

- [Three-repository PR inventory (Markdown)](THREE_REPOSITORY_PR_INVENTORY_2026-12-21.md)
- [Machine-readable PR inventory (JSON)](THREE_REPOSITORY_PR_INVENTORY_2026-12-21.json)

Snapshot totals: 21 open PRs in Miniature Inference, 1 in SUPER, and 63 in Studious Pancake (85 total). The inventory records PR #444 separately as a previously merged Studious Pancake PR, not as an open item. Refresh this catalog before any merge, close, rebase or dispatch decision.
