# Krypton Money & Intelligence Engine 2.0

**Status:** integrated product/technical specification added to PR #165. Design and contract scope only; not a deployed product, financial institution, GPU service, or autonomous execution system.  
**Product parent:** https://github.com/BobIvans/miniature-infrence/issues/163  
**Three-repository owners:** Miniature Inference = sole control plane; SUPER = workers/runtime; Studious Pancake = read-only RepoIntel/Web3 evidence.  
**Execution gate:** Miniature PR #127 remains OPEN/DRAFT/FROZEN. GPU/cloud dispatch, paid capacity, financial execution, public publishing, deployment and merge remain disabled.

## 1. Product thesis

Krypton is one **offline-first personal AI workbench and commercial platform** that turns locally collected information into searchable knowledge, typed decisions, approved AI tasks, software/media artifacts and measurable commercial services.

The intended loop is:

`CAPTURE → PRESERVE → TRANSCRIBE → LABEL → CONNECT → DECIDE → COMPILE CONTEXT → APPROVE → EXECUTE → VERIFY → MONETIZE`

The user should be able to work offline for long periods, including roughly one hour or more of selected audio/video material, and later synchronize only the chosen records and task context. A local library is not a disposable chat transcript: originals, timestamps, source identity, hashes, edits, decisions and derived artifacts remain traceable.

The commercial vision is not “unlimited cash” or exploitation of financial bugs. It is compounding lawful value: find an unmet need, build an app or workflow, prove that it works, sell it, measure margin, and reinvest. A “global money reset” is treated as an observable research topic (payments, monetary policy, settlement rails, digital currencies and regulation), not as an established secret plan or a source of guaranteed funding.

## 2. One app, one account, one project graph

Use one Krypton workspace with connected views, not independent apps or data silos:

1. **Inbox / Capture** — voice, video, text, files, browser-selected sources and explicit imports.
2. **Library** — local-first media vault, transcript archive, knowledge index, versions and retention controls.
3. **Decisions** — typed DecisionCards, evidence links, confidence, owner, status, due date and follow-up tasks.
4. **Chat / AI Router** — provider-neutral assistant, context selection, model routing, BYOK, local models, usage/price transparency.
5. **Code Factory** — Codex CLI and permitted coding adapters, repo map, task DAG, worktrees, patch review, tests and Draft PRs.
6. **Creator Studio** — lyrics, rhyme, voice takes, real-time autotune, audio tracks, video editing, subtitles, clips and draft publishing.
7. **Offline Music** — playback of user-owned/licensed or lawfully cached audio with playlists, local library and no model call during ordinary playback.
8. **Compute Market** — qualified GPU/CPU/model capacity, quotes, reservations, usage receipts, tenant limits and pricing.
9. **App Market / SaaS Builder** — app templates, API connectors, generated tools, previews, deployment packages and subscriptions.
10. **Web3 Intelligence** — public chain/token/pool observations, wallet analytics from user-selected public addresses, protocol research and offline/paper simulations.
11. **Money & Funding Observatory** — public rates, payment rails, stablecoin/CBDC regulation, grant opportunities, funding eligibility, runway and unit economics.
12. **Growth / Distribution** — TikTok and other authorized channel drafts, asset-rights tracking, campaign experiments and analytics.
13. **Billing / Wallet Connections** — invoices and PSP/CASP integrations; Krypton does not hold user seed phrases or silently act as a custodian.
14. **Admin / Security** — grants, consent, data export/deletion, tenant boundaries, spend budgets, audit trail and global STOP.

All views use the same Workspace, Project, SourceAsset, DecisionCard, Task, Artifact, RightsEvidence, UsageReceipt and ApprovalReceipt identifiers.

## 3. Offline capture, library and decision compiler

### 3.1 Capture and preservation functions

- Record selected microphone input and import owner-selected audio/video/files.
- Accept explicit browser-selected pages, user-selected text, authorized GitHub repository data and user-authorized messaging exports/connectors.
- Store original bytes or a source reference, source URI, capture time, device, duration, codec, language hint, consent reference, SHA-256, retention and sync status.
- Chunk large media, write a local manifest, checkpoint progress and resume interrupted uploads without duplicating artifacts.
- Maintain local playback/preview and metadata access without a provider request.
- Preserve original media immutably; edits, normalized audio, derived clips and transcripts are separate child artifacts.
- Never silently collect all browser tabs, cookies, account tokens, hidden ChatGPT DOM/history, private Telegram channels, OS audio, calls or screen content. A source must be selected and authorized.

### 3.2 Transcription and enrichment

- Local ASR first when the device/runtime supports it; cloud ASR is an optional, explicitly approved job.
- Word/segment timestamps, language detection, diarization/speaker labels with confidence, punctuation and transcript correction.
- Audio/video metadata, chapter/scene markers, keyframes and user-approved frame summaries.
- Searchable full text, tags, project/topic labels, named-entity candidates, references, duplicate detection and source-to-output provenance.
- Batch operations must handle at least a one-hour user-selected media item through chunking, resumable jobs and partial-result checkpoints. This is a target acceptance test, not a current performance claim.
- Labeling and transcript corrections must be reversible and retain the original output plus model/version evidence.

### 3.3 Typed decisions and knowledge graph

A transcript or idea does not automatically become an instruction. The compiler extracts candidate records:

- `IDEA`: new possibility.
- `TASK_REQUEST`: requested work with actor/scope/acceptance criteria.
- `DECISION`: an owner-confirmed choice.
- `EVIDENCE`: a sourced observation.
- `BLOCKER`: missing dependency, approval, rights, credentials or evidence.
- `QUESTION`: an unresolved issue requiring research or owner input.

Each `DecisionCard` contains source references, timestamp/segment, faithful text, normalized interpretation, confidence, status (candidate/confirmed/rejected/superseded), project, dependencies, owner and next action. User confirmation is required before a model inference becomes a binding decision or broad policy.

The knowledge map links `SOURCE → TRANSCRIPT → TOPIC → IDEA → DECISION → TASK → RUN → ARTIFACT → TEST → EVALUATION`. Search results must point back to exact source segments/files and hashes. Do not destroy rejected ideas: keep them searchable with reason and provenance.

### 3.4 Selective online handoff

The default is **offline/private until selected**. The user or a bounded policy chooses what may leave the device:

1. Build a minimal ContextPack from the selected source segments/files.
2. Show destination provider/model, redactions, estimated input/output cost and retention/data-handling warning.
3. Remove unrelated personal/account data and secrets.
4. Require the relevant outbound-data grant.
5. Send the pack through the provider adapter; record provider, model/version, request ID, usage, cost and result.
6. Link the answer to original evidence and preserve a separate model-generated artifact.

Do not upload an entire library by default. Local indexing/search/transcription must continue when the network is unavailable.

## 4. AI model, free-access and coding aggregation

### 4.1 Provider-neutral Model Router

Catalog each provider/model with:
- provider and endpoint/API type;
- model ID, revision, capabilities and modalities;
- licence and permitted commercial use;
- input/output price, free-tier rules, context length and rate limits;
- region, data retention/training terms and security status;
- latency, reliability and measured task quality;
- BYOK/service-account support, health and last-verified timestamp.

Route by task requirements (code, reasoning, transcription, embeddings, image/video, translation, local inference), privacy, quality, latency, current lawful availability and cost per accepted result. Support fallback and circuit breakers. Never claim a model is available for sale just because a consumer UI exposes it.

### 4.2 Free-token and credit discovery

The app can discover and catalogue publicly documented free APIs, trial credits, open-weight models, community inference endpoints and grant-backed research compute. For each item, store its exact terms, owner, region, cap, reset semantics, commercial/resale permission, credential model, expiry and evidence URL.

**Permitted supply classes:**
- `OWNED_COMMERCIAL` — company-controlled hardware/services with commercial rights.
- `CONTRACTED_COMMERCIAL` — capacity whose written contract permits the intended resale/hosting.
- `CUSTOMER_BYOK` — the customer's own credentials, used only for that customer and under their provider terms.
- `RESEARCH_GRANT` — purpose-restricted research/innovation access; not sellable unless terms expressly permit.
- `PROMOTIONAL_CREDIT` — promotional credits, not presumed transferable or resellable.
- `PERSONAL_CONSUMER_PLAN` — user-only subscription allowance; never inventory for customer resale.

Do not pool personal ChatGPT/Claude/Gemini subscriptions, share OAuth sessions/API keys, rotate accounts to evade quotas, proxy a consumer login for customers, scrape browser sessions or circumvent rate limits. The provider connector must enforce each service's rules and stop when terms do not allow the intended use.

### 4.3 Codex and coding workers

- Codex CLI is a local coding client: user signs in with their own eligible ChatGPT account or uses a separately permitted API arrangement.
- A customer-facing SaaS coding service must use its own authorized service identity, customer BYOK, or contractually permitted capacity; never relay the owner's personal Go/Codex subscription allowance to paying customers.
- Miniature creates TaskGrant/ChangeIntent, controls repo/path/budget/expiry and records the Task DAG.
- SUPER runs Codex CLI or other coding adapters in isolated worktrees/containers with explicit filesystem and network allowlists.
- Coding roles can be Planner, Implementer, Test Engineer, Security Reviewer and Integrator. Multiple workers are only parallel when paths and task ownership do not overlap.
- Outputs are patches + ArtifactReceipt + UsageReceipt + exact test/evaluator results. Failed or unverified patches do not count as accepted coding output.
- Merge, deploy and public release remain separate approvals. The current unauthenticated TaskGrant preflight is not production authorization.

## 5. Creator, voice, autotune and video

### 5.1 Voice desk

- Push-to-talk and explicit recording; local waveform, transcript and capture indicator.
- Voice commands produce typed intents and task proposals, never unrestricted shell execution.
- Keep dry vocal, monitored/wet vocal, backing track, guest input and final mix as separate tracks.
- Voice identity, performer consent, source asset and derivative rights stay linked to every take.
- Local playback and live monitoring operate without cloud calls.

### 5.2 Real-time autotune and audio processing

- Native low-latency DSP for pitch correction, key/scale, retune speed, formant-preserving shifts, EQ, compression, reverb, delay, monitoring and presets.
- Audio callback must not perform LLM/network/database/file I/O, allocate unpredictably or wait on cloud jobs.
- Background AI may suggest key, BPM, harmony, lyric timing, mix changes or arrangement, but the musician applies or previews changes.
- Preserve dry source and processed render separately. Ordinary DSP/playback must be measurable as zero model/provider calls.

### 5.3 Video and short-form creator workflow

- Import owner-owned/licensed footage; select highlights; transcript-aligned edits; beat markers; 9:16/1:1/16:9 exports; captions, translations, cover and metadata.
- Make TikTok/YouTube/Instagram drafts through official authorized APIs, with account scopes and platform audit requirements.
- Default to draft-only. Publish only after exact account, asset, rights, caption, destination and schedule approval.
- Keep platform downloads, stream ripping, DRM bypass and unauthorized music use out of the system.

### 5.4 Offline music player

- Local files or approved provider downloads where the licence/official API expressly permits offline playback.
- Local playlists, metadata, bookmarks, queue, equalizer, playback speed, background play and user-controlled library sync.
- Do not rip, download, cache or rehost Spotify/YouTube streams, bypass ads/DRM or imitate a provider's private playback protocol.
- The competitive proposition is user-owned audio + creator catalogue + editing/remix tools + offline-first library, not unauthorized copying of commercial streaming catalogues.

## 6. Compute marketplace and pricing engine

### 6.1 Product model

Sell an evidenced compute service, not an abstraction called “unlimited tokens”. Catalogue capacity by provider, region, hardware SKU, model/checkpoint/licence, quantization, runtime, context, concurrency, availability window and service-level evidence.

A capacity offer must identify whether it is:
- dedicated GPU instance/hour;
- shared inference endpoint with bounded concurrency;
- model/API usage by input/output units;
- coding task/run with verified result;
- media processing minute/job;
- storage/egress;
- contracted reserved capacity.

### 6.2 Metering and price calculation

Record input tokens, output tokens, cache tokens, GPU seconds, CPU seconds, storage GB-hour, egress, retry/failure and accepted output independently. Do not conflate prefill/input tokens with generated output tokens.

Suggested quote formula:

`Customer price = metered variable cost + allocated fixed cost + risk/reliability reserve + support + target gross margin`

Before listing an offer, verify:
- supplier cost and commercial/resale permission;
- measured sustained capacity and p50/p95 latency;
- model-quality and security acceptance;
- tenant isolation, hard quotas, cancellation and STOP;
- overage, failed-run and refund policies;
- gross margin at realistic utilization, not theoretical peak tok/s.

A no-cost grant cannot be silently marked as commercial inventory. Capacity quotes expire and are versioned. If exact capacity is unavailable, show “waitlist/quote required”, not an invented number.

### 6.3 Customer packages

Use packages as price hypotheses, not promised token bundles:
- Trial / developer sandbox;
- Solo BYOK;
- Builder coding workspace;
- Creator media workspace;
- Team workspace;
- Studio shared commercial compute;
- Enterprise reserved capacity (quote-only).

Show the actual model/hardware, included metering units, fair-use/concurrency limits, provider costs where appropriate, overage price, retention, SLA and exclusions before purchase.

## 7. App marketplace and SaaS builder

- App/function catalogue with manifest, input/output schema, owner, risk, permissions, price and test fixtures.
- Connectors for GitHub, Codex CLI, model providers, local storage, transcription, media tools, calendar, email, payments, analytics and official social APIs.
- A user prompt produces a FeatureSpec, acceptance tests and bounded implementation DAG.
- Reuse canonical Miniature tasks; SUPER builds/test-runs; Studious provides read-only evidence where relevant.
- Generate isolated app previews and Draft PRs; production deploy only after owner approval.
- Offer first-party Krypton modules and third-party apps only with connector authorization, published terms, data processing and revenue-sharing agreement.
- Marketplace billing uses payment-provider checkout/invoicing. Provider connector secrets are scoped and never exposed to coding agents.

## 8. Web3 and global money system observatory

### 8.1 Read-only intelligence

- Public token/pool/protocol/chain identity, prices, liquidity, fees, volumes, funding/treasury disclosures and timestamps.
- Exact chain ID, token mint/contract, pool/program ID, oracle/provider, block/slot and freshness for every observation.
- Wallet portfolio view only from a user-selected public address or authorized wallet connection; never ask for seed phrases/private keys.
- Flashloan/DEX route research using historical/local fixtures, fee/slippage/gas/priority cost modelling and deterministic simulation. All outputs marked paper/shadow/simulation; no transaction signing or broadcast.
- Smart-contract and protocol risk research, audit evidence and source citations.

### 8.2 Money infrastructure and reset research

Track verifiable changes in:
- central-bank policy and public balance-sheet data;
- fiat FX, payment rails, remittance costs and settlement times;
- stablecoin issuer disclosures/reserves and relevant rules;
- tokenized deposits, tokenized real-world assets and market infrastructure;
- CBDC research/legislation/rollout milestones;
- financial inclusion, identity/KYC, sanctions and AML obligations;
- global grants, innovation programmes, compute subsidies and procurement.

Classify claims as `OFFICIAL_FACT`, `MARKET_DATA`, `COMPANY_CLAIM`, `ANALYST_HYPOTHESIS`, `REMOTE_VIEWING/UNVERIFIED` or `DISPROVEN/OUTDATED`. A “global reset” alert must link the primary source and actual event/date. Do not present NESARA/GESARA/QFS, secret funds, remote-viewing claims or “money glitches” as verified funding.

### 8.3 Financial activity boundaries

- Start with invoices, subscriptions and payments through an authorized payment institution/PSP.
- Web3 analytics can be read-only. For regulated crypto services (custody, exchange, trading platform, order execution/transfer on behalf of clients), use a duly authorized CASP or obtain the applicable authorisation before offering the service.
- Keep Krypton non-custodial; no agent-controlled signing, customer fund custody, autonomous trade, borrowing, exchange or settlement.
- No payment exploits, refund abuse, fake identity/transactions, credit manipulation, promo abuse, hidden minting, double-spend tests against live systems or use of payment bugs to obtain money. Test only in provider sandboxes and owned local fixtures, with written permission.

## 9. Capital discovery and funding engine

- Public opportunity crawler for grants, accelerator programmes, research access, compute credits, procurement, competitions, investor programmes and customer-funded pilots.
- Eligibility filter by Latvian/EU company status, SME/startup criteria, sector, TRL, IP ownership, co-financing, geography, applicant type and remaining programme budget.
- Evidence pack from company/project facts, budgets, work packages, CVs, milestones, impact, quotations and prior awards.
- Deadline tracker, application checklist, missing-document warnings and reminder workflow.
- Separate grant, equity, debt, revenue, customer prepayment, cloud credits and in-kind support. Do not book grants/credits as revenue or transferable compute inventory.
- AI may prepare drafts and calculations but a human signs/submits declarations and accepts grant obligations.

**Current verified Latvia lead (not an award):** LIAA's Innovation Voucher programme is shown as open while funding remains, with up to €25,000 and support intensity varying by voucher type; project deadline is 29 February 2028. The programme supports feasibility research, industrial research/experimental development, design, IP protection, certification/testing and qualified-personnel attraction. Conditions and remaining budget must be rechecked at application time. Official sources: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts. LIAA programme detail: https://www.liaa.gov.lv/en/article/funding-innovation-vouchers-has-been-increased-and-support-options-have-been-expanded.

## 10. Repository architecture and runtime ownership

- **Miniature Inference:** sole workspace/project/task identity, Task DAG, grants, ChangeIntent, approvals, STOP, EventStore, canonical memory, provider/budget/usage ledger, price catalogue and product UI/API.
- **SUPER:** isolated worker runtime, Codex/CLI adapter, inference engines, AMD hardware qualification, audio/video/ASR/DSP workers, model/provider connectors and measured execution receipts.
- **Studious Pancake:** canonical RepoIntel context, exact-SHA evidence, public Web3 and market-data research, offline/paper route simulation. No wallet signer, live trade or customer scheduler.
- No duplicate scheduler, memory database, provider cost ledger, wallet ledger, media engine or graph.

### AMD / DeepSeek candidate lane

The AMD + DeepSeek-V4.1-Flash-1214 combination is a candidate serving profile, not yet a qualified production offer. A future qualification manifest must pin exact checkpoint/revision/tokenizer hash, vLLM commit/container digest, ROCm version, GPU SKU/device IDs/topology, quantization, host RAM/pinned-memory and NVMe requirements, serving config, context length and measured workload. The published vLLM MI300X recipe points to TP4 with Engram CPU offload; verify the exact 1214 checkpoint on the pinned ROCm build rather than transferring benchmarks from another checkpoint. Do not launch GPUs/cloud until #127 is reconciled and a separate hardware GoalContract is approved.

### Codex CLI path

The intended coding loop is Krypton task → Miniature grant + exact repo/path scope → SUPER isolated worktree → Codex CLI/local coding adapter → tests → independent evaluator → ArtifactReceipt/UsageReceipt → Draft PR. Local Codex CLI execution is distinct from selling AI compute. Personal subscription capacity is not customer inventory. The app can launch a local CLI through an explicitly installed desktop companion; a browser-only page cannot silently run arbitrary local shell commands.

## 11. Pricing and business experiments

Test three independent revenue lines before bundling them:
1. **Krypton workspace SaaS:** seats/workspace/month for capture, library, decisions, coding orchestration and creator workflow.
2. **Qualified compute:** separately priced inference/compute with visible measured units, supplier rights, limits and margin.
3. **App marketplace:** subscription or usage fee for third-party/first-party tools, subject to publisher rights and revenue terms.

Potential add-ons: media minutes, storage, team collaboration, reserved GPU, enterprise retention/region policy, private deployment and integration support.

Run experiments against explicit cohorts and success metrics:
- Activation: time from first capture to first useful transcript/DecisionCard.
- Retention: weekly active projects and recurring workflows.
- Coding: accepted patches/task, clean-checkout test pass rate, cost per accepted patch, p50/p95 latency.
- Compute: utilization, output tokens/s, accepted task/hour, cost/accepted task, gross margin, queue time and failed-run rate.
- Creator: export completion, repeat edits, rights-review pass rate and creator retention.
- Marketplace: app install-to-activation, paid conversion, churn, support burden and net revenue.
- Capital: submitted eligible applications, award rate, grant dependency and post-grant commercial viability.

No “unlimited compute” or guaranteed return claims. A target price is not a price until costs, contract rights and service levels are measured.

## 12. Phased delivery

**Phase 0 — offline value (first usable MVP)**
- Local capture/import; local searchable library; hour+ chunked ASR/transcript; labels and source links; DecisionCards; offline queue and selective outbound ContextPack.
- User-facing privacy and STOP controls; backup/export/delete.

**Phase 1 — online intelligence and code**
- Provider catalogue with terms; BYOK/local routing; one Codex CLI adapter; repository map; isolated worktree; tests; receipts; Draft PR.
- No consumer-quota pooling and no production dispatch until signed TaskGrant verification is complete.

**Phase 2 — creator and media**
- Real-time native DSP/autotune; dry/wet tracks; video highlight/captions; local preview; official platform draft adapters.
- Rights ledger and independent review before monetization/publication.

**Phase 3 — compute and app marketplace**
- Qualified owned/contracted compute offers; metering, tenant isolation, pricing, quota/STOP and billing through a payment provider.
- App catalogue, signed manifests, permission declarations, sandbox tests, publisher workflow.

**Phase 4 — Web3 and global money integrations**
- Read-only data, source provenance, paper simulations and compliant provider connections.
- Any regulated service requires licensed partner or authorisation, legal review and separate security acceptance.

**Phase 5 — expansion**
- International provider supply, regional deployments, enterprise, creators/studios, developer marketplace and capital partnerships only after product-market fit, legal reviews and audited unit economics.

## 13. Minimum acceptance suite

1. A selected one-hour media item can be imported, chunked, hashed, transcribed and searched offline; interrupted work resumes and creates no duplicate source.
2. Every transcript segment/tag/DecisionCard points to exact source and timestamp; corrections preserve provenance.
3. A typed DecisionCard can be confirmed, rejected or superseded; no draft idea silently triggers a task.
4. Only selected ContextPack data can leave the device; user can inspect destination, data, redactions and estimated cost.
5. Offline playback and native DSP produce zero AI provider calls.
6. Codex CLI task can only run inside its granted repo/path/worktree with resource budgets; no grant = no mutation.
7. Provider discovery distinguishes free API, personal plan, BYOK, grant, promotion, owned and contracted commercial supply; prohibited/resale-unknown capacity cannot be sold.
8. Every compute run produces measured usage and cost receipts; prices cannot exceed approved customer caps.
9. Web3 test mode uses pinned historical/local fixtures and cannot sign/broadcast.
10. Payment sandbox rejects replay, amount/target mutation, idempotency collision and unauthorized refunds/settlement.
11. Creator publish path is draft-only by default and rejects unknown/denied rights.
12. Tenant isolation, data retention/deletion, secret redaction, revocation and global STOP are tested.
13. No UI copy says “unlimited”, “guaranteed profit”, “secret reset funds” or “free compute for resale” without independently valid evidence.

## 14. Research references and compliance checkpoints

- LIAA Innovation Voucher: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- LIAA Innovation Voucher programme changes: https://www.liaa.gov.lv/en/article/funding-innovation-vouchers-has-been-increased-and-support-options-have-been-expanded
- LIAA startup support: https://liaa.business.gov.lv/en/support-opportunities/start-support
- EU AI Act timeline: https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/when-does-ai-act-go-effect-what-its-timeline-implementation
- Latvijas Banka crypto-asset service provider authorisation: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers
- ESMA MiCA transitional period statement: https://www.esma.europa.eu/sites/default/files/2026-04/ESMA75-113276571-1679_Statement_on_the_end_of_transitional_periods_under_MiCA.pdf
- European Commission digital euro framework update: https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2481
- OpenAI Codex with ChatGPT plan: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- OpenAI Services Agreement (account, API key and usage-limit restrictions): https://openai.com/policies/services-agreement/

This specification is not legal, tax, investment or grant-award advice. Recheck laws, programme availability, provider terms and prices before launch or application.


## 15. Superpower layer — capabilities that compound

Krypton should feel like a personal and company-wide capability multiplier. These are engineering goals with measurable acceptance criteria, not claims of unlimited money, flawless prediction or autonomous authority.

1. **Persistent external memory:** searchable, source-linked recall across permitted chats, notes, repos, media, decisions and project events. Preserve the raw archive and rejected ideas; never replace the source archive with one lossy summary.
2. **Offline-first continuity:** capture, transcription, tagging, retrieval and local playback continue without internet; synchronization resumes safely and idempotently.
3. **Intent-to-execution compiler:** voice/text request → DecisionCard → GoalContract/TaskSpec → dependency DAG → authorized workers → tests/evaluation → artifact and usage receipts.
4. **Universal app/function fabric:** typed connectors and app manifests make permitted browser APIs, CLI tools, model endpoints, creator platforms, business systems and payment providers composable.
5. **Org-wide swarm:** a single company operating model with specialized teams, independent evaluators, clear ownership and one serialized integration lane.
6. **Elastic compute routing:** route each task to local CPU/GPU, owned accelerator, contracted cloud, customer BYOK, or authorized API according to privacy, quality, latency, cost and legal terms.
7. **Self-improving product loop:** monitor user pain and product metrics, propose features, make isolated prototypes, evaluate, stage and request release approval. No self-changing permissions or production policy.
8. **Revenue and capital flywheel:** turn useful artifacts into paid pilots/subscriptions/compute/app sales, measure contribution margin, then reinvest a bounded amount into capacity and research.
9. **Creative intelligence:** generate original hooks, lyrics, audio/video variants and humorous ads; compare against licensed/publicly available trend evidence and measured audience results.
10. **Global financial observatory:** monitor official macro, payments, FX, stablecoin, tokenization and policy data with event timestamps and confidence labels.
11. **Frontier/space programme:** build a commercially useful space-data/compute application and research-access funding track; treat personal spaceflight as a long-term, separately funded milestone.
12. **Human command and safety:** one visible STOP, action preview, revocable grants, audit trail, budget ceilings, privacy controls and human approval at consequential boundaries.

A “superpower” is counted only when a repeatable workflow produces a verified result with measurable improvement (time saved, cost, accuracy, revenue, reliability, or user value).

## 16. The Krypton company swarm — entire organization

Miniature owns the only company Task DAG, scheduler, policy, canonical memory, usage ledger, approval inbox and STOP. Teams are logical roles, not separate schedulers or independent authorities. SUPER runs approved worker tasks; Studious supplies read-only evidence.

| Team / virtual function | Core work | Required output |
|---|---|---|
| Executive / Portfolio | goals, priorities, capacity allocation, dependencies | owner-approved GoalContracts and weekly portfolio review |
| Intelligence / Research | market, technology, policy, competitor, opportunity radar | sourced EvidenceCards with freshness/confidence |
| Product / Design | customer interviews, UX, PRD, pricing hypotheses | validated FeatureSpecs and acceptance tests |
| Software Engineering | frontend, backend, integrations, infrastructure | isolated patches, tests and Draft PRs |
| AI / Model Research | model catalogue, quality/latency/cost benchmarks | pinned model cards and evaluation receipts |
| Compute Operations | AMD qualification, queues, capacity, reliability | device health and measured usage receipts |
| Security / Privacy | threat model, grant checks, secret boundaries, abuse testing | independent findings and release gates |
| QA / Evaluation | unit, contract, integration, adversarial and clean-checkout testing | reproducible evaluation receipts |
| Creator / Music | writing, rhyme, audio, DSP/autotune, mix, stems | rights-aware audio/artifact versions |
| Video / Podcast | recording, transcription, editing, shorts, captions | timestamped project assets and previews |
| Growth / Ads | trend monitoring, creative experiments, landing pages | draft campaigns and incrementality reports |
| Sales / Customer Success | leads, pilots, onboarding, retention, support | CRM evidence, paid pilot and churn reasons |
| Finance / Pricing | cost accounting, margins, runway, invoices | reconciled unit economics and price versions |
| Funding / Partnerships | grants, accelerators, compute access and investors | eligibility matrix and owner-reviewed application pack |
| App Marketplace | app registry, publisher onboarding, reviews, revenue share | signed manifests, permission declarations and test receipts |
| Web3 / Financial Intelligence | read-only on-chain data, protocol research, paper simulation | exact-chain evidence and non-executable simulation report |
| Space / Frontier R&D | satellite-data applications, research compute, mission partnerships | customer-backed feasibility study and funding dossier |
| Legal / Compliance | platform/provider terms, licences, EU/Latvia rules | jurisdiction- and capability-specific compliance checklist |

### Swarm execution rules

- Every task declares owner team, accountable human, repo/path ownership, input source hashes, dependencies, expected artifact, acceptance tests, budget and expiry.
- Independent read-only research and CPU fixture tests can run in parallel. Shared-file mutation has one writer; use isolated worktrees and branch leases.
- A separate evaluator challenges factual claims, rights, security and test quality. The implementer cannot mark their own result independently verified.
- Children inherit parent scope, expiry and budget; agents cannot enlarge grants, add providers, create spend authority or change policy.
- Progress is event-driven. Urgent blockers/owner decisions go to the operator; routine progress to Workbench; code/test traces to PR history.
- Native agent sessions are counted only with real worker/session identifiers and TaskReceipts. Parallel API calls are not autonomous agents.
- Current PR #127 frozen state and unauthenticated TaskGrant boundary remain hard stops for mutating dispatch and hardware launches.

## 17. Funny Ads Intelligence Lab — observe, predict, create, test

Build an opt-in **Ad Observatory** for public/authorized advertising evidence and Krypton’s own campaign metrics. It should answer: what creative formats are appearing, what makes them engaging, which humour/hook could fit our product, what evidence supports that idea, and what should we test next?

### Inputs and permissions

- X: use authorized Ads API analytics for campaigns/accounts the customer connects, and public organic references only where platform terms allow. X's official analytics documentation supports synchronous short-window reporting for near-real-time optimization and asynchronous jobs for larger historical reporting.
- TikTok: use Creative Center as a discovery surface for public trends, top ads and creative examples. Use approved TikTok Marketing/Organic/Symphony interfaces for customer-authorized campaign and creative workflows; do not rely on undocumented Creative Center endpoints or scrape authenticated pages.
- First-party: landing page events, consented product analytics, coupon/referral attribution, conversion and customer feedback.
- Never covertly track individual viewers, infer sensitive traits, scrape private accounts, collect personal ad profiles or copy another advertiser's protected video/audio.

### Creative generation

For each product or offer, generate a small test set:
- 3–5 genuinely different concepts, not superficial text permutations;
- 6–15 second video variants where suitable;
- one clear hook, one product benefit and one CTA;
- optional humour, surprise, visual demonstration, creator testimonial or before/after;
- readable captions and branding early in the video;
- unique landing-page/campaign IDs for attribution.

X's current official creative guidance recommends concise copy (often 50–100 characters), 6–15 second video variants, captions, a clear CTA and several creative formats to test. These are starting hypotheses, not universal guarantees. TikTok Creative Center exposes Top Ads, trending hashtags and creative tools including Symphony. See links in Section 23.

### Prediction and learning

- Score candidate concepts using disclosed features: opening-frame movement, hook clarity, relevance, pacing, caption readability, originality, brand fit and past first-party campaign outcomes.
- Return a probability range/confidence label and a reasoned explanation, not a certainty or guaranteed-view forecast.
- Distinguish public popularity from incremental sales; views and likes alone do not prove profit.
- Use small, bounded experiments and holdout/control groups where possible. Do not repeatedly optimize toward clickbait, deception, political persuasion or sensitive-attribute targeting.
- Learn from completion rate, qualified watch time, CTR, conversion, CAC, contribution margin, refunds and negative feedback.
- Keep a human review before account connection, campaign activation, targeting changes or spending. Prepare paused/draft campaigns only until exact approval and spend caps are supplied.

### Fun-to-watch product surface

Offer a user-facing discovery feed of short, clearly labelled *sponsored / public ad examples* and creative breakdowns where reuse/embedding is permitted. Make it entertaining and educational, with “why this hook works” notes. Do not make a covert viewer surveillance product or republish full ads without rights. The feed can also showcase Krypton-created drafts and invite voluntary feedback.

## 18. Music intelligence, rhyme and remix studio

- Support original Russian rap, melodic trap, club, pop and cross-language writing with syllable counts, stress marks, internal/multisyllabic rhyme families, assonance, consonance, cadence, breath points, hook variation and tempo/beat alignment.
- The rhyme engine should propose multiple original lines and explain meter/rhyme trade-offs, while preserving the user's own source text and revision history.
- For an OG Buddha or other named-artist collaboration, use the actual rights-holder-provided stems/lyrics/brief, written asset-level permissions and a human-approved creative direction. A name reference is not proof of permission to use master, publishing, samples, vocal identity or likeness.
- Do not imitate a living artist's exact voice or distinctive signature style. Translate the reference into broad attributes such as melodic Russian rap, punchy internal rhymes, syncopated flow, playful imagery and bass-forward production, then create original lyrics and sound.
- Remix workflow: source intake → rights ledger → stem analysis → tempo/key → original composition/arrangement → dry/wet recording → mix/master → clip variants → rights review → owner-approved release.
- Every output stores source/parent IDs, rights scope, contributor split, territory, term and permitted monetization. Unknown rights mean private draft only.

## 19. Compute-to-cash flywheel and pricing intelligence

Model the business as an auditable loop:

`DISCOVER DEMAND → BUILD/QUALIFY CAPACITY → SELL A DEFINED SERVICE → METER USE → VERIFY VALUE → COLLECT THROUGH PSP → PAY COSTS/TAX → REINVEST APPROVED SURPLUS`

- Compute products can include hosted inference, dedicated GPU hours, coding runs, transcription/media minutes, batch jobs and private team workspaces.
- Sell only capacity actually provisioned or contractually reserved, after load/soak tests and commercial rights verification.
- Every quote displays model/checkpoint, hardware, region, performance basis, queue/concurrency, included units, price version, expiry, overage, storage/egress, refund/failed-run policy and service limits.
- A pricing optimizer may recommend price changes using utilization, supplier cost, demand, support cost, churn, competitor public prices and margin. A human approves price publication and contractual changes.
- Auto-scale only within an explicitly pre-approved owned/contracted envelope and hard monthly/daily spend ceiling. No credit-card use, leasing, cloud/GPU provisioning or paid API spend outside that envelope.
- A “compute abundance” dashboard can show actual free idle local/contracted capacity, grant hours remaining, queue time and future reservations. Never label theoretical, borrowed, promotional, personal-plan or unqualified capacity “unlimited”.

## 20. Space and frontier R&D track

Create a credible bridge between today's AI/compute revenue and future participation in the space economy. Focus first on **space-related products that customers and research programmes can fund**, not on promising an affordable personal spaceflight.

### Commercial product lanes

- Satellite/earth-observation data pipelines for climate, agriculture, logistics, coastal/water monitoring and insurance.
- AI inference on satellite imagery, anomaly detection and time-series intelligence.
- Edge/distributed compute orchestration for remote sites and intermittently connected infrastructure.
- Podcast/video/content and education tools for space/science organisations.
- Secure knowledge, simulation and software automation for aerospace suppliers/research teams.
- Later: mission software, onboard/ground data processing and qualified hardware partnerships.

### Funding and milestones

ESA Space Solutions says eligible Business Applications activities can receive zero-equity support from €60,000 to €3M+ per activity, with technical/commercial guidance and partner access; eligibility depends on the specific call and a viable space-based business application. ESA also runs Business Incubation Centres for space-connected startups. These are application opportunities, not a grant guarantee or personal space-tourism subsidy.

Stages:
1. Build an Earth-observation/data prototype using public/licensed datasets.
2. Find an EU customer with a measurable operational problem.
3. Prepare a feasibility study and pilot with costs, data rights, validation metrics and commercial plan.
4. Apply to matching ESA ACCESS / Space Solutions or relevant EU programmes.
5. Turn the pilot into a paying service; expand to remote/edge compute and aerospace suppliers.
6. Treat a commercial astronaut/spaceflight experience as a separate long-term personal goal funded from lawful, realized surplus or an explicitly dedicated sponsorship—not from customer funds, grant misuse, leverage or speculative token sales.

## 21. Expanded acceptance tests

1. Three independent repo lanes have task owners, exact SHA pins and one Miniature DAG; no duplicate schedulers or simultaneous writes to shared files.
2. The org swarm emits a team board with task state, owner, dependencies, budgets, receipts and blockers; no imaginary agent count.
3. Ad Observatory records each example's source URL, observed date, platform, public/authorized status, rights/reuse status and confidence.
4. Ad prediction is backtested on held-out first-party outcomes and reports calibration/error; it never promises views or profit.
5. Each creative experiment has a unique hypothesis, control/variant, budget ceiling, success metric and stop condition.
6. The music/rhyme engine supports original multi-syllabic rhyme and beat-aligned drafts while preserving source and rights lineage.
7. A named-artist remix workflow rejects any missing/unknown master, publishing, sample, performer or monetization permission.
8. Compute price suggestions are tied to measured supply, costs, rights, utilization and margin; no “unlimited” inventory can be published.
9. Space opportunity claims link to current official programme calls and distinguish space-business grants from personal spaceflight cost.
10. All growth spend, compute provisioning, paid APIs, app-store publication, merge, production deployment, invoice settlement and financial/crypto actions remain behind the exact approval gates.

## 22. Additional operating metrics

- Org throughput: accepted artifacts per day, clean-checkout pass rate, blocker age, rework rate, decision latency and owner interruption rate.
- Swarm quality: independently accepted tasks / completed tasks, source citation coverage, security findings, false-positive rate and cost per accepted artifact.
- Ads: hook hold rate, 3-second/6-second/complete views, qualified watch time, CTR, conversion, CAC, incremental lift, contribution margin and negative-feedback rate.
- Music: lyric acceptance/edit distance, rhyme/meter quality, vocal latency, DSP underruns, creator repeat use and rights-review pass rate.
- Compute: sustained output tok/s by model/hardware, p50/p95, utilization, queue time, accepted jobs, cost per accepted job, gross margin and availability.
- Capital: eligible applications, submission/award status, co-financing, grant-to-revenue dependence, runway and customer-funded R&D share.
- Space: customer pilots, datasets/rights, validated model accuracy, operational savings, programme fit and recurring contract value.

## 23. Additional current official references

- X Ads creative best practices (short copy, formats, captions and short videos): https://business.x.com/en/advertising/creative-best-practices
- X Ads API analytics (synchronous and asynchronous reporting): https://github.com/xdevplatform/docs/blob/main/x-ads-api/analytics.mdx
- X Ads API access and application: https://docs.x.com/x-ads-api/getting-started/step-by-step-guide
- TikTok Creative Center (Top Ads, trends and creative tools; page updated July 2026): https://ads.tiktok.com/resources/help/article/creative-center
- TikTok API for Business / Marketing and Organic APIs: https://ads.tiktok.com/resources/help/article/marketing-api
- ESA Space Solutions funding and current open-call routes: https://business.esa.int/funding
- ESA Space Solutions application criteria and funding ranges: https://business.esa.int/how-to-apply
- ESA Space Applications / Business Incubation Centres: https://business.esa.int/esa-space-applications



## 24. Voice-first accessible PC and Web3 action layer

### 24.1 Input channels

Krypton provides equivalent, user-configurable ways to express intent:
- push-to-talk voice capture with a visible recording indicator;
- local/offline speech recognition where supported, followed by editable transcript;
- typed commands and structured form controls;
- eye-gaze focus/dwell selection through a supported eye tracker;
- deliberate blink gestures only when the user explicitly enables and calibrates that input;
- switch scanning, keyboard shortcuts, touch and standard assistive technology APIs.

Do not require speech, fine motor control or a particular disability profile. Support user-selected speech rate, language, contrast, large targets, focus order, screen-reader labels, captions, switch timing and alternative confirmation.

Windows 11 already offers on-device Voice Access for voice control and dictation, plus Eye Control and gaze APIs for supported devices. Krypton should integrate with the operating system's accessibility layer and add cross-app workflows rather than replacing or intercepting these capabilities. Device requirements and privacy permissions must be checked at runtime. References: Microsoft Voice Access (https://support.microsoft.com/en-us/accessibility/windows/voice-access/use-voice-access-to-control-your-pc-author-text-with-your-voice), Eye Control (https://support.microsoft.com/en-us/accessibility/windows/eye-control/eye-control-basics-in-windows), eye-tracking privacy (https://support.microsoft.com/en-us/windows/privacy/windows-eye-tracking-and-privacy), and gaze API overview (https://learn.microsoft.com/en-gb/windows/apps/develop/input/gaze-interactions).

### 24.2 Capture → transcript → typed decision → action

The PC companion runs a traceable workflow:
1. User activates push-to-talk, types a command, selects a file, or uses calibrated gaze/blink/switch input.
2. Capture is visibly active; raw recording is stored as a source artifact with local timestamp and hash.
3. ASR produces an editable transcript with timecodes and confidence; the original recording remains immutable.
4. The compiler extracts candidate labels, topics, named tasks, decisions and uncertainties. It distinguishes what the user said from the model's interpretation.
5. The user can confirm, correct, reject or defer a typed DecisionCard. A voice capture is not by itself authorization to perform an external action.
6. The action planner prepares a readable ActionPlan: exact apps, targets, files, text, repo, commands, dependencies, cost/budget, expected side effects and rollback.
7. Approved low-risk tasks can run in parallel; the app displays each task's state, output and cancel control.
8. The result is checked, linked to the original recording and written as an ArtifactReceipt/UsageReceipt plus a new Decision/Event.

### 24.3 Voice/assistive PC command bus

Examples:
- "Record this meeting note, transcribe it offline, label it as compute-financing research, and prepare three DecisionCards. Do not send anything."
- "Open my Krypton repo workspace, inspect the selected issue, create a task plan and ask Codex to prepare a Draft PR. Do not merge."
- "Summarize this video, preserve its source and timestamps, create a short clip draft and wait before publishing."
- "Compare these two compute quotes and calculate the one-year cost. Do not accept the quote or incur an expense."
- "Pause all agents and stop outbound sync."

Actions are typed, allow-listed service commands, not arbitrary blind GUI clicking or unrestricted shell. A native desktop companion can use supported Windows UI Automation/accessibility interfaces and a narrowly scoped local IPC protocol. A browser page alone cannot launch arbitrary local commands or read hidden local files.

### 24.4 Parallel action and human control

- Miniature creates one DAG and assigns isolated task IDs, worktree/device/resource leases and inherited grants.
- Parallelize independent reads, transcription chunks, research, tests and generation tasks; serialize conflicting file edits, payments, account settings and actions against the same external target.
- Each task reports queued/running/awaiting-owner/completed/failed/cancelled, with provenance and a visible stop/pause action.
- One global STOP cancels queued work, requests safe cancellation of running work and blocks new admission; every worker must acknowledge or time out as a blocker.
- The system never interprets accidental voice fragments, stutters, false ASR positives, double blinks or dwell time as consent to pay, publish, merge, delete, trade or sign.
- For high-impact actions require exact payload review plus an accessible, deliberate confirmation. Provide undo/rollback when technically possible.
- Eye gaze/blink signals are local input events, not identity proof, user authentication or cryptographic consent. Use a separate authenticated owner session and step-up method for consequential actions.
- Do not persist raw eye-tracking/gaze streams by default; process locally, minimise retention and allow immediate disable/revoke.

## 25. Solana Actions/Blinks and accessibility-safe Web3 interface

### 25.1 Blinks as a distribution and interaction surface

Use Solana Actions/Blinks as shareable links that return structured action metadata and a transaction for preview. A Blink may be embedded in the Krypton feed, dashboard, creator page or message. It is not a trusted instruction and does not sign a transaction by itself.

Every Web3 Action must show:
- domain and verified app identity;
- chain/network and program IDs;
- exact token mints, account addresses and amounts;
- destination, fee payer, slippage/expiry and any allowance/authority changes;
- quote slot/block, timestamp and stale-data state;
- simulation outcome and all warnings;
- whether the action changes custody, lending, borrowing or token approvals.

Use Wallet Standard and wallet-held keys. The connected address is only a claim until a server verifies an appropriate signed message. Never collect seed phrases, private keys or wallet export files. The wallet owner, not an AI worker or Blink URL, signs and sends. Sources: Solana Actions/Blinks docs (https://solana.com/developers/docs/tools/actions), wallet signatures and fee payer model (https://solana.com/developers/docs/core/wallets), message authentication (https://solana.com/developers/docs/frontend/messages-and-auth) and production signing safety (https://solana.com/developers/docs/core/transactions/signing-in-production).

### 25.2 Flashloan research versus one-year financing

A DeFi flashloan is an atomic transaction pattern: the loan and repayment must complete within the same transaction, otherwise the transaction reverts. It is not a one-year credit facility and cannot be priced as 1.25% annual lending without changing the product into a different kind of loan.

The Krypton Web3 Lab may:
- ingest public, timestamped pool/lender/oracle/fee evidence;
- identify exact chain, token mint, pool/program and lender;
- construct deterministic local-fork or historical-state fixtures;
- model loan premium, DEX fees, gas/priority costs, price impact, slippage, reverts, stale state and repayment;
- compare multiple independent route proposals using the same snapshot;
- run adversarial evaluation and publish a paper/shadow report;
- create a human-readable Blink/Action preview for a permitted user-owned operation.

It must not autonomously borrow, swap, deploy a receiver, sign or broadcast transactions. The current Studious Web3 work remains read-only/paper simulation. Real customer-facing lending, exchange, custody, transfer or execution is a separately scoped legal/regulated product and must be provided through a licensed/authorised partner or after required authorisation. An EU MiCA exemption for a fully decentralised arrangement must not be assumed merely because software uses smart contracts or Blinks; assess actual control, intermediation, custody, advice and service facts. EBA's November 2026 report explains MiCA's scope and its exclusion of services provided without an intermediary in a fully decentralised manner, as well as staking/lending/borrowing activities; this is not a blanket exemption for an operator. Reference: https://www.eba.europa.eu/sites/default/files/2026-11/33382389-2e75-4da8-845c-4201664befe9/Report%20on%20use%20of%20EMTs%20and%20other%20selected%20stablecoins%20in%20decentralised%20finance.pdf.

## 26. Compute Finance Market — a CoreWeave-style financing research lane

This section is a product and pricing design, not an offer of credit or a claim that Krypton has lender capital.

### 26.1 Finance the capacity, not speculative token throughput

The opportunity is to match:
- GPU/accelerator owners seeking equipment or working-capital finance;
- AI customers with signed/reservable compute demand;
- hardware vendors, lessors, infrastructure funds and banks;
- qualified compute operators who can document utilization and cashflows.

Potential structures to research with licensed financing partners:
- equipment lease or sale-and-leaseback;
- secured asset-backed term loans;
- receivables/contract-backed infrastructure finance;
- customer prepayments or reserved-capacity commitments;
- vendor financing;
- project finance for a ring-fenced data-centre/SPV with contracts and collateral.

Krypton can provide a data room, GPU asset register, contract-quality report, demand forecasts, stress tests, covenants/coverage dashboard and lender comparison. It must not present itself as a lender, deposit-taker, investment marketplace, loan broker or arranger without jurisdiction-specific analysis and any required authorisation.

### 26.2 CoreWeave benchmark — disclosed public terms, not a universal quote

CoreWeave's August 10, 2026 announcement and SEC filing describe a $2.6bn delayed-draw term loan facility to finance infrastructure required for customer contracts, including GPU servers. Disclosed SOFR pricing is Term SOFR + 5.50 percentage points; base-rate loans are base rate + 4.50 points. The facility matures on September 1, 2031; the filing also discloses a 0.50% per-annum fee on the average daily undrawn amount. Sources:
- SEC credit agreement disclosure: https://www.sec.gov/Archives/edgar/data/1769628/000176962826000357/crwv-20260807.htm
- Company announcement: https://investors.coreweave.com/news/news-details/2026/CoreWeave-Closes-2-6-Billion-Loan-Facility-Expanding-Financing-Flexibility-for-AI-Infrastructure/default.aspx

An illustrative one-month benchmark from the published CME Term SOFR table was 4.19074% on 21 December 2026. Adding the disclosed 5.50-point spread gives an indicative 9.69074% annual rate before fees and other terms; the actual loan uses the contractually applicable Term SOFR tenor, draw dates, floors, fees and covenants. Benchmark source: https://www.global-rates.com/en/interest-rates/cme-term-sofr/.

At a constant $100,000,000 principal outstanding for a full year:
- 1.25% annual interest = $1,250,000 (interest only; excludes fees, taxes and amortisation).
- 1.25 percentage-point margin over 4.19074% Term SOFR implies 5.44074% = $5,440,740 a year.
- CoreWeave-style illustrative 9.69074% = $9,690,740 a year.
These are arithmetic illustrations, not loan offers or predictions of a future benchmark.

A public Swiss SME corporate-loan page from PostFinance/Kamuno states individually assessed interest rates of 3.5–9.9% and an all-in fee of 1.2–2.5% of the loan. It does not establish that the same terms apply to CHF 100m, GPUs or an infrastructure project. Source: https://www.postfinance.ch/en/business/products/financing/corporate-financing/corporate-loan.html. For a CHF 100m scenario the lender must provide a term sheet, currency basis, draw schedule, collateral valuation, covenant package, fees, amortisation and hedging terms.

### 26.3 Krypton differentiation

Do not try to outspend CoreWeave on day one. A differentiated wedge is:
- serve smaller AI companies, studios, developers and regional operators;
- aggregate a transparent catalogue of genuinely available owned/contracted capacity;
- support multi-vendor hardware and mixed local/remote inference;
- let operators prove capacity with benchmark, uptime, isolation and revenue receipts;
- finance specific GPUs only against independently verified assets and contracted customer demand;
- let customers reserve capacity or prepay for a defined service through an authorised payment provider;
- offer a portable model/coding/media runtime without promising unlimited tokens.

Pricing should be based on verified supply and demand, not on a headline interest rate. Model lender cost, benchmark rate, credit spread, expected loss, collateral haircut, liquidity, arrangement/commitment fees, asset depreciation/obsolescence, insurance, power, cooling, datacentre, egress, operations and utilisation. Compute selling price additionally includes measured cost per accepted task, support, failure reserve and gross-margin target.

A 1.25% rate would be a very aggressive financing hypothesis and cannot be advertised without a funded lender term sheet, loss model, collateral package, borrower credit assessment and legal review. Do not subsidise it from customer funds, grant-restricted credits or unapproved leverage.

## 27. Extra acceptance checks for voice, Web3 and finance

1. A user can operate the primary workflows by voice, typed input, switch scanning or supported eye gaze without a mouse.
2. Accidental/multiple blinks, partial phrases, ASR uncertainty and dwell jitter never confirm a consequential action.
3. Captures retain exact audio source, timestamps, transcript version, user corrections and typed DecisionCard lineage.
4. Parallel task actions are displayed in a DAG with separate cancel states and one global STOP.
5. No web/desktop action escapes the allow-listed app, target, repo, path, budget or local IPC grant.
6. A Solana Blink displays the exact transaction summary and simulation outcome and hands signing to the user's wallet; the worker never receives key material.
7. Flashloan tests run only on deterministic local/historical fixtures and assert atomic repayment/revert behavior; no live mainnet execution.
8. One-year GPU finance is represented as a term loan/lease/receivables contract, not as a flashloan.
9. Finance comparisons show benchmark date, currency, rate basis, spread, fees, amortisation and sensitivity. No single advertised 1.25% rate without an enforceable term sheet.
10. CoreWeave and Swiss comparison rates are clearly identified as disclosed benchmark examples, not indicative Krypton customer offers.
11. Accessibility inputs are privacy-minimised, locally processed where practical, user-controlled and immediately revocable.
12. All funding/credit/loan offers are reviewed by humans and originate from an authorised counterparty.

## 28. New references for accessibility, Web3 and financing

- Windows Voice Access: https://support.microsoft.com/en-us/accessibility/windows/voice-access/use-voice-access-to-control-your-pc-author-text-with-your-voice
- Windows Eye Control: https://support.microsoft.com/en-us/accessibility/windows/eye-control/eye-control-basics-in-windows
- Windows eye-tracking privacy: https://support.microsoft.com/en-us/windows/privacy/windows-eye-tracking-and-privacy
- Windows gaze API: https://learn.microsoft.com/en-gb/windows/apps/develop/input/gaze-interactions
- Solana Actions/Blinks: https://solana.com/developers/docs/tools/actions
- Solana wallet security: https://solana.com/developers/docs/core/wallets
- Solana production signing: https://solana.com/developers/docs/core/transactions/signing-in-production
- EBA DeFi/stablecoin report (Nov 2026): https://www.eba.europa.eu/sites/default/files/2026-11/33382389-2e75-4da8-845c-4201664befe9/Report%20on%20use%20of%20EMTs%20and%20other%20selected%20stablecoins%20in%20decentralised%20finance.pdf
- CoreWeave SEC credit agreement disclosure: https://www.sec.gov/Archives/edgar/data/1769628/000176962826000357/crwv-20260807.htm
- CME Term SOFR reference table: https://www.global-rates.com/en/interest-rates/cme-term-sofr/
- Swiss corporate loan product terms: https://www.postfinance.ch/en/business/products/financing/corporate-financing/corporate-loan.html


## 29. UAE/EU/Swiss group architecture and tax controls

This section is an architectural planning model, not personal tax advice, a tax opinion, a legal entity recommendation or a licence. Select countries, legal forms and activities only after qualified local advice and actual substance, contracts, people, management and customer footprint are known.

### 29.1 Separate functions; do not use an empty tax shell

Potential group functions to assess:
- **UAE HoldCo/IP owner:** holding shares and genuinely developed/owned software IP, strategic group governance and documented licensing.
- **UAE operating SaaS/technology company:** builds and sells Krypton software, workflow automation, software subscriptions and permitted compute services with real UAE management and resources.
- **EU local operating companies:** each hotel, hospital-support, real-estate or property-services activity in the country where the assets/people/customers are; local VAT, payroll, property, healthcare and consumer rules apply.
- **Swiss finance partner:** a FINMA-authorised bank or other appropriately licensed institution supplies regulated deposit, custody, investment, credit or payment services. Krypton provides software, data rooms and workflow orchestration under a carefully reviewed outsourcing/technology agreement. Do not brand Krypton as a private bank or accept deposits/lend to the public unless the relevant licence and capital/regulatory requirements are met.
- **Asset/project SPVs:** ring-fenced property, hotel or compute assets may be held in local entities where commercial, lender and liability rationale supports it; no artificial fragmentation or tax-only entity chain.

A group chart must record beneficial ownership, directors, decision location, staff, premises, IP development and maintenance, customer contracting entity, risk control, funding/capitalisation, intercompany services, transfer pricing and each entity's tax registrations.

### 29.2 UAE 0% tax is conditional

- Standard UAE corporate-tax framework: 0% on taxable income up to AED 375,000 and 9% above that threshold for ordinary taxable persons.
- A Qualifying Free Zone Person may have 0% on **Qualifying Income**, not all global group profits. Other taxable income may be subject to 9%.
- Qualification includes adequate UAE substance, qualifying income/activity, transfer-pricing compliance, audited financial statements and other statutory conditions; registration and filing obligations still apply.
- Do not assume that banking, financing, leasing, property, healthcare or hospitality income qualifies for the Free Zone 0% rate. Test the exact activity, income counterparty, exclusions, de-minimis limits, IP nexus and current Cabinet/Ministerial Decisions before selecting a Free Zone or writing a price/profit forecast.
- Separate branches or subsidiaries only for real business reasons; artificial splitting to multiply tax thresholds or manipulate qualifying status is not a compliant design.
- Cross-border services, withholding, VAT, permanent establishment and Pillar Two rules can still matter. The UAE government says foreign banks operating in Dubai are subject to a 20% tax on annual taxable income under Dubai Law No. 1 of 2024, with a credit mechanism for corporate tax paid; do not put a bank subsidiary in a generic 0% SaaS tax model.
- A founder's personal tax residence is separate from the company's place of incorporation. A UAE company registration does not automatically make a Latvia-resident founder a UAE tax resident or exempt the founder from Latvian tax. VID's published criteria include a Latvian declared residence or at least 183 days in any relevant 12-month period, with treaty tie-breakers and closer personal/economic ties also relevant. A genuine change of residence needs evidence and the applicable authority process.

Official source checkpoints:
- UAE FTA Free Zone Persons conditions: https://tax.gov.ae/en/faq.aspx?keyword=Free+Zone+Person
- UAE Ministry of Finance Corporate Tax: https://mof.gov.ae/en/public-finance/tax/corporate-tax-in-the-uae/
- UAE Government taxation overview and foreign-bank-in-Dubai tax: https://u.ae/en/information-and-services/finance-and-investment/taxation/other-taxes
- Latvian VID residence determination: https://www.vid.gov.lv/lv/rezidences-statusa-noteiksana

### 29.3 Swiss private banking and credit partner boundary

- A private-bank brand, custody, deposit-taking, lending, investment management, payments and financial intermediation are distinct regulated activities. A technology provider may supply software but must not take control of client assets or market itself as the regulated institution.
- FINMA explains when accepting public deposits or offering financing on own account can trigger a bank licence. FINMA's bank licensing page identifies at least CHF 10 million paid-up minimum capital plus a Swiss-managed organisation, capital/liquidity/risk management, independent audit and proper governance.
- A Swiss FinTech licence is not a universal substitute for a bank licence: the specific category is subject to its own limit and cannot simply be assumed to allow deposit-taking while investing funds or paying interest.
- A lower-cost first product is a **Banking/Financing Partner Workbench**: client onboarding checklist, consent-based data room, GPU asset register, contract verification, borrower cashflow and DSCR model, collateral register, covenants, portfolio monitoring, invoice/payment initiation through the partner and auditable approval history. The licensed partner makes credit decisions, holds deposits and performs regulated services.
- AI may prepare risk summaries, compare term sheets and alert on covenant breaches; credit approval, suitability decisions, AML decisions and release of funds remain with the authorised institution and accountable personnel.
- Do not promise 1.25% funding or central-bank pass-through. A policy rate is not a customer credit rate. Price any facility only from a binding term sheet with tenor, benchmark, margin, fees, collateral, drawdown conditions, amortisation, covenants and risk allocation.

Official source checkpoints:
- FINMA bank licensing: https://www.finma.ch/en/authorisation/banks-and-securities-firms/getting-licensed/banks/
- FINMA FinTech and financial-service licensing: https://www.finma.ch/en/bewilligung/fintech/
- SNB current policy rate page and statements: https://www.snb.ch/en/the-snb/mandates-goals/monetary-policy/monetary-policy-strategy

## 30. Krypton FacilityOS — hotel, hospital, residence and shared-space operations

### 30.1 One facility platform, separate operating policies

A property owner/operator can use one interface across:
- luxury hotels, serviced apartments and resorts;
- hospitals, clinics and care facilities;
- apartments, residences and mixed-use buildings;
- social/common rooms, conference/event spaces and coworking areas;
- swimming pools, spas, gyms and water-treatment equipment.

Each location is an independent tenant/property/workspace with its own staff roles, vendors, approved budgets, data-retention policy, devices, access controls, local law and emergency procedures. Hospital patient systems must be logically and operationally separated from hotel guest systems and general consumer AI.

### 30.2 Facility modules and automations

| Module | AI-assisted workflows | Action gate / safety |
|---|---|---|
| Front desk / reservations | availability, room assignment suggestions, multilingual guest messages, check-in task plans | identity checks, payment, room access and refunds follow verified staff/provider policy |
| Housekeeping | room-turnover queue, priority from checkout/arrival/occupancy, linen/supply prediction | human sign-off for room-ready and guest privacy; do not infer guest presence from covert surveillance |
| Maintenance | voice/photo fault report, equipment manuals, work order, vendor dispatch and SLA | emergency hazards immediately route to human/on-call response; workers cannot disable safety systems |
| Procurement | forecast food, linen, filters, medical non-drug supplies, spare parts and approved vendors | purchase orders within an approved amount/vendor/contract; medicine and controlled items require licensed procurement channels |
| Energy / HVAC | occupancy-aware energy suggestions, temperature/air-quality alarms, load forecasts | safety limits and building-management controllers take precedence; preserve manual override |
| Water / pools / spa | filtration and pump telemetry, pressure/flow, sensor readings, test schedule, maintenance alerts | chemical dosing and pool safety use certified controllers, verified measurements and qualified staff; AI recommendation alone cannot alter dosing |
| Apartments | rent/service tickets, repair scheduling, utilities, lease document extraction, resident notifications | access credentials, deposits, eviction, legal notices and refunds need proper authorisation |
| Social / event rooms | booking, capacity planning, cleaning, AV setup, catering and accessibility requests | capacity, fire exits, alcohol/age rules and safeguarding are enforced outside the LLM |
| Hospital non-clinical ops | bed/room turnaround logistics, facilities, equipment maintenance, laundry, catering, staff scheduling and non-clinical stock | clinical prioritisation, triage, diagnosis, treatment, medication, patient discharge and medical device settings remain with qualified clinical personnel and validated systems |
| Finance / revenue ops | occupancy revenue, invoices, approved supplier bills, budget variance, utility costs and monthly reports | no autonomous bank transfer, credit, payroll change or cash release |
| Security / safety | alarm routing, incident reporting, drill plans, access audit and escalation | fire, life-safety, clinical alarms, emergency access and protective systems remain certified, fail-safe and manually operable |

### 30.3 Voice/typed operating workflow

Examples:
- "Room 412 checkout is complete. Prepare housekeeping, inspect the minibar, record maintenance issues and notify reception when ready."
- "The pool circulation pressure is below its safe operating band. Alert facilities, open a work order and keep the system in its certified safe state."
- "Summarise the next 24 hours of room occupancy, staffing and supply shortages. Draft purchase requests but do not place orders."
- "Prepare the hospital's non-clinical equipment-maintenance list. Do not change clinical device settings."
- "Schedule social room B for the residents' event, check accessibility needs, cleaning and capacity, and ask before charging the booking fee."

Input → transcript/typed intent → structured work order → policy and role check → cost/side-effect preview → approval where required → connected system/API/device action → independent confirmation → event/receipt.

### 30.4 Device, API and building integration catalogue

Use vendor-supported interfaces and explicit device identity:
- Property-management systems (PMS), channel managers and booking/guest services.
- CMMS/EAM for maintenance and asset lifecycle.
- ERP/procurement/inventory, supplier catalogues and purchase-order workflow.
- Accounting, invoicing, POS and payment service providers.
- Building Management Systems (BMS), BACnet/IP, Modbus gateways through certified integration controllers, HVAC, energy meters, water/pump telemetry and approved pool controllers.
- Door/access-control platforms, room sensors and guest Wi-Fi only with lawful basis, minimised collection and visible policies.
- Hospital HIS/EHR/CMMS/RTLS and medical-device systems only through approved interoperability and clinical governance; non-clinical automation is the default.
- Messaging, voice and notification channels with staff authentication and quiet-hour/escalation rules.

No generic LLM should directly speak unauthenticated BACnet/Modbus commands or operate a clinical/physical actuator. Use typed device adapters, hard interlocks, constrained setpoints, signed command envelopes, local fail-safe controllers and an independent device-state readback.

### 30.5 Facility data model

Core records:
`Portfolio → Property → Building → Floor → Zone → Room/Asset/Device`

Operational records:
`WorkOrder, Reservation, OccupancyEvent, Inspection, MaintenancePlan, InventoryItem, Supplier, PurchaseIntent, StaffShift, SafetyIncident, SensorReading, ApprovalReceipt, ActionReceipt`.

Every device action includes property/zone/device ID, current state, target state, permitted range, requestor identity, policy version, action expiry, approval, controller response and post-action reading. Store only necessary occupancy and patient/guest data. A speech recording in a room is never implicitly authorised by a facility-management login.

## 31. Healthcare, property and regulated-service safeguards

- GDPR applies to identifiable guest, employee and patient data. Health information is a special category requiring a valid Article 9 condition and suitable safeguards; use minimisation, role-based access, encryption, retention limits, DPIA where required and clear controller/processor agreements.
- AI used for medical diagnosis, treatment decisions, patient triage or other medical-device purposes may fall under medical-device and EU AI Act requirements. Do not market a general property AI assistant as a clinical decision system.
- Clinical staff retain responsibility for diagnosis, treatment, medication and patient discharge; AI can assist with admin/translation/scheduling only within documented hospital governance.
- High-risk physical systems (fire, access, lifts, pool chemistry, gas, medical equipment and critical HVAC) require certified controllers, safety cases, manual override and tested fail-safe modes.
- Dubai virtual-asset activities require the relevant VARA licence before conducting regulated VA activities in or from Dubai, excluding DIFC where another regulator applies. For EU clients, MiCA/CASP permissions and the rules of the actual service also apply. Do not assume the UAE licence passports into the EU.

Sources:
- GDPR official text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EU AI Act official text: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- EU MDR: https://eur-lex.europa.eu/eli/reg/2017/745/oj
- UAE VARA licensed activities: https://www.vara.ae/en/licenses-and-register/licensed-activities/
- EU ESMA MiCA transition statement: https://www.esma.europa.eu/sites/default/files/2026-04/ESMA75-113276571-1679_Statement_on_the_end_of_transitional_periods_under_MiCA.pdf

## 32. Group-wide command examples and permission profiles

- **Owner / Portfolio Director:** read portfolio metrics; plan budgets and tasks; approve contracts, large budgets, financing and deployment; no ability to bypass regulated-role gates.
- **Property Manager:** reservations, work orders, shifts, inventory and quotes for assigned properties; no clinical authority or bank custody.
- **Hospital Operations Manager:** non-clinical logistics and facilities only; clinical users manage clinical systems.
- **Facilities Technician:** selected device readings and constrained maintenance actions for assigned zones; no unrestricted control system write.
- **Finance Controller:** invoices, reconciliations, draft payment batches and budget reports; payment release requires dual control/provider authentication.
- **Bank Partner Officer:** regulated onboarding, credit and custody through the institution's own authorised systems; Krypton receives only minimum approved status/evidence.
- **AI Worker:** task-scoped retrieval and draft recommendations only; no autonomous credential escalation, cash transfer, medical decisions, high-risk actuator write or regulated financial operation.

Voice/text command has to resolve the authenticated person, selected property, allowed role, exact asset/action, budget, safety band, approval and cancellation path. Ambiguous property or target = clarify, not guess.

## 33. Implementation sequence for FacilityOS and group operations

**Stage 1 — asset-light technology demonstrator**
- Build one tenant/property dashboard with rooms/assets/work orders/suppliers.
- Add voice + typed commands and local event capture.
- Implement reservation/housekeeping/maintenance mock connectors with deterministic fixtures.
- Display proposed actions and collect approvals. No live door, medical, pool or payment action.

**Stage 2 — one hotel / serviced-apartment pilot**
- Connect one PMS and one CMMS using vendor sandbox/test tenant.
- Automate room-turnover checklist, maintenance intake, energy reporting, supplier drafts and guest message drafts.
- Human confirms room-ready, guest charges and vendor orders.

**Stage 3 — pools / building systems**
- Start read-only telemetry; validate sensors and calibration.
- Alert and produce maintenance tasks; only later support constrained certified-controller setpoints after physical safety review.

**Stage 4 — hospital non-clinical pilot**
- Begin with facilities, asset maintenance, inventory and scheduling in a non-production environment.
- Conduct DPIA, security assessment, hospital IT/clinical governance approval and interoperability qualification before any patient-connected data.
- Do not implement autonomous clinical decisions.

**Stage 5 — bank/finance partnership**
- Integrate one authorised PSP/bank partner for invoices and account status.
- Later, if the business model requires lending, custody, investment management or virtual-asset services, contract the appropriate licensed institution or begin a distinct licensing project.

**Stage 6 — multi-country portfolio**
- Repeat the validated adapters across properties and jurisdictions, preserving tenant/data separation, local supplier contracts, emergency standards, tax rules and local licences.

## 34. Acceptance tests for legal entity and FacilityOS operations

1. UAE entity record includes actual activities, qualifying-income assessment, substance evidence, transfer pricing and audit status; no blanket 0% flag.
2. Founder tax residency checklist records Latvia declared home, day count, personal/economic ties, treaty evidence and VID process.
3. Group transfer pricing and permanent establishment review exists for every material cross-border service.
4. Banking/deposit/lending and crypto services are not exposed in product catalogue unless legal role and licences are recorded and verified.
5. Facility tenants cannot access another hotel's guest data, another hospital's patient data or another residence's access logs.
6. Voice/typed action preview identifies authenticated operator, location, resource, exact target, cost, side effect and expiry.
7. Guest/patient/employee recordings are consented, purpose-limited and not collected by default.
8. Pool, HVAC, fire, access and medical devices remain in certified safe controllers with human override; model outputs cannot escape allowed ranges.
9. Hospital workflows are non-clinical unless an explicitly governed, regulated clinical system is separately approved.
10. Purchase/payment/credit/lease actions enforce amount, counterparty, budget, dual control and idempotent receipts.
11. Emergency workflow remains available if cloud/model/network is unavailable.
12. Each automated operation records a verifiable post-action readback, not merely a model claim of success.
