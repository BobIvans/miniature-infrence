# Product Expansion, User Integration and Market Qualification Portfolio

**Mission:** CC-MASTER-2026-12-04  
**Added:** 2026-12-05  
**Status:** Future capability portfolio and research assignments. Nothing listed here is represented as deployed, commercially approved or runtime-qualified.

## 1. Product statement: one Tab to iterate intelligence

Miniature is intended to become one persistent browser Tab where users state Aims, connect their own projects and sources, direct agent swarms, watch work in progress, capture real-world workflows, run experiments, inspect evidence and turn successful outcomes into improved reusable functions.

The Tab is an **Intelligence Iteration Surface**. Its organising concepts are Aims, capabilities, observations, experiments, evidence, outcomes and verified functions—not a human-versus-AI identity contest. Do not force users to think in terms of competing human and AI identities. At the same time, the security plane must retain the authenticated principal, actor role, consent, source provenance, action authority and immutable receipts. Identity-neutral product language never means anonymous access or unaccountable actions.

The primary journey is browser-first. A user signs into Miniature, connects a selected GitHub repository directly to Miniature, opens the remote Workbench, states an Aim, and asks the swarm to research, edit, test and prepare a patch. The user can guide the swarm from the Tab or, where supported, from ChatGPT. A local coding CLI is **not** required for this first product journey.

## 2. Routes between ChatGPT, GitHub and Miniature

These are distinct connections and must not be conflated.

| Route | What it provides | Important limit | Miniature responsibility |
|---|---|---|---|
| User → GitHub OAuth/App → Miniature | Direct access to repositories the user selects, with separately scoped read/write permissions | Permission is whatever the user grants; organisation policy may require approval | Own OAuth/App installation, repository ACL, branch/patch/PR workflow, revocation and receipts |
| User → ChatGPT GitHub app | ChatGPT can search/read and analyse accessible repository content in supported ChatGPT surfaces | The documented GitHub connection is read/search only; it does not push code or create commits | Do not depend on it for writes; Miniature's direct GitHub integration applies authorised patches |
| User → ChatGPT App → Miniature remote MCP | ChatGPT can call exposed Miniature tools such as mission status, Aim proposal, plan/launch/pause/stop, agent inspection, ReviewBundle and function proposal | Availability depends on ChatGPT plan, app distribution, region, account surface, tool permissions and OpenAI policy | Publish/qualify the official app and authenticated remote MCP; Miniature remains the source of truth |
| Sign in with ChatGPT (SIWC) identity | User may use ChatGPT identity in supported partner/app flows | Identity sign-in is not access to ChatGPT chats, memories, files or API keys | Use only the documented OAuth flow and explicitly requested scopes |
| SIWC ChatGPT plan usage | Eligible AI requests may use the user's included ChatGPT Work/Codex allowance or allowed credits | Current Help Center lists Go/Plus/Pro/Business for commercial app plan usage. Open-source local app plan usage has a separate Plus/Pro path. Hosted commercial SaaS requires OpenAI approval/partner eligibility. Free everyday text chat is not a transferable plan-usage pool | Implement only after exact approval and current eligibility verification; no Free-plan token pooling, account rotation, quota resale or other-user requests |
| ChatGPT Free manual ReviewBundle | User can keep using ChatGPT Free to reason about a pinned, source-linked task/review packet and return a review or plan to Miniature | Not a live API, no automatic private-chat import, and not a way to send writes to GitHub from ChatGPT's read-only connector | Keep copy/paste and downloadable Markdown/JSON packets as a first-class fallback; Miniature's own GitHub connection performs approved writes |

### Intended first-user workflow

1. User creates a Miniature account and connects GitHub directly, selecting a repository and exact permission scope.
2. Miniature provisions an isolated browser workspace and shows files, editor, terminal, Agent Floor and task inspector in one Tab.
3. User creates an Aim. The mission compiler expands it into evidence-linked candidate tasks, then the scheduler admits authorised work.
4. Agents research and edit isolated workspaces, run tests and return patch/evaluation receipts. The user sees the live event timeline and can pause, stop, review or reject.
5. User may send a pinned ReviewBundle to ChatGPT Free for external reasoning and paste the resulting review back. When an official ChatGPT App/MCP route is available, the same canonical Mission APIs can be exposed in ChatGPT.
6. Miniature applies approved patches through its own GitHub grant. The browser workspace and mission memory persist independently from the ChatGPT conversation.

Do not require Codex CLI, local CLI credentials or a PC agent to achieve this journey. Optional local devices can be considered later as extra compute or capture nodes, not as the primary user route.

### Required OpenAI/GitHub verification

Current documentation checked 2026-12-05:

- OpenAI SIWC Terms: https://openai.com/policies/sign-in-with-chatgpt-terms/
- SIWC quickstart: https://developers.openai.com/siwc/quickstart
- SIWC open-source plan usage: https://developers.openai.com/siwc/token-sharing-open-source
- ChatGPT plan usage availability: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- ChatGPT Free FAQ: https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq
- ChatGPT GitHub connection: https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt
- ChatGPT Apps/MCP authentication: https://developers.openai.com/plugins/build/auth

The official terms distinguish user identity from optional plan-use scopes. ChatGPT conversations and memories are not automatically transferred by SIWC. The ChatGPT GitHub connection is not a write credential. Recheck availability and commercial-partner requirements before each release; never promise Free-plan app automation unless it has been tested on the actual Free account and supported surface.

## 3. Browser Workbench: Cloudroom fork or substitute?

Do not fork Cloudroom simply because it already runs coding harnesses. The editor and agent-session runtime are separable products. Compare Miniature-native Monaco + terminal/process API, Cloudroom Core as an optional agent-session runtime adapter or fork, BB, Eclipse Theia, OpenVSCode Server and code-server.

For each, compare licence and upstream obligations, browser embedding, authentication, multi-tenant isolation, terminal isolation, workspace persistence, Git operations, port previews, extensions, mobile behaviour, accessibility, UI customisation, session migration, resource footprint, observability, agent event export, STOP/revoke semantics and long-term maintenance.

Miniature owns the Mission DAG, EventStore, Library, permissions, budgets, resource admission, task/lease authority, evaluator and integration writer. A workbench may own editor rendering and workspace interaction; an agent harness may own one execution session. Neither may become a competing orchestration plane.

**Decision rule:** adopt or wrap an existing component when it meets the measured requirements. Fork only when an independently tested, high-value gap cannot be closed by an adapter or upstream contribution. The decision must cite exact commits, licences, test receipts, cost and rollback path.

References:
- Cloudroom Core: https://github.com/davidondrej/cloudroom-core
- Theia: https://theia-ide.org/
- OpenVSCode Server: https://github.com/gitpod-io/openvscode-server
- code-server: https://github.com/coder/code-server

## 4. Selected-tab recording → evidence → reusable functions

A user should be able to say or click **Record this Tab**, attach an Aim, perform a workflow and stop recording. The result is a replayable Library artifact from which agents can propose a better workflow, reusable function, automation or test.

Preserve original user-selected tab/window video and any separately authorised audio track; visible recording state; start/pause/resume/stop events; exact capture grant; timestamps; screen frames/keyframes; transcript; UI/action timeline; source route metadata where permitted; user-stated Aim and expected outcome; agent-proposed functions, dependencies, candidate code and tests; exact video timecodes; resulting patch and evaluation.

Voice may start, pause or stop capture only when the user has granted the relevant microphone/control capability. Tab video, tab audio, microphone, system audio and camera are separate capture scopes. Do not silently record all tabs, harvest session cookies or capture unrelated applications. Original media remains a private source object; transcripts, frame embeddings and annotations are versioned derivatives. Show what is recording, where it is stored, who can access it, retention and deletion controls.

Existing owners: W5-01 capture grants; W5-02 multimodal import; W5-03 retrieval; W6-18 Golden Data Annotation. W7-03 joins those pieces into one user-visible outcome journey.

## 5. Telegram: authorised personal search and a 100,000-tenant data plane

The user's already-authorised Telegram browser session may expose the chats/channels available to that same account. A supported TDLib/MTProto client or official user export is the preferred durable ingestion route. Never extract and upload reusable browser cookies or session credentials to a shared server.

Telegram MTProto exposes both per-peer message search (messages.search) and global search (messages.searchGlobal) with query filters and pagination. The latter is user-only: it searches what the currently authorised user can access; it does not provide an operator with a way to query unrelated users' private accounts.

For a service with 100,000+ users:
- each user separately authorises their account and selected chats/channels, or uploads an export;
- each tenant has independent source IDs, keys, ACLs, retention, export and deletion;
- source ingestion is incremental and resumable using cursors, IDs and update state;
- labels include tenant/source/account/peer/channel/topic/message IDs, timestamps, sender reference, language, media type, reply/forward relation, entities, tags, exact hash, sensitivity, training eligibility, access scope and annotation version;
- indexes are rebuildable derivatives: exact metadata, ACL filters, FTS/BM25, entity/topic labels, RepoIntel relations and optional vectors;
- data labelling is parallelised by tenant and immutable batch, with idempotent jobs, bounded queues, priorities, confidence, adjudication and held-out evaluation sets;
- tenant ACLs are applied before retrieval; cross-tenant search is only over content that each owner explicitly published/shared.

The performance question is measured freshness, import throughput, index throughput, storage/egress cost and P50/P95/P99 retrieval latency under concurrent, ACL-protected workloads at 1K/10K/100K tenants. Use W7-04 to establish actual rate limits and benchmark; do not assume Telegram is a contracted unlimited storage/API provider.

References:
- https://core.telegram.org/method/messages.search
- https://core.telegram.org/method/messages.searchGlobal
- https://core.telegram.org/api/search

Telegram remains an optional personal BYOS/archive adapter and convenience transport. Miniature's canonical Library/object store, provenance graph and retrieval service remain authoritative.

## 6. Voluntary device resources and the $3/day or $99/month hypothesis

The contributor marketplace may offer distinct, metered resource products: CPU time and worker slots; GPU/VRAM/HBM time with exact backend compatibility; host RAM capacity/bandwidth reserved locally on each node; storage bytes, IOPS and cache tiers; first-party network transfer/bandwidth and separately authorised residential-egress QA; browser/media codec sessions and NPU capability.

Do not treat networked PCs as one transparent shared RAM machine. RAM stays node-local unless a specific distributed-memory runtime and network topology are separately qualified. Place small tasks on the smallest compatible node; place large memory/GPU jobs where they can actually fit; partition only when divisible.

The contributor earnings target is a **hypothesis, not a guaranteed payment**. A user earning $3/day receives about $90 per 30-day month; a fixed $99/month promise is a larger commitment. For 1,000 earning devices, this is $90,000–$99,000 monthly payout; for 100,000 devices, $9.0M–$9.9M/month. At a 30% gross margin before other fixed costs, buyer billings must be at least payout / 0.70: roughly $129k–$141k per month per 1,000 devices, or $12.9M–$14.1M per month per 100,000 devices.

Pay only for independently verified accepted work or a separately funded rewards budget. Disclose workloads, schedules, caps, owner priority, power/thermal/network impact, retention and pause/revoke. Calculate payout from actual customer billings, resource scarcity, utilisation, reliability and verified quality. Separately price hardware classes; a cheap phone is not a MI300X and idle RAM is not equivalent to GPU decode. Include electricity, hardware depreciation, ISP limits, taxes, support, fraud, payment fees, insurance, egress and storage costs.

Residential egress remains separately authorised, destination-bound and disabled by default; no open proxy or arbitrary third-party traffic. Compare effective cost, latency, throughput, service levels, reliability and location of contributor resources against established GPU cloud, VPS, object storage, CDN and network providers. "Free idle resources" are not zero-cost once compensation, support, coordination and service guarantees are included.

## 7. Security experimentation as a permanent product capability

W6-23 already defines an isolated Security and Resilience Lab. Treat it as a continuous learning loop:
1. Create disposable Miniature clones, synthetic users, synthetic repositories and synthetic secrets.

**Free-tier security hypothesis:** include a useful baseline security posture view, safe configuration/permission checks and bounded synthetic smoke tests for the user's own selected workspace as a core free feature. Higher-cost managed red-team capacity, continuous cloud simulation and formal compliance reporting may be separate paid products only after demand and unit economics are validated. Never expose another tenant's findings or use private user data as a security-training set without a separate grant.

2. Run coordinated attacker agents against those test targets to discover prompt injection, confused-deputy paths, IDOR, permission errors, SSRF, unsafe egress, rate/resource exhaustion, dependency compromise, sandbox escape attempts and destructive file/process operations.
3. Run defender agents to produce source-linked remediation patches and regression tests.
4. Use a separate evaluator to replay the exploit and prove the remediation.
5. Promote only accepted fixes via the single integration writer; retain findings as reusable security functions and golden challenge cases.

Attack agents are expressly allowed to attempt destructive actions **inside disposable test environments**. Production and third-party systems are not targets for destructive experiments. Every experiment has a test-only identity, finite resource envelope, synthetic data, network boundary, kill switch, snapshot and recovery receipt.

## 8. SaaS products and marketing experiments

Potential offerings to validate separately: browser-based agentic coding Workbench and swarm supervisor; GitHub-connected repository/function engineering with persistent project memory; private personal/team knowledge archive and multimodal capture; security/resilience testing as a managed or self-hosted service; verified data annotation and evaluation factory; heterogeneous compute/storage marketplace; authorised browser/session QA and residential-egress QA for customer-owned destinations; API/MCP integration for external assistant control of Miniature.

Do not assume all offerings belong in the first release. For each, validate a specific buyer, pain, replacement cost, willingness to pay, retention, support burden, security/legal requirements, unit economics and distribution channel. Run no-spend discovery first; public campaigns, paid ads, user-data sharing and external outreach require explicit approval. Funnel metrics must connect marketing exposure to activated accounts, completed verified work, retained users and paid conversion—not vanity clicks.

Use the existing NextActionCandidate pool and DecisionReceipt. Do not create a second product backlog.

## 9. Illustrative business and valuation ranges for investor planning

The following is a scenario model, not a forecast, current company valuation, funding offer or representation of existing traction. Every input is hypothetical. Revenue recognition for a marketplace must be checked with an accountant: the table counts only the platform fee on compute GMV, not gross marketplace volume.

| Metric (annualised run rate) | Low / early validation | Base / product-market fit | Upside / network scale |
|---|---:|---:|---:|
| Paid individual seats | 1,000 | 10,000 | 50,000 |
| Average paid seat / month | $15 | $20 | $25 |
| Individual SaaS revenue | $180,000 | $2,400,000 | $15,000,000 |
| Enterprise/team contracts | 10 × $2,000/mo | 40 × $500/mo | 200 × $1,000/mo |
| Enterprise/team revenue | $240,000 | $240,000 | $2,400,000 |
| Compute marketplace GMV / month | $50,000 | $400,000 | $2,000,000 |
| Marketplace fee rate | 12% | 15% | 15% |
| Platform fee revenue (not GMV) | $72,000 | $720,000 | $3,600,000 |
| **Total annual platform revenue** | **$492,000** | **$3,360,000** | **$21,000,000** |
| Assumed gross margin | 50% | 65% | 72% |
| **Gross profit** | **$246,000** | **$2,184,000** | **$15,120,000** |
| Assumed annual operating expenses | $900,000 | $1,800,000 | $8,000,000 |
| **Illustrative EBITDA** | **-$654,000** | **$384,000** | **$7,120,000** |
| Indicative EV / revenue scenario multiple | 2–3× | 3–5× | 5–8× |
| **Illustrative enterprise-value range** | **$0.98M–$1.48M** | **$10.1M–$16.8M** | **$105M–$168M** |

The multiples are scenario choices, not promises. A July 2026 compilation reports a 3.1× median private SaaS M&A EV/revenue multiple for Q1 2026 and a 2.4×–8.1× middle-half range across its longer-run private sample; quality, growth, retention, margins, revenue concentration and transaction terms matter more than selecting the top of the range. Source: https://www.arraycapital.com/insights/saas-valuation-multiples/ (published 2026-07-29; underlying private transaction data through Q1 2026).

A private B2B SaaS benchmark should not be applied mechanically to a pre-revenue project, a marketplace with gross-versus-net accounting uncertainty, or a hardware-heavy compute operator. Seed/venture pricing may reflect team, technical proof, market size, growth and negotiated dilution rather than a revenue multiple. Enterprise value is not equity value: adjust for cash, debt, working capital and dilution.

### What changes the model most

- Paid conversion and retention: users who only consume a free tier may create support/storage costs without subscription revenue.
- Gross margin per workflow: count model/inference, GPU hours, object storage, retrieval, network egress, customer support and security operations.
- Marketplace unit economics: marketplace GMV is not platform revenue; compute payouts and operational costs must be covered by buyer demand.
- Capital intensity: the one-MI300X research target is not equivalent to a large fleet; model actual GPU-hours, utilisation and accepted coding goodput.
- Contributor rewards: $3/day × 1,000 active devices is about $90,000/month; $99/month × 1,000 is $99,000/month. These are cash obligations, not free growth.
- Residential egress: price only after destination authorisation, abuse controls, ISP/legal review, attribution and customer demand.
- Customer acquisition: include CAC, payback, churn, sales cycle, gross retention and expansion revenue.

The model should expose all assumptions in editable inputs and show 12/24/36-month sensitivity ranges. Replace assumptions with measured revenue, paying users, customer contracts, device utilisation, payouts, costs, churn and cash flow as soon as evidence exists. Until then, current company valuation and debt capacity remain unverified; scenario bands are useful for setting milestones, not claiming investor-ready value.

## 10. Priority and implementation rule

The new ideas are candidates in the existing mission DAG—not a promise to implement everything immediately. W2-12 ranks the NextActionCandidate pool; W2-16 expands the DAG; W2-22 controls context revisions; M1-000 integrates accepted work. W7 records explicit future assignments, dependencies, artefacts and gates so later workers can research and execute them without losing the source request.

Suggested priority order:
1. ChatGPT/GitHub route qualification and browser Workbench architecture decision.
2. A real user journey: connect GitHub → edit/run in one Tab → direct agents → review/apply an evidenced patch.
3. Selected-tab record → timestamped Library artifact → function proposal → test result.
4. User-authorised Telegram/archive ingestion and tenant-isolated data labelling.
5. Contributor economics and a small demand-validated resource pilot.
6. Historical-intent completeness campaign and the marketing/product experiment portfolio.
7. Scenario financial model refinement as actual user/revenue/cost data becomes available.

Research and local synthetic tests may run in parallel where dependencies allow. External account linking, production capture, paid campaigns, payouts, deployment and commercial resource routing remain gated by the relevant approvals and evidence.

## 11. Implementation status is evidence-based

The manifest additions are PLANNED future tasks. They do not prove that the browser IDE, ChatGPT App, Telegram connector, 100K-tenant retrieval, recording pipeline, contributor marketplace, SaaS revenue or valuation has been implemented. Agents must update each task only from exact commit/test/runtime receipts and preserve the original source request.


## 12. Full personal-library import without repetitive file prompts

Offer a clear user action such as **Connect my selected library** or **Import all selected sources**. The user may grant a broad personal-context scope over chosen accounts, repositories, folders and source categories, so the system can index and retrieve the user's own authorised archive without asking once per file. Show the selected sources and categories before activation, retain source identity and coverage receipts, and provide pause, revoke, export and deletion controls from one settings surface.

This is a grant to process the selected material for the declared personal service purpose; it is not a transfer or waiver of the user's underlying rights. Model training, publication to other users, cross-tenant sharing and disclosure to third-party providers are distinct purposes and must not be silently included. A user can choose a broad personal archive scope while still keeping those separate purposes off.

The historical ChatGPT export route remains the reliable way to import prior ChatGPT conversations into Miniature. A connected GitHub repository or ChatGPT account identity alone does not grant access to every past conversation or memory.

## 13. Network quality qualification and Android participation

Treat connection quality as a measurable resource profile, not a single speed-test number. Record sustained and burst download/upload, regional RTT, jitter, packet loss, route stability, uptime, data caps, IPv4/IPv6/NAT characteristics where relevant, cost per delivered GB, and the time/conditions under which the measurement was made. Rank nodes by the requirements of each task: some jobs need high bandwidth, others need low latency, stable sessions or local data locality.

Compare the effective service against GPU clouds, VPS, object storage, CDN and network providers using current public tariffs and controlled measurements. Do not equate bandwidth measurement with permission to route arbitrary third-party traffic through a residential IP.

The mobile roadmap must evaluate responsive web/PWA, Trusted Web Activity and a native Android app. A phone can be a user-facing Tab client and may optionally contribute selected device resources, but Android background limits, battery and thermal constraints, user-activity priority and Google Play requirements must be qualified first. The core browser Tab must work without the mobile app or a resource contribution offer.


## 14. Ten concrete routes for ChatGPT Free, GitHub and Miniature

The requirement is a browser-first Miniature product where users connect GitHub, edit in Monaco, direct Miniature's remote agent swarm and use ChatGPT Free as an external reasoning/supervision surface. The product must not require local Codex CLI. The routes below are separate patterns with different capabilities; they are not ten interchangeable ways to obtain a hidden Free API.

| # | Route | What the user can do | Free-plan status / boundary | Product decision |
|---:|---|---|---|---|
| 1 | **Published Miniature ChatGPT App (Apps SDK + remote MCP)** | Open Miniature inside ChatGPT, authenticate to their own Miniature tenant, inspect mission/task/evidence and invoke explicitly scoped propose/pause/stop/review tools. Miniature workers continue executing remotely. | Best direct ChatGPT-to-Miniature route, but Free availability depends on app review, plan, region, account surface and current rollout. Must pass a real Free + Latvia/EEA acceptance test. | Primary official integration target; do not claim availability before the test receipt. |
| 2 | **Miniature GitHub App / OAuth** | User connects GitHub directly to Miniature; Miniature provisions the selected repository in the Monaco Workbench and its workers use scoped repo access to prepare branches/patches/PRs. | Independent of ChatGPT's GitHub connection and not a way to consume ChatGPT inference. | Required for the first browser IDE journey. Keep read, branch-write and PR-write scopes separate. |
| 3 | **ChatGPT GitHub app/connector** | User separately connects GitHub inside ChatGPT so ChatGPT can retrieve and reason about authorised repository files. | Documented connector is read/search-only; it does not push code, create commits or update PRs. Availability varies by plan and ChatGPT surface. | Useful additional context path, never the write path. |
| 4 | **Pinned ReviewBundle / SupervisorBundle handoff** | Miniature exports a bounded packet with Aim, exact repo/commit, files, evidence, open questions and acceptance tests; user asks ChatGPT Free to review/plan; user imports the structured reply. | The dependable Free fallback. It is user-mediated, not live API access and not full-chat import. | Ship as a first-class experience, not a temporary workaround. |
| 5 | **GitHub Issue / PR command round-trip** | User places an approved Miniature task or review receipt in an issue/PR comment; a signed Miniature GitHub App webhook maps it to the canonical Mission API and returns status/artifact links. ChatGPT may draft the comment, but the user decides to post it. | Works without ChatGPT plan sharing. A ChatGPT GitHub connector alone remains read-only. | Async bridge and audit trail; never treat an unsigned comment as authority. |
| 6 | **Official ChatGPT data export → Source Library** | User requests their personal ChatGPT export, then imports the ZIP/JSON through Miniature's historical-intent pipeline. | Available to signed-in personal Free accounts as well as other listed individual plans; export can take time and only includes data present in that account export. | Use to recover prior ideas/functions that were not yet recorded in this repository. |
| 7 | **User-triggered browser companion / selected-tab share** | User explicitly clicks “Share selected context” or “Record this Tab”; the companion sends only the chosen page snippet, capture or video artifact into the user's Library/ReviewBundle. | Does not read the user's private ChatGPT session or turn the ChatGPT page into an API. Requires explicit permission and visible UI. | Optional companion; use Chrome `activeTab` / `tabCapture` only after a user gesture and request narrow optional permissions. |
| 8 | **Sign in with ChatGPT identity only** | User can use ChatGPT as an identity provider for account registration/login where the integration is enabled. | Sign-in shares only the approved identity claims. It does not expose ChatGPT chats, memories, files or model inference by itself. | Optional authentication choice; do not sell it as AI capacity. |
| 9 | **Sign in with ChatGPT + plan usage** | In supported apps, an eligible user may separately authorise eligible AI requests to consume their own ChatGPT Work/Codex plan allowance. | Current Help Center lists Go, Plus, Pro and Business for commercial app plan use; Free is not listed. Open-source clients have a documented OAuth path for eligible accounts, while hosted commercial products require the relevant OpenAI eligibility/approval. It is quota-controlled, not unlimited. | Keep as a later optional provider adapter. Never claim Free users can fund Miniature inference through this route. |
| 10 | **Miniature inference router: BYO provider / free official quota / open weights** | The Miniature website's own AI chat and agents use an explicitly configured provider key, the user's own eligible provider account, or self-hosted/open-weight inference. ChatGPT Free remains the separate external supervisor. | Can keep the website functional without borrowing ChatGPT Free. Each provider has its own terms, rate limits, privacy and cost. | Required architecture for in-site generation; provider-neutral and metered, with local/open models as an optional route. |

### Recommended user journey (no CLI)

1. User signs into Miniature and installs its GitHub App on one selected repository with least-privilege permissions.
2. Miniature creates the remote workspace and opens the repository in **Monaco**; the user edits, searches, views diffs and runs permitted workspace commands in the browser.
3. User states an Aim. Miniature compiles evidence-linked TaskSpecs and dispatches remote workers into isolated workspaces. Mission/EventStore, leases, approvals, evaluator and M1-000 remain authoritative.
4. User opens ChatGPT Free separately. When the published Miniature app is available on that account/region, they connect it to their Miniature tenant and ask it to inspect or guide the swarm. Otherwise they use the pinned ReviewBundle flow.
5. The Miniature App submits only explicit, bounded tool arguments. The swarm works in Miniature; ChatGPT is a supervisor/reasoning surface, not the execution host.
6. The user reviews an exact patch/evaluation receipt. Miniature uses its own GitHub grant to apply the approved change.

There are three separate grants: (a) the user's GitHub-to-Miniature grant, (b) the user's GitHub-to-ChatGPT read grant, and (c) the user's ChatGPT-App-to-Miniature OAuth grant. One does not imply another. The web IDE does not need the ChatGPT GitHub connector to open a repository. A ChatGPT App does not automatically inherit the user's GitHub grant.

**Hard distinction:** a published Apps SDK app is ChatGPT calling Miniature tools from inside ChatGPT. It is not Miniature embedding the ChatGPT Free model in its own website. Sign-in with ChatGPT plan usage is a different documented integration and, under the current plan eligibility matrix, is not a Free-plan inference backend. Do not copy browser cookies, scrape ChatGPT tabs, replay hidden web requests or claim an unofficial consumer-chat endpoint.

Primary OpenAI documentation reviewed 2026-12-05:
- Apps submission and directory: https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/
- Apps/MCP quickstart: https://developers.openai.com/plugins/build/app-quickstart
- ChatGPT app availability varies: https://help.openai.com/en/articles/20001497-troubleshooting-plugins-and-apps-in-chatgpt
- ChatGPT GitHub connector (read-only): https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt
- Sign in with ChatGPT plan eligibility: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- Sign in with ChatGPT developer quickstart: https://developers.openai.com/siwc/quickstart
- OpenAI Free data export: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data

## 15. Telegram search capability is not a blanket right to build an AI corpus

The MTProto method `messages.searchGlobal` has a real, useful search surface: query text, filters such as broadcasts/groups/users, date bounds and offset/pagination fields. It searches content visible to the currently authorised Telegram account; it is not an operator-level API for searching unrelated users' private accounts. The method is a search interface, not a guaranteed complete archive export or a 100,000-user bulk-ingestion contract.

A critical rights restriction must be included in the architecture before any Telegram experiment:
- Telegram API Terms prohibit using Telegram data for training, fine-tuning, benchmarking or other development/enhancement/deployment of AI/ML systems.
- Telegram's Content Licensing Terms prohibit scraping, indexing, harvesting, aggregation or using Telegram data for AI/ML, with a narrow exception requiring every relevant user to provide explicit, informed, affirmative and continuing consent for the specific content and chat/context. Consent in one context is not transferable to other chats or the wider platform.
- Telegram Bot Platform terms prohibit collection aimed at creating large datasets, ML models or AI products; content users voluntarily submit directly to a bot may be handled only with clear disclosure and individual, explicit, active and revocable consent.

Therefore the earlier idea of treating an authenticated Chromium session as permission to gather all accessible Telegram content into a shared Miniature training/benchmark corpus is **not accepted**. Authentication proves account access, not platform licensing or every participant's rights. Do not extract/replay browser cookies, upload session files or build a shared index of private conversations.

W7-04 must first produce a rights/capability decision matrix. Any approved initial test must use synthetic fixtures, properly licensed data or user-selected content whose permitted purpose has been verified. Personal search/archive storage, platform operation, research indexing and AI/ML use are separate purposes and need separate eligibility decisions. Until then:
- `messages.searchGlobal` may be studied against synthetic/public test fixtures to understand filters, cursors and latency;
- do not ingest private Telegram messages into Golden Data, model training, function discovery or cross-tenant retrieval;
- a user's own export or selected message share may be retained only after a documented rights/terms review and a narrowly scoped consent flow;
- all participants' content rights, retention/deletion, access restrictions and revocation must be considered, not just the exporting account's login.

For permitted non-Telegram sources, the 100K-tenant retrieval architecture remains: stable source/tenant IDs, append-only occurrence records, per-tenant keys/ACLs, idempotent batches, resumable cursors, queues partitioned by tenant/source, metadata+FTS/BM25 before optional vectors, and ACL filtering before ranking. Benchmark at 1K/10K/100K using synthetic or properly licensed fixtures; publish freshness, ingest/index throughput, storage/egress and P50/P95/P99 latency. This scale test does not grant permission to ingest Telegram content.

Primary Telegram terms:
- MTProto search: https://core.telegram.org/method/messages.searchGlobal
- API Terms: https://core.telegram.org/api/terms
- Content Licensing Terms: https://telegram.org/tos/content-licensing
- Bot Developer Terms: https://telegram.org/tos/bot-developers

## 16. Platform agreement: one Tab to iterate intelligence

**User-facing agreement copy (draft):**

> Miniature is one Tab for turning Aims into tested outcomes. Connect only accounts, repositories, files, media and devices that you own or are authorised to use. You choose which sources are included, what each source is used for, how long it is retained, whether it may be sent to a named provider, and whether your device contributes resources. A broad “Import my selected library” grant can cover the source categories and accounts you select without asking you to approve every file separately. That grant is for the stated personal workspace/search purpose; it does not transfer ownership, override source-platform terms, authorise use of other people's data, or silently include model training, public sharing or third-party disclosure. Recording and device contribution are off until you explicitly enable them and remain visible, pausable and revocable. You can inspect source provenance, export your library and request deletion under the published retention policy.

The product's organising language remains identity-neutral: **Aim → Observation → Experiment → Evidence → Outcome → Verified Function**. Do not present the product as a contest or hierarchy between a human and an AI. The internal accountability model remains explicit: authenticated principal, tenant, actor role, capability grant, source provenance, consent receipt, action authority and immutable event/evaluation receipt.

A single broad opt-in over *selected sources* can prevent repetitive file-level prompts. It cannot waive third-party rights, change Telegram/OpenAI/GitHub terms, erase other participants' data rights or grant blanket model-training permission. Keep the following purposes separately selectable: personal retrieval; team sharing; external provider processing; public publication; model training/evaluation; resource contribution; media capture. Default optional purposes off.

## 17. Selected-tab recording and function discovery

Chrome provides a technically suitable user-triggered path: `activeTab` grants temporary access after the user invokes the extension, and `tabCapture` can provide the selected tab's media stream after an explicit user gesture. The `tabCapture` permission is separately declared and has a browser permission warning. This is not permission for silent all-tab recording.

The browser companion should:
- display a clear capture indicator and selected tab/window name;
- request tab video, tab audio, microphone, system audio and camera as separate grants;
- expose click and voice controls for start/pause/resume/stop only after consent;
- preserve immutable original video/audio with hashes and timestamp metadata;
- create versioned transcripts, keyframes, UI/action timelines and searchable derivatives;
- let the user attach an Aim and expected result, then let agents propose reusable functions, tests, tutorials and a PatchBundle linked to exact timecodes;
- measure dropped frames, A/V sync, recording overhead, indexing time, retrieval P50/P95 and storage cost;
- retain source ACLs and delete/retention policy across original and derived artifacts.

Primary Chrome references:
- https://developer.chrome.com/docs/extensions/reference/permissions-list
- https://developer.chrome.com/docs/extensions/reference/api/tabCapture
- https://developer.chrome.com/docs/extensions/reference/api/desktopCapture

## 18. Resource marketplace: payout arithmetic and network competitiveness

The $3/day and $99/month targets are payout hypotheses, not a promise or a universal rate for every PC/phone. $3/day is about $90 per 30-day month. At 1,000 / 10,000 / 100,000 earning devices, this creates $90K / $900K / $9M monthly payout liability. At $99/month, it creates $99K / $990K / $9.9M per month.

Do not mix payout split and gross margin:
- At a 15% marketplace take rate, contributors receive 85% of buyer billings. Funding a $90/month contributor payout requires about $105.88/month in buyer billings per active device; Miniature retains about $15.88 before its own payment, coordination, support, fraud, infrastructure and tax costs. At $99 payout, billings are about $116.47 and the retained 15% is about $17.47.
- At a 30% gross contribution margin (70% of billings paid to contributors), buyer billings need to be about $128.57 for a $90 payout and $141.43 for a $99 payout. This is a different commercial split, not the same as a 15% take rate.
- At 1,000 devices these examples scale to approximately $106K–$141K monthly customer billings, depending on the split; at 100,000 devices, approximately $10.6M–$14.1M/month. This is before any additional cost not already counted in the margin definition.

A fixed payout without committed buyer demand or a separately funded rewards budget is unsustainable. The contributor ledger must pay for verified accepted work or an explicitly funded reward campaign, not mere installation or idle uptime. Report actual demand, eligible hardware, job fill rate, utilisation, accepted quality, electricity/power, depreciation, owner priority, egress, storage, reliability, fraud and net payout. Phones should be treated as a distinct mobile class with foreground/background, battery, thermal and app-store constraints, not as cheap GPU servers.

Do not position Miniature as a replacement ISP or promise the fastest residential internet. A competitive resource network would sell selected **edge compute, browser/codec sessions, locality, cache or authorised customer-owned QA**, where proximity and task fit matter. Qualify each node by sustained/burst upload and download, RTT, jitter, packet loss, uptime, route stability, region, caps and cost per delivered GB. Raw bandwidth does not confer permission to resell the user's residential IP. Keep arbitrary residential proxy/egress disabled; require verified customer-owned destinations and explicit opt-in for any QA route.

Salad's published support guidance illustrates why rewards cannot be fixed in advance: rates vary by GPU, customer workload priority, demand, uptime and region, and container/bandwidth jobs may have idle gaps. Reference: https://support.salad.com/faq/jobs/how-much-can-i-earn-with-salad/

## 19. Investor growth targets: 12, 24 and 36 months

The following is a planning model to set milestones and discuss investor ambition. It is **ILLUSTRATIVE_NOT_FORECAST**: no customer count, contract, revenue, marketplace volume, margin or valuation in these rows is asserted to exist today. ARR is annualised run-rate at the milestone, not cumulative revenue. Compute marketplace revenue is only Miniature's fee, not total marketplace GMV.

| Scenario / milestone | Paid seats × ARPU/month | Annual enterprise revenue | Marketplace GMV/month × fee | Annual platform revenue (ARR) | Gross margin / gross profit | Annual OpEx | EBITDA | Indicative EV / revenue | EV range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Conservative / 12m | 500 × $15 | $30K | $10K × 12% | $134K | 50% / $67K | $600K | -$533K | 2–3× | $0.27–0.40M |
| Conservative / 24m | 2K × $18 | $135K | $75K × 12% | $675K | 55% / $371K | $1.1M | -$729K | 2–4× | $1.35–2.70M |
| Conservative / 36m | 5K × $20 | $360K | $200K × 12% | $1.85M | 60% / $1.11M | $1.5M | -$391K | 2–4× | $3.70–7.39M |
| Base / 12m | 1.5K × $18 | $135K | $50K × 15% | $549K | 58% / $318K | $900K | -$582K | 3–5× | $1.65–2.75M |
| Base / 24m | 8K × $20 | $600K | $250K × 15% | $2.97M | 65% / $1.93M | $2.4M | -$470K | 3–6× | $8.91–17.82M |
| Base / 36m | 25K × $22 | $2.70M | $1M × 15% | $11.10M | 68% / $7.55M | $5M | $2.55M | 4–7× | $44.4–77.7M |
| Upside / 12m | 5K × $20 | $360K | $150K × 18% | $1.88M | 62% / $1.17M | $1.5M | -$332K | 4–7× | $7.54–13.19M |
| Upside / 24m | 30K × $24 | $3.60M | $1M × 18% | $14.40M | 72% / $10.37M | $7M | $3.37M | 5–8× | $72–115.2M |
| Upside / 36m | 100K × $25 | $12M | $4M × 18% | $50.64M | 75% / $37.98M | $25M | $12.98M | 5–8× | $253.2–405.1M |

Formulas: paid seats × ARPU × 12 + enterprise annual revenue + marketplace GMV/month × take rate × 12 = platform ARR; gross profit = ARR × gross margin; EBITDA = gross profit − OpEx. Rounded figures may differ slightly. The scenario EV multiple is a transparent sensitivity assumption, not a promised market multiple. The upside is an ambitious network-scale target and should not be used as the base operating budget.

Before investor use, W7-08 must add editable assumptions for free-to-paid conversion, MAU, retention/churn, CAC/payback, support load, GPU/inference/storage/egress COGS, provider payout ratio, utilisation, working capital, taxes and financing. Show cash burn/runway, dilution and an EV-to-equity bridge (cash, debt and working capital). Use dated, source-linked public SaaS/marketplace valuation references and explain why a pre-revenue venture valuation is not a simple revenue multiple. A $1B debt facility is not inferred from a high upside EV row: debt capacity requires underwriting, collateral, cash flow, covenants and an actual lender.

## 20. Future-work coverage and priority selection

The following existing tasks now collectively cover the user's requested idea families; future chats must add newly recovered requirements to the same candidate graph, not create a second backlog:

- **ChatGPT / GitHub / browser coding:** W3-02, W3-11, W3-12, W3-13, W7-01.
- **Monaco one-Tab, identity-neutral Intelligence Iteration Surface and agreement copy:** W7-01, W7-02.
- **Selected tab/video/voice → transcript/evidence → reusable function:** W5-01..W5-03, W7-03.
- **Telegram and high-volume source indexing:** W5-05, W7-04, subject to the restrictive Telegram rights gate in Section 15.
- **Recover missing historical ideas/functions from exports and prior projects:** W7-05.
- **Voluntary PC/phone compute, RAM, storage, bandwidth and payout economics:** W6-08, W7-06, W7-09.
- **SaaS product discovery, freemium security and marketing experiments:** W7-07.
- **12/24/36-month profits, valuation, financing and investor assumptions:** W6-22, W7-08.
- **Defensive destructive security exercises inside disposable clones:** W6-23.
- **Durable execution, agent interoperability, observability/data lineage and distributed resource placement:** W0-09.

The permanent completeness loop is: official/user-supplied exports and connected source receipts → preserve immutable original and provenance → extract ideas/functions/decisions → match against mission tasks, repo symbols, tests and runtime evidence → classify COVERED / PARTIAL / MISSING / DUPLICATE / CONFLICTED / SUPERSEDED / UNVERIFIABLE → create typed NextActionCandidates and ContextRevisionProposals → rank by expected impact, evidence, dependency, cost, risk and reversibility → let the existing scheduler select the next executable slice. W7-05 must not pretend to inspect chats, accounts or exports it has not received.

Suggested first-product priority remains: (1) real GitHub-to-Monaco-to-agent patch journey, (2) Free ChatGPT App availability test plus manual ReviewBundle fallback, (3) function-level evidence/evaluation and one working worker, (4) selected-tab capture, (5) isolated security lab, (6) historical export completeness, (7) rights-qualified data ingestion, (8) measured contributor-market economics, then (9) broader SaaS marketing and investor scenarios. W0-09 is a comparative research gate, not permission to install every SOTA framework. Monaco remains the default editor; Cloudroom Core remains an optional harness/session adapter, not the IDE.


## 21. Future-agent motto and authorised intelligence acquisition

**Motto: maximise verified intelligence gained per unit of authorised information, token, second, joule and dollar.**

The future agent platform should systematically discover, qualify, acquire, index, connect, retrieve, reason, experiment, evaluate and distil information from the richest sources it is authorised to use. It should not equate data volume with intelligence. Exact provenance, source rights, retrieval quality, evidence coverage, freshness, reproducibility and downstream verified outcomes matter more than raw corpus size.

The research programme should compare:
- first-party documentation, source repositories, official exports and user-selected material;
- authorised public and licensed technical corpora;
- source-specific user contributions with clear purpose and rights;
- synthetic and generated challenge sets;
- structured data, code, PR history, test outcomes, video-derived transcripts and multimodal annotations where enabled;
- retrieval and compression methods that preserve exact source lineage.

For each source class, agents record permitted purposes: service retrieval; user-only workspace search; shared/team search; public search; research/benchmarking; model training/fine-tuning; and external provider routing. A permission for one purpose does not imply the others. Platform terms and other participants' rights are independent gates. For Telegram, the existing W7-04 restriction remains binding: Miniature Terms cannot override Telegram's AI/ML scraping restrictions or substitute for the specific consent Telegram requires from every relevant participant in the relevant context.

## 22. GitHub PR Inbox and ChatGPT architecture-review loop

The intended workflow is now formalised in [GITHUB_PR_INBOX_AND_CHATGPT_REVIEW_FEDERATION_2026-12-05.md](GITHUB_PR_INBOX_AND_CHATGPT_REVIEW_FEDERATION_2026-12-05.md).

The Miniature website receives selected GitHub repositories through its own GitHub App. The PR Inbox has a manual **Sync GitHub** control, signed webhook ingestion, and a low-cost conditional reconciliation fallback. It stores PR metadata, exact base/head hashes, bounded diffs, reviews, comments, labels, CI status and reaction observations in the canonical event/source graph.

Webhook events are the primary refresh mechanism. GitHub's published webhook event catalogue includes PR, issue/comment, review, review-comment, label and workflow/check events; it does not list a separate reaction-added/removed webhook. Therefore eyes/rocket reactions are collected only by a user-requested sync or low-frequency reconciliation of watched PRs. Near-real-time control should use signed comment or label webhooks. ETag/304 and rate-limit-aware serialized requests prevent needless API traffic.

The user can choose **Prepare ChatGPT Reviews**. Miniature creates immutable assignments pinned to each PR's exact head SHA and sends bounded packets to parallel chats for architecture, security, testing and performance review. An assignment is marked USED/PICKED_UP only after the receiving chat acknowledges the exact assignment and packet hash. A PR is never globally marked used: usage belongs to a reviewer assignment and exact commit. If the PR head changes, old assignments become stale and new packets are issued.

The new task chain is **W3-14 → W3-15**. Returned assistant findings become source-linked review receipts, then ranked NextActionCandidates or remediation TaskSpecs. Accepted patches return through the existing evaluator and M1-000 integration authority. For the canonical Miniature parent mission, keep one parent PR and one integration writer; other repositories use their own owning-repository PR path.

## 23. Adaptive thinking, agent-to-agent evaluation and efficient context

The engine will allocate three internal cognitive-depth modes:
- T1 fast/reactive: deterministic functions and small model calls for routine classification, routing and state changes.
- T2 deliberate: retrieve exact evidence, compare alternatives, plan, execute and verify for ordinary code and PR review.
- T3 deep/adversarial: independent hypotheses, critic and external evaluator for critical security, rights, privacy, architecture, repeated failures or expensive irreversible decisions.

A versioned complexity/uncertainty score initially considers impact, uncertainty, novelty, irreversibility, blast radius and prior failure. Initial thresholds are hypotheses, not universal facts; agents must calibrate them on historical tasks and held-out outcomes. Token savings are not success when they increase rework, missed evidence or regression.

Every agent run should report compact lineage IDs and numeric counters: source/artifact/chunk/context hashes, model/tool versions, input/output/cached tokens where available, context bytes, unique source/chunk counts, duplicate ratio, compression, tool calls, retries, latency, resources, cost confidence, tests, evaluator outcome and accepted/rejected status. Do not retain hidden chain-of-thought or duplicate full source payloads into every run. Use content-addressed bundles and lossless original storage with source-linked derived summaries.

Agents may submit peer evaluations with exact evidence anchors. Independent M1-008 evaluation remains the main correctness label. Peer scores are advisory; suspected misconduct must be distinguished from confirmed findings, environment failures and missing telemetry. A score cannot grant authority, change budget, restrict a user or approve an agent's own patch. W2-23, W2-24 and W2-25 implement these loops.

## 24. Tool reuse before custom implementation

Before inventing a function, forking Cloudroom, or creating a new IDE/harness integration, agents must inspect current internal functions and upstream open-source candidates. They should download/pin and test the smallest relevant tool in a disposable sandbox, audit its licence/SBOM/security posture, benchmark it on the same task as the in-house alternative, and then choose reuse, adapter, upstream contribution, fork or build. Cloudroom Core remains a candidate execution/session runtime; Monaco remains the first browser editor. Neither decision is final until the same-task evidence exists.

The new **W0-10** task prevents an agent from rejecting a candidate from its name or README alone and also prevents installing unverified software directly into a production/control-plane environment.

## 25. Startup thesis and first measurable wedge

The proposed company thesis is: **Miniature is a persistent browser workbench that converts user Aims and connected repositories into verified, reusable engineering outcomes through an observable, evidence-linked agent swarm.**

The initial wedge should not be “everything AI” and should not require compute-market liquidity, Telegram ingestion, video archives, Android or unlimited external AI. Validate one complete journey first:

GitHub connect → Monaco workspace → Aim → one or more isolated agents → tests → independent evaluation → reviewed patch/PR → repeat use.

North-star candidates:
- time to first independently accepted patch;
- weekly active workspaces with at least one verified outcome;
- accepted improvements per unit of total cost;
- repeat use by repository/team;
- defect escape and rollback rate;
- free-tier cost per activated and retained workspace;
- gross margin per successful workflow.

The startup roadmap task W7-10 must choose at most two initial product bets, define 12/24/36-month gates, test willingness to pay, and include a kill/continue rule. Security posture checks can be a free baseline feature; expensive continuous managed red-team capacity may be a separate later product. The investor scenario model W7-08 remains a hypothesis until actual usage, cost, customer and revenue receipts replace assumptions.

## 26. Product terms, rights and default media retention

A product-facing legal draft was added at [docs/legal/TERMS_OF_SERVICE_PRIVACY_AND_DATA_USE_DRAFT_2026-12-05.md](../legal/TERMS_OF_SERVICE_PRIVACY_AND_DATA_USE_DRAFT_2026-12-05.md). It is explicitly not production-ready or a legal compliance certification.

The default capture plan is transcript-first: transiently process user-selected audio/video, do not persist raw recordings in the Library/logs/backups by default, and retain only the requested transcript plus necessary source metadata. A future video archive requires a separately disclosed and approved feature. Transcripts may still contain personal or confidential data, so they retain source ACL and retention controls.

A one-time Import My Selected Library grant can cover chosen accounts, repositories, exports, folders and categories without per-file prompts. It does not waive third-party terms, grant other participants' rights or automatically authorise cross-user model training/publication. Miniature Terms are the user's service agreement with Miniature; they cannot rewrite OpenAI, GitHub or Telegram contracts. Legal counsel must review the final operator, purposes, legal bases, retention and jurisdiction before launch.


## 27. ChatGPT source acquisition: authorised user does not mean automated scraping

The future-agent motto includes high-coverage scraping/indexing/aggregation **only where the source platform permits the acquisition method and intended use**. ChatGPT has a specific restriction: its current Terms of Use prohibit automatic/programmatic extraction of data or Output from ChatGPT Services. Therefore the user may contribute their own ChatGPT material to Miniature through an official export, a user-selected manual transfer, or an official Apps SDK context handoff. Do not scrape signed-in ChatGPT tabs, traverse account history automatically, call hidden endpoints or reuse browser cookies, even when the account belongs to the user. OpenAI's terms state the user owns Output as between the user and OpenAI and to the extent permitted by law, but the user must hold rights to Input and any embedded third-party material.

This source-specific rule is part of W0-10 and W7-05; it does not prevent Miniature from indexing permitted GitHub repository metadata/code, public technical documentation, licensed corpora, user-provided exports or other sources whose terms allow the intended processing.


## 28. Correction: PR reactions are authored by ChatGPT/assistant, then consumed by Miniature

The intended showcase is not a user clicking reactions to navigate their own PRs. ChatGPT (or another authorised external assistant acting as reviewer/architect) reviews the current PR and leaves a GitHub reaction as a compact machine-readable signal. Miniature later reads that signal from the GitHub PR and maps it to the canonical Mission/EventStore. This is a lightweight bridge while no live ChatGPT-to-Miniature app session exists.

The assistant must act through an explicitly authorised GitHub connection or, in the future, through the published Miniature ChatGPT App which invokes Miniature's supervisor API. The ChatGPT GitHub read-only connector by itself cannot create reactions. If Miniature's GitHub App posts a reaction on behalf of a ChatGPT App tool call, GitHub will display the Miniature App/bot identity; the immutable internal receipt must preserve that the initiating actor was CHATGPT_APP, with tenant, connection, assignment, tool-call and request IDs. Never impersonate the user's GitHub identity or claim that a reaction came directly from ChatGPT when the underlying GitHub actor was the Miniature App.

Use reactions as advisory navigation signals:
- 👀: ChatGPT reviewed the pinned PR and asks Miniature to prepare/queue a ReviewAssignment.
- 🚀: ChatGPT requests a bounded swarm plan for the exact PR head; plan first, not automatic production dispatch.
- 👍: positive review signal for a pinned finding/head; not merge permission.
- 👎: request revision/rejection; not STOP and not a destructive action.
- 😕: missing context or clarification request.
- ❤️: bookmark a PR/function.
- 🎉: celebration only after a verified receipt.
Only GitHub's standard reactions are accepted: +1, -1, laugh, confused, heart, hooray, rocket and eyes.

### Immediate stop

There is no native GitHub reaction meaning STOP and no dedicated reaction webhook. Do not promise an immediate STOP from a reaction-only signal. The urgent control path is an authenticated Miniature App tool call, Miniature Tab Stop button or a signed issue/PR comment such as “🛑 MINIATURE STOP mission=<id> task=<id>”. GitHub's issue_comment webhook can trigger the command path. The system must check actor allowlist, tenant, mission/task, idempotency, exact target and current lease before stopping; the process supervisor confirms child-process exit and blocks future admissions.

The emoji route remains an asynchronous demo/backup. Its measured reaction-to-Miniature latency must be published separately from the near-real-time webhook/App STOP latency.

## 29. Personal Telegram voice archive and adaptive Russian/English Library UI

A future user-specific workflow should support an explicit Telegram Web tab/channel selected by its owner. The user's stated personal archive includes thousands of hours of voice messages in private channels intended for that user. The system should study a visible Chromium agent that navigates the selected channel, identifies the oldest/newest available message, downloads or streams one permitted voice recording at a time, and resumes from a durable cursor rather than relying on scroll position.

Progress is tracked by account grant, peer/channel identity, message ID, date, duration, available size, media checksum, transcript status, ASR version, language, transcript artifact and failure/omission state. A user can pause, resume, inspect and correct the cursor. The system must detect incomplete virtualized lists, duplicates, edits/deletions, missing media, flood waits and changed UI layout. Raw audio is transient by default and only the transcript plus required provenance enters durable Miniature storage. Russian and English transcription are first-class; mixed-language segments, timestamps, optional speaker separation and confidence are recorded where supported.

An adaptive Library UI should organise transcripts into navigable topics, timeline, source channel, dates, people/speakers when appropriate, named entities, key moments, linked messages, search and summaries. Every derivative links back to the exact Telegram message ID and source timestamp. The user can correct topic labels and transcript text without overwriting the immutable source occurrence.

This is a candidate for W3-17, not yet a deployed or legally qualified capability. The rights review must distinguish the account owner's own recordings and user-only transcription from messages authored by other participants and from any shared AI/ML training, benchmarking or Golden Data purpose. A private channel being accessible to the owner is not by itself proof that every speaker's content may be used for every purpose. The narrow, account-owner-selected first experiment must be assessed against Telegram's current terms and applicable rights before enabling it.

## 30. Telegram as external archive versus “unlimited free storage”

Evaluate a user-owned Telegram destination as BYOS/transport only if the supported client method and intended use are allowed. The Bot API's standard download limit, self-hosted Local Bot API file capability, TDLib/MTProto account scope, channel history access and actual storage/retention guarantees are different things. A self-hosted Local Bot API server's documented unlimited bot-file downloads do not create unlimited Telegram cloud storage, do not provide general access to old private user-channel history and do not give Miniature an SLA or ownership of the user's Telegram account.

Do not advertise “unlimited free storage” as a Miniature guarantee. Candidate positioning: “connect your own Telegram archive; Miniature indexes and stores searchable transcripts while original media remains in your selected source.” Disclose that the source platform owns availability, limits and account terms. Also evaluate ordinary object storage, user-owned buckets and local encrypted archives. Miniature must still have quotas for transcript/index storage, requests, egress and restore operations.

## 31. Agent frameworks and production multi-agent differentiation

The first-party benchmark map now covers CrewAI, LangGraph, AutoGen/Microsoft Agent Framework, Hugging Face smolagents, OpenAI Agents SDK and Miniature-native worker contracts. Test each candidate for:
- explicit control flow and causality;
- durable checkpoints and restart recovery;
- schema migration and old-state compatibility;
- retry idempotency and external side-effect handling;
- hard loop/token/time/tool/resource caps;
- child-process STOP and cancellation;
- state/memory bloat and context compaction;
- fan-out and manager bottlenecks;
- model/provider portability;
- tool auth, prompt injection and sandbox boundaries;
- tracing, event lineage, evaluator quality and human approval latency;
- cost/accepted-task and single-agent versus multi-agent performance.

Published claims such as “2–3× token overhead” or “framework archived” are benchmark hypotheses, not facts about every version. Record exact version, date, source commit, licence, test environment, baseline and confidence. The differentiator to validate is durable, bounded, secure and evidence-evaluated agent work, not a feature checklist.

## 32. Research and funding strategy updates

The full current research map is [STARTUP_FUNDING_TELEGRAM_ARCHIVE_AND_MARKET_EXPANSION_2026-12-05.md](STARTUP_FUNDING_TELEGRAM_ARCHIVE_AND_MARKET_EXPANSION_2026-12-05.md). It adds personal Telegram voice archive, external-storage feasibility, EU AI compute access, LIAA/EIC funding, Latvia/EU tax and talent comparisons, ads, production deployment and a 1,000-registered-user financial sensitivity.

Current opportunity leads to verify at application time:
- LIAA Innovation Vouchers: up to €25,000, 45–100% support, while funding lasts, deadline 29 February 2028.
- EuroHPC AI Factories: free customised SME/startup support; Latvia is listed as an AI Factory Antenna location; access tiers range from small Playground to Fast Lane up to 50,000 GPU-hours for 1–3 months and Large Scale above 50,000 GPU-hours subject to review.
- EIC Work Programme 2027: more than €1.8 billion across schemes; EIC Accelerator has a grant component below €2.5 million and an investment component from €0.5–10 million. Grant funding is non-dilutive if awarded and spent under its rules; the investment component is equity/quasi-equity, not “free equity”.

Do not move incorporation country based on the 33% headline. Latvia's 2026 33% is the top personal income-tax rate above a threshold, not the general corporate tax. Standard total employee social insurance is 34.09% (23.59% employer and 10.50% employee). Corporate tax is generally deferred on retained profit and charged on distributed/deemed distributed profit, with the 20/80 base calculation. Compare actual founder, payroll, dividend, reinvestment, grant eligibility, substance, talent and compliance scenarios before any relocation recommendation.

## 33. Agent research schedule and high-speed interconnectivity

The research motto is invoked at new Aim definition, before writing/forking a non-trivial function, before material PR review, after failures/security incidents/cost spikes, before changing memory/inference/storage/network/scheduler architecture, on upstream security/version changes, and through bounded weekly SOTA and monthly architecture reviews. It is not a request to browse or run an LLM on every task.

For connectivity, benchmark end-to-end goodput rather than one speed-test number: throughput, RTT, jitter, loss, tail latency, network path stability, protocol overhead, serialization, queue time, storage IOPS, data locality, concurrency, context transfer size and cost per accepted task. Test cross-node and cross-provider routes with fixed datasets and repeatable fixtures. Agents should propose protocol/runtime changes only when the measured bottleneck is network or serialization, not merely because a new protocol is fashionable.

## 34. Idea identity, normalisation and evolution tracking

The future intent graph must detect whether a statement is old, repeated, paraphrased, extended, contradicted or genuinely new without deleting its original source occurrence.

Normalisation stages:
1. preserve the exact source text, language, source ID, timestamp and hash;
2. create a locale-aware normalised sentence projection (Unicode normalization, whitespace, casing, punctuation and safe typographic normalisation);
3. produce a structured intent representation: subject, action, object, constraints, desired outcome, evidence, scope and time horizon;
4. compare exact hashes, normalised hashes, BM25/lexical overlap, entity/function identifiers, semantic vectors and code/repository graph links;
5. classify the relation as EXACT_DUPLICATE, NORMALISED_DUPLICATE, NEAR_DUPLICATE, RELATED_EXTENSION, CONFLICT, SUPERSEDES, REOPENED or UNRELATED;
6. preserve every occurrence, even when it points to the same canonical intent;
7. record what is newly added compared with the earlier proposal (novelty delta), what was already covered, and whether a previous decision has changed;
8. send uncertain or conflicting merges to human/independent review rather than merging automatically.

The canonical intent is a linked cluster with temporal versions, not one flattened sentence. This is how agents can tell “we discussed this six months ago” from “the current message adds a new requirement” without losing provenance.

## 35. Ads and demonstration format

A real demo can show ChatGPT/assistant review signals, GitHub PR Inbox, Monaco, an isolated swarm, a verified patch and a clear STOP action. Ads may describe this as “AI-supervised coding swarms with durable state and verified patches” only when the capabilities are actually live. Mention ChatGPT by name only where the actual Apps SDK integration is approved and functioning; do not imply OpenAI sponsorship.

Potential monetisation includes clearly labelled sponsor-supported free workspace features, paid team workspaces, security testing, managed deployment, enterprise integrations and compute-marketplace fees after demand proof. Ads must never be shown as ChatGPT's own response or presented as independent model endorsement. A token-saving claim requires a matched baseline and measured cost-per-accepted-task reduction.

## 36. Future deployment and funding tasks

W3-18 owns safe preview/staging/production deployment with branch pins, secret broker, environment protection, human approval, canary, health checks, rollback and independent receipts. W7-12 owns non-dilutive grants, free compute, equity/quasi-equity, tax, country, talent and startup collaboration research. W7-13 owns ads and product marketing evidence. W7-14 owns Telegram and BYOS/storage economics. W7-15 owns the 1,000-registered-user cohort and valuation sensitivity.


## 37. ChatGPT Work event-triggered PR review option
Evaluate OpenAI's current event-triggered ChatGPT Work tasks for GitHub PR opened/ready/closed events and supported review/comment/commit activity. This may provide a product-native trigger for ChatGPT to inspect new swarm PRs, subject to plan, region and account availability. The GitHub app remains read-only; a separate authorised Miniature App/GitHub App route is required for reaction posting, task mutations or STOP commands. This is an optional additional input, not a replacement for Miniature's canonical GitHub webhook PR Inbox.
