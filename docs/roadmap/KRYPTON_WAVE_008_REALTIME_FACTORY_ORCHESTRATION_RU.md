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
