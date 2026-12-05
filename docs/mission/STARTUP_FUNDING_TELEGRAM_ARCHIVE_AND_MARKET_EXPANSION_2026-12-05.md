# Startup Expansion, Telegram Personal Archive, EU Funding and Monetisation Research

**Mission:** CC-MASTER-2026-12-04  
**Added:** 2026-12-05  
**Status:** Research portfolio and illustrative planning; no funding application, incorporation move, payout, storage guarantee or product launch is claimed.

## 1. Core startup thesis

Miniature should first prove a browser-first **Intelligence Iteration Workbench**:

GitHub connection → Monaco workspace → Aim → remote agents → tests → independent evaluation → verified patch/PR → durable project context → repeat usage.

The product's differentiation is not the largest swarm. It is an observable, durable and cost-controlled system that improves engineering outcomes with evidence, reusable functions and a clear audit trail.

The first user experience must not require local Codex CLI, Telegram, mobile installation, personal device contribution, raw-video archiving or access to a paid GPU pool.

## 2. Telegram voice archive: explicit personal-use research track

A founder-specific future use case is a large personal Telegram archive: thousands of hours of voice messages in private channels intended for the account holder. The desired product flow is:
1. user explicitly selects the Telegram Web tab/channel and starts a visible import session;
2. an authorized browser worker navigates the UI and observes what messages have already been processed;
3. it downloads or streams one permitted voice message at a time through the user's visible authorized session or an approved TDLib/MTProto client;
4. it records a durable progress manifest so the session can stop and resume exactly;
5. audio is decoded and transcribed using a selected Russian/English speech-recognition route;
6. raw audio is transient by default and is discarded after successful processing unless a separately approved media-retention feature is enabled;
7. transcript segments are stored in the user's private Library with stable source/message IDs, timestamps, language, confidence and provenance;
8. the user can navigate topics, people/speakers where appropriate, dates, entities, themes, summaries and exact source timecodes in an adaptive Library UI.

### Progress and resume identity

Persist a small TelegramVoiceImportCursor per account/tenant/channel:
- source account grant ID and account identity hash;
- peer/channel ID (privacy-preserving internal representation);
- last observed message ID and date;
- ordered page/history cursor and overlap window;
- message ID, media type, duration, available byte size and source timestamp;
- download/transcription status, content checksum, parser/ASR version and retry count;
- language, transcript artifact ID/hash, segment count and quality status;
- observed list position only as a UI hint, never as the durable cursor;
- errors, omissions, rate-limit/flood wait and manual checkpoint state.

A virtualized Telegram Web list can reorder, load only visible messages or omit old history. Resume by stable message IDs and overlapping source pages, not by scroll pixel position. Reconcile duplicates, deleted/edited messages and gaps. Stop safely on authentication expiry, rate limits, CAPTCHA/human challenge, unclear channel selection or permission uncertainty. Never export/replay browser cookies or upload reusable session files to Miniature.

### Personal archive versus shared AI/ML corpus

Do not treat every Telegram workflow as the same purpose:
- **personal retrieval/transcription for the account holder** is a separately evaluated user-requested service use case;
- **team sharing/publication** is a separate purpose;
- **shared cross-user search, training, fine-tuning, benchmarking or Golden Data use** is a separate and more restrictive purpose.

Telegram's current Content Licensing Terms permit ordinary, legitimate, intended use of Telegram as a user. They also expressly prohibit scraping/indexing/aggregation of platform data for AI/ML development, enhancement, benchmarking or deployment, with a narrow exception requiring explicit, informed, affirmative and continuing consent from every relevant user for the specific content and specific chat/channel/context. Telegram API Terms additionally require compliance with the Content Licensing Terms. The exact legal and technical route for a private channel that contains only the account holder's own voice messages must be reviewed rather than presumed prohibited or presumed permitted.

The first experiment should be a rights-reviewed, account-owner-selected pilot on the user's own messages, with no cross-user training, no shared corpus, no public exposure and no use of other participants' messages unless all applicable permissions are verified. If Telegram's terms do not permit the proposed third-party workflow, switch to official user export or another permitted personal archive route. Miniature's own Terms cannot override Telegram's.

Official sources:
- Telegram Content Licensing Terms: https://telegram.org/tos/content-licensing
- Telegram API Terms: https://core.telegram.org/api/terms
- Telegram TDLib: https://core.telegram.org/tdlib
- Telegram API message history: https://core.telegram.org/method/messages.getHistory
- Telegram Bot API: https://core.telegram.org/bots/api
- Telegram Bot API FAQ: https://core.telegram.org/bots/faq

### Bot API, user-client and storage distinction

Do not assume the Bot API and a logged-in user account are interchangeable. The current standard Bot API documents a 20 MB file download limit and 50 MB upload limit. Telegram's self-hosted Local Bot API server documents unlimited bot-file downloads and uploads up to 2,000 MB, but this is a bot API deployment capability, not unlimited Telegram storage, not general access to a user's old private-channel history, and not a Miniature-owned storage SLA. A personal account archive likely requires a separately approved user-client/export path.

## 3. “Unlimited free storage” hypothesis: qualify before marketing

Evaluate a Telegram-backed user-owned archive as an optional BYO destination/transport, with Miniature storing transcript/index metadata only. Compare:
- Telegram account/channel storage used in the ordinary user-facing product;
- Bot API and self-hosted Local Bot API limits;
- TDLib/MTProto user-client behavior and account rights;
- Cloudflare R2, S3-compatible EU object storage, Backblaze B2 and other current providers;
- user-owned buckets/local NAS and encrypted client-side archives.

Measure per-user and 100K-tenant cost for transcript bytes, metadata, indexes, backups, egress, restore, provider failure, deletion, rate limits, API change risk and user support.

Do not advertise **“unlimited free storage”** unless Miniature has a verified right, service contract, capacity plan, abuse limits, restore path and durable funding for that promise. A user's own Telegram storage can potentially act as an external BYOS destination under a valid use case, but Miniature must disclose that it is Telegram-hosted and subject to Telegram account limits, terms, availability and retention. A safer initial proposition is “bring your own archive; Miniature stores searchable transcripts and references, not raw media by default.”

## 4. Multi-agent ChatGPT/GitHub emoji demo

ChatGPT or another authorised external assistant is intended to leave a reaction on a GitHub PR as a compact, visible work signal. Miniature periodically reads the reaction through the connected GitHub App and translates it into an authenticated Mission event. This is not a user manually clicking an emoji in the Miniature UI.

Suggested reaction meanings:
- 👀 (eyes): ChatGPT has inspected the pinned PR and requests/queues a review packet;
- 🚀 (rocket): ChatGPT proposes a bounded swarm plan for the exact PR head; plan first, not automatic production dispatch;
- 👍 (+1): positive review/acceptance signal for the exact finding or PR head, not merge authority;
- 👎 (-1): request revision/rejection signal, not a destructive action;
- 🎉 (hooray): verified task celebration / completion projection only;
- 😕 (confused): request clarification or flag missing context;
- ❤️ (heart): bookmark/favourite a PR or reusable function.

GitHub's standard reaction API supports only +1, -1, laugh, confused, heart, hooray, rocket and eyes. There is no native stop reaction. Do not overload thumbs-down as STOP.

### Immediate STOP and pause

A reaction does not generate a dedicated GitHub webhook and therefore cannot be guaranteed to arrive immediately. For immediate control use:
- official Miniature ChatGPT App/MCP tool call request_stop or request_pause when that connection is available;
- an authenticated GitHub issue/PR comment such as “🛑 MINIATURE STOP mission=<id> task=<id>”, received through the issue_comment webhook;
- a visible Miniature Tab Stop button.

The emoji reaction remains a low-cost asynchronous signal that can be reconciled on watched PRs. A command comment or authenticated App call is the urgent control path. STOP must reach the process supervisor, prevent future admission and return an independently observed stop receipt; a UI badge alone is insufficient.

The demo must identify the true actor. A ChatGPT App calls Miniature's authenticated supervisor tool; Miniature uses its scoped GitHub App installation to post the reaction. GitHub displays the Miniature App/bot identity, while the internal receipt records actor_kind=CHATGPT_APP, authorised tenant, connection and request ID. Never impersonate the user's GitHub identity or claim that ChatGPT's built-in read-only GitHub connector can write reactions.

### Demo sequence

1. ChatGPT reviews an exact PR head and posts 👀.
2. Miniature's watched-PR reconciler observes the reaction and opens a pinned ReviewAssignment.
3. Miniature dispatches a bounded architecture/security/test/performance swarm after normal TaskSpec admission.
4. Agents return evidence-linked findings, PatchBundles and evaluator receipts.
5. ChatGPT reads the summary and can post 🚀 to request the next bounded iteration or 👎 to request revision.
6. For urgent stop, ChatGPT invokes the Miniature request_stop tool or posts the signed “🛑 MINIATURE STOP ...” comment; workers stop and the supervisor verifies process exit.
7. Miniature posts a concise receipt/comment and a new pinned PR or task candidate for the next ChatGPT review.
8. The demo shows API reads, event latency, actor identity, exact head SHA and no duplicate work.

## 5. Live production apps from the browser Workbench

A future user journey may deploy a connected GitHub project to a live preview and then production. Keep deployment as a distinct authority:
- Preview deployment from a pinned branch/commit may be automated within an approved environment.
- Production deploy requires exact commit, successful checks, security/evaluation receipts, configured GitHub environment protection and an authorised human approval.
- Use staged/canary rollout, health checks, rollback, migration compatibility and backup/restore verification.
- Secrets are injected only by the protected deployment environment after approvals; never put production secrets in agent prompts or workspace files.
- ChatGPT may propose a deployment and review its evidence; it does not independently grant production permission.
- A stop/cancel request terminates future deployment steps where possible and records any already irreversible external effect.

GitHub Actions environments support required approvals, branch restrictions and secret access gates; actual availability varies by repository visibility and plan. Test this against the exact connected GitHub account and repository plan before promising the UX.

## 6. EU funding, free compute and collaboration research

Build a live, source-pinned funding register. Separate:
- non-dilutive grants and vouchers;
- free/allocated compute time and infrastructure access;
- tax relief and payroll support;
- equity or quasi-equity investment;
- loans, guarantees and repayable advances;
- private investment and commercial partnerships.

Potential starting routes verified on 2026-12-05:
- **EuroHPC AI Factories:** the programme describes free customised support for SMEs/startups, with Latvia included as an AI Factory Antenna location. Playground access is intended for small allocations, with a stated target of two working days and 1–3 month allocation windows; Fast Lane offers up to 50,000 GPU-hours for up to three months, and Large Scale Access supports more than 50,000 GPU-hours for up to one year subject to peer review.
- **LIAA Innovation Vouchers:** currently listed up to €25,000 and 45–100% support, while funding remains available; current project deadline is 29 February 2028.
- **LIAA startup support:** research the current support for highly qualified employees, including the listed 45% of actual hours and up to €300,000 de minimis ceiling, and check eligibility gates/remaining budget with LIAA.
- **EIC Work Programme 2027:** announced €1.8B+ across schemes. EIC Accelerator is listed at €578M, with grants below €2.5M and investments from €0.5M to €10M. The grant component is non-dilutive subject to eligibility and funding rules; the investment component is equity or quasi-equity and is not free equity-free cash.
- **Other candidates:** Eurostars/Eureka, Horizon Europe consortia, Digital Europe, EDIHs, national innovation grants, regional programmes, research partnerships and AI Factory service allocations. Check current open calls and eligible activity before ranking.

A “free compute” opportunity is valuable only after verifying applicant eligibility, supported use, accelerator/model stack, allocation length, data location, queue priority, egress, privacy, commercial-use rights, reporting and match-funding requirements.

## 7. Latvia versus other EU incorporation and talent locations

Do not relocate because of a headline “33% tax” assumption. Latvia's 2026 rules separate:
- 33% top personal income-tax rate for income above the stated threshold;
- 34.09% standard total mandatory social insurance contribution for employees (23.59% employer and 10.50% employee);
- 20% corporate income tax on distributed/deemed distributed profit, with the 20/80 base calculation making the effective company-level tax on net dividends 25%;
- undistributed profit is generally not taxed until distribution or a deemed-distribution event.

A comparison must model founder personal tax residency, payroll and social contributions, employee stock options, distributed/reinvested profit, VAT, IP ownership, grants eligibility, substance/management location, double-tax treaties, permanent establishment risk, accounting/compliance cost, investor expectations, talent supply, universities, AI research groups, cloud/AI infrastructure, co-founder network and hiring/relocation.

Compare Latvia with plausible alternatives such as Estonia, Lithuania, Poland, Finland, Sweden, Ireland and the Netherlands using current official sources and the same compensation/profit scenarios. A lower headline corporate rate does not automatically make a jurisdiction cheaper or more fundable. Do not recommend tax relocation without professional cross-border tax advice and substance analysis.

## 8. Ads, growth and product marketing experiments

Test a truthful demo concept:
**“Your AI supervisor reviews the swarm. Miniature coordinates agents, tracks every patch and returns verified results.”**

A more provocative variant—“ChatGPT evaluates your coding swarm and steers its next task”—may be used only when an official ChatGPT App integration is actually live and the demo shows the true actor, tool calls, PR receipts and task outcomes. Do not imply OpenAI sponsorship, endorsement or guaranteed token savings. Measure actual tokens avoided against an agreed single-agent/manual baseline before claiming savings.

Test separate revenue hypotheses:
- free baseline security checks with capped resources;
- sponsor-supported free workspace features, with clearly labeled ads;
- paid team workspaces and durable coding projects;
- managed security/resilience test runs;
- paid enterprise integrations and private deployment;
- compute marketplace fees only after verified demand;
- optional user-owned archive/storage integrations.

For video ads, create a 30–60 second real workflow demonstration: connect a GitHub repository, show Monaco, an Aim, agent activity, a ChatGPT review signal, evaluator receipt and approved patch. Never show fabricated live workers, synthetic savings as actual results or a partner logo as endorsement. Measure view-to-activation, activated workspace, accepted patch, retention and willingness to pay.

## 9. 1,000-user startup valuation and unit-economics sensitivity

W7-15 must model 1,000 registered users as a funnel, not as 1,000 paying customers. Inputs should separately include:
- registered users;
- monthly active users and weekly active workspaces;
- users who connect GitHub;
- users who complete one accepted patch;
- free-to-paid conversion and paid seats;
- ARPU, churn, cohort retention and enterprise conversion;
- average model tokens, provider/local inference cost, storage, egress, support and security cost per active user;
- gross margin per successful workflow;
- compute GMV, contributor payout and Miniature take-rate revenue;
- CAC, payback, working capital and runway.

Publish conservative/base/upside cases and sensitivity tables. Enterprise value must be shown as an illustrative range, not a “valuation of 1,000 users” based on vanity registrations. An investor narrative should foreground verified outcomes, retention, gross margin and repeat use.

## 10. Research triggers: when agents should read the intelligence motto

The research motto is not a requirement to browse every source on every task. Agents should read/execute the source-discovery protocol at these moments:
1. **New Aim or product wedge:** map the best current approaches, target benchmark and measurable end-state before committing to architecture.
2. **Before writing or forking a non-trivial tool:** inspect internal function registry, upstream source, versions, license, SBOM, security advisories and alternatives.
3. **Before every material PR review:** check the changed code/function against current repository symbols, tests, issue history and relevant standards.
4. **After a failure, outage, security finding or cost spike:** retrieve similar historical cases and current upstream fixes/advisories.
5. **Before changing inference, memory, storage, networking or orchestration:** compare current SOTA approaches and run a matched benchmark.
6. **On upstream version/security changes:** perform event-driven compatibility and vulnerability review.
7. **Scheduled exploration:** weekly high-value source/benchmark digest and monthly architecture frontier review, with strict no-spend budgets and no duplicate work.
8. **Before funding, incorporation or marketing decisions:** refresh current calls, eligibility, tariffs, legal terms and market evidence.

For interconnectivity and speed, compare end-to-end goodput rather than headline bandwidth: sustained/burst throughput, RTT/jitter/loss, queue wait, serialization, data locality, protocol overhead, concurrency, storage IOPS, context transfer size, reliability and cost per accepted task. Test real cross-provider and cross-node routes using fixed workloads.

Sources checked 2026-12-05:
- EuroHPC AI Factories: https://www.eurohpc-ju.europa.eu/ai-factories_en
- Playground access: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
- Fast Lane access: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/fast-lane-access-ai-factories_en
- Large Scale access: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/large-scale-access-ai-factories_en
- EIC 2027 funding: https://eic.ec.europa.eu/eic-funding-opportunities/eic-funding-opportunities-2027_en
- EIC Accelerator: https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en
- LIAA Innovation Vouchers: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- LIAA programmes: https://liaa.business.gov.lv/en/support-opportunities/development-and-innovation
- Latvia Ministry of Finance corporate tax: https://www.fm.gov.lv/en/corporate-income-tax
- Latvia Ministry of Finance tax changes 2026: https://www.fm.gov.lv/en/changes-taxation-and-finances-2026


### ChatGPT Work GitHub event triggers
OpenAI's current connected GitHub documentation describes event-triggered ChatGPT Work tasks for eligible accounts, including PR opened/ready/closed activity and, depending on the selected trigger, reviews, comments, commits or merges. Treat this as an additional possible event source: it may prompt ChatGPT to review a PR without the user manually asking each time. The exact plan, region, account surface and available trigger types must be tested. The ChatGPT GitHub app itself remains read-only; it cannot post reactions or write code. A separate official Miniature ChatGPT App/MCP tool with a Miniature GitHub App write grant is still required for ChatGPT-originated reactions or commands.

Official references:
- ChatGPT GitHub integration and event-triggered tasks: https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt
- Connected apps and event-triggered tasks: https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt
