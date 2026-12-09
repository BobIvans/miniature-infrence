# Miniature — Everything Agent, Compute Commons and 2027+ Capital Vision

**Date:** 2026-12-09  
**Status:** STRATEGIC VISION / PROPOSED ROADMAP; implementation and funding are not claimed.  
**Stack:** Documentation follow-on to PR #97.  
**Product north star:** Infrastructure for AI builders — one user-controlled workbench for memory, models, agents, compute, applications and verified work.

## 1. Executive vision

Miniature is not intended to be only a chatbot, coding agent, browser extension, GPU broker, Web3 bot or social network. It is a shared control plane and product family that lets a person or organization:

1. Preserve user-selected knowledge and decisions across tools.
2. Recover forgotten goals, unresolved questions, side quests and unfinished work.
3. Build a cited, token-budgeted context capsule for each task.
4. Choose among authorized AI models, agents, local devices and cloud/HPC resources.
5. Coordinate isolated workers and independent evaluators.
6. Turn voice, text, screen demonstrations and approved app data into tasks, software, media and other useful outputs.
7. Verify results, record actual costs and return accepted outcomes to memory.
8. Discover applications, skills, compute providers, commerce and creator opportunities through a transparent ecosystem.

**Core promise:** Build anything. Remember everything the user authorizes. Use the best available model and compute. Let agents do bounded work. Verify before accepting.

The long-term ambition is a global AI-work and compute ecosystem. The company must earn that ambition through working products, users, utilization, verifiable task completion, partner contracts and independently reviewed economics.

## 2. One platform, distinct product surfaces

### 2.1 Miniature Work OS

- Responsive web app/PWA, browser side panel and later desktop/mobile companions.
- One project/user identity with permissioned connectors.
- Multiple independent model sessions (ChatGPT, Codex, Gemini, other providers and local models) connected through a durable project/event ledger.
- Shared task status, artifacts, evidence, decisions and handoffs; never pretend separate providers share one context window.
- User-facing status: what is captured, what will be sent, which model/provider is used, how much it costs and what permissions apply.

### 2.2 Universal Memory Fabric

Three distinct layers:

1. **Source archive:** user-selected imports, original text/media, timestamps, hashes and source identity.
2. **Knowledge/evidence graph:** normalized goals, decisions, tasks, open questions, hypotheses, constraints, partners, funding opportunities, artifacts, experiments and outcomes.
3. **Active context capsules:** small task-specific evidence packages sent to authorized workers.

Source connectors to stage:
- ChatGPT and other AI exports supplied by the user; selected visible conversation capture where allowed.
- Telegram Bot API for messages in chats where the bot is authorized; user-selected Telegram exports for private history. Do not scrape private account sessions.
- GitHub issues, PRs, commits, CI and repository docs through authorized GitHub scopes.
- Browser selected text/page/tab, user-started screen sessions and voice notes.
- YouTube or other feeds through official APIs/authorized metadata or user-selected links; do not assume permission to download or rehost third-party media.
- Local documents, Markdown/JSON, recordings and approved cloud-drive files through explicit connectors.

### 2.3 Goal Discovery / Recall Engine

Do not create a second orchestrator or a separate opaque memory product. This is a bounded service over the existing memory and task ledger.

- Extract explicit user aims separately from assistant proposals and external claims.
- Detect unfinished goals, unanswered questions, side quests, stalled tasks and superseded plans.
- Link every item to a source message, file, PR, URL, timestamp or recording segment.
- Rank by project relevance, urgency, user priority, evidence quality, freshness and estimated completion cost.
- Generate a concise Russian-first/English-capable daily or project mind map.
- Every mind-map node opens evidence and offers safe actions: inspect, summarize, create task, resume, defer, dismiss or delete.
- A recalled goal is not permission to execute it. Require normal admission, budget, permission and human approval gates.

### 2.4 Agent Factory / coding workbench

- Goal contract → task graph → leases → isolated worktree/sandbox → change intent → tests/evaluation → independent review → accepted result.
- One accountable writer per artifact; separate reviewer/evaluator.
- Retry, repair and recovery are bounded by attempt and budget caps.
- Preserve the existing repository ownership: Miniature owns agent/inference execution; Studious Pancake remains canonical RepoIntel owner and the Solana project remains separate.
- Keep production/live actions disabled by default where existing project contracts require it.

### 2.5 Compute Commons and model router

Treat compute access as distinct classes, not one fungible balance:

- Free provider tier.
- Sponsor/grant credits, subject to provider terms and expiry.
- Government/EuroHPC/HPC allocation, with its own eligible hardware and accounting.
- Local/user-owned compute, explicitly opted in.
- BYOK / user-paid provider credentials.
- Miniature-paid commercial compute.
- Partner-provided capacity under written contract.

The router compares model/version, workload, region, GPU/accelerator, VRAM, queue, throughput, latency, quality, cost, data policy, quota and expiry. Credits are not transferable or resold unless the provider contract expressly permits it.

### 2.6 Web3 and developer infrastructure

Separate application family with:
- Solana, Ethereum and Sui adapters.
- Read-only chain/indexer data and protocol state.
- Developer tools, simulations, transaction/contract inspection, security review and reproducible research.
- The existing Studious Pancake project as a specialized integration, not copied into a second codebase.
- Mainnet transaction signing, borrowing, trading, token issuance and broadcasting remain separately permissioned and fail-closed; testnet/fork/simulation/read-only comes first.

### 2.7 Creator Studio and social media

A creator tool first, social network later:
- User-started screen/window capture for tutorials, workflows and reactions.
- Microphone recording, live monitoring, voice effects/Auto-Tune, speech cleanup, captions and translation.
- Original songs, beats, podcasts, voice clips, short videos and multilingual adaptations.
- Topic discovery from user-selected feeds, saved links and official APIs.
- Script, post and video generation; publishing only through authorized APIs or explicit export.
- Playlists and Spotify integration according to Spotify's API and content rights; no extraction or redistribution of Spotify streams.
- Content categories: voice only; voice + beat; original music; tech/coding; education; commentary; entertainment; generated video; podcasts.
- Future social feed may support discovery, sharing, creator pages, analytics, ads and creator payouts after moderation, rights, safety and unit economics are demonstrated.

### 2.8 Regulated commerce is a separate vertical

The user's brainstorm mentions medicine/drug e-commerce across the EU and Canada. This is not a casual dropshipping feature and must not be mixed into ordinary ecommerce.

Only a future lawful healthcare-commerce product may be explored, through licensed local pharmacies/wholesalers, approved products, jurisdiction-specific prescriptions and required import/distribution authorizations. Controlled or prescription medicine distribution must not be facilitated outside lawful licensed channels. Supplements and ordinary consumer goods require separate product classification and claims review. This vertical has a hard regulatory/legal gate before cataloguing or fulfilment.

## 3. Token- and data-efficient memory pipeline

The optimization target is **cost per successfully completed and independently verified task**, not the shortest prompt.

Pipeline:
1. Capture only selected and authorized sources.
2. Deduplicate using hashes and canonical source IDs.
3. Extract structured entities/events with source pointers.
4. Store raw archive separately from normalized facts and task capsules.
5. Run hybrid retrieval: exact lexical, semantic, metadata, source/project, time and symbol/PR search.
6. Rerank for task relevance, freshness, evidence quality and contradictions.
7. Expand only the parent document/source ranges needed for the task.
8. Build a compact cited capsule; show user what is about to be sent.
9. Reuse/cache stable components; invalidate on source/version changes.
10. Write the task outcome, rejected hypotheses, new decisions and unresolved questions back to the ledger.

Use real provider usage reports to populate existing accounting fields:
- `cached_input_tokens`
- `uncached_prefill_tokens`
- `output_tokens`
- `accepted_draft_tokens`
- `rejected_draft_tokens`

Do not create a parallel token-accounting subsystem. Measure input/output categories, cache hit rate, cost, latency, retrieval recall/precision, citation validity, evaluator pass rate, successful task rate and human correction effort.

## 4. Funding thesis: capital, compute and ecosystem resources

### 4.1 Keep four ledgers separate

1. **Cash capital:** grants, equity investments, revenue, loans and contracts.
2. **Compute capacity:** actual GPU-hours, model access, HPC allocations, cloud credits and local compute.
3. **Commercial distribution:** customers, channel partnerships, product marketplace revenue and co-marketing.
4. **Strategic public benefit:** open-source contributions, language access, education, research and public infrastructure.

Do not count construction commitments for a data centre as a grant to Miniature; do not count list-price GPU-hour equivalents as consumed capacity; do not count a credit twice; do not add grant cash and investment equity without labelling their different terms.

### 4.2 Ambitious but uncommitted capital scenario supplied by the founder

Preserve these as a **founder aspiration / negotiating hypothesis**, never as an existing offer, valuation or forecast:

- OpenAI: hypothetical $40B cash investment for 15% of Miniature.
- US/EU private capital: hypothetical $30B for a further 5%.
- US strategic/public programme or consortium capital: up to $30B of capacity, procurement, infrastructure or public-private commitments, not assumed direct unrestricted cash.
- 2027 ambition: $7M equivalent of free/partner-provided compute access, measured using actual eligible capacity consumed.
- Separate technical throughput idea: up to 30B coding tokens. This is a token-volume target, not $30B cash or a known government programme. Define output vs input tokens, model, date range and evaluation quality before making any claim.

Illustrative equity math only:
- $40B for 15% implies about $266.7B post-money valuation and $226.7B pre-money.
- A later $30B for 5% implies $600B post-money and $570B pre-money.
- If these are sequential new-share rounds, founder/previous holders retain 80.75%, OpenAI 14.25%, and the second investor group 5%, before option pool, other dilution or special voting rights.
- A 15% employee option pool or special voting class changes the fully diluted and control picture. It cannot be promised twice or described as free money.

No public evidence currently establishes that OpenAI has offered Miniature $40B, that a US/EU investor consortium has offered $30B for 5%, or that a Trump administration programme has committed $30B to this company. A future OpenAI IPO or a pre-IPO strategic deal is not a funding route that can be assumed. No parent-company shares should be offered in exploratory outreach.

### 4.3 Partner and funding channels to pursue by maturity

**Near-term non-dilutive / capacity routes**
- AMD Developer Program and AMD AI Start-Up Program, based on their different developer/startup eligibility rules.
- Latvian AI Factory Antenna and EuroHPC Playground/Fast Lane/Large Scale, subject to applicant, VAT, technical and call-specific eligibility.
- LIAA vouchers and startup support where company/stage/expense eligibility is satisfied.
- Microsoft for Startups and AWS Activate where legal entity, account, investor or paid-tier requirements are met.
- OpenAI for Startups API credits through the published VC partner/referral route; benefits are not an entitlement to consumer ChatGPT or Codex quota.
- University and research-institution collaborations, including Horizon Europe/EIC where the research and consortium requirements fit.

**US Genesis Mission research route**
DOE announced up to $20M total for the Genesis Mission Platform R&D Partnerships Program, with anticipated awards up to $2M. Relevant topics include data infrastructure, federation and stewardship, scientific frameworks and computational modeling. Applications are due January 15, 2027 at 5 p.m. EST. A lead institution and at least one collaborator are required; consortium membership is required before award, not necessarily before initial application. Miniature's best-fit hypothesis is a research partnership on evidence-backed scientific data/context federation and agent workflows—not an unsupported claim that the programme is a $30B free startup compute grant.

**Larger capital pools / later-stage access**
- VC and growth equity funds.
- Corporate venture capital and strategic technology partners.
- Sovereign wealth funds and public investment entities.
- Family offices and private wealth co-investment syndicates.
- Infrastructure and data-centre investors.
- Private credit / project finance for contracted infrastructure with cash flows and collateral.
- Public procurement and government-backed R&D consortia.
- Development finance / blended-finance structures only for qualifying development impact and eligible geographies.
- M&A/acquisition marketplaces as possible exit or buyer-discovery channels, not assumed grant providers.
- Web3 ecosystem grants and protocol partnerships for open developer infrastructure, not a substitute for regulated investment capital.

These pools have different mandates, diligence, minimum scale, return expectations and legal forms. Large institutional capital is normally accessed through a credible fund manager, eligible consortium, lead investor, procurement contract or proven commercial relationship—not by treating total assets under management as startup grant money.

### 4.4 Growth-rate discipline

The brainstorm asks for 30% annual growth and scenarios up to 300%. Model these as separate sensitivities:
- Base planning case: 30% year-on-year growth in *eligible compute capacity or qualified funding pipeline*, only if supported by signed programme renewals and actual utilization.
- High case: 100% growth, requiring new regions/providers and additional institutional partners.
- Extreme case: 300% growth from a small initial base, explicitly labelled speculative and not used for payroll commitments or investor promises.

Do not claim that aggregate global investment, sovereign funds or public budgets grow 300% yearly. Funding pipeline, awarded capital, available credits, provisioned GPU-hours, consumed GPU-hours and revenue must each have separate denominators and evidence.

### 4.5 OpenAI partnership ask

Start with an attainable technical proposal:
1. Miniature ChatGPT App using Apps SDK/MCP for user-owned memory search, cited context capsules and task/evidence status.
2. A user-controlled browser companion, distinct from the ChatGPT App.
3. A measured Codex/agent workflow pilot; no shared or resold consumer subscriptions.
4. A capped API credit and rate-limit research request if eligible.
5. Joint benchmark/research and developer ecosystem collaboration.
6. Only later, after proof, discuss strategic investment or a scoped joint venture/revenue share.

OpenAI for Startups documents VC referral-based benefits including possible API credits, rate-limit upgrades and technical support. It does not publish a guaranteed $40B investment programme for Miniature.

## 5. Revenue loop and user compute economy

Long-term concept:
`People → useful AI work → reviewed outcomes → customer value → revenue → more compute and better tools`

Potential products:
- Personal/Team Work OS subscriptions.
- Enterprise private memory and audit.
- Paid agent tasks / code-review workflows.
- Compute routing and managed inference.
- Marketplace fees for third-party agents and integrations.
- Creator subscriptions, licensed media tools and revenue-sharing.
- Developer/Web3 infrastructure contracts.
- Compliant, licensed healthcare or regulated commerce only after legal gate.

An optional capacity wallet may display distinct sources (sponsor, grant, local, BYOK, paid, partner). It is an accounting and routing interface, not automatically a transferable token, investment, deposit or promise of yield. Users who voluntarily contribute compute must choose device, workload, time, power and bandwidth caps, see compensation/benefit terms and stop participation. No residential IP resale.

Tokenized assets, pooled funds, profit rights, buybacks, lending and advertised returns require separate financial-regulatory analysis and licensed partners where required. Do not promise 30% or 300% investment returns.

## 6. Ordered delivery sequence

### Phase 0 — source-of-truth and data safety
- Audit existing task graph, control plane, event ledger, provider registry and budget governor.
- Confirm one canonical memory store and one RepoIntel owner.
- Define source provenance, deletion, retention, encryption, consent and export.
- Add source import adapters without background scraping.
- Create fixed retrieval benchmark and context-cost evaluation.

### Phase 1 — Memory + Goal Discovery MVP
- Import user-selected ChatGPT/Telegram exports and selected GitHub/browser sources.
- Parse roles, dates, source links, project IDs, goals, decisions, unanswered questions, constraints, tasks and outcomes.
- Build a clickable mind map with Russian/English labels and evidence drill-down.
- Add task capsule compiler with real token accounting.
- Human approves create/resume/send actions.

### Phase 2 — Agent Shell coding MVP
- One real workflow from request to isolated worktree to tests/review/PR.
- Model/provider adapter and quota-aware admission.
- One writer, one reviewer, bounded retry/budget, replay and receipts.
- Demonstrate a verified repo task before expanding agent types.

### Phase 3 — Audio Follow-Along / Voice Companion
- Implement Miniature-native synchronized TTS first, with exact word/segment timings.
- Add browser adapter for eligible visible ChatGPT read-aloud sessions on a best-effort basis.
- Voice commands, mic transcription, visible recording state and consent.
- Keep ChatGPT's internal playback control optional because no supported public control/timing interface is established.

### Phase 4 — Compute Router / qualification
- AMD ROCm benchmark lane and provider-neutral benchmark contract.
- Exact workload/model/hardware records; distinguish task classes from serving optimizations.
- Route by verified goodput, cost, latency, privacy, quota and availability.
- Add cloud/HPC provider adapters and separate credit ledgers.

### Phase 5 — Web3 Developer Workspace
- Read-only data, simulation/fork, contract/program analysis, security review and test evidence.
- Integrate Studious Pancake through stable APIs/events; no duplicate repository graph.
- Keep live signing/trading/borrowing disabled until separately approved and audited.

### Phase 6 — Creator Studio
- Screen tutorials, audio recording, low-latency voice monitoring/effects, transcription, captions, translation and original media.
- Creator rights and licensed catalogue management.
- Topic-to-script-to-video-to-export workflow.

### Phase 7 — Distribution / social network
- Public profiles, feed, search/recommendations, creator analytics, moderation, appeals, content provenance and rights enforcement.
- Official publishing integrations and user-authorized cross-posting.
- Build a competing social platform only after creator workflows show repeat use and sustainable moderation/hosting economics.

### Phase 8 — Regulated verticals / healthcare commerce
- Separate company/product boundary if required.
- Country-by-country licensing, product authorization, prescription rules, pharmacy partnerships, imports, traceability, privacy and pharmacovigilance.
- No direct medicine fulfilment or cross-border dropshipping until qualified counsel and licensed operators approve each jurisdiction and product class.

### Phase 9 — Institutional scale
- Renew compute allocations with utilization evidence.
- Research consortia and procurement contracts.
- VC/CVC/family office/sovereign/infrastructure introductions.
- Consider equity only when traction, unit economics, governance and IP boundaries justify it.

## 7. Success metrics

- Percentage of imported records with valid provenance.
- Goal recall precision and false reactivation rate.
- Retrieval recall/precision, stale/contradictory fact detection and citation validity.
- Token spend per independently accepted task.
- Successful coding tasks per dollar and per GPU-hour.
- Agent review/evaluator pass rate and human correction minutes.
- GPU-hours awarded, provisioned and consumed, by provider/hardware; credit expiry and actual effective cost.
- Paying users, retention, gross margin, revenue per completed job and repeat usage.
- Creator publish/export rate, rights compliance and moderation response time.
- Web3 simulation reproducibility and security findings.
- Regulated commerce compliance status before any go-live.

## 8. Explicit non-claims

- This document does not say the full platform exists.
- It does not claim $40B OpenAI funding, $30B private funding, $30B public funding, 15% equity commitments or a guaranteed OpenAI IPO.
- It does not claim a government programme grants 30B coding tokens.
- It does not claim $7M of 2027 compute is secured.
- It does not authorize scraping private conversations, hidden screen recording, cookie extraction, provider quota pooling, unlicensed medicine sales, copyrighted music redistribution, autonomous wallet signing or guaranteed investment returns.
- Every future function needs a code owner, capability ID, permission model, acceptance tests, source evidence and implementation status.
