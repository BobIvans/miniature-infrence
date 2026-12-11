# Advertising, Growth, Marketing Automation and Consented Data Collaboration
**Date checked:** 2026-12-05  
**Canonical parent:** `BobIvans/miniature-infrence#94`  
**Status:** RESEARCH_AND_TASK_CONTRACT; NO_CAMPAIGN_PUBLISHED; NO_AD_SPEND; RUNTIME_NOT_IMPLEMENTED

## 1. Executive conclusion

Miniature should build a trustworthy, privacy-preserving growth system, not a cross-device surveillance network or a second ad-tech control plane.

The recommended sequence is:

1. Qualify the product, audience, evidence-backed claims and conversion events.
2. Produce real, user-approved product demonstrations from a single source recording.
3. Start with small, manually approved campaigns on channels for which the company and ad account are eligible (including OpenAI Ads Manager and X Ads, subject to current policy and account readiness).
4. Build a small first-party sponsorship/sponsored-discovery surface inside Miniature itself only after the core experience, consent UI and ad separation are qualified.
5. Offer data-sharing/training collaboration as separate, named, purpose-specific opt-ins. Never infer Miniature's rights from a user's settings or agreements with ChatGPT or another provider.

These are future tasks under the existing W7 product/market wave and existing consent, memory, integration and privacy owners. This document and manifest update do not create an operating ad network, publish a campaign, or constitute a partnership.

## 2. OpenAI / ChatGPT Ads: verified facts as of 2026-12-05

### 2.1 Viewer plans versus advertiser accounts

OpenAI's current Help Center says ads may appear to eligible users on ChatGPT Free and Go. Plus, Pro, Business, Enterprise and Edu accounts remain ad-free. Ads are shown separately and do not influence ChatGPT answers. They may appear below responses; a multi-image ad format is also being tested during image generation.

This is separate from advertiser eligibility. An advertiser signs in to OpenAI Ads Manager at `https://ads.openai.com/` with an OpenAI account. The advertiser's ChatGPT subscription tier is not the same thing as its advertising account or campaign budget. A Free account can be used to sign up; a campaign is a paid placement and may accrue spend after approval, billing and campaign activation.

### 2.2 First-ad onboarding

The official account setup supports two paths:
- Enter a website URL during signup; Ads Manager uses the website to help draft the first ad, which the advertiser reviews and edits before setting up the campaign.
- Skip the first-ad wizard and create campaigns after entering Ads Manager.

The UI's phrase "create your first ad" therefore means an onboarding/creative workflow, not an offer of unlimited free ad delivery. Do not publish until the budget, billing, country, start/end dates, legal/brand details and pause status have been checked. Campaigns can use Views (CPM), Clicks (CPC) or Conversions objectives. A total campaign budget provides a clearer hard cap than an average daily delivery target; official documentation says daily delivery can fluctuate within stated weekly caps.

The OpenAI Ads landing page currently displays a localized `₹5,000 credit when you spend ₹5,000` promotion with an end date of December 31. This is a localized currency offer and must not be represented as a benefit for a Latvian legal entity unless the applicable promotion terms explicitly confirm eligibility. An advertised credit is not a free campaign.

### 2.3 Latvia and the EEA

The OpenAI Ads Manager country availability page currently lists **Latvia as available for self-service**. The legal entity that advertises and is billed must be based in an available country. Country eligibility, currency, billing and account verification are distinct from the user's ChatGPT Free/Go/Plus plan.

The current ChatGPT Ads Help Center says personalised ads are not initially available in the European Economic Area or Switzerland. Contextual relevance may still be used. Advertisers do not receive ChatGPT conversations, chat history, memories or personal details; they receive aggregated, non-identifying performance information such as views and clicks. If a user directly messages an advertiser, the advertiser sees the messages intentionally sent to it.

### 2.4 Three different ChatGPT pathways — do not conflate them

1. **ChatGPT Ads:** paid sponsored placements inside ChatGPT, bought through OpenAI Ads Manager or an authorised partner. The destination can be Miniature's own landing page. This is not a ChatGPT app integration or endorsement.
2. **Miniature ChatGPT App / Apps SDK / MCP:** an approved, official app route that lets a ChatGPT user explicitly invoke Miniature tools or UI from ChatGPT, subject to actual publication, region, account and policy eligibility. It does not insert ChatGPT into the Miniature website and does not grant access to private ChatGPT account history.
3. **Miniature website / mobile app:** Miniature's own product and UI. It can provide a user-triggered "Open in ChatGPT" route only after a supported official integration exists; otherwise offer a normal sign-in, export/import, or provider connection path.

No one of these pathways automatically gives Miniature permission to read a user's ChatGPT account, copy its chat history, use a user's subscription as a pooled API, or advertise as an official OpenAI partner. OpenAI names/logos and partnership wording require exact applicable brand permissions and, for partner claims, a real documented agreement.

## 3. Product positioning and first campaign concept

### 3.1 Audience hypothesis — qualify, do not assume

Initial candidate customer groups:

- **Independent developers and freelancers:** work across multiple repositories, AI chats, code changes and review tasks; need continuity and proof of what changed.
- **Small engineering/product teams:** coordinate multiple contributors and agents, need task ownership, evidence, approvals and a recoverable project record.
- **Research and knowledge teams:** need exact source provenance, versioned context, clear uncertainty and repeatable evidence packs.
- **AI-native consultancies / studios:** need a trustworthy client-facing delivery record across research, coding, tests and review.

Do not infer that a particular individual "needs" Miniature from their private messages, browser history, mental/health state, financial details or unrelated personal activity. Qualify demand through opt-in interviews, a voluntary landing-page form, public professional/keyword/contextual ad targeting, declared product interests and aggregate, consented first-party funnel events.

Start with developers and small engineering teams because their pain can be demonstrated through a repository connection, an Aim, a patch, tests and a review receipt. Validate willingness to pay before broad demographic targeting.

### 3.2 Draft pre-launch message (only as a concept / waitlist claim)

**Headline:** Your AI work, with receipts.

**Body:** AI-assisted work is easy to start and harder to verify. Miniature is being built to connect project context, tasks, source evidence and reviews—so teams can see what changed, what was tested and what remains uncertain.

**CTA:** Join the early-access list.

This is pre-launch copy. Do not claim a working autonomous swarm, unlimited memory, guaranteed savings, support for every AI provider, or a finished ChatGPT integration until a real runtime/evaluation receipt proves it.

### 3.3 ChatGPT Ads creative example

A factual campaign concept for a digital productivity/software product:

- **Primary message:** Turn project goals into traceable work.
- **Value:** Keep authorised project context, repository tasks, evidence and reviews connected.
- **Proof frame:** Show one real source-linked task, the real diff, the tests that actually ran, and a real reviewer/evaluation receipt.
- **CTA:** Explore the early-access preview.

OpenAI lists digital products/education among supported initial ad categories, but each ad, landing page, claim and advertiser is still subject to its current review and policies. Approval is not guaranteed.

### 3.4 A real recording → many approved assets

The future creative workflow should record a single genuine product run once, then produce reviewed variants:

1. Create a shot list tied to a real, reproducible workflow and a pinned application build/commit.
2. Use a user-started screen recording or uploaded footage. Retain the original privately with a hash, rights/consent receipt and capture metadata.
3. Transcribe the approved narration and index timestamps/scene boundaries.
4. Extract all factual claims from the voiceover, overlays and screenshots; require a matching source, test, product version or approved claim record for each.
5. Edit a master video and derive vertical 9:16, square 1:1 and horizontal 16:9 cuts, plus 6/15/30/60-second variants, subtitles, captions, thumbnails and RU/EN/LV versions as required by the destination.
6. Run rights, privacy, security, accessibility, AI-generated-content disclosure, music/voice and platform-format checks.
7. Let a human approve the exact final asset and the destination separately. Only then may a scheduler prepare a draft or publish with a separate per-channel grant.

**Illustrative 30-second storyboard (not footage and not evidence):**

- 0–3s: "Your AI work starts in many places. Can you prove what actually shipped?"
- 3–9s: show a real Miniature Aim and linked repository/task context.
- 9–17s: show the actual worker/task state and code diff (never a simulated RUNNING state).
- 17–24s: show tests and evidence/decision receipt that actually exist.
- 24–30s: "See what changed. See what was tested. Keep control. Join the Miniature early-access list."

A demo must visibly distinguish planned, simulated, partial and runtime-verified states. Never stage fake browser/Chromium activity, fake Google Docs collaboration, fake agent sessions, fake user testimonials, fake metrics or a fabricated ChatGPT/OpenAI endorsement.

## 4. How Miniature can identify likely customers responsibly

Use a **need qualification funnel**, not invisible surveillance:

- Public channel targeting: developer/product/team-lead topics, repository/agent-workflow intent and relevant professional communities.
- Opt-in discovery: landing page, waitlist, explicit problem selection, voluntary user interviews and demo requests.
- Product-led signals inside Miniature: account activation, optional GitHub connection, Aim created, first reviewed delivery, repeated verified workspace and paid conversion. Use minimised, aggregated analytics with disclosed purpose and applicable consent.
- Contextual placement: show a clearly labelled sponsor or integration suggestion within a relevant Miniature page/category, not by reading unrelated browsing activity.
- Feedback and experiments: test distinct messages against cohort-level outcomes such as qualified signup, first successful workflow, retention, cost-to-serve and willingness to pay.

Never upload private chats, repository source, browser history, personal identifiers, cookies, health/financial/legal/political content or sensitive profile segments to an advertising platform to find lookalike users. Never allow an advertiser to query individual users or infer who has a sensitive problem. Exclude sensitive or vulnerable contexts from sponsored placements.

## 5. Miniature's own sponsored discovery / advertising surface

A future Miniature-owned sponsor surface can be useful, but it should begin as a **small first-party sponsored directory**, not a general third-party ad exchange.

Initial allowed placements to research:
- Clearly labelled sponsored integrations, developer tools, training and infrastructure offers in Miniature's own Marketplace or resource directory.
- Directly sponsored public educational content or events, separated from technical recommendations.
- A user-controlled "show relevant offers" preference and a visible "Why am I seeing this?" explanation.
- A privacy-safe campaign report containing aggregate impressions, clicks and opted-in conversions only.

Required boundaries:
- Ads never appear as model-generated answer content and cannot influence model rankings, task decisions, benchmark scores or tool selection.
- Sponsor rank is never disguised as an evidence-based technical recommendation. Label paid placement at the point of display.
- No ads in sensitive/high-stakes or emotionally vulnerable workflows.
- No reading of private chats, raw prompts, repository source, page content, browser history or unrelated user activity for advertising.
- No sale, transfer or enrichment of personal user data with ad networks or data brokers.
- No fingerprinting, cross-device identity stitching or third-party cookie syncing.
- No injected ads, overlays or replacements on third-party websites. Do not use the Chrome extension as a general ad-delivery layer.
- Keep the first ad placement on Miniature-owned web surfaces. Any mobile-native placement must be separately reviewed against Apple/Google store policies and local law.

Chrome Web Store's Limited Use policy restricts extension browsing data to the disclosed single purpose and prohibits using or transferring it for personalised advertising/data brokers. Chrome's policies also require clear disclosure and consent, easy ad removal, and prohibit deceptive/system-notification-like ads; AdSense may not serve ads inside Chrome Web Store Products, and ads must not interfere with native third-party site ads. Treat this as a strong reason not to monetise extension browsing signals or place Miniature ads over other websites.

Apple's App Tracking Transparency applies when app-collected data is linked with third-party app/site data for tracking. Apple's App Store privacy labels must describe data collected by the app and integrated third-party SDKs. Google Play has a separate data-safety/user-data/advertising-ID policy regime; app installation or store presence does not provide access to store visitors' identities or activity.

## 6. Cookies, devices, App Store and Google Play — what we can and cannot access

- A first-party cookie on `miniature.example` can support that site's own session/preferences within that browser profile, subject to applicable law and consent requirements. It does not let Miniature read all websites' cookies.
- Chrome extension permissions are scoped by the browser and the permissions the user grants. They do not provide universal access to all devices, browser profiles, apps or web accounts.
- A mobile app receives only its own app/device APIs and permitted integrations. App Store and Google Play are distribution/review/catalogue channels, not a database of all store users or all installed apps.
- A user may voluntarily sign into the same Miniature account on web/mobile to synchronise their own approved settings and workspaces. This is account-based service continuity, not an unrestricted cross-device advertising identity.
- In the EEA, non-essential storage/access technologies require a valid consent path under the ePrivacy rules; GDPR principles include specified purposes, transparency and data minimisation. A generic Terms acceptance is not a substitute for granular, informed choices where consent is the required basis.
- No browser fingerprinting, hashed-email workaround, device graph or covert cookie matching to reconstruct an advertising identity.

## 7. Purpose-bound data collaboration and model training

### 7.1 Consent schedules must be separate

The main Service Agreement may contain linked schedules, but these permissions remain independent:

1. **Core service and secure archive:** store/process only the user-selected sources needed to provide the service.
2. **External inference provider:** disclose only the selected request/context to the named provider under the current provider route and terms.
3. **Service quality and analytics:** limited operational telemetry and, where appropriate, de-identified aggregate metrics.
4. **Research/evaluation dataset:** separately selected data categories, scope, redaction, retention and review.
5. **Miniature model training:** independent optional opt-in, with rights-to-train checks, dataset lineage and withdrawal/exclusion process.
6. **Named partner/provider training:** a separate opt-in naming the recipient, country/region, purpose, data classes, retention, onward-transfer rules and contact/withdrawal path.
7. **Public/community contribution:** separate publication licence and explicit preview; never infer public licence from service use.
8. **Compute/device contribution and marketplace:** separate resource, payment and network-egress consent.

Declining optional training, research, sponsored offers or compute contribution must not block core service access unless a specific contribution is genuinely required for that product feature and is disclosed before use.

### 7.2 ChatGPT/OpenAI training controls do not transfer rights to Miniature

OpenAI's current Help Center says personal Free/Plus/Pro workspaces have the "Improve the model for everyone" setting enabled by default, with an opt-out; Business/Enterprise/Edu data is not used for training by default. Voice mode has a separate control. These settings govern OpenAI's own use of eligible content under its terms. They do **not** give Miniature permission to ingest, train on, disclose, sublicense or resell the same conversations.

A user saying "I allow ChatGPT to improve its models" is not consent for Miniature to train on that content. Conversely, Miniature's opt-in cannot override a source platform's terms, a workspace administrator's rules, copyright, confidentiality, data-subject rights or another person's interests. The user must have the necessary rights to contribute every included source.

### 7.3 OpenAI / ChatGPT collaboration route

If Miniature and OpenAI ever support a deeper integration:
- use a documented official API, published ChatGPT App/Apps SDK/MCP or a separately signed data-processing/partner agreement;
- show the exact data that will be sent, to whom, for what purpose, in which region, and under which retention/training settings;
- keep the provider inference switch distinct from training-data contribution;
- do not claim a partnership before a signed agreement and approved integration;
- never scrape private ChatGPT UI/DOM, read cookies or automatically export personal chat history.

The existing W3-13 task owns the official ChatGPT App/MCP and identity/provider boundary. ChatGPT Ads is separately an advertising-buying route, not a data-sharing or partnership contract.

## 8. Durable memory beyond a model context window — secure, not infinite

A model context window is a temporary working budget, not the canonical memory store. Miniature can support more total authorised project history than one prompt can contain by maintaining:
- private, tenant-scoped canonical source objects and immutable source receipts;
- compact metadata, IDs, hashes, timestamps and consent/purpose records;
- rebuildable search/FTS/entity/graph/vector projections;
- task-scoped retrieval bundles that include only the sources the user/agent is authorised to use;
- exact omission/coverage records and source rehydration when still permitted.

This does **not** create an infinite context window, unlimited storage, unlimited inference or unlimited user retention. At each task, workers receive finite ContextBundles based on model limits, budget, sensitivity and purpose.

To reduce insider/corruption risk, qualify:
- encryption in transit and at rest, tenant-key separation and controlled key rotation;
- least-privilege storage roles, short-lived access and just-in-time decrypt;
- separate security/key administrators from content-access operators;
- dual-control break-glass access with a case reason, expiry and immutable audit receipt;
- append-only, signed, hash-chained access/audit events and independently protected backups;
- tamper detection, alerting, export/restore drills and documented incident response;
- retention schedules, data-subject access/export/deletion, legal-hold exceptions and derivative/index/training-dataset lineage.

A tamper-evident audit trail makes unauthorised change more detectable; it cannot guarantee protection from every administrator, compromised key, provider, court order, vulnerability or colluding insider. Never advertise "impossible to corrupt" or "we keep everything forever." Do not store hidden chain-of-thought, passwords, private credentials, unnecessary personal data or raw source archives in public Git.

## 9. Future task and PR decomposition

All tasks below are proposed additions to the existing W7 market wave in PR #94. The IDs are mission task IDs, **not GitHub PR numbers**. Create a child PR only after the parent contract is reviewed and the relevant task is admitted through the canonical DAG. Keep each PR small, testable and separately approved.

| Future PR work package | Mission task | Goal / primary ownership |
|---|---|---|
| PR-MKT-01 — Market and audience qualification | W7-16 | Qualify the initial customer segments, user need, pricing, funnel and claims; no private-data targeting. |
| PR-VIDEO-01 — One-recording creative factory | W7-17 | Turn one genuine, rights-cleared demo recording into reviewed multi-channel video/copy assets. |
| PR-ADS-01 — External ad-channel orchestration | W7-18 | Qualify OpenAI Ads Manager, X Ads and other permitted channels; prepare campaigns, budgets and reports with a human launch gate. |
| PR-SPONSOR-01 — First-party sponsored discovery | W7-19 | Research/build a clearly labelled, opt-in sponsored directory inside Miniature; no cross-site tracking or ad injection. |
| PR-DATA-COLLAB-01 — Purpose-bound model collaboration | W7-20 | Separate provider inference, analytics, evaluation, Miniature training and named partner training permissions. |
| PR-MEMORY-INTEGRITY-01 — Protected archive and verifiable access | W1-02 / W1-18 | Implement tenant-isolated source vault, tamper-evident admin access, recovery, retention and deletion evidence. |

### W7-16 — Market and audience qualification

- Owner: M1-009.
- Dependencies: W2-10, W2-25, W7-08, W7-13.
- Deliver: dated competitor/channel research, interview plan, candidate ICPs, pricing tests, problem/solution evidence, funnel definitions, measurable conversion events and a claim/uncertainty register.
- DoD: at least three evidence-backed segments; interview or pilot evidence; no unsupported TAM or conversion forecast; privacy review; decision to proceed, revise or stop.

### W7-17 — One-recording creative factory

- Owner: M1-005.
- Dependencies: W5-02, W2-24, W7-02, W7-13.
- Deliver: a reproducible user-started capture/upload workflow; raw asset hash and rights receipt; transcript/timestamps; claim extractor linked to MarketingClaimEvidence; edits and localisations; draft/export adapter; review UI.
- DoD: 1 approved source recording → master script/storyboard → at least 3 dimension/length variants → accurate RU/EN/LV caption variants → human-approved final export; no fake features, metrics, testimonials or endorsements.

### W7-18 — External ad-channel orchestration

- Owner: M1-000.
- Dependencies: W0-06, W1-15, W3-13, W7-16, W7-17.
- Deliver: dated capability matrix and permitted account/API/partner routes for OpenAI Ads Manager, X Ads and later channels; channel-specific creative specs; campaign draft, bid/budget, geographic eligibility and attribution controls; approval/STOP/reporting.
- DoD: draft-only by default; exact advertiser entity, account, channel, region, currency, audience, budget cap, schedule, creative hash and destination are reviewed; no publish/spend without an explicit authenticated approval and confirmed campaign status.
- Non-goals: no account sharing, no hidden automation through browser cookies, no circumvention of platform rules and no claim that ChatGPT Ads gives access to ChatGPT conversation data.

### W7-19 — Miniature first-party sponsored discovery

- Owner: M1-005.
- Dependencies: W0-06, W1-15, W1-18, W2-03, W7-16.
- Deliver: inventory for direct sponsors/approved listings, ad-label/UI contract, sponsor due diligence, relevance rule, "Why shown?" detail, user controls, frequency caps, reporting and separation from model answer/evidence ranking.
- DoD: placement only on Miniature-owned surfaces, clearly labelled and dismissible; no sensitive context, raw prompts, browsing history, third-party data or cross-device tracking; aggregate reporting only; user can disable/personalisation can remain off.
- Non-goals: no programmatic ad exchange, third-party data brokerage, Chrome-page overlays or monetisation of extension browsing data.

### W7-20 — Purpose-bound model collaboration and training

- Owner: M1-008.
- Dependencies: W0-06, W1-02, W1-15, W1-18, W2-24.
- Deliver: consent schemas/schedules, named recipient/provider and region records, rights-to-train checks, dataset lineage, redaction/quality gates, withdrawal/exclusion workflow, provider terms matrix and counsel review.
- DoD: independent toggles for core storage, provider inference, product analytics, research/evaluation, Miniature training, named third-party training, public licensing and resource contribution; each toggle states data, purpose, recipient, retention, region and withdrawal; refusal does not block unrelated service; deletion/withdrawal has a verified downstream receipt.
- Non-goals: no automatic reuse based on another provider's settings, no blanket sublicence, no training on content the user lacks rights to contribute, no promise of perfect model unlearning.

### PR-MEMORY-INTEGRITY-01 — protected archive and verifiable access

- Existing owners: W1-02 (storage) and W1-18 (lifecycle/security).
- Deliver: private tenant-isolated originals, signed receipts, key separation, dual-control break-glass, hash-chained/WORM-style logs where supported, backup/restore, access reviews and deletion lineage.
- DoD: clean-room tenant-isolation test, tamper-detection test, restore receipt, audited privileged-access test, export/deletion test and a dated retention/cost schedule.
- Non-goal: indefinite retention or absolute immunity from malicious administrators/compromised infrastructure.

## 10. Current PR audit and consolidation decision

The following PRs were inspected as of 2026-12-05:

- **#94** — canonical single-parent Command Center/agent mission; open Draft. It already owns W7-13 monetisation/video validation, W1-15 consent, W1-18 data lifecycle, W3-13 ChatGPT interoperability, W7-02 UI and the canonical task DAG. New marketing requirements belong here first.
- **#57** — ChatGPT Repo-to-Agent-Swarm SaaS integration; open Draft, 2 files / 332 additions. Useful official Apps SDK/MCP integration concept; it is not an advertising campaign or proof of a published ChatGPT app.
- **#65** — Riga/EU compute and X launch; open Draft, docs-only. It already says X ads/posts remain paused pending explicit spend approval; no campaign was launched.
- **#67** — short-video creator pipeline; open Draft, docs-only. Useful basis for rights-aware media production and multi-language captions; no ads or posts were purchased/published.
- **#71** — cross-system agent/compute/Web3 hub with draft X copy; open Draft, docs-only. Reuse its X copy only after claims are verified.
- **#87** — Chrome-first control-center source candidate; open Draft and stacked on #32. Its UI reads existing GET endpoints; it does not prove a fully hosted production application or agent runtime.
- **#88** — large aggregate runtime portfolio PR; open Draft, 196 changed files and a very large stacked diff. Do not treat its stated target metrics or included source components as accepted production evidence without exact-SHA, independent tests and base/stack review.

Decision: keep #94 canonical. Do not create a second marketing master PR. Do not close, merge or delete source PRs automatically; W0-01/W0-07 must determine exact ancestry, overlap, implementation status and whether a source slice is ported or superseded. No cross-repository PR can merge changes into multiple repos atomically.

## 11. Truthful current status

- Research findings and proposed task decomposition: documented.
- OpenAI Ads Manager account/campaign created: **NOT VERIFIED**.
- OpenAI/X campaign published: **NO**.
- Ad spend: **NONE AUTHORISED**.
- Miniature first-party ad server/marketplace: **NOT IMPLEMENTED**.
- ChatGPT Apps SDK/MCP published app: **NOT VERIFIED**.
- Recording/creative factory: **NOT IMPLEMENTED**.
- Full user-history import and secure private archive completeness: **NOT VERIFIED**.
- Training-data collaboration agreement with OpenAI or another provider: **NO AGREEMENT CLAIMED**.

## 12. Primary source register (re-check before implementation)

- OpenAI, Ads in ChatGPT: https://help.openai.com/en/articles/20001047-ads-in-chatgpt
- OpenAI, Ads Manager Account Setup: https://help.openai.com/en/articles/20001213-ads-manager-account-setup
- OpenAI, Ads Manager Beta Overview: https://help.openai.com/en/articles/20001206-ads-manager-beta-overview
- OpenAI, Ads Manager Availability: https://help.openai.com/en/articles/20001245-ads-manager-availability
- OpenAI, Creating campaigns for ChatGPT Ads: https://help.openai.com/en/articles/20001210-creating-campaigns-for-chatgpt-ads
- OpenAI, Ads policies: https://openai.com/policies/ad-policies/
- OpenAI Ads: https://ads.openai.com/
- OpenAI, Data controls in ChatGPT: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt
- OpenAI, How your data is used to improve model performance: https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance
- Chrome Web Store, Limited Use: https://developer.chrome.com/docs/webstore/program-policies/limited-use
- Chrome Web Store, Program Policies: https://developer.chrome.com/docs/webstore/program-policies/policies
- Apple, User Privacy and Data Use: https://developer.apple.com/app-store/user-privacy-and-data-use/
- Apple, App Privacy Details: https://developer.apple.com/app-store/app-privacy-details/
- Google Play, Developer Program Policy: https://support.google.com/googleplay/android-developer/answer/18265346
- X Ads, Policies: https://business.x.com/en/help/ads-policies
- GDPR, Regulation (EU) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/
- ePrivacy Directive, Article 5(3): https://eur-lex.europa.eu/eli/dir/2002/58/art_5/par_3/oj/eng

Dynamic provider/advertiser availability, pricing, campaign eligibility, policy and country status must be stored with a retrieval date, legal entity jurisdiction, source URL and reviewer. Obtain qualified Latvia/EU legal review for production notices, advertising, profiling, data sharing and training schedules.
