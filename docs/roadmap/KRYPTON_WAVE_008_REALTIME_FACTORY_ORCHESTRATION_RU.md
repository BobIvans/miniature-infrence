# Krypton Wave 008 — Unified Real-Time Agent, Memory, Creator, Commerce & Growth Runtime

> Parent: [PR #140](https://github.com/BobIvans/miniature-infrence/pull/140) — the existing umbrella execution blueprint.
> Status: PROPOSED / DOCUMENTATION ONLY. No dispatch, GPU launch, paid API, capture, publishing, ad spend or financial action is enabled.
> Date: 2026-12-21 (Europe/Riga).
> Interpretation: the user's shorthand “wen3” is treated as Alibaba Wan 3.0. Keep the provider adapter replaceable if a different model was intended.

## 1. Executive outcome

Extend the existing Krypton umbrella into one event-driven operating system that can coordinate, but not conflate, these simultaneous domains:

1. Up to 1,000 logical agent/task sessions, with bounded active workers and model requests.
2. Dynamic, source-linked memory and authorized data observations.
3. Codex and other coding/research workers, using one task authority and one integration writer.
4. AMD MI300X inference, with the one-card AMD-credit campaign separated from SUPER's four-card TP4 campaign.
5. Wan 3.0 video-generation jobs and TikTok/X content/ad workflows.
6. Ordinary commerce: air filters, measured low-EMF environment products/services, and luxury-vehicle discovery/lead generation.
7. Music production with local, low-latency, real-time pitch correction/Auto-Tune in the headphone monitoring path.
8. Compliance, security, rights, telemetry, human approval and STOP controls shared across all domains.

This is one architecture and one PR, not one monolithic process. Each workload has its own queue, resource budget, data policy and failure boundary. The control plane coordinates them through typed events and task receipts.

## 2. Canonical repository ownership

| Repository | Sole responsibility | Must not become |
|---|---|---|
| miniature-infrence | Global Goal/Task DAG, event and decision ledger, worker registry, permissions, routing, budgets, evaluation, integration and STOP | A second media engine, commerce ERP, or DeFi execution system |
| super | Dedicated four-MI300X DeepSeek-V4.1-Flash-1214 TP4 inference implementation and experiment evidence | A second global scheduler or memory authority |
| studious-pancake | Existing RepoIntel, market intelligence, simulations and sender-free paper/shadow components | A live trading service, wallet signer or competing knowledge graph |

Reuse existing owners and interfaces. Do not copy their internals into a fourth repository.

## 3. System topology

One request becomes a durable task graph:

OWNER INPUT
→ GoalContract
→ policy and data classification
→ Task DAG
→ event ledger
→ capability/resource router
→ isolated worker or local media/audio adapter
→ immutable artifacts and TaskReceipts
→ independent evaluator
→ one integration writer
→ one aggregate PR
→ explicit owner approval
→ optional approved external side effect
→ telemetry and learning

### Separate execution planes

- Control plane: goals, tasks, event state, permissions, budgets, approvals and STOP.
- Agent plane: Codex, researcher, planner, implementer, reviewer and compliance agents.
- Inference plane: model serving and request admission.
- Memory plane: private Vault, evidence store, indexes and context compiler.
- Local real-time audio plane: audio interface, DSP, pitch correction and headphone monitoring.
- Media rendering plane: video generation, editing, export and asset storage.
- Distribution plane: official TikTok/X/YouTube and owned-site connectors.
- Commerce plane: catalog, supplier/dealer validation, inventory/lead records and order-state adapters.
- Evaluation plane: independent tests, claims checks, rights checks, replay and release decision.

A slow LLM call must never be in the live headphone monitoring path. Video generation is an asynchronous job, not a real-time audio effect. GPU inference admission must not be bypassed by launching a separate worker directly.

## 4. 1,000-agent orchestration and dynamic concurrency

### Logical scale versus physical execution

- 1,000 is the maximum registered logical task/session population for the design.
- It does not mean 1,000 simultaneous model generations, browser sessions, GPU workers or external API calls.
- Tasks wait in durable queues while their workers are blocked on tools, CI, review, human approval, media rendering or resources.
- Every active request consumes a separately measured budget.
- One controller owns dispatch, lease/fencing, retries, priorities, quotas and cancellation.
- One serialized integration writer owns shared repository mutation.
- An independent evaluator cannot approve its own implementation.

### Proposed resource policy

| Resource | Default before approval | Later pilot proposal, subject to owner approval |
|---|---:|---:|
| Logical task/session records | Up to 1,000 in simulation/registry | Up to 1,000 |
| Active workers | 0 | Start at 8 CPU/tool workers; raise only from measured backpressure |
| Active inference requests | 0 | Start at 1 on the single-card lane; tune by workload |
| GPU jobs | 0 | One exclusive job per approved GPU allocation |
| Social publishing | Off | Draft queue first; manual approval per post |
| Paid ad campaigns and spend | Off / $0 | $0 until separate account, policy and budget approval |
| Wan 3.0 paid generation | Off | Queue only after provider, rights and spend approval |
| Browser/desktop observation | Off | Explicit allowlist and visible user-controlled capture |
| Recording / microphone capture | Off | Explicit user start, visible indicator and stop control |

The proposed pilot caps are not active settings. Do not activate them from this document or infer authorization from a PR merge.

### Scheduling policy

Prioritize by dependency critical path, user priority, deadline, remaining work, expected verified value, resource demand and waiting age. Apply aging/fairness to avoid starvation. Use backpressure and hysteresis rather than synchronized mass retries or context compaction.

Each task must declare:
- task_id, parent_goal_id, owner repo and assigned role;
- required capabilities and allowed tools;
- data classification and external provider allowlist;
- CPU, memory, GPU, inference, API, time and money budgets;
- dependency IDs, lease/fencing token and idempotency key;
- expected artifact, acceptance tests and independent evaluator;
- cancellation, recovery, timeout and STOP behavior.

## 5. Event and observation model

Use one typed append-only event envelope:

- event_id, schema_version, event_type, occurred_at, received_at;
- goal_id, task_id, parent_task_id, agent_id and correlation_id;
- source_connector, source_object_id, source_version or content hash;
- data_classification, consent/authorization reference and retention policy;
- state transition, resource delta, evidence references and artifact references;
- idempotency key, actor, policy decision and next action.

Required event families:

1. GOAL_CREATED / GOAL_CHANGED / GOAL_STOPPED.
2. TASK_READY / TASK_LEASED / TASK_STARTED / TASK_BLOCKED / TASK_RESUMED / TASK_COMPLETED / TASK_FAILED / TASK_CANCELLED.
3. OBSERVATION_CAPTURED / OBSERVATION_REDACTED / OBSERVATION_REJECTED.
4. MEMORY_INGESTED / MEMORY_LINKED / MEMORY_COMPACTED / MEMORY_EXPIRED / MEMORY_RESTORED.
5. MODEL_REQUESTED / MODEL_ADMITTED / MODEL_COMPLETED / MODEL_REJECTED / MODEL_FAILED.
6. MEDIA_JOB_QUEUED / MEDIA_JOB_RENDERED / MEDIA_ASSET_REVIEWED.
7. AD_DRAFTED / AD_REVIEWED / AD_APPROVED / AD_REJECTED / AD_PUBLISHED / AD_PAUSED.
8. PRODUCT_VERIFIED / SUPPLIER_VERIFIED / LEAD_CREATED / ORDER_STATE_CHANGED.
9. AUDIO_SESSION_STARTED / AUDIO_SESSION_STOPPED / AUDIO_PROFILE_CHANGED.
10. EVALUATION_PASSED / EVALUATION_FAILED / INTEGRATION_READY / PR_OPENED / OWNER_APPROVED.

### Observation boundaries

Permitted observations are limited to:
- user-selected files and explicitly allowlisted folders;
- browser page content the user explicitly shares or authorizes;
- official platform APIs and public analytics allowed by their terms;
- application telemetry generated by our own services;
- opt-in audio capture with visible recording state.

Never silently collect cookies, browser session databases, passwords, private messages, hidden app state, wallet keys, private files outside the allowlist or other users' personal data. Do not build covert keylogging or surveillance. Secret detection/redaction runs before indexing, prompting, logging or external routing.

## 6. Dynamic memory and context placement

Use one canonical private Vault with immutable originals, source hashes and derived artifacts. RepoIntel remains the canonical code intelligence owner.

| Tier | Intended contents | Placement / policy |
|---|---|---|
| Hot | Current task state, short active context, request-local KV | GPU HBM where applicable; bounded by admission and KV watermarks |
| Warm | Recent task summaries, reusable context, event projections | Host DRAM / pinned memory only where the runtime supports it and tests prove correctness |
| Cold | Immutable source files, transcripts, media, code snapshots, receipts | Encrypted object storage or local durable storage; content-addressed |
| Search | Metadata, graph edges, embeddings and lexical index | Derived, versioned and rebuildable; never the only copy of a fact |

Context compiler:
1. Resolve goal, dependencies, current task and source references.
2. Retrieve exact evidence before semantic summaries.
3. Deduplicate by content hash and canonical source identity.
4. Rank by task relevance, freshness, reuse frequency, dependency impact and deadline.
5. Apply data-classification and provider-egress policy.
6. Pack context within token and latency budgets.
7. Preserve omitted-source references, uncertainty and unresolved conflicts.
8. Store an immutable context receipt: source IDs/hashes, selected ranges, scores, model/tokenizer, budget and output hash.

KV placement candidates:
- HBM → host DRAM → durable storage is a tiering concept, not a promise that any current runtime supports all tiers.
- Prefer reuse-aware retention, including LFU/reuse frequency, only with deadline, priority, freshness, capacity, locality and fairness constraints.
- Do not use a raw LFU policy as the sole eviction decision.
- NVMe is a durable artifact/cache tier by default, not an assumed active KV decode tier.
- Benchmark migration bytes, stall time, re-prefill cost, cache hit rate and quality before promoting a new placement strategy.

## 7. Model and compute routing

### AMD lanes are not interchangeable

**Miniature Inference / AMD $100 campaign**
- One physical MI300X (gfx942) only.
- Task 001 local-first control plane, no GPU spend.
- Task 002 single-card platform qualification after Task 001.
- Exact DeepSeek-V4.1-Flash-1017 full-model TP1 remains BLOCKED_UNQUALIFIED until independently proven.
- Smaller model is a clearly named platform control only.
- Owner approval is required before launching an instance or spending credit.

**SUPER**
- Separate four-physical-MI300X TP4 target for DeepSeek-V4.1-Flash-1214.
- One lease over all four devices for an isolated benchmark.
- vLLM + ROCm + AITER is the initial selected baseline in its branch documentation; other engines/kernels remain candidates until exact matched evidence.
- No four-card result may be represented as one-card performance, and no 0909 result proves 1214 performance.
- This lane needs its own hardware, account, budget and owner authorization.

The control plane may route jobs to an approved endpoint, but it does not merge these hardware scopes or spend a credit automatically.

### Routing objectives

Optimize quality-adjusted accepted work per dollar and GPU-second, not raw token count. Track separately:
- input and uncached prefill tokens;
- cached input tokens;
- committed output tokens;
- code and reasoning output tokens;
- speculative draft, accepted and rejected tokens;
- active decode streams, queued requests and waiting logical sessions;
- TTFT, TPOT/ITL, p50/p95/p99 latency, good requests and verified task success.

## 8. Creator and social distribution

### Wan 3.0 video adapter

Interpretation of “wen3”: Alibaba Wan 3.0. It is an external video-generation provider adapter, not presumed to run on MI300X. Current public model documentation describes text-to-video and image-to-video, 480p/720p/1080p output and clips up to 30 seconds.

Pipeline:
- approved brief and original/licensed input assets;
- rights and identity checks;
- 9:16 / 1:1 / 16:9 shot plan;
- async provider job with request ID, status and cost receipt;
- generated asset stored with model/version/prompt/source provenance;
- automated technical QC, human creative review and export;
- draft package for TikTok/X/owned channels.

No API calls or paid generation are enabled by this PR. Provider pricing and availability must be checked at runtime before any approved job.

### TikTok, X and other channels

- Use official, currently authorized APIs and documented account permissions.
- Generate post, video, caption, subtitle, localization and ad variants as drafts.
- Track content IDs, creative hashes, consent/rights, disclosure, destination, status and analytics.
- Human owner approval is required before public publication.
- Separate organic publishing approval from paid-ad approval.
- Ad spend defaults to $0; campaign creation and billing activation require a separate explicit budget approval.
- Never evade platform review, targeting restrictions, disclosure requirements or API limits.

## 9. Commerce and product verticals

### A. Air filters / indoor air

Permitted MVP scope:
- product catalog, supplier and product identity verification;
- independently supportable filter class, CADR, airflow, room-size assumptions, noise, energy use, replacement-filter availability and warranty;
- compare measured performance only when test method and source are recorded;
- returns, safety, shipping, inventory and after-sales workflow.

Do not claim an air filter cures asthma, prevents disease, removes all pollutants or makes a room medically safe unless the exact claim is legally approved and substantiated. Avoid fake certification logos or fabricated test data.

### B. Low-EMF environment products / spaces

Use neutral, verifiable framing such as “measured low-EMF environment” only when measurements support the description. Avoid absolute “EMF-free”, “radiation-proof” or health-protection promises without a validated measurement protocol and legal review.

Every report records:
- instrument make/model, serial, calibration date and measurement uncertainty;
- measured frequency bands, locations, distance, duration and operating conditions;
- background readings, repeat samples and raw data;
- applicable comparison standard and its version;
- clear distinction between measurement, interpretation and marketing claim.

Do not imply that the service treats, prevents or diagnoses a health condition.

### C. Luxury cars

A vehicle is not an ordinary dropship parcel. MVP is a verified dealer/vehicle discovery and lead-generation or referral marketplace:
- verified seller/dealer identity and authority to list;
- VIN/chassis identity, ownership/title, liens where legally checkable, mileage, history, condition and inspection evidence;
- truthful price, fees, delivery/import taxes and jurisdiction;
- buyer consent before sharing lead details;
- human dealer/buyer negotiation and transaction.

Do not have agents take custody of customer funds, sign vehicle contracts, promise title transfer or act as escrow. Payments and vehicle sale workflows require separate licensed, jurisdiction-specific review.

### D. Medicines and regulated health products — blocked by default

- No prescription-medicine dropshipping, promotion, fulfillment or ad automation.
- No controlled drugs, recreational drugs, cannabis, research chemicals or unlicensed pharmacy flows.
- Latvia online medicine sales are limited to non-prescription medicines sold by a pharmacy with the required specific licence/notification. This is not a general dropshipping permission.
- A future OTC-only workflow may be considered solely as a licensed pharmacy partner's system, after the exact product, pharmacy licence, local registration, fulfilment and platform market-policy checks pass.
- TikTok's current Latvia market row says OTC medicines may be allowed if registered with the regulator and ads are restricted to adults; prescription medicine is not allowed.
- X's current OTC-market list does not include Latvia; the policy says health/pharmaceutical promotion outside listed markets is prohibited. Therefore X OTC campaigns targeting Latvia default to DENY.
- Even where a platform allows an OTC category, this does not authorize an unlicensed seller or override Latvian/EU law.

Medicine catalogue ingestion, order-taking, dropshipping, targeting and paid campaigns are disabled in this wave. Any later exception needs a separate legal/compliance release.

## 10. Real-time music and headphone Auto-Tune

This is a local DSP workload, not a cloud-agent job.

Signal path:
MIC → AUDIO INTERFACE → LOCAL DSP / PITCH CORRECTION → HEADPHONES
                       ↘ DRY RECORDING + WET RECORDING → DAW

Requirements:
- Local DAW/plugin or device DSP; never route live monitoring through a remote LLM or video model.
- Dry and processed recordings remain separately recoverable.
- User can bypass, mute, set key/scale, adjust retune/humanize/formant and select monitoring mode.
- Record sample rate, buffer, plugin version, device and complete measured round-trip latency.
- Test crackles, underruns, CPU spikes and latency under real session load.
- Voice assistant and command transcription use a separate bus and do not speak over the performer.
- Music generation/remixing requires original or appropriately licensed source material, with provenance and rights receipts.

Real-time Auto-Tune latency depends on plugin mode, interface, sample rate, buffer and the full signal path. Do not treat a vendor's plugin-only delay as end-to-end headphone latency.

## 11. Rights, privacy, security and human approvals

- User-owned, licensed or otherwise authorized music/video/image assets only.
- Record composition/master/sync/remix/territory/term permissions where applicable.
- Record model/provider/version and input provenance for generated media.
- Mark synthetic/AI-generated content where platform policy or law requires disclosure.
- Explicit consent for voice/likeness cloning; no impersonation without authorization.
- Encrypt private Vault objects and access tokens; least privilege, rotation and revocation.
- Keep secrets out of Git, logs, embeddings and prompt context.
- User can inspect, export, delete and revoke observation permissions.
- Visible microphone/capture state and out-of-band STOP.
- No ad spend, public post, order acceptance, financial transaction, wallet signing, contract signing or cloud deployment without the separate explicit approval required for that action.

## 12. One-PR implementation workstreams

All workstreams are tracked under this single Wave 008 parent Goal and one aggregate PR. Internal task branches/worktrees are implementation isolation mechanisms, not separate public PRs by default.

| ID | Workstream | Owner | First artifact / acceptance |
|---|---|---|---|
| W008-01 | Goal/Event/Task integration contracts | miniature-infrence | Versioned schemas; idempotent replay tests |
| W008-02 | 1,000 logical-session simulator and resource governor | miniature-infrence | No unbounded dispatch; parent/child budgets enforced |
| W008-03 | Dynamic Memory / Context Compiler / Vault | miniature-infrence + existing RepoIntel adapter | Source hashes, retrieval receipts, retention and restore tests |
| W008-04 | Observation connectors and permission boundary | miniature-infrence | Allowlist, visible capture, consent and secret redaction tests |
| W008-05 | Codex/research/implementation/reviewer worker adapters | miniature-infrence | Isolated worktree, lease/fencing, actual-diff gate |
| W008-06 | Single-card AMD credit lane | miniature-infrence | Task 001 first; no launch in this wave |
| W008-07 | SUPER four-card TP4 route contract | super | Exact 1214 manifest, exclusive four-GPU lease and benchmark plan |
| W008-08 | Media job router and Wan 3.0 adapter | miniature-infrence | Async stub, request receipt, cost cap and rights gate |
| W008-09 | TikTok/X publishing connectors | miniature-infrence | Draft-only API adapter, official permissions and idempotency |
| W008-10 | Paid Ads review and budget gate | miniature-infrence | Draft campaigns only; spend remains $0 |
| W008-11 | Air-filter catalog and supplier evidence | product module / adapter | Product identity and claims-evidence validation |
| W008-12 | Low-EMF measurement evidence schema | product module / adapter | Raw measurements, calibration and no unsupported health claims |
| W008-13 | Luxury-car verified lead workflow | product module / adapter | Seller/listing validation and consented leads; no custody of funds |
| W008-14 | Medicine-category deny policy and compliance matrix | policy engine | Prescription and unlicensed flows denied; Latvia OTC gate tested |
| W008-15 | Local real-time audio/Auto-Tune bridge | desktop/audio adapter | Local DSP path, bypass, dry/wet recording and measured latency |
| W008-16 | Independent cross-domain evaluator and aggregate receipts | miniature-infrence | Cross-workstream replay, rights/security/privacy/budget tests |

Studious Pancake is a read-only RepoIntel and evidence adapter in this wave; its live trading boundary is unchanged.

## 13. Implementation order and parallelism

Parallelize CPU-only research, schema design, connector mocks, documentation, unit tests and provider-policy checks. Do not parallelize writes to the same canonical files or run competing GPU benchmarks on the same cards.

1. Audit and freeze interfaces: GoalContract, Event, Task, ArtifactReceipt, TaskReceipt, policy decision and resource budget.
2. Implement core control-plane and local simulation.
3. Implement Vault and context receipts with data classification.
4. Implement worker adapters and independent evaluator.
5. Implement media, ads and commerce adapters as mocked/draft-only connectors.
6. Implement local audio bridge separately; benchmark it on the target local device.
7. Qualify one-card or four-card inference only in its separately authorized hardware lane.
8. Run cross-domain replay with all external side effects disabled.
9. Produce one aggregate result, test report and PR diff.
10. Require explicit human review before merge or external action.

Do not attempt to “run everything at once” by giving every subsystem unlimited concurrency. Concurrency is admitted dynamically against measured resource availability, deadlines, policy and quality.

## 14. Acceptance gates

### Orchestration
- 1,000 logical tasks can be created, persisted, paused and resumed in deterministic simulation.
- Duplicate event replay does not duplicate tasks or side effects.
- Stale lease/fencing token cannot commit.
- Parent budget and permissions constrain every child.
- STOP blocks dispatch even if a worker/model ignores cancellation.
- Active concurrency remains within configuration under overload.

### Memory and observations
- Every retrieved fact links to a source object/hash/range.
- Re-ingestion is idempotent and content-addressed.
- Secret scanner runs before external routing.
- Revoked path/connector permission blocks future capture.
- Retention, export, delete and restore tests pass.
- No unauthorized cookies, secrets or private user data are captured.

### Inference
- Exact model, checkpoint, runtime, precision and physical GPU count recorded.
- Input, cached input, output, code-output and rejected speculative counters are distinct.
- Three or more repeat measurements, percentiles, errors and sustained soak are recorded for any headline.
- No projected or per-GPU-normalized result is labelled a measured TP4 result.

### Media and ads
- Wan job is asynchronous and has a provider/cost/rights receipt.
- Social connectors create drafts only until per-publication approval.
- Ad campaigns remain paused with zero spend until separate approval.
- Rights, provenance, AI disclosure and claim review are required.

### Commerce
- Air-filter claims map to product-specific evidence.
- Low-EMF claims map to traceable measurement reports.
- Luxury vehicle seller/listing identity is verified before lead publication.
- Medicines fail closed unless a separately approved licensed-pharmacy path is implemented; prescription products stay denied.

### Audio
- Audio monitoring does not depend on WAN/cloud/model availability.
- End-to-end round-trip latency and underrun rate are measured on the actual device.
- Assistant speech cannot overwrite or mask the user recording.
- Dry source remains available after processing.

### Release
- Independent evaluator is not the implementer.
- Aggregate diff matches ChangeIntent and contains no secrets.
- No new duplicate scheduler, ledger, integration writer or RepoIntel graph.
- Rollback, data retention and operator STOP tested.
- Human owner explicitly approves merge.

## 15. Current execution state and no-spend rule

This wave is a design and integration specification. It does not authorize execution.

Required initial values:
- dispatch_enabled = false;
- gpu_launch_enabled = false;
- paid_api_enabled = false;
- wan_generation_enabled = false;
- social_publish_enabled = false;
- ad_spend_enabled = false;
- browser_observation_enabled = false;
- audio_capture_enabled = false;
- commerce_order_acceptance_enabled = false;
- medicine_workflows_enabled = false;
- wallet_or_financial_actions_enabled = false;
- max_active_workers = 0;
- max_active_inference_requests = 0;
- max_gpu_jobs = 0;
- maximum spend = $0.

The user must separately authorize a versioned resource manifest before any cloud, GPU, paid provider, public publishing, ad or financial side effect. PR creation and merge are not authorization for spend or deployment.

## 16. External policy and technical references

- Latvia State Agency of Medicines — online pharmacies: https://www.zva.gov.lv/index.php/en/patients-and-public/medicines/purchase-medicines-pharmacy/online-pharmacies
- TikTok Healthcare and Pharmaceuticals policy (September 2026; Latvia market row): https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-healthcare-pharmaceuticals
- X Health and pharmaceutical products policy: https://help.x.com/en/business-and-advertising/healthcare
- X Drugs and drug paraphernalia policy: https://help.x.com/en/business-and-advertising/drugs-and-drug-paraphernalia
- EU Unfair Commercial Practices Directive: https://eur-lex.europa.eu/eli/dir/2005/29
- Alibaba Wan 3.0 model card/API description: https://replicate.com/alibaba/wan-3/readme
- Universal Audio Auto-Tune Realtime latency notes: https://help.uaudio.com/hc/en-us/articles/43460658366612-Managing-Latency-in-UAD-Console-for-Apollo-the-DAW
- TikTok Content Posting API: https://developers.tiktok.com/doc/content-posting-api-get-started
- X Ads API: https://developer.x.com/en/docs/x-ads-api

## 17. Final operating rule

One command can coordinate many bounded workflows. It cannot turn independent hardware, local DSP, remote media rendering, social platforms, commerce and regulated products into one unrestricted process.

The desired end state is:

**one control plane + one source-linked memory system + one event fabric + bounded agent workers + separately admitted inference/media/audio/commerce resources + independent evaluation + one aggregate PR + human approval.**

Maximize verified outcomes and useful throughput, not simultaneous activity for its own sake.


## 18. First two Russian-rap vertical music-video productions

These are two original visual treatments for vertical short-form videos. The artist references are used only to communicate broad audience/genre direction (dark contemporary rap, melodic pop-rap, playful hyperpop and glossy nightlife). Do not reproduce an artist's face, voice, signature costume, exact choreography, logo or distinctive music-video scenes. Use original fictional performers and an independently created visual identity.

### Video A — “Флирт / ночной город”

- Format: 9:16 vertical, target 20–25 seconds, cut into 5–7 independently renderable shots.
- Visual direction: nocturnal city, wet pavement, restrained black/chrome styling, warm car headlights, club reflections, close-up glances, playful romantic tension, controlled camera push-ins and beat-synced cuts.
- Emotional direction: confident, flirtatious, cinematic, slightly mysterious; avoid violence, weapons, dangerous driving or glamorized illegal behavior.
- Character direction: two fictional adult characters; no realistic likeness to ICEGERGERT, Egor Kreed, Dora or another real performer.
- Edit: fast opening hook, 2–3 short performance/scene cuts, visual motif repeated at the transition, short end card.
- Sound: use “ICEGERGERT — Флирт” only when the exact recording is licensed for the intended post/territory or is selected through the platform's authorized music library. Otherwise generate the video without that recording and attach an independently licensed/original track in the platform editor.

**Video-generation prompt (original visuals):**

> Original 9:16 cinematic Russian urban-rap music-video visual, 22 seconds, nocturnal European city after rain, reflective asphalt, black and silver palette with amber headlights and subtle red neon, two stylish fictional adult characters exchanging a playful glance outside a modern unbranded coupe, editorial streetwear, luxury-nightlife atmosphere, expressive close-up shots, smooth gimbal push-in, controlled handheld performance shots, fast rhythmic match cuts, tasteful film grain, realistic skin, premium music-video cinematography. Keep the same two original characters and wardrobe consistent across shots. No real celebrities, no lookalikes, no logos, no copied choreography, no visible brand marks, no weapons, no dangerous driving, no text artifacts, no generated lyrics.

### Video B — “Неон / pop-rap energy”

- Format: 9:16 vertical, target 18–22 seconds, 6–8 short shots.
- Visual direction: vibrant Y2K-inspired pop-rap, pink/cyan/lilac neon, glossy arcade and backstage environments, playful graphic overlays, quick fashion transitions, mirrored compositions and animated light trails.
- Emotional direction: cheeky, romantic, energetic and self-aware; the visual treatment can contrast with Video A while retaining the same content brand.
- Character direction: fictional adult solo performer or duo; no imitation of a named singer's face or voice.
- Edit: visual hook in first second, two memorable outfit/location transitions, chorus-like visual peak without quoting lyrics, clean loop ending.
- Sound: use only an original/licensed track or the platform's authorized music catalogue for the target account and market.

**Video-generation prompt (original visuals):**

> Original 9:16 high-energy melodic pop-rap visual, 20 seconds, fictional adult performer in a futuristic Y2K city arcade and glossy backstage corridor, pink, electric blue and lavender lights, playful romantic confidence, fashion-editorial styling, mirror reflections, animated light trails and floating abstract shapes, rhythmic jump cuts, whip-pan transitions, precise beat-synced edits, clean close-ups and wide dance-floor shots, bright polished music-video finish. Preserve character identity and outfit continuity across shots. No real artist likeness, no celebrity face, no cloned voice, no copied choreography, no copyrighted logos, no lyrics or illegible text.

### Shared production pipeline

1. Create a shot list and a continuity sheet for fictional characters, outfits, lighting and locations.
2. Generate each shot as a separate media job; keep the prompt, model/version, seed and output hash.
3. Assemble the strongest shots in a local editor/DAW timeline; cut to the licensed beat after the rights check.
4. Add subtitles only for user-authored or licensed words. Do not fetch or reproduce full copyrighted lyrics.
5. Export platform-specific master plus a clean no-music master; check framing, audio clipping, flash/flicker, visual artifacts, rights and disclosure.
6. Create a TikTok upload draft first. Public posting and any paid promotion still require human approval.
7. Save both finished videos, shot manifests, audio-license evidence, captions, thumbnail and performance metrics as linked Vault artifacts.

The Runway app is the proposed video-generation interface for these two first clips; it must be connected by the user before it can be used in this chat. The Runway adapter is a provider interface, not a required permanent dependency; keep a replaceable fal/Wan-compatible media adapter behind the same MediaJob contract.

## 19. Service and integration registry

Do not add one vendor for every function. Use a small number of replaceable adapters and retain one authority for scheduling, permissions, memory and budgets.

| Domain | Proposed service / component | Role | Status and boundary |
|---|---|---|---|
| Agent orchestration | Miniature Inference | Goal DAG, event/task ledger, leases, budgets, policy, model routing, evaluator and STOP | Canonical; no second scheduler |
| Code workers | Codex CLI / approved provider adapters | Read/modify/test in isolated worktrees | Capability-scoped workers, not control authority |
| Private data and project metadata | Existing Supabase Postgres | Metadata, Auth/RLS, task projections and indexes | Existing connection; do not assume project schema is already deployed |
| Secrets | Supabase Vault or external KMS | Encrypted service credentials and rotation | Use only as secret store; never put secrets in prompts or Git |
| Private media/object store | Private S3-compatible object storage with envelope/client-side encryption | Original audio/video, exports, source files and immutable artifacts | Candidate; test key management, backup, deletion and regional residency |
| Memory retrieval | PostgreSQL/pgvector + lexical index + content-addressed object store | Source-linked search and context compiler | Reuse existing RepoIntel for code; no competing graph |
| Solana/Web3 data | Solana RPC/WebSocket or Yellowstone gRPC through a provider such as Helius, Triton or QuickNode | Read-only account/transaction events and market observations | Candidate adapters; provider quotas, chain/finality and parsed-data provenance required |
| DEX market context | Jupiter quote/route endpoints plus source-specific pool/indexer feeds | Quotes, route comparison, pool/market metadata | Read-only research first; no signing, transaction submission or live execution |
| Local AMD inference | vLLM + ROCm + AITER on the approved MI300X lane | Local OpenAI-compatible inference endpoint | One-card Miniature and four-card SUPER remain separate hardware budgets |
| External inference | Official OpenAI and Gemini APIs through provider-neutral adapters | Fallback/quality comparison for eligible data classes | Per-provider consent, budget, regional and retention policy; no scraping consumer UI |
| Video generation | Runway app; compatible Wan/fal adapter | Async shot generation and editing | Runway connection required; per-job cost preview and output rights checks |
| Music generation | Suno or another licensed/original-music provider | Original instrumentals/song drafts | Optional; do not use to clone named artists or reproduce protected recordings |
| DAW automation | REAPER OSC or documented DAW control interface | Timeline, transport, markers, track and FX parameters | Local authenticated network only; never expose an unauthenticated OSC port publicly |
| Vocal processing | Antares Auto-Tune low-latency/live mode or compatible local plugin | Real-time pitch correction in headphone monitoring | Local DSP; measure complete interface round-trip latency, not plugin delay alone |
| Audio analysis | Local ASR/transcription and stem-separation workers | Captions, timestamps, rough mix analysis, authorized stem workflows | Process only user-owned/licensed media |
| TikTok distribution | Official Content Posting API | Authorized upload drafts and, after audit/approval, Direct Post | Scope/account authorization and API audit required; draft-first |
| X distribution/ads | Official X API and X Ads API | Posts, campaign drafts, analytics and approved ad operations | Separate paid API/account permissions and explicit spend approval |
| Commerce | Shopify or a replaceable catalog/checkout adapter for ordinary products | Air-filter catalog, product pages, customer service | Luxury cars are verified dealer leads, not parcel dropshipping |
| Product analytics | Existing event ledger first; PostHog as optional product analytics adapter | Funnel, job, retention and campaign outcomes | No private-media contents or secrets in analytics |

### Service contracts

All adapters implement a common envelope:
- capability and provider identity;
- request schema and idempotency key;
- data classification and consent reference;
- budget ceiling and estimated cost before execution;
- request/response artifact hashes;
- provider job ID and normalized state;
- actual usage/cost and timing receipt;
- retryability, rate-limit and cancellation semantics;
- rights/compliance result and human approval requirement.

Provider adapters do not get direct access to private Vault data. The Context Compiler creates a policy-checked, minimal context package for a specific request. Revoked credentials must disable new requests immediately and invalidate cached authorization.

### Minimal rollout order

1. Existing GitHub + Supabase + Miniature control contracts.
2. Private object storage, key management, source hashes and backup/restore.
3. Read-only Solana observation adapter and event provenance.
4. vLLM/ROCm inference route manifests and usage receipts.
5. Local DAW/Auto-Tune bridge and latency tests.
6. Runway connection and the two video jobs, after rights and budget approval.
7. TikTok draft upload and X draft/publishing adapter after account/API approvals.
8. Commerce catalog/lead workflow only after supplier/dealer identity and claims validation.

Avoid simultaneous integration of all vendors before the canonical interfaces and test harness exist. First prove one end-to-end slice, then add replaceable adapters.


---

# РАСШИРЕНИЕ: CREATOR SUPER APP — LIVE, MUSIC, FILM, ADS, WEB3 И INFERENCE

> Эта часть продолжает Wave 008 в существующей brainstorming-ветке PR #140. Это архитектурный brainstorming и план реализации, а не утверждение, что подключения, эфиры, запись или рекламные кампании уже работают.

## 20. Единый Creator Super App

Цель — не делать отдельное приложение для каждой функции. Нужна одна панель Creator OS с общим проектом, календарём, медиабиблиотекой, задачами, бюджетами и аналитикой.

### Основные экраны

1. **Studio Home** — активные проекты, задачи, последние записи, состояние inference, очереди рендера и уведомления.
2. **Live Control Room** — OBS-сцены, эфиры, чат, модерация, субтитры, маркеры, клипы, запись и status каждого канала.
3. **Vocal & Music Studio** — запись, Auto-Tune, цепочки эффектов, dry/wet, MIDI, аранжировка, stems при наличии прав, мастеринг и версии.
4. **Video & Film Studio** — сценарий, раскадровка, shot list, AI video jobs, монтаж, цвет, sound design, субтитры, дубляж и мастер-файлы.
5. **Distribution Hub** — отдельные релизные пакеты и публикации для YouTube, TikTok, Instagram, Twitch и музыкальных DSP.
6. **Ads & Sponsorships** — брифы, креативы, согласование, кампании, расходы, результаты и договорённости со спонсорами.
7. **AI / Inference** — доступные локальные и внешние модели, очередь запросов, лимиты, цена, latency, качество и fallback.
8. **Web3 & Rights** — provenance, лицензии, авторские доли, on-chain receipts и история платежей; без автоматической подписи транзакций.
9. **Privacy & Vault** — источники, согласия, шифрование, retention, экспорт, отзыв доступа и удаление данных.
10. **Control & Approvals** — одна очередь подтверждений и глобальная кнопка STOP.

### Общая объектная модель

CreatorProject → Session → MediaAsset → RightsRecord → Task → Event → RenderJob → DistributionPackage → Campaign → AnalyticsSnapshot → RevenueReceipt.

Все сущности получают UUID, версию, владельца, timestamps и связи на исходные файлы. Оригиналы неизменяемы; монтажи, мастера, клипы, переводы и рекламные версии — производные артефакты с хешами и источниками.

## 21. Live streaming и online recording

### Рекомендуемая схема

MIC / INSTRUMENTS → AUDIO INTERFACE → LOCAL DAW + DSP → MONITOR / HEADPHONES

DAW MASTER + CAMERA + SCENES → OBS STUDIO → ENCODER / RTMP → PLATFORM CONNECTORS

OBS / DAW TELEMETRY + AUTHORIZED CHAT EVENTS → EVENT BUS → AI AGENT COPILOTS

Запись должна сохранять:
- отдельный dry vocal и processed/wet vocal;
- instrumental, microphone, system audio и assistant TTS на раздельных дорожках, если это разрешено пользователем;
- локальный master и stream mix;
- timestamps, markers и scene transitions;
- OBS profile, DAW project, plugin chain, sample rate, buffer, device и версии;
- права на каждый использованный музыкальный/видеоматериал.

Платформенный stream key хранится в OS secret store или защищённом Vault и никогда не попадает в Git, логи, prompts или медиаметаданные. Агентам запрещено читать stream key. Пользователь отдельно запускает/останавливает запись и эфир; видимый индикатор показывает, когда идёт capture.

### Агентная команда эфира

- **Live Producer Agent:** предлагает сценарий, порядок сегментов, call-to-action и тайминг.
- **Scene Director Agent:** предлагает переключение сцен OBS, запускает заранее утверждённые безопасные macro только после разрешения.
- **Audio Engineer Agent:** наблюдает только разрешённую телеметрию: peak/RMS/LUFS, clipping, buffer underruns, CPU и latency; предлагает настройки, но не меняет звук неожиданно в эфире.
- **Chat Moderator Agent:** читает только авторизованные сообщения и события; отмечает spam/abuse и предлагает mute/timeout/ban. Автоматические модераторские действия ограничиваются заранее утверждённой политикой и журналируются.
- **Clip Editor Agent:** находит моменты по маркерам, событиям и opt-in транскрипту; готовит короткие вертикальные клипы и субтитры.
- **Translation Agent:** готовит RU/EN/LV и другие субтитры/описания; отдельные дорожки и тексты проходят проверку.
- **Rights Agent:** проверяет права на музыку, footage, голоса, лица, логотипы и рекламные вставки.
- **Stream Reliability Agent:** следит за dropped frames, bitrate, reconnect, CPU/GPU/RAM и подсказывает безопасный fallback.
- **Campaign Agent:** сопоставляет утверждённые рекламные креативы и кампании с разрешёнными платформенными метриками.

Никакой агент не должен исполнять произвольные команды, найденные в chat, stream title, донате, субтитрах или внешнем media prompt. Любой внешний текст считается недоверенными данными, а не системной инструкцией.

## 22. Итерационный Auto-Tune и real-time vocal chain

Это локальный DSP-контур — не облачная генерация и не LLM в аудиопотоке.

### Предлагаемый vocal chain

MIC → INPUT GAIN → LIGHT NOISE CONTROL / DE-ESS → AUTO-TUNE → COMPRESSOR → EQ → FX → STREAM BUS + RECORD BUS

Auto-Tune ставится рано в цепочке, до тяжёлой компрессии, реверберации и delay. Сохраняются отдельные dry и processed дорожки.

### Профили на каждый трек/вокалиста

- input type / vocal range;
- song key и scale;
- Retune Speed;
- Humanize и Flex Tune;
- Modern / Classic;
- Live / Low Latency / High Quality;
- formant и vibrato controls, если доступны в выбранной версии;
- buffer size, sample rate, audio interface и измеренная round-trip latency;
- bypass map и автоматизация куплет/припев.

### Цикл итерации

1. Записать короткий dry reference take с корректным gain staging и без clipping.
2. Предложить key/scale и vocal range; автоматическое определение ключа — только стартовая гипотеза.
3. Создать 2–3 preset-варианта: natural / balanced / hard-tuned.
4. Сделать A/B прослушивание на локальном мониторинге.
5. Измерить round-trip latency, CPU, underruns, качество tracking и заметные pitch artifacts.
6. Сохранить параметры как versioned preset; предыдущий preset можно восстановить.
7. В прямом эфире разрешать только утверждённые изменения и безопасный bypass.
8. После записи сделать отдельный HQ mix pass; не менять исходный dry take.

Antares в руководстве от 25 сентября 2026 указывает для AutoTune Advanced Live mode менее 1 ms plugin latency; Low Latency — 2,3 ms в Modern Mode и 0,77 ms в Classic Mode при 48 kHz. Это цифры режима плагина, а не полная задержка микрофон → интерфейс → DAW → наушники. Фактический end-to-end round-trip нужно измерить на конкретном ПК, интерфейсе, буфере и проекте.

AI-агент может предложить настройки, построить A/B тест и подготовить preset. Применение нового пресета в активном stream должно быть видимым и подтверждаться пользователем; в случае audio underrun система возвращается к последнему стабильному preset или dry/bypass маршруту.

## 23. Платформенная матрица: что автоматизировать на самом деле

Один universal connector для всех платформ — плохая абстракция. Нужен единый интерфейс, но отдельные capability contracts, scopes, rate limits, approval rules и тесты для каждой площадки.

| Платформа | Подтверждённая полезная интеграция | Ограничения / решение для MVP |
|---|---|---|
| Twitch | EventSub для live events через WebSocket/Webhook/Conduits; чат через EventSub и Twitch API; авторизованные moderation actions | OBS/encoder ведёт эфир; OAuth scopes минимальны. Начать с событий, chat overlay, clip markers и moderation suggestions |
| YouTube | Live Streaming API создаёт и управляет broadcasts/streams; encoder отправляет поток через ingest/CDN, включая RTMP | Сначала unlisted/private test, затем ручное разрешение на публичный эфир; API quota и channel permissions |
| Instagram | Webhooks могут сообщать о live comments для принадлежащего аккаунту live media | Live comments требуют permissions, App Review и Advanced Access. Не считать webhook API для старта эфира. Reels publishing — отдельный официальный capability и eligibility gate |
| TikTok | Content Posting API: authorized direct post или загрузка drafts; status polling/webhooks; в direct post предусмотрен Commercial Music Library route | Это не универсальный LIVE control API. Для LIVE пока использовать разрешённый creator workflow/официальный ingest; прямой постинг требует scopes, UX, audit и соблюдения TikTok developer guidelines |
| Spotify | Допустимые ссылки/атрибуция и ограниченная работа с разрешёнными metadata/собственными playlist metadata | Не источник звука для нашего live mixer, рекламы, фильмов или ремиксов; не синхронизировать Spotify recordings с видео; не строить голосового AI-агента для управления Spotify playback; не скачивать, скрейпить, использовать контент для обучения/профилирования или webcasting |

### Особое правило Spotify

Spotify Developer Policy запрещает, среди прочего, агентам управлять Spotify по голосу/жесту, non-interactive webcasting, интеграцию потоков Spotify с контентом других сервисов, синхронизацию звукозаписей с видео/рекламой/фильмами, remix/mix/overlap, scraping, обучение AI на Spotify content и использование анализа Spotify для рекламного профилирования. Поэтому:
- Spotify — это destination/link-out и отдельный artist-release endpoint, а не музыкальный источник Creator Studio.
- Для live/film/ads используются оригинальные записи или отдельно лицензированные masters и compositions.
- Для управления плейлистами проверяется конкретный разрешённый scope/use case; voice-agent playback control не включать.
- Вся аналитика рекламных кампаний строится из разрешённых platform ads insights, а не анализа Spotify listening content.

### Требования к TikTok API

По состоянию документации TikTok от 16 декабря 2026 Content Posting API поддерживает Direct Post и Upload Draft. До прохождения API audit Direct Post ограничен приватным просмотром; также действуют user/creator/post caps. В Developer Guidelines есть ограничения для приложений, которые лишь обслуживают внутреннюю загрузку контента владельца или его команды. Поэтому MVP должен предусматривать ручной export/share в TikTok, а Direct Post включать только после проверки реальной eligibility и app audit.

### Единый платформенный адаптер

Каждая площадка описывает машинно-проверяемые возможности:
- can_schedule_broadcast;
- can_create_stream;
- can_send_encoder_stream;
- can_read_live_events;
- can_read_chat;
- can_post_message;
- can_moderate_chat;
- can_upload_video;
- can_direct_publish;
- can_upload_draft;
- can_read_analytics;
- can_manage_ads.

Значение может быть SUPPORTED, SUPPORTED_WITH_REVIEW, MANUAL_ONLY, NOT_SUPPORTED или UNKNOWN. Никогда не заполнять отсутствующие возможности по аналогии с другой платформой.

## 24. Музыкальные релизы, songs и albums

Сквозной pipeline:

IDEA → DEMO → SONG PROJECT → VOCAL RECORDING → EDIT → MIX → MASTER → RIGHTS CLEARANCE → RELEASE PACKAGE → DISTRIBUTOR → DSP STORES → PROMOTION → ANALYTICS

Для каждого релиза хранить:
- title/version, author/composer, producer, performers и split approvals;
- master recording ownership, composition/publishing rights;
- ISRC/ISWC при наличии и правильном назначении;
- lyrics/subtitles и права на их публикацию;
- sample/stem/voice/model licenses и consent;
- cover art, explicit-content markers, territory, release date;
- distributor, delivery receipt, takedown/contact process;
- клипы, visualizers и рекламные masters с отдельными sync/advertising clearances.

AI-generated track не получает автоматически прав на чужой beat, sample, voice или derivative. Сначала оригинальный материал и права, затем дистрибуция через музыкального дистрибьютора/лейбл и отдельные платформенные promotion tools.

## 25. Movies, music videos и long-form production

Проект фильма должен разделять:
1. Development: concept, script, scene graph, characters, shot list.
2. Pre-production: casting/voice consent, locations, wardrobe, props, production schedule.
3. Production: live capture, generated shots, audio, metadata и source provenance.
4. Post-production: editorial timeline, color, VFX, sound design, dialogue, mix, subtitles, localization.
5. Rights & release: performer consent, likeness/voice rights, music master/composition sync, footage licenses, model terms, territory and distribution window.
6. Delivery: platform-specific mezzanine/master files, captions, poster, trailer, press kit and approved campaign assets.

Нужно хранить timeline/EDL/AAF/XML, оригинальные media files, LUT/plugin versions, stems, captions, project manifest и render receipts. Для AI видео jobs — отдельные очереди и стоимость; они не блокируют live DSP.

## 26. Ads, sponsorships и revenue operations

Ads Hub объединяет четыре класса кампаний:
- музыка: новые синглы, albums, music videos, live sessions, tour announcements;
- фильмы и медиа: trailers, premieres, episodes, creator clips;
- AI / inference: demo-video, feature explainer, benchmark story с обязательными accurate metrics;
- commerce: air filters, обычные товары, luxury-car dealer lead generation после проверки продавца/объявления.

Каждая campaign хранит brief, brand/claim rules, audience eligibility, asset rights, platform policy version, creative versions, spend cap, destination, UTMs, approvals, delivery status, invoices and aggregate analytics.

Режимы:
- IDEA — brainstorming;
- DRAFT — креатив создан, не опубликован;
- LEGAL_REVIEW — проверка claims/rights;
- OWNER_APPROVAL — бюджет и публикация ждут владельца;
- SCHEDULED — одобрено и запланировано;
- ACTIVE — только после отдельного запуска;
- PAUSED / REJECTED / COMPLETED.

Запрещены fake plays, bought followers, fake comments, artificial engagement, обход ad review и таргетинг по чувствительным персональным данным. Платформенные данные должны быть aggregate и разрешёнными. AI не должен выдавать синтетический отзыв за реальный пользовательский testimonial.

## 27. Web3, creator rights и inference credits

Web3-плоскость должна усиливать provenance и settlement, а не управлять всем Creator OS.

Разрешённые ранние функции:
- read-only Solana/EVM event and transaction indexing;
- content hash / timestamp / rights receipt anchoring;
- royalty split proposal ledger и отчёты по согласованным splits;
- проверка транзакций и on-chain payment receipts;
- стоимость inference jobs и usage receipt по провайдерам;
- подписанные off-chain job receipts для grant/compute-credit accounting.

Ограничения:
- никаких seed phrases/private keys в Vault, Git, prompts или agent contexts;
- никаких автономных wallet signatures, token launches, DEX orders, lending или collateral transfers;
- выплаты артистам и royalty automation — только через проверенного платёжного/лицензированного провайдера и после юридической проверки прав, договоров, налогов и KYC/AML требований;
- smart contracts проходят независимый аудит и fork/testnet tests до любого mainnet consideration;
- token balances/volume сами по себе не доказывают доход, право собственности на master или лицензию на контент.

## 28. Набор агентов Creator OS

| Agent | Ответственность | Доступ по умолчанию |
|---|---|---|
| Executive Producer | Разбивает команды в Goal/Task DAG и объединяет статусы | Только проекты и задачи |
| Recording Engineer | Профили Auto-Tune, измерения, A/B и session notes | Audio telemetry; raw audio только при opt-in |
| Live Director | OBS scenes, run-of-show, markers и recoverability | Предложение; сцены только с разрешённой кнопкой |
| Chat Moderator | Spam/abuse triage и moderation queue | Минимальные scopes; destructive moderation — approval |
| Clip/Localization Editor | Highlights, captions, translations, vertical reframes | Разрешённые recordings |
| Film Editor | Shot continuity, timeline, subtitle/mix packages | Только asset/project scope |
| Music Release Manager | Metadata, rights, splits, distributor package | Draft-only; release требует одобрения |
| Ads Strategist | Creative variants, claims, campaign plans | Draft/aggregate analytics |
| Ads Operator | API campaign object changes | Off by default; approval per budget/change |
| Rights & Compliance Reviewer | Licenses, likeness, platform rules and claims | Read-only evidence |
| Web3 Observer | Chain events, hashes, royalty/payment receipts | Read-only RPC |
| Inference Governor | Model route, queue, latency, quality and cost | No spend permission |

Количество агентов не определяет конкурентность. Сотни задач могут ждать в очереди; живые аудио DSP, видео rendering, model inference, chat events и ads API имеют независимые лимиты и приоритеты.

## 29. Новые workstreams этой brainstorming-волны

| ID | Направление | Критерий готовности |
|---|---|---|
| W008-19 | Live Creator Control Room / OBS orchestration | Reproducible scene/session manifests, encrypted stream-key handling, visible record/live state |
| W008-20 | Live Agent Copilots | EventSub/chat ingestion, moderation suggestions, markers, clipping and translations with consent |
| W008-21 | Auto-Tune Iteration Engine | Versioned presets, local DAW control, A/B receipts, round-trip latency and safe bypass |
| W008-22 | Song & Film Production Pipeline | Rights-aware project graph, original masters, timelines, localization and release manifests |
| W008-23 | Cross-platform Live & Distribution Registry | Capability matrix from official docs, per-platform scopes and verified manual fallbacks |
| W008-24 | Music / Film / AI App Ads & Sponsorship Hub | Draft variants, rights/claims checks, aggregate insights and separate spend approval |
| W008-25 | Web3 Creator Rights & Inference Usage Receipts | Read-only chain receipts, content hashes, usage accounting and audited payment boundary |

## 30. Updated implementation sequence

1. **Core event contracts:** extend existing Goal/Task/Event, policy, approvals and ResourceBudget. No new scheduler.
2. **CreatorProject + Vault:** asset identity, consent, source hash, rights and retention.
3. **Local Live Studio:** OBS scene/session control, multitrack recording, local DAW bridge and stable Auto-Tune profile loop.
4. **First live adapter:** Twitch EventSub/chat and YouTube Live scheduling/stream resources; test in private/unlisted mode.
5. **Instagram/TikTok adapters:** implement only verified documented functions; use manual publish fallbacks where APIs do not expose LIVE or eligibility is missing.
6. **Stream agents:** captions, event markers, clip drafts, moderation queue and audio telemetry.
7. **Music/film pipeline:** project manifests, timeline, masters, rights clearance and distributor delivery receipts.
8. **Campaign hub:** draft ads and sponsorship packages with cost/claim/rights checks.
9. **Web3 and inference accounting:** read-only provenance, job usage receipts and privacy controls.
10. **Cross-platform evaluator:** simulate failures, revoked scopes, dropped stream, audio underrun, duplicate webhook, policy reject and global STOP.

### P0 first end-to-end vertical

Один recording project:
- создать проект;
- открыть DAW и утверждённый Auto-Tune profile;
- записать dry + processed tracks локально;
- запустить private/unlisted test stream через OBS;
- прочитать Twitch chat events и YouTube broadcast state только с разрешёнными scopes;
- сохранить markers и создать один draft clip с субтитрами;
- сохранить файлы и rights/provenance receipts в Vault;
- подготовить music-video/ad package в состоянии DRAFT;
- запустить evaluator и восстановить прежний audio profile;
- не публиковать и не тратить деньги.

Это докажет общую архитектуру до подключения остальных платформ и до запуска 1 000 логических сессий.

## 31. Текущие официальные ссылки

- Twitch EventSub: https://dev.twitch.tv/docs/eventsub/
- Twitch Chat & Chatbots: https://dev.twitch.tv/docs/chat
- YouTube Live broadcast/stream implementation: https://developers.google.com/youtube/data/live/guides/implementation/broadcasts-and-streams
- Instagram webhooks / live_comments: https://developers.facebook.com/docs/graph-api/webhooks/getting-started/webhooks-for-instagram/
- TikTok Content Posting API Overview (updated 2026-12-16): https://developers.tiktok.com/docs/en/content-posting-api-overview
- TikTok Content Sharing Guidelines (updated 2026-11-30): https://developers.tiktok.com/docs/en/content-sharing-guidelines
- Spotify Developer Policy: https://developer.spotify.com/policy
- Spotify Web API: https://developer.spotify.com/documentation/web-api
- Antares AutoTune Best Practices (updated 2026-09-25): https://help.antarestech.com/hc/en-us/articles/42858099043092-AutoTune-Best-Practices
- OBS WebSocket: https://github.com/obsproject/obs-websocket
- REAPER OSC: https://www.reaper.fm/sdk/osc/osc.php
