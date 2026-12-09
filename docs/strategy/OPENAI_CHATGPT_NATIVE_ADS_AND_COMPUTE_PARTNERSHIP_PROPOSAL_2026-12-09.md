# OpenAI Collaboration Proposal — ChatGPT Apps, Native Ads and Compute Access

**Date:** 2026-12-09  
**Status:** PROPOSED — NOT SENT / NO PARTNERSHIP OR COMPUTE GRANT CONFIRMED  
**Project:** Miniature — Infrastructure for AI builders  
**Primary request:** a scoped technical and compute-credit pilot, paired with a native ChatGPT app and a compliant ChatGPT Ads campaign.

## 1. The proposal in one paragraph

Miniature proposes a privacy-first continuity and agent-workflow layer for ChatGPT users: users can explicitly save selected answers, context, decisions and goals to their own Miniature library; retrieve a compact, cited context capsule; turn unfinished goals into reviewable tasks; and hand approved coding work to official Codex or other authorized agents. We want to build a ChatGPT App through Apps SDK/MCP, run a small Ads Manager/Sponsored Business Agent pilot, and request a limited OpenAI API-credit and rate-limit allocation for reproducible evaluation of agent workflows. The product will not bypass Free-plan limits, reuse browser cookies, scrape private ChatGPT history, resell subscription quota or treat a consumer ChatGPT subscription as a public inference endpoint.

## 2. What we are asking OpenAI to collaborate on

### A. Native ChatGPT app integration

Build and submit a Miniature app using the Apps SDK and MCP. Start with a narrow, useful surface:

1. Search a user's explicitly connected Miniature memory.
2. Save an explicitly selected answer, decision or source to a chosen Aim.
3. Retrieve an existing Aim, unresolved question or approved task.
4. Compile a short, source-linked context capsule for a user-selected task.
5. Show task status, agent activity, test results and evaluator evidence.
6. Return an explicit handoff or deep link to the Miniature web/desktop workspace.
7. Display account/provider usage separately and explain when a feature requires a separate API key or plan.

The ChatGPT app runs inside ChatGPT. It does not grant Miniature access to every past ChatGPT conversation or to the user's ChatGPT model allowance as an API.

### B. Official Codex workflow for Free users

Codex is currently included with ChatGPT Free and Go, with plan-dependent usage limits. Users can sign in to supported Codex clients, including the Codex CLI, with their ChatGPT account. Codex Cloud is not included with Free or Go.

Proposed Miniature integration:
- Launch a user-authorized Codex CLI process in a selected repository/worktree.
- Pass only the task packet and files selected by the user.
- Reuse Codex's own sign-in and official plan entitlements.
- Show a clear notice that usage is charged against the user's plan allowance and that limits remain in force.
- Collect only supported CLI outputs, task status and user-approved usage information.
- Save patch/evidence references back into Miniature's task ledger.
- Never inspect, copy, proxy, replay or share browser cookies, account tokens or session credentials.
- Never represent a Free Codex allowance as a scalable or transferable compute pool for other users.

This gives Free users a genuine integration without bypassing the plan boundary.

### C. Sponsored Business Agent / native ad pilot

OpenAI documents Sponsored Business Agents as an eligible ChatGPT Ads format. An ad can let a user start a conversation with a business's AI representative. An eligible advertiser can create the agent in Ads Manager and attach it to a supported conversion-optimized campaign by enabling agent chats.

Pilot concept:
- Create a Miniature Business Agent that answers factual questions about the product, its current capabilities, supported integrations and early-access process.
- It must clearly distinguish live features, prototypes and roadmap proposals.
- Offer conversation starters such as:
  - “Show me how Miniature retrieves an unfinished project goal.”
  - “How does Miniature transfer an approved task to Codex?”
  - “Which compute providers can I compare?”
- The agent must link to the website and privacy policy.
- Any ad must be visibly sponsored and must not imply that OpenAI endorses Miniature.
- The agent's answers must not access the user's private ChatGPT conversation or memory unless the user separately connects Miniature and authorizes the scope.

Access to Sponsored Business Agents is limited to eligible Ads Manager accounts; the format is not guaranteed for every new advertiser.

### D. ChatGPT Ads and advertiser tooling

Request:
- access to the relevant Ads Solutions onboarding route for an early-stage developer product;
- guidance on whether a Latvian legal entity / early-stage company can qualify for self-service or partner onboarding;
- a small, capped pilot campaign and transparent measurement;
- support for an eligible Sponsored Business Agent if the account qualifies;
- a technical contact for ad-format, landing-page and conversion-measurement questions.

Miniature will pay for any approved campaign budget unless a written promotional credit or partner allocation is confirmed. Ad spend must never be assumed to create API compute credits.

## 3. The compute request — precise and honest

We want OpenAI compute to help run evaluations and approved agent work, but the request must distinguish three different resources:

1. **ChatGPT consumer usage:** the allowance for a person using ChatGPT or signing into Codex. It is not a general-purpose API endpoint and cannot be pooled or resold by Miniature.
2. **OpenAI API credits:** a promotional/partner grant applied to one API organization, subject to API terms, usage and rate limits.
3. **Codex plan usage:** plan-bound use of official Codex clients; Free users have limited access, while Codex Cloud is not part of Free or Go.

### Current published API-credit benefit

OpenAI currently documents monthly API credits for eligible paid ChatGPT subscriptions:
- Pro $100 tier: $100 API credits for a full billing period.
- Pro $200 tier: $200.
- Pro $500 tier: $500.
- Eligible Business Standard seats: $20 per paid seat.
- Eligible Business Premium seats: $100 per paid seat, with a $500 monthly workspace cap.

Eligibility requires a paid Pro/eligible Business subscription active for at least seven days and ownership of the linked API organization. The first grant is prorated. Unused credits expire at the end of the billing cycle. Free, Go, Plus and free-trial subscriptions do not qualify. These credits fund the linked API organization; they do not increase ChatGPT or signed-in Codex allowances and do not cover Codex usage billed through API keys.

This benefit is not a free grant for a ChatGPT Free user. Do not recommend buying a Pro subscription solely on the assumption that the API credits are extra free value: the subscription itself is paid and the API credits are separately restricted.

### Requested OpenAI pilot support

Ask OpenAI to consider:
- a one-time API credit grant for a defined, non-production research pilot;
- a temporary rate-limit uplift for the pilot API organization if benchmarks and safety review justify it;
- access to developer office hours or a technical partner contact;
- optional evaluation support for context retrieval, agent orchestration and coding-task goodput;
- clear eligibility guidance for an early-stage independent developer without an incorporated company or VC referral.

Request a negotiated pilot ceiling in **USD API credits and a maximum token budget**, not a promise of unlimited ChatGPT messages. The suggested research envelope is an initial 30-day pilot, with an optional 300-million-token upper ceiling only if the model mix, token categories, rate limits, quality gates and credit value are agreed in advance. Treat 300M as an unapproved proposal, not a forecast or confirmed entitlement.

### What the pilot will measure

- cached input tokens and uncached prefill tokens separately;
- output tokens;
- accepted and rejected speculative-draft tokens where the provider reports them;
- wall-clock latency, queue time and rate-limit errors;
- cost per independently verified task;
- task completion, evaluator pass rate and human corrections;
- data handling, prompt-injection resistance and permission-boundary tests.

The goal is not to maximize raw token burn. It is to show that compact context and independent evaluation achieve more useful, verified work per dollar.

## 4. Why this is useful to OpenAI

Potential value to OpenAI, subject to a pilot proving it:

- A new, privacy-preserving way for Free users to organize their work around ChatGPT without bypassing limits.
- A ChatGPT app that turns answers into user-owned, source-linked goals and actions.
- A documented workflow from ChatGPT to Codex and independent evaluation.
- A new advertiser experiment: a Sponsored Business Agent that provides accurate product explanations instead of a generic landing page.
- Reproducible research into reducing repeated context, stale prompt payloads and abandoned agent tasks.
- An AMD-first cross-provider benchmark that can evaluate OpenAI models alongside open models without claiming that one provider's compute runs on another provider's hardware.
- An opt-in path to introduce more builders to OpenAI tools, while respecting plan boundaries and API billing.

## 5. Function types for co-development

| Function family | Native ChatGPT / OpenAI integration | Miniature-owned service |
|---|---|---|
| App discovery | ChatGPT App Directory listing and deep link | Miniature website and onboarding |
| Memory retrieval | MCP tool calls to the user's connected Miniature workspace | Private archive, hybrid search, citations |
| Save to Aim | User-selected save action in ChatGPT app | Aim/decision ledger and source provenance |
| Context compiler | Return compact context for a chosen task | Deduplication, ranking, token budgets |
| Codex handoff | Official Codex CLI with user's ChatGPT sign-in | Worktree, task lifecycle, operator controls |
| Agent evaluation | API model calls if credits and limits allow | Independent tests, evidence receipts, scorecards |
| Sponsored agent | Eligible ChatGPT Ads Business Agent | Factual Miniature product FAQ/lead qualification |
| Ad creation | Ads Manager draft, preview, confirmed campaign actions | Creative brief, localized script and demo assets |
| Usage reporting | Official API organization usage and billing reports | Unified per-task cost ledger across providers |
| Compute routing | OpenAI API as one authorized provider | Multi-provider scheduler and AMD-first infrastructure |
| Safety | OpenAI policy, permissions and API safeguards | Consent, scopes, secrets protection, user approval |

## 6. Compute and hardware: keep the AMD lane separate

AMD remains Miniature's preferred external GPU route. OpenAI API credits are a separate route; they do not convert into AMD GPU hours and cannot be used to claim that OpenAI is donating MI300X hardware.

The current proposal should specify:
- model and checkpoint actually tested;
- GPU SKU and number of physical devices;
- VRAM, ROCm/runtime version and serving stack;
- exact cloud provider, region and current hourly price;
- output tokens/sec and total token counts measured over a fixed duration;
- quality/evaluation result and full cost breakdown.

The mentioned “$1.99/hour” and “300M Inkling 2 Mini” must remain **unverified workload assumptions** until the exact provider offer, GPU instance, model revision, token period (per hour/day/month/total), input/output split and benchmark are confirmed. Never imply that one $1.99 GPU-hour guarantees 300M generated tokens.

## 7. Business and privacy commitments

- Miniature will not sell or disclose users' private ChatGPT conversations, memory, browser history, code or credentials to advertisers.
- A ChatGPT App only receives the data that the user authorizes through its connector flow.
- Browser capture remains explicit, visible, scope-limited and revocable.
- Ads are clearly labeled and separated from organic recommendations and independent technical benchmarks.
- A sponsored business agent only answers about the advertiser's product and approved public information.
- No ad is inserted into a user's ChatGPT answer by Miniature.
- No ChatGPT or Codex quota bypass, cookie reuse, hidden endpoint or account-sharing mechanism.
- External writes, campaign spend and publication require an explicit user confirmation.
- The user can export/delete Miniature records and revoke connected services.

## 8. Proposed outreach route

1. Build and privately test the narrow Apps SDK/MCP app.
2. Create an evidence-backed public landing page and demo video that labels roadmap features honestly.
3. Submit the app to the ChatGPT App Directory.
4. Use Ads Manager to draft and preview a small Miniature campaign; do not launch until legal-entity eligibility, billing, campaign target, budget and creative are approved.
5. Check whether the account has Business Agent access; if not, request guidance from Ads Manager support or the Ads Solutions team.
6. Send the technical pilot proposal through OpenAI's official developer/startup or sales/partnership channels.
7. If applying for the standard OpenAI Startup API-credit path, first confirm eligibility: OpenAI's public startup page currently asks for a VC referral code, product/use description, company name, valid business email and basic funding information. Do not claim that a private individual with no VC referral meets that route.
8. Keep the requested API grant, Free-user Codex workflow, Ads campaign budget and AMD cloud grant in separate budgets and terms.

## 9. Draft email to OpenAI

**Subject:** Proposal: ChatGPT App + Sponsored Business Agent + privacy-preserving agent-workflow compute pilot

Hello OpenAI Apps, Ads and Developer Partnerships teams,

I am building Miniature, an early-stage AI workbench that helps people preserve selected context across their AI tools, recover unfinished goals, compile compact task briefs and coordinate reviewed coding-agent workflows.

I would like to explore a small collaboration with OpenAI across three connected areas:

1. **ChatGPT App:** an Apps SDK/MCP app for user-authorized memory search, saving selected answers to Aims, source-linked context retrieval and task status.
2. **Native advertising:** a compliant ChatGPT Ads pilot, ideally including an eligible Sponsored Business Agent that can explain Miniature's product and demonstrate its workflows in a clearly sponsored conversation.
3. **Developer compute:** a capped API-credit and rate-limit pilot for reproducible evaluation of context efficiency, multi-agent handoffs and independently verified coding work.

We are not asking to bypass ChatGPT Free limits or turn consumer subscriptions into shared API credentials. Our proposed Free-user path uses the official Codex client and the user's own plan allowance, respecting all usage limits. Any swarm-scale API execution would use a separately authorized API organization and a written grant or paid budget.

The initial pilot would publish a narrow scope, privacy policy, token accounting, fixed task benchmark and acceptance criteria. We would measure cost per verified task, context-token reduction, latency, quality and safety. Miniature is also developing an AMD-first external compute path, which will remain separately measured and funded.

Would your team be able to advise on the correct Apps, Ads and developer-partnership contacts, and whether an early-stage independent developer without a VC referral can be considered for a limited technical pilot or API-credit grant?

Thank you for considering the proposal.

Regards,

[Name]  
Miniature — Infrastructure for AI builders  
[Public repository]  
[Website]  
[Contact email]

## 10. Decision and status

- Apps SDK/MCP app: PROPOSED.
- Official Codex CLI integration: PROPOSED; use only supported ChatGPT sign-in and plan limits.
- Sponsored Business Agent: RESEARCHED; account eligibility required.
- ChatGPT Ads campaign: RESEARCHED; advertiser eligibility, legal entity, billing and explicit launch approval required.
- OpenAI API credit/rate-limit pilot: REQUEST PROPOSED; not awarded.
- 300M token pilot ceiling: UNAPPROVED / SUBJECT TO MODEL MIX, CREDIT VALUE AND RATE-LIMIT REVIEW.
- AMD GPU workload: separate provider and hardware qualification.
- No outreach has been sent, no account has been connected and no campaign, paid spend or compute grant has been activated by this document.

## Official sources checked 2026-12-09

- Apps SDK: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- Codex with ChatGPT plans: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- API credits benefit: https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions
- Startup programme: https://openai.com/business/why-openai/startups/
- Ads Manager plugin: https://help.openai.com/en/articles/20001558-using-the-ads-manager-plugin-in-chatgpt-and-codex
- Sponsored Business Agent: https://help.openai.com/en/articles/20001651-setting-up-a-sponsored-business-agent-in-ads-manager
- Sponsored Agents FAQ: https://help.openai.com/en/articles/20001524-sponsored-agents-in-chatgpt-ads
- Campaign objectives: https://help.openai.com/en/articles/20001210-creating-campaigns-for-chatgpt-ads
- Ads eligibility/privacy: https://help.openai.com/en/articles/20001047-ads-and-privacy-controls-in-chatgpt
- AMD Developer Cloud: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
