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

**Current verified Latvia lead (not an award):** LIAA's Innovation Voucher programme is shown as open while funding remains, with up to €25,000 and support intensity varying by voucher type; project deadline is 29 February 2028. The programme supports feasibility research, industrial research/experimental development, design, IP protection, certification/testing and qualified-personnel attraction. Conditions and remaining budget must be rechecked at application time. Official sources: https://liaa.business.gov.lv/en/atbalsta-possibilities/ (programme landing pages may move) and https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts. LIAA programme detail: https://www.liaa.gov.lv/en/article/funding-innovation-vouchers-has-been-increased-and-support-options-have-been-expanded.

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
