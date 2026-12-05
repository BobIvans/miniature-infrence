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
