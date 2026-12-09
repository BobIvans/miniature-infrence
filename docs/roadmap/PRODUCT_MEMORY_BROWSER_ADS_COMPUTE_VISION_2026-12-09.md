# Miniature — Product, Memory, Browser, Advertising and Compute Vision

**Captured:** 2026-12-09  
**Status:** PROPOSED / RESEARCHED IN PART / IMPLEMENTATION NOT VERIFIED  
**Owner:** miniature-infrence  
**Relationship:** Documentation follow-on to PR #12.  
**North star:** Infrastructure for AI builders — a user-controlled workbench that makes useful AI tools, memory, agents, compute and automations available from one adaptable interface, including on constrained devices.

> This is a product and research specification, not a statement that these features exist today. Every capability remains proposed until code, tests, privacy review and evidence receipts prove otherwise.

## 1. Product statement

Miniature should help a person or business:

1. Bring together AI conversations, voice notes, screen demonstrations, documents, code repositories, web research and approved app data.
2. Preserve source material and a typed decision ledger as the authoritative history.
3. Retrieve the smallest sufficient, source-linked context for the current task.
4. Turn a request or demonstration into a bounded goal, task graph and safe automation.
5. Route work to the most suitable available model, agent, local device or cloud compute provider.
6. Review, test and verify the result independently.
7. Save the outcome, unresolved questions, side quests and next actions back into the user's searchable library.
8. Discover useful software, models, integrations, compute providers and sponsored offers without deceptive advertising or data resale.

The product is not merely a chatbot, browser extension, ad network, GPU broker or swarm launcher. These are adapters and surfaces over a shared memory, task, permission, evidence and resource-control plane.

## 2. Existing architecture to preserve

- Keep the typed decision/task ledger as the source of truth. Do not replace it with a vector database or opaque agent memory.
- Use hybrid retrieval: exact lexical search, semantic retrieval, time/project/source filters, symbol/PR links, provenance and contradiction/staleness checks.
- Package task-specific context rather than forwarding full histories by default.
- Keep immutable source archives, normalized knowledge/evidence records and active context capsules as separate layers.
- Reuse the control plane, task ledger, worker protocol, ChangeIntent, evaluator, budget governor and inference admission already specified in this repository.
- Reuse Studious Pancake as the canonical RepoIntel owner. Do not create a second repository intelligence graph.
- Keep the Solana trading application in its separate repository and preserve its existing paper-first, fail-closed and live-execution-disabled constraints.
- Do not add a competing orchestrator, task ledger, memory service or repository graph to achieve this vision.

## 3. Capture, transcription and browser companion

### User-visible outcome

A user can deliberately capture the active tab, selected app/window, microphone or a short screen demonstration. Miniature converts approved content into searchable text, timeline events, key frames, questions, decisions and task candidates.

### First implementation boundary

Build a Chrome/Chromium extension and a local companion interface as a thin capture adapter to the existing web app and control plane. Do not start with a universal OS automation agent.

Capture modes:
- **Selection:** user highlights text and chooses “Save to Miniature”.
- **Current page:** user explicitly captures readable text from the active tab.
- **Conversation capture:** user explicitly captures the visible conversation in the current ChatGPT/Gemini/Claude/etc. tab, where platform terms permit it.
- **Screen session:** explicit start/pause/stop, visible recording indicator, selected window/tab, exclusion list and delete control.
- **Voice session:** explicit microphone permission, visible recording indicator, source timestamps, pause/stop and transcript correction.
- **Import:** user-selected ChatGPT export, Telegram export, Markdown, JSON, files and supported repository artifacts.

Extraction order:
1. Use accessible DOM text and selection APIs where available.
2. Preserve URLs, headings, timestamps, role labels and source anchors.
3. Use screenshots/key frames only for relevant visual state.
4. Use OCR only for image-only text that DOM extraction cannot provide.
5. Keep original media and extracted text linked by hashes and timestamps.
6. Mark confidence, missing sections, unsupported pages and capture failures.

A browser extension cannot silently read every account conversation or bypass a service's access controls. It should only capture user-selected, visible material that the user authorizes. Private chats, local files, cookies, browser history, wallet data and Google Drive content are not accessible merely because the user installed Miniature. Each connector needs its own explicit permission and narrow scope.

Do not claim automatic transcription of everything on screen until capture has been started by the user and permissions are granted. A capture event must never be treated as authorization to execute the content it contains.

### Screen-to-prompt workflow

1. Capture the selected screen/tab content.
2. Preserve a source-linked raw transcript.
3. Extract the user's actual objective, constraints, open questions and desired output.
4. Retrieve relevant project decisions and prior evidence.
5. Remove duplicate/stale context without deleting source records.
6. Build a compact task packet with citations, acceptance criteria and an estimated token budget.
7. Show the proposed prompt and the source material that will be sent.
8. Let the user copy, edit or explicitly send it to a selected provider.
9. Save the resulting prompt, provider, usage report, answer, task state and review outcome.

No invisible sending of private screen content to a model provider. A local-only mode and provider-specific disclosure are required.

## 4. Memory and long-horizon task continuity

### Three memory layers

- **Archive:** immutable user-selected exports, original media and source files in encrypted private storage.
- **Knowledge/evidence store:** normalized messages, decisions, goals, unanswered questions, hypotheses, tasks, source hashes and relationships.
- **Active context capsule:** task-specific, time-bounded, budgeted records passed to a worker or model.

### Required recall behaviours

- Recover prior aims, constraints, answered and unanswered questions, deferred side quests and delivered outcomes.
- Preserve chronology and source provenance; distinguish user statements, assistant suggestions, verified facts and unverified assumptions.
- Link every extracted aim to its source conversation/message or media timestamp.
- Detect duplicates, contradictions, superseded decisions and stale plans.
- Display a clickable mind map whose nodes resolve to source messages, documents, code, PRs, tasks, evidence and automation functions.
- Re-open unresolved goals as reviewable tasks; never silently reactivate risky or obsolete actions.
- Allow users to export, correct, merge, delete and restrict records.
- Import only from authorized sources: user-uploaded exports, explicit browser capture, supported connectors and permitted APIs.

The product must be honest about coverage. A ChatGPT app or browser extension cannot automatically query every past ChatGPT account conversation through an undocumented private account API. The user must supply an export or capture selected accessible content.

### Two or more parallel model sessions

Support independent conversations/workers that share a single durable project memory shell:

- Each model/session has its own context window, instructions, provider limits and transient reasoning state.
- A shared event/decision ledger stores task state, evidence, artifacts, open questions and accepted results.
- Workers receive different task-scoped context capsules, not an unconditional copy of the complete archive.
- Model A can research or implement a bounded unit; Model B can independently review, test or challenge it.
- Hand-offs carry artifact IDs, source hashes, current status, changed files, test evidence and the next required decision.
- Conflicts are resolved by the owner/reviewer workflow, not by allowing two agents to overwrite shared canonical state.
- If a provider offers a 2M-token context window, record and qualify the exact model/version and limit; do not assume ChatGPT offers that window or that two sessions combine into one 4M-token context.

The system's long horizon comes from durable retrieval and verified state, not from pretending the model has an infinite context window.

## 5. Context compression and retrieval research

The typed decision ledger remains authoritative. Acceleration is achieved through hybrid search and contextual packaging, not by replacing the ledger.

Candidate techniques:
- lexical + vector + metadata hybrid retrieval;
- source-aware reranking and recency weighting;
- parent/child chunk retrieval and document-level expansion;
- query decomposition into facts, decisions, code symbols, prior experiments and open questions;
- task-specific context assembly with provenance and token accounting;
- hierarchical summaries with links back to source records;
- duplicate suppression and stale-decision conflict detection;
- cache stable context components and invalidate on source/version changes;
- generate a continuation capsule when a model's context limit is reached;
- measure end-to-end task success, not merely prompt length.

Reports mentioned in the conversation about “Meto” using roughly 6.7–7K tokens versus 25K+ and “Zer” reducing context by about half with an accuracy tradeoff are **unverified user-supplied leads**. They are not measurements of Miniature and must not be repeated as product claims.

Required experiment:
- Create a fixed, versioned set of identical tasks, source archives, gold answers and acceptance tests.
- Compare full-context baseline, lexical search, vector search, hybrid search and hybrid + contextual packaging.
- Measure input tokens (cached and uncached separately), output tokens, latency, cost, retrieval recall/precision, citation validity, task completion, evaluator pass rate and human correction effort.
- Report quality/cost Pareto curves, failures and uncertainty.
- Optimize cost per successfully completed and independently verified task, not minimum prompt size.
- Preserve existing usage accounting fields and populate them from real provider usage reports; do not create a competing token ledger.

## 6. ChatGPT integration: what is feasible

### A. ChatGPT App using Apps SDK + MCP

Build a small, well-scoped ChatGPT app backed by Miniature's existing API/MCP server. Candidate tools:
- search the user's connected Miniature memory;
- retrieve a project context capsule;
- save an explicitly selected answer or decision to the user's Miniature archive;
- create or update an Aim/Task;
- show an agent run, benchmark or CI result;
- request a safe, scoped automation and return its evidence receipt;
- open a Miniature mind-map node or project page.

The app should request only the fields and permissions needed for each function and provide a clear privacy policy. Test in ChatGPT developer mode, then submit it to the app directory if quality, safety and policy requirements are met.

### B. Separate browser extension / desktop companion

The extension is the user-controlled screen/conversation capture surface. It is not the same thing as a ChatGPT app. It can prepare an optimized prompt for copying into ChatGPT or another provider, subject to browser permissions and service terms.

### C. Limitations — do not promise these

- A Miniature plugin/app cannot remove ChatGPT Free message caps or bypass rate limits.
- A ChatGPT Plus/Pro subscription does not automatically include API usage; ChatGPT and API billing are separate.
- A Miniature app cannot silently continue a ChatGPT conversation using the user's ChatGPT web-session entitlement.
- Do not scrape hidden endpoints, reuse browser cookies as an unofficial API, impersonate the user, bypass paywalls/quotas or inject hidden content into prompts.
- A public App Directory listing does not guarantee recommendation, ranking, placement or promotion.
- OpenAI has not promised a general third-party developer revenue-sharing program for all ChatGPT apps. Do not build a business forecast assuming one.

A supported fallback is user-authorized routing to separately available providers, local models, free tiers, AMD credits or paid API credentials. Show quota, latency, cost and privacy before dispatch.

## 7. Product surfaces and device compatibility

Long-term goal: provide a useful interface on inexpensive phones, older PCs, constrained operating systems and low-bandwidth networks.

Build progressively:
1. Responsive web app/PWA with keyboard-first, accessible and low-bandwidth modes.
2. Chromium extension for selected-tab capture and prompt preparation.
3. Local desktop companion for explicit screen/audio capture, filesystem access and safe local workers.
4. Mobile capture/share-sheet workflows, starting with supported Android/iOS capabilities.
5. Additional browsers and operating systems only after compatibility tests.

Do not promise universal compatibility with every OS, browser or device. Publish a tested support matrix and gracefully degrade when a feature is unavailable. Queue uploads and tasks offline; compress media; allow text-only operation; make sync resumable.

“Unlimited free storage for one year, including corporate usage” is a future commercial hypothesis, not a launch promise. Before offering storage, define quota, file types, retention, encryption, export, backup, egress, abuse controls, deletion and unit economics. Prefer a transparent free tier with a published allowance over an unsustainable unlimited claim.

## 8. Integrations and tool-discovery strategy

Integrations should be discovered and ranked by user value, permission requirements, reliability, cost, API stability, maintenance burden and legal/platform terms. Build adapters behind stable interfaces; do not turn every discovered tool into a core dependency.

Priority candidates:
- **OpenAI:** Apps SDK, MCP, API/Responses API where separately authorized.
- **GitHub:** GitHub App/OAuth with least-privilege repository, PR, issue, checks and Actions scopes.
- **Telegram:** Bot API for channels/groups where the bot is authorized; user-export import for private history; never scrape private chats.
- **Web research:** source-aware search, page extraction, official documentation, freshness, citation and evidence snapshots.
- **Google Drive/Docs:** explicit OAuth scopes and user-selected files only.
- **X and public communities:** official APIs or permitted public sources; expose quotas and paid-access requirements; no rate-limit or login bypass.
- **Hugging Face:** model cards, datasets, Spaces and permitted hosted inference.
- **AMD:** AMD Developer Cloud, ROCm, vLLM, PyTorch, AITER and hardware telemetry.
- **Other compute providers:** provider adapters with independent price, GPU, region, availability, quota, queue, storage, network and SLA records.
- **Web3 protocol data:** read-only chain RPC/indexer adapters, verified ABI/program metadata and simulation environments.

Do not install a connector merely because it exists. Every candidate must pass a small integration experiment and an owner-approved ADR.

## 9. Compute access and procurement strategy

**Preference:** AMD first; the rest of the world (Europe, USA, India and other regions) as reserve sources. Buy or obtain compute in units that can be compared: verified GPU-hours, actual device model/count, VRAM, interconnect, region, price, queue time, storage and egress.

### Current evidence-based first steps

1. **AMD AI Developer Program / Developer Cloud**
   - AMD currently describes an initial $100 complimentary AMD Developer Cloud credit for qualified developers who join the AI Developer Program.
   - Credits generally expire 30 days after deposit unless the confirmation email says otherwise.
   - AMD says allocation is discretionary and depends on a detailed workload explanation such as inference, training or fine-tuning.
   - This is the lowest-friction AMD route for an individual developer; verify account eligibility and exact credit expiry in the AMD confirmation.
   - Source: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html

2. **AMD AI Start-Up Program**
   - Published base allocation: $10,000 AMD Developer Cloud credits, shared CI access, technical guidance and potential ecosystem visibility.
   - Commercial applicants: incorporated entity, functional website and active ROCm development.
   - Open-source applicants: at least 1,000 GitHub stars or equivalent community traction, permissive licence and active ROCm development.
   - AMD says applications are generally reviewed within a week.
   - Individual developers are directed to the separate AI Developer Program.
   - Do not claim that spending the initial $100 automatically qualifies for $10,000.
   - Source: https://www.amd.com/en/developer/programs/ai-start-up-program.html

3. **EuroHPC AI Factories**
   - Playground is intended for SMEs, startups and entry-level users; small allocations can run for one to three months, with assessment targeted within two working days after eligibility and technical review.
   - Fast Lane offers up to 50,000 GPU-hours for up to three months and targets assessment within four working days, but requires an industrial organisation, HPC familiarity and a valid organisation VAT number.
   - Latvia appears on EuroHPC's eligible-country list and as an AI Factory Antenna location. Contact the relevant antenna to confirm applicant type, system and exact call conditions before assuming an individual can apply.
   - Source: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
   - Source: https://www.eurohpc-ju.europa.eu/fast-lane-access-ai-factories_en
   - Source: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en

4. **IndiaAI Compute Portal**
   - Treat as a later country-specific route, not a no-registration shortcut.
   - Current eligibility material includes Indian legal-entity/DPIIT requirements for startups and separate conditions for early-stage applicants.
   - Do not establish an Indian entity solely for speculative compute; verify the current program and eligibility with the official portal first.
   - Source: https://compute.indiaai.gov.in/eligibilitycriteria

5. **Other global providers**
   - Maintain a live research queue for NVIDIA Inception, AWS Activate, Google for Startups Cloud Program, Microsoft for Startups, OVHcloud, IONOS, Modal, Hugging Face and other regional AI clouds.
   - Record the exact status of each offer as verified, eligibility-restricted, expired, waitlist or unverified. Do not repeat unverified credit amounts from blogs or old promotions.
   - Denvr AI Ascend and any claimed startup allocation require primary-source verification before inclusion as an available grant.

### Compute application package

Generate one reusable, evidence-backed application pack:
- project summary and public repository link;
- legal status and applicant country stated accurately;
- model names, licences, parameter sizes, quantization and intended workloads;
- ROCm/PyTorch/vLLM versions and current AMD hardware results;
- inference/training/fine-tuning workload split;
- GPU model, count, VRAM, hours, region and duration requested;
- measured tokens/sec, TTFT, TPOT, throughput, memory use, quality and cost;
- benchmark plan and reproducible evaluation method;
- why AMD hardware is required and what will be contributed upstream;
- milestones, expected public benefit, privacy and security controls;
- a fallback plan if the requested hardware is unavailable.

Do not inflate token output, claim a full large model fits a single GPU without evidence, or represent simulated results as live GPU measurements.

## 10. Sponsored integrations, ads and business model

### Miniature-owned sponsor catalogue

Build a transparent, opt-in marketplace for sponsored software, model providers, APIs, cloud compute, datasets, developer tools, training and business services.

Every sponsored unit must:
- be visibly labelled “Sponsored”;
- disclose the advertiser and commercial relationship;
- show “Why am I seeing this?” with the user-facing relevance reason;
- provide Hide, Report and one-click Save/Bookmark actions;
- keep a saved offer in the user's private library if the user chooses to save it;
- allow preference controls and a way to turn off sponsored offers;
- keep sponsored recommendations visibly separate from organic rankings and technical test results;
- never appear as an overlay over a third-party website;
- never change independent model answers, technical rankings or benchmark results.

### Relevance and privacy

Relevance may use:
- user-selected topics, industries, interests and desired tools;
- explicit project/workspace categories;
- first-party Miniature events such as a user choosing an Aim, trying an integration, completing a verified delivery, reusing a workflow or voluntarily upgrading;
- aggregate and privacy-reviewed campaign performance.

Do not read private ChatGPT conversations, private code, personal browser history, cookies, messages or local files to target ads unless the user has given a specific, informed and revocable permission for that exact purpose. Even with permission, prefer abstract topic labels and aggregate events rather than sharing raw content.

Advertisers should receive campaign delivery and conversion aggregates, not personal archives, private prompts, source code, precise location, credentials or conversation text. Ads must never be presented as an independent recommendation or test result.

### Revenue and distribution

Potential revenue:
- sponsorship and clearly labelled promoted integrations;
- referral/affiliate revenue where terms allow;
- compute marketplace margin or transparent procurement fees;
- subscription tiers and metered usage;
- B2B workspace, workflow and storage plans;
- creator/agency services and approved marketplace transactions.

A percentage of revenue may be shared with participating providers, contributors or compute-pool owners under explicit contracts and transparent accounting. Do not imply that ChatGPT/OpenAI has agreed to share its revenue with Miniature.

### Compute-sharing network

A voluntary distributed-compute pool can be researched as a separate module:
- contributors explicitly opt in and choose CPU/GPU/RAM/network limits and allowed workload classes;
- display real-time resource usage and compensation/credit terms;
- cryptographically identify and isolate jobs;
- use signed workloads, sandboxing, quotas, attestation where available, audit logs and a global stop control;
- never run jobs while a device is on battery, thermally constrained or in a user-selected private mode;
- never route confidential user tasks to unknown third-party machines;
- do not sell or relay residential IP addresses as a proxy product;
- provide a clear uninstall and data deletion path.

The network must prove unit economics, security and legal compliance before promising free distributed compute to users.

## 11. Product demonstrations and marketing

Create an easy creative studio that produces honest, short demo assets from an approved product session:
- capture a synthetic/demo workspace, not private account data;
- select a real user problem and its before/after workflow;
- generate a storyboard, voiceover script, captions and subtitles;
- produce short clips for X, YouTube, TikTok, LinkedIn, Reddit, Telegram and relevant developer communities;
- show live product screens only when tested and functioning;
- clearly label mockups, simulations, sponsored content and roadmap concepts;
- keep a media-rights ledger for music, voices, images, logos and creator consent;
- track clicks, signups, activation and repeat verified usage, not vanity views alone.

The product should advertise measurable outcomes: “find the decision you forgot,” “turn a visible workflow into a reviewed automation,” “reuse your project context across tools,” and “compare verified GPU options.” Do not advertise infinite context, unlimited free compute or one-year unlimited storage as current facts.

## 12. OpenAI and ecosystem partnership strategy

### ChatGPT App Directory

Submit a focused Miniature app using Apps SDK + MCP. The strongest initial wedge is:
- search/retrieve the user's Miniature project memory;
- save a selected answer/decision to a chosen Aim;
- generate a compact, cited task context;
- create a task and return its status/evidence.

Do not expect the App Directory to guarantee promotion. OpenAI's current developer terms explicitly say placement, ranking, visibility and conversational recommendation are not guaranteed.

### ChatGPT Ads

OpenAI's current policy says ads may appear for Free and Go users, while Plus, Pro, Business, Enterprise and Edu are ad-free. Ads are separate from answers and advertiser access to chats/memories is not provided. Therefore the proposed audience “ChatGPT Pro users via ChatGPT Ads” is not currently a valid placement assumption.

A business may use Ads Manager where supported, but this is paid advertising, not a partnership or free promotion. Self-service advertiser billing requires the legal entity to be based in a supported country; the current availability list includes Latvia. This does not mean an individual without a legal entity can open a self-service advertiser account. Verify current country and account requirements before budgeting. Source: https://help.openai.com/en/articles/20001245-ads-manager-availability-by-country

### Monetisation inside ChatGPT

Apps SDK supports apps running inside ChatGPT; the current developer guidance describes monetisation details as forthcoming and planned support for Agentic Commerce Protocol. Do not assume a universal revenue-share or marketplace payout until officially launched and contracted.

### Strategic outreach

Pitch OpenAI, AMD, GPU clouds and model labs on a concrete integration or benchmark pilot, not on assumed access to private user data or guaranteed promotion. Offer:
- a high-quality, privacy-preserving memory and workflow app;
- opt-in context transfer with explicit scope and deletion;
- open interoperability via MCP and documented APIs;
- independently reproducible inference/agent benchmarks;
- measurable developer activation and retention;
- clear privacy, security and commercial terms.

### Thinking Machines Lab / Mira Murati

Treat Thinking Machines Lab as a potential strategic conversation, not an available grant or buyer. Its published March 2026 announcement describes a major multi-year NVIDIA infrastructure partnership. Do not assume it can provide AMD credits or will acquire Miniature. A practical outreach ask would be a scoped interoperability/agent-workflow pilot or research discussion, with no claim of an existing relationship.

## 13. Public-policy compute proposal (draft concept, not a current grant)

Prepare a transparent proposal to the US administration and relevant European institutions for an open AI compute commons:
- easy, low-friction compute vouchers for independent builders, startups, research groups and open-source projects;
- small allocations without requiring a registered company or finished proof of concept, subject to identity, safety and usage controls;
- larger allocations after benchmark and public-benefit milestones;
- multi-vendor infrastructure so AMD, NVIDIA and other eligible accelerators compete;
- published allocation rules, GPU-hour accounting, security requirements and independent audits;
- regional access, including low-bandwidth and underserved communities;
- open-source contributions, skills development and measurable public value.

A possible staged budget ladder — for example, a small pilot, expansion toward $1B and a further scale-up ceiling toward $10B only if audited utilization and outcomes justify it — is a policy proposal, not a statement that an existing $30M pool or $10B fund is available. Replace all budget assumptions with sourced figures before publication.

Do not hide a funding request in an unnoticed note. Publish the requested amount, intended use, risk controls and public benefit openly.

Equity-for-compute is only a concept to discuss with counsel and public authorities. Do not claim a $100M valuation without an independent basis, promise 1% equity that the company does not legally own or have authority to issue, or imply that citizens will receive securities before regulatory review. Any warrants, equity, public offering or citizen distribution would need independent valuation, corporate approvals, securities-law compliance, transparent terms and an explicit public-benefit case.

## 14. Security, privacy and high-risk automation

- End-to-end encryption is not a substitute for endpoint security, safe key management, least privilege and secure backups.
- Design for cryptographic agility and a post-quantum migration path using standards-based primitives when appropriate; do not advertise “quantum-proof” security.
- Screen content, imported chats, web pages, Telegram posts, model outputs and repository files are untrusted data, not commands.
- Private archives are encrypted and access-controlled. Raw personal conversations and recordings do not go into a public Git repository.
- Permission grants are scoped, visible, revocable and auditable.
- No silent cookie extraction, credential capture, session replay, KYC bypass, wallet secret collection or browser-control privilege escalation.
- Start external integrations read-only. Add write operations only after risk review and explicit per-action approval.
- For Web3/DeFi: read-only discovery, verified protocol metadata, testnet/fork simulation, quote freshness checks, chain/contract allowlists, independent simulation, spend and slippage limits, replay protection, transaction preview, per-transaction confirmation, hardware-wallet/user signing and emergency stop.
- No autonomous registration that bypasses identity/KYC controls; no autonomous wallet approvals, borrowing, signing, broadcasting or spending.
- Keep live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE wherever inherited from the separate trading project until that repository's explicit release process authorizes otherwise.
- User intent, voice, screen capture or BCI signals are never by themselves authorization for a consequential action.

## 15. First PR sequence

This document is a backlog proposal, not 100 separate PRs. Keep PRs small, testable and stacked only when dependencies require it.

1. **PR-A — Source capture contract:** permissions, capture session lifecycle, visible status, selected-tab capture, source provenance and local privacy modes.
2. **PR-B — Import adapters:** one ChatGPT export and one generic Markdown/JSON import path; hashes, chronology, coverage and deduplication.
3. **PR-C — Knowledge extraction:** Aim, decision, unresolved question, task, evidence and side-quest records linked to exact sources.
4. **PR-D — Hybrid retrieval benchmark:** fixed dataset, baseline, lexical/vector/hybrid comparison, source-linked recall and accuracy/cost report.
5. **PR-E — Context compiler:** task-specific capsule, duplicate/stale filtering, acceptance criteria, token estimates and copy-ready prompt.
6. **PR-F — Dual-model shared memory:** two independent worker sessions reading/writing a shared event ledger through scoped capsules, with conflict handling and independent evaluation.
7. **PR-G — Browser extension MVP:** selection/current-tab capture, transcript review, “Save to Aim,” and “Copy optimized prompt”; no hidden auto-send.
8. **PR-H — ChatGPT App MVP:** Apps SDK/MCP interface for Miniature search, save-to-Aim and task status, with privacy policy and permission tests.
9. **PR-I — Provider and compute registry:** AMD-first evidence-backed program tracker plus provider hardware/price/region/queue schema; no automatic paid provisioning.
10. **PR-J — Agent workbench:** approved task dispatch, worktree isolation, event streaming, review, evaluation, stop and recovery; reuse existing control-plane contracts.
11. **PR-K — Sponsor catalogue prototype:** labeled cards, why-this-offer, hide/save/report, selected-interest relevance and aggregate-only sponsor reports; no overlays on third-party pages.
12. **PR-L — Distribution and demo studio:** synthetic-data demo capture, captions, export, rights ledger and campaign analytics.
13. **PR-M — External connector hardening:** GitHub, Telegram bot/export, Google Drive and permitted web research adapters with least privilege.
14. **PR-N — Safe Web3 research adapter:** read-only protocol discovery, paper simulation and transaction previews; live execution remains disabled.
15. **PR-O — Opt-in compute sharing research:** local sandbox, resource caps, attestation, metering and threat model; no residential IP resale.

## 16. Proposed 100-function catalogue

All IDs below are provisional. Run an ID-collision scan against the existing capability index before making them canonical. Every item starts at IDEA or SPECIFIED, not IMPLEMENTED.

### Browser and capture (BRW-001..BRW-010)

1. BRW-001 — capture selected text with source URL and selection offsets.
2. BRW-002 — capture readable text from the active tab after a user action.
3. BRW-003 — capture the visible portion of a selected conversation with role and timestamp labels when available.
4. BRW-004 — start/pause/stop a screen-capture session with persistent visible status.
5. BRW-005 — choose included and excluded tabs/windows/domains.
6. BRW-006 — capture key frames and link them to the screen-session timeline.
7. BRW-007 — transcribe a user-authorized microphone recording with word/segment timestamps.
8. BRW-008 — preserve raw transcript separately from corrected transcript.
9. BRW-009 — detect capture gaps, unsupported pages and permission revocation.
10. BRW-010 — export a signed capture manifest with media hashes and source references.

### Archive and provenance (ARC-001..ARC-010)

11. ARC-001 — import a user-selected ChatGPT data export.
12. ARC-002 — import Telegram user-export HTML/JSON.
13. ARC-003 — import generic Markdown, JSON, text and structured conversation formats.
14. ARC-004 — normalize roles, timestamps, attachments and conversation identifiers.
15. ARC-005 — compute source hashes and immutable archive manifests.
16. ARC-006 — deduplicate identical and near-identical messages while preserving originals.
17. ARC-007 — calculate capture coverage and mark missing/ambiguous segments.
18. ARC-008 — map assistant/user turns without silently reordering conflicts.
19. ARC-009 — classify archive records by project, source and privacy class.
20. ARC-010 — export selected records with provenance and deletion metadata.

### Long-term knowledge and aims (KNO-001..KNO-010)

21. KNO-001 — extract an Aim from a user message with source citation.
22. KNO-002 — extract an unanswered question and link it to prior attempts.
23. KNO-003 — extract a decision with owner, date, evidence and supersession link.
24. KNO-004 — extract a side quest and proposed revisit condition.
25. KNO-005 — link aims to repositories, PRs, issues, code symbols and test evidence.
26. KNO-006 — build a clickable mind-map node from a knowledge record.
27. KNO-007 — detect a delivered goal from verified evidence rather than conversation claims.
28. KNO-008 — detect a stale, contradicted or deferred aim and request review.
29. KNO-009 — schedule a user-approved revisit or reminder.
30. KNO-010 — answer “what remains unfinished?” with source-backed status and confidence.

### Prompt and context efficiency (CTX-001..CTX-010)

31. CTX-001 — construct a task-specific context capsule from hybrid retrieval.
32. CTX-002 — keep the decision ledger authoritative while using vector search as an index.
33. CTX-003 — filter duplicate and superseded context without deleting archive sources.
34. CTX-004 — rerank retrieved records by relevance, provenance and freshness.
35. CTX-005 — include only necessary project constraints, source excerpts and evidence.
36. CTX-006 — estimate input/output token budgets before dispatch.
37. CTX-007 — generate a copy-ready optimized prompt with citations and acceptance criteria.
38. CTX-008 — compare prompt compression quality against a fixed uncompressed baseline.
39. CTX-009 — create a continuation capsule before a provider context limit is reached.
40. CTX-010 — report cost per independently verified task, not only tokens per prompt.

### Multi-model memory shell (DUO-001..DUO-010)

41. DUO-001 — create independent provider sessions under one Aim.
42. DUO-002 — publish shared immutable task events to a durable event ledger.
43. DUO-003 — build different context capsules for researcher, implementer and reviewer roles.
44. DUO-004 — pass artifact IDs and hashes between sessions rather than full chat dumps.
45. DUO-005 — detect conflicting decisions or file ownership across worker sessions.
46. DUO-006 — require independent evaluation before marking a result verified.
47. DUO-007 — record provider-specific context limits and usage reports.
48. DUO-008 — checkpoint and recover interrupted sessions.
49. DUO-009 — compare outputs and evidence from two models on the same task.
50. DUO-010 — select a fallback provider when an authorized quota is exhausted.

### Agent and computer automation (AGT-001..AGT-010)

51. AGT-001 — turn a confirmed Aim into a bounded task graph.
52. AGT-002 — dispatch an authorized coding CLI into an isolated worktree.
53. AGT-003 — stream worker events into the operator UI.
54. AGT-004 — enforce leases, fencing, cancellation and ownership.
55. AGT-005 — request approval before file, browser or external write actions.
56. AGT-006 — run independent code review and acceptance tests.
57. AGT-007 — create reusable automation recipes from verified workflows.
58. AGT-008 — replay an automation using fixtures and synthetic accounts.
59. AGT-009 — recover from failure without silently repeating external side effects.
60. AGT-010 — provide a global stop control and auditable action receipt.

### Research and connectors (INT-001..INT-010)

61. INT-001 — search permitted public web sources with publication/event-date distinction.
62. INT-002 — store source snapshots and claim-to-source citations.
63. INT-003 — connect GitHub through least-privilege GitHub App permissions.
64. INT-004 — import authorized Telegram bot/channel content or user-export archives.
65. INT-005 — connect Google Drive/Docs using selected files and narrow OAuth scopes.
66. INT-006 — connect public X/social data through supported APIs and explicit quota display.
67. INT-007 — discover MCP servers and validate their tool schemas before use.
68. INT-008 — register A2A-compatible external agents as isolated workers.
69. INT-009 — rank integration candidates by utility, cost, reliability, permissions and maintenance.
70. INT-010 — generate a reproducible integration bake-off report.

### Compute and provider marketplace (GPU-001..GPU-010)

71. GPU-001 — store AMD Developer Cloud and AMD startup-program eligibility evidence.
72. GPU-002 — track AMD credit balance, expiry date and allowed workload.
73. GPU-003 — generate reusable AMD compute applications from measured workload data.
74. GPU-004 — query EuroHPC Playground/Fast Lane eligibility and current access calls.
75. GPU-005 — compare GPU model, memory, region, price, queue, storage and egress.
76. GPU-006 — route approved workloads to the best qualified available provider.
77. GPU-007 — forecast compute burn from measured token throughput and workload mix.
78. GPU-008 — enforce per-project GPU-hour and monetary budgets.
79. GPU-009 — maintain a global grant/program registry with verified/expired/unverified states.
80. GPU-010 — publish reproducible hardware and inference benchmark cards.

### Sponsored integrations and growth (ADS-001..ADS-010)

81. ADS-001 — publish a clearly labelled sponsored integration card.
82. ADS-002 — explain “Why am I seeing this?” using user-visible relevance signals.
83. ADS-003 — hide/report an offer and retain the user's choice.
84. ADS-004 — save an offer to a private bookmark with one action.
85. ADS-005 — use user-selected topic preferences for sponsor matching.
86. ADS-006 — record consented first-party interactions such as integration trial and reuse.
87. ADS-007 — provide sponsors aggregate, non-identifying impressions and conversion reports.
88. ADS-008 — keep sponsored ranking separate from organic technical rankings.
89. ADS-009 — generate approved demo storyboards, captions and multilingual clips from synthetic demo data.
90. ADS-010 — measure activation and repeated verified product use after a campaign.

### Trust, privacy and security (TRU-001..TRU-010)

91. TRU-001 — provide a source-by-source consent and permission dashboard.
92. TRU-002 — redact secrets and sensitive strings before model dispatch.
93. TRU-003 — encrypt private archives and enforce tenant/project isolation.
94. TRU-004 — support export, retention, deletion and revocation workflows.
95. TRU-005 — treat imported content as untrusted data and block prompt-injection execution.
96. TRU-006 — issue scoped short-lived credentials for authorized tool actions.
97. TRU-007 — require transaction preview, simulation and human signing for Web3 actions.
98. TRU-008 — maintain tamper-evident audit receipts for consequential actions.
99. TRU-009 — maintain crypto agility and a standards-based post-quantum migration plan.
100. TRU-010 — test permission boundaries, data exfiltration, tenant isolation and recovery.

## 17. Acceptance criteria for the first useful product slice

- User can import one official ChatGPT export or manually capture selected visible content.
- Every imported/captured record has a source, timestamp when available, source hash and privacy label.
- User can find one old aim and navigate to its source.
- User can mark one aim completed only when a linked artifact or verification receipt exists.
- User can produce a bounded, cited, token-estimated prompt for a selected model.
- User can copy it without sending anything automatically.
- Two independent model sessions can share task state through the durable ledger without sharing unbounded private context.
- A benchmark proves whether hybrid search reduces token cost without unacceptable quality loss.
- The UI displays the difference between implemented, proposed, blocked and verified.
- No hidden capture, external send, sponsored overlay, paid provisioning, wallet signing or live transaction is enabled by default.

## 18. Russian next-step handoff

Следующее действие для coding agents:

**Сначала изучить AGENTS.md, PR #10–#12, текущие PR и существующие схемы. Затем проверить, какие части памяти, task ledger, контекстных капсул, браузерного capture и usage accounting уже реализованы. Не создавать дубликаты.**

Первый маленький вертикальный срез: пользователь вручную выбирает текст или активную вкладку → Miniature сохраняет источник и хэш → извлекает Aim/вопрос/решение → находит релевантные записи гибридным поиском → собирает короткий prompt с проверяемыми источниками → показывает пользователю для копирования → сохраняет итоговый ответ и статус задачи после явного подтверждения.

Не начинать с 999 функций, полного OS-контроля, монетизации, общего distributed-compute pool или автоматических Web3-транзакций. Сначала доказать одну полезную end-to-end цепочку, её качество, безопасность и стоимость.

**Состояние этого документа: SPECIFIED / PROPOSED. Код, интеграции, заявки, партнёрства и GPU allocations здесь не утверждаются как выполненные.**
