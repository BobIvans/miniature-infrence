# Consented Experimental Routing, User Resources and Intent Reconciliation

**Mission:** CC-MASTER-2026-12-04  
**Status:** Design/implementation contract; no provider, training, device resource or network sharing is active.  
**Canonical owner:** Miniature Inference Factory. RepoIntel and Web3 evidence remain in Studious Pancake.

## 1. Product decision

The Command Center must remain useful when every optional contribution is OFF. Use one readable Platform User Agreement and one primary participation screen. The coherent Shared Compute Participation package may use one primary ACCEPT_AND_ENABLE action for the combined purpose of contributing idle device capacity to approved platform workloads; CPU, GPU, NPU, host RAM, RAM bandwidth and local storage do not need separate pop-up consent dialogs when they are part of the same declared package. The package receipt still records the included resource vector, device, limits, policy version and withdrawal state. Separate legal-purpose records remain necessary where processing has genuinely distinct purposes or legal bases (for example model-training contributions, optional screen/audio/video capture and future paid residential egress). A simple UI does not justify vague bundled consent. A single bundled acceptance must not silently authorize every use.

Group the physical capacity contribution into one coherent Shared Compute Participation purpose when the same declared workload/service uses CPU, GPU, NPU, RAM, RAM bandwidth, local cache/storage and first-party artifact-transfer bandwidth together. Record the resource vector and owner limits inside one package grant rather than forcing one dialog per component. Keep model-training, optional media capture, external provider policy, cross-user publication and future paid residential-egress purposes explicitly described and mapped to their actual legal basis.

Refusing or withdrawing one optional purpose must not disable the core app or unrelated purposes. Experimental inference consent is not model-training consent. GPU contribution is not permission to use a residential IP. A provider's own data policy is not replaced by our consent UI.

This is an engineering contract, not a final contributor agreement or legal opinion. Obtain privacy, consumer, employment, tax, telecommunications/network-abuse, intellectual-property and local EU/Latvia legal review before launch, especially before revenue-share, training or residential egress.

## 2. Consent receipt and UI

Use one UserContributionConsent receipt per subject, purpose and scope. Store identity/tenant; exact purpose and scope; notice/policy version and SHA-256; affirmative action/time; data or resource categories; recipient/provider; retention/deletion; compensation where relevant; expiry and withdrawal.

The UI must explain what leaves the device, who receives it, why, retention, whether it can train models, whether other users can access it, resource caps, compensation formula and withdrawal. Refusal is a valid choice. Withdrawal is available from the same settings surface and must be as easy as granting. Preserve auditable lineage and disclose practical deletion limits before consent.

All optional purposes default OFF. Do not infer consent from inactivity, pre-tick boxes or use of the core product. If an accept-all convenience action is offered, the user must still be able to inspect and separately reject every optional purpose.

Reference anchors checked 2026-12-04:
- GDPR Article 7 requires demonstrable consent, separation from other matters, withdrawal at any time and withdrawal as easy as giving consent: https://eur-lex.europa.eu/eli/reg/2016/679/oj/
- OpenAI Sign in with ChatGPT Terms (effective 2026-11-04) apply to supported ChatGPT plan connections. Plan requests must belong to the authenticated user and a runtime they control; usage/tokens cannot be pooled, transferred, resold or used for another user's requests: https://openai.com/policies/sign-in-with-chatgpt-terms/
- Gemini API's current pricing page distinguishes Free and Paid data-use terms. It currently states Free-tier content may be used to improve products, while Paid-tier content is not used for that purpose. Recheck terms dynamically: https://ai.google.dev/gemini-api/docs/pricing

## 3. Experimental model and provider routing

The provider registry must be policy-aware, not merely a list of model names. Each route advertises official integration method, authenticated subject, model/version, current quota/rate limits, cost, data-use policy, retention/region where documented, capabilities, measured latency/quality, experimental flag and policy checked-at date.

Routing rules:
1. Prefer local/free/low-cost routes only when the required capability and data policy fit.
2. Before sending a prompt to a route whose provider may use its contents for improvement/training, require separate consent for that provider/purpose and disclose the data scope. Otherwise minimize/redact the payload or select a suitable route with a documented policy.
3. Experimental route usage is separately opt-in and visibly labelled; results carry model, provider, route, policy revision, request ID and evaluation provenance.
4. Unknown provider data-use terms do not silently become safe. Treat UNKNOWN as ineligible for private content until the policy is verified or the user chooses an approved alternative.
5. Refresh provider terms, quotas and model availability; free-tier eligibility is not a permanent entitlement.
6. Never scrape consumer AI websites, reuse session cookies, bypass rate limits, rotate accounts or pool subscription usage for other people.
7. ChatGPT plan use, where supported and eligible through the official Sign in with ChatGPT flow, is same-user and user-controlled only. It is not a general-purpose pooled API.
8. Gemini Free/Paid data-use differences are displayed using current provider metadata. Free API access does not mean unlimited throughput.
9. Grok, Notion and other assistants are connected only through official API, OAuth, MCP or other documented authorized interfaces. Unknown quotas stay UNKNOWN.
10. Sending a prompt to an experimental provider never by itself authorizes our own model training. MODEL_TRAINING consent and data-rights review remain separate.

The UI may support ChatGPT, Gemini, Grok, Notion and future compatible providers through adapters, but must not assume every provider offers an unrestricted free API. A user can also use free consumer accounts manually in their own tabs; this is different from routing other users' traffic through that account.

## 4. Model intelligence without a brittle global safety ceiling

The model's trained computation and the external agent loop are different. Inkling 2 Mini's standard three internal middle-layer passes remain intact; do not short-circuit them to make a benchmark look faster.

The current 8-step / 12-call / 20-tool / 4,096-token / 15-minute pilot is the SMOKE/first-qualification profile, not a universal ceiling for difficult tasks. Use explicit finite profiles:
- QUICK: short, reversible, low-dependency operations.
- SMOKE: first model/runtime correctness and worker qualification.
- BALANCED: ordinary multi-step research and implementation.
- DEEP: unfamiliar requirements, cross-module reasoning, complex research or large migrations.
- EXPERIMENTAL: isolated tests of new models, tools or policies.

Each TaskSpec has finite total input/output token, model-call, tool-call, retry, wall-time, cost, child-task and recursion ceilings. Defaults may be generous for a task profile, but are never infinite. The worker cannot raise its own limits. Stagnation detection is task-aware: two unchanged reads in a deep research task are not sufficient grounds to terminate it. Repeated identical destructive actions, repeated unchanged patches and circular execution remain strong stop signals.

When more budget is genuinely needed: checkpoint; show consumed/remaining tokens, calls, tools, time and cost; request the authorized user's explicit approval for a proposed ceiling; create a new immutable TaskSpec/budget revision and linked attempt/run; resume from the checkpoint. No hidden self-escalation and no same-profile retry against unchanged state without a newly approved plan.

Risk classification must distinguish unusual/novel from unauthorized/harmful. Complexity or novelty alone is not a reason to block a useful task. Surface uncertainty and consequences, route high-impact work to independent review and ask for the exact permission needed. STOP, revocation, legal prohibitions and explicit user boundaries remain authoritative.

## 5. User-authorized PC commands — standard and advanced modes

The standard allowlisted argv profile remains the default. Add an explicitly selected USER_AUTHORIZED_GENERAL_COMMAND profile for a user who chooses broader control. It is not enabled at installation and is not inferred from a browser/desktop grant.

Every general-command request must appear in the authenticated Command Center tab before execution. Show the exact executable/interpreter, argv and command/script bytes, target, working directory, files/paths, network destinations, timeout, output cap, data mutation and concrete risks (deletion/overwrite, external network, credentials, privilege/elevation, irreversible effect). Bind approval to exact request and TaskSpec hashes, device, target, scope, expiry and action count.

Support DENY, ALLOW_ONCE, ALLOW_FOR_TASK and a bounded WORKSPACE_SESSION grant. A session grant is confined to named workspace roots, target device, time window, resource/network ceilings and maximum actions. Keep an always-visible session indicator, log every action/result and provide immediate revoke/STOP. High-impact/irreversible actions may still need a separate per-action acknowledgement.

Run as the signed-in user by default. Use process execution with shell=False; if the user explicitly chooses PowerShell/Bash or another interpreter, show that interpreter and the exact command bytes in argv. Administrator/system elevation requires separate OS-level confirmation for that individual action. App-level permission cannot bypass Windows UAC, OS protections, provider terms or third-party access controls.

Do not reject an unfamiliar/complex command merely because it is unusual. Show accurate risk context and request the exact permission. General command permission is opt-in, scoped, visible and revocable; it is not hidden shell access.

## 6. Voluntary compute, RAM, storage and residential egress

A contributor is a user who opts into a clearly described resource offer. Nothing runs on their machine before offer activation; pause/revoke stops new job admission.

Offers can cover CPU share, GPU/VRAM, RAM reserved locally for a worker, disk/storage bytes and retention, bandwidth/network egress, schedules, idle-only behavior and maximum concurrent jobs. Each offer has explicit workload classes, caps, expiry and compensation disclosure.

Different computers cannot simply combine physical RAM into one shared transparent RAM pool over the internet. Reserve RAM locally per worker and distribute independent tasks/data partitions to separate nodes, with explicit inter-node transfer. Model sharding across nodes needs its own qualified runtime/topology.

Residential egress is a separate high-risk opt-in. It is not a blanket open proxy or free-internet entitlement. Require destination allowlists, workload class, daily transfer caps, abuse prevention, transparent exit-IP attribution, operator contact/complaint handling and immediate revoke. Never route arbitrary third-party traffic through a contributor's home address. Egress is not required for inference or code execution.

Show device impact, power/bandwidth/storage use, schedule, pause-on-user-activity, data retention and compensation options (DONATE, CREDITS, CASH, REVENUE_SHARE). Meter actual work with signed usage receipts and disclose the formula/platform share. Do not build commercial products on contributed hardware before disclosing the commercial purpose, compensation and data processing and obtaining the relevant consents.

## 7. Data capture and low-cost ingestion pipeline

Use one content-addressed original store and one source/identity graph. Build rebuildable indexes, not duplicate memory systems.

1. Acquire only user-selected files/official exports, authenticated connectors, selected browser/tab capture, locally authorized audio/video and authorized system events.
2. Preserve exact original bytes privately; compute SHA-256, byte length, MIME, encoding, language, timestamps and provenance. Never normalize by overwriting originals.
3. Verify archive manifests, checksums, message/attachment counts, import cursor and source coverage. Unknown coverage stays UNKNOWN.
4. Assign stable source/conversation/message/artifact/topic/idea/function/task/run/event IDs. Preserve duplicate message occurrences; add semantic duplicate links rather than deleting provenance.
5. Use format-specific extractors for text/Markdown, JSON/XML/CSV/YAML, code/repository snapshots, browser/chat/email, image/screenshot, audio/transcript, video/frame/timecode and terminal/tool/event logs.
6. Keep original language and create English canonical terms/summaries with language, extractor/model version, confidence and source-span links.
7. Index exact IDs/hashes and ACLs first; then FTS/BM25, entities/topics, RepoIntel graph, optional embeddings and temporal/quality reranking.
8. Retrieve bounded task-specific Context Capsules with source locators, token accounting and coverage warnings; use the cheapest index/route that meets recall/quality targets.
9. Benchmark recall, precision, citation/locator correctness, latency, token and storage cost against a fixed labelled corpus.
10. Keep retention/deletion tenant- and purpose-scoped. Raw private archives never go in public Git.

Prefer deterministic parsing and metadata extraction before expensive multimodal models. Use local/lightweight transcription/classification when adequate. Embeddings/indexes are derived and rebuildable. Never send an entire archive into every worker prompt.

## 8. History-to-implementation reconciliation and forgotten-feature mining

After importer, retrieval, repo/function graph and evaluation foundations exist, agents must inspect every available source record and compare each request/idea/function to exact repository evidence.

For each item, preserve source ID, message ID, span/timecode and source hash. Classify lineage as NEW, EXISTING, REVIVED, CHANGED, CONTRADICTED, DUPLICATE_ALIAS, SUPERSEDED or AMBIGUOUS. Classify delivery as IMPLEMENTED_VERIFIED, PARTIAL, DOC_ONLY, PLANNED, BLOCKED, NOT_FOUND or UNKNOWN_COVERAGE.

IMPLEMENTED_VERIFIED requires exact repo commit, path/symbol/API and relevant tests/CI; claims about live behavior additionally require a runtime receipt. A planned document, green static lint or third-party benchmark is not proof of deployed functionality. Unknown archive coverage prevents a definitive NOT_FOUND verdict.

Correlate related topics, functions, dependencies, contradictions, duplicates, aliases, PRs, commits, tests, CI and runtime receipts. Identify requested work never added, duplicate concepts, stale tasks, unresolved blockers, prior decisions and new useful ideas. Output a priority-ranked backlog with owners, dependencies, source/code evidence and measurable acceptance criteria.

Deduplication only creates canonical links; it never deletes or rewrites original user message occurrences. Use Type-2/independent review for contradictory, ambiguous, high-consequence or high-impact conclusions. Persist decision, evidence, reviewer, confidence method and short rationale—not hidden chain-of-thought.

Append the result as IntentReconciliationReceipt into the existing AIM→TOPIC→IDEA→FUNCTION→TASK→RUN→EVENT→ARTIFACT→TEST→EVALUATION→DECISION graph. Update the existing priority graph; do not create a second registry.

## 9. Implementation work packages

- W2-10: History-to-Implementation Reconciliation and Forgotten Feature Mining; depends on W2-02, W2-03, W2-04 and W2-07.
- W4-06: Free-first provider eligibility, experimental routing and per-route data policy; depends on W4-01, W2-09 and W0-06.
- W1-15: The single canonical ParticipationConsent registry, schema, purpose checks, grant/withdrawal events and lineage gates.
- W6-04: Contributor Settings UI only, consuming W1-15; it must not create another consent schema, ledger or consent service.
- W6-05: Voluntary compute/RAM/storage/network offers, metering and settlement; consumes W1-15, the inference registry, PC/device adapter and event ledger.
- W6-06: Contributed training/evaluation-data governance; consumes W1-15, imported archives and media ingestion.

All optional offers remain OFF until the relevant services and independent tests are implemented. GPU spend and paid provider use remain separately approved.

## 10. Required independent tests

- Refusing/withdrawing one consent does not block unrelated app functions or other consent purposes.
- Unknown provider data-use policy cannot receive private user content.
- Experimental inference opt-in cannot be inferred as model-training opt-in.
- ChatGPT plan use cannot be pooled, sold or used for another authenticated user's request.
- Provider terms/quota snapshots expire and require refresh; no free/unlimited claims.
- General shell is unavailable by default and binds the exact preview/hash/device/scope/expiry.
- Changed command bytes or target require a new grant; OS/admin elevation cannot be inherited.
- Workspace-session grants are confined, visible, metered and revocable; STOP reaps the process tree.
- RAM reservations are per-worker/per-node, never represented as network-wide physical RAM.
- Network egress cannot run as an unbounded proxy; destination and daily limits are enforced.
- Resource revocation prevents new work; meter receipts reconcile actual use and compensation.
- Training admission checks rights, secrets, sensitivity, consent and lineage; UNKNOWN means EXCLUDED.
- Intent reconciliation uses source hashes and exact code/test/CI/runtime evidence, flags unknown coverage and never deletes source occurrences.
- Type-2 review detects contradictions and false implemented claims; reviewers are independent of authors.

## 11. Non-goals and explicit boundaries

- No secret collection, cookie copying, hidden capture, silent background processing or pre-consented training.
- No use of another user's provider plan, API token, residential IP or machine without explicit authorization.
- No unmetered free compute/storage, open residential proxy or unlimited free-inference claim.
- No accepted-implementation claim based only on model-generated code or a document.
- No automatic GPU spend, provider payment, provisioning, deployment or commercial exploitation of user resources.
- No change to Inkling's fixed trained three-pass model architecture.


## 12. Sign in with ChatGPT — plan eligibility and isolation (verified 2026-12-04)

The provider registry must model Sign in with ChatGPT as a distinct official connection, not as a generic OpenAI API key or shared token pool.

- Anyone may be able to use ChatGPT sign-in for identity in a participating app, but **using a ChatGPT plan for AI requests in a participating commercial app currently requires an eligible Go, Plus, Pro or Business plan**. A Free account is not eligible to contribute Free-plan usage to the model router.
- A Free account may still sign in where supported, but this provides sign-in only unless OpenAI's current eligibility rules change.
- The user must separately choose whether the connected app may use their eligible plan. App/workspace permissions, weekly usage limits and credits apply; these are not an additional token pool.
- Requests using plan usage must serve only the authenticated user's own requests from a local or remote runtime that the same user controls. Do not pool, transfer, resell, gift, share or use one subscriber's plan to fulfil another user's requests.
- A user may use their own ChatGPT Free app directly in its official UI. It is not a general-purpose programmable API and must not be scraped or converted into a cross-user service.
- Store the authenticated subject, connection grant, plan-use choice, selected app, current policy/version, per-app limit and usage receipts. Revalidate eligibility and terms before each route or after policy expiry.

Official sources:
- OpenAI Help Center, updated 2026-12-04: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- OpenAI Sign in with ChatGPT Terms, effective 2026-11-04: https://openai.com/policies/sign-in-with-chatgpt-terms/revisions/2026-11-04/

This provider route is optional. A user who is on ChatGPT Free can still use the app's own qualified local model, other eligible official provider APIs or their own user-mediated ChatGPT tab, subject to each source's policies.


## Unified agreement UX clarification (2026-12-04)

The product UX is intentionally simple: one Platform User Agreement, one Shared Compute Participation package and one primary acceptance action. A user should not be forced through repeated dialogs for CPU, GPU, RAM, NPU, SSD and first-party transfer bandwidth when these are components of one shared-compute purpose. The package grant stores its full resource vector, limits, policy revision, device and withdrawal state.

This does not turn one generic click into consent for every unrelated data-processing purpose. The legal basis for core service processing and the basis for using user text/code to train models, recording optional screen/audio/video or publishing content to other users must be mapped accurately. Where consent is relied upon for distinct purposes, it must be specific and informed. A single page and one primary click can still carry transparent purpose records without many intrusive pop-ups.

## Residential egress product clarification

The intended future product is paid, on-demand access through a contributor's residential network exit, not sale or transfer of the IP address as property. It is not enabled for ordinary swarm traffic and is not enabled now. Only an authenticated buyer explicitly requesting a qualifying residential-egress session may trigger matching against a contributor who has accepted the relevant future offer.

Before enabling a paid session, define IP reputation/health checks, rate and destination policy, authenticated customer/use class, abuse complaints, quarantine/cooldown, metering, contributor compensation and dispute handling. IP reputation can change and cannot be guaranteed as permanently clean. Assess Latvian/EU legal classification and each contributor ISP contract against actual technical operation. Dormant design work does not activate residential egress; existing compute and Tab work proceed without it.


## 8. The Tab as an Intelligence Iteration Surface

Miniature's user-facing product is one persistent Tab for stating Aims, directing work, observing agents and tools, recording selected workflows, running experiments, inspecting evidence and improving reusable functions. Describe the product through capabilities, tasks, evidence and outcomes rather than framing it as a contest or identity split between humans and AI. The same task/evidence model may contain human-submitted, agent-proposed, automated or imported work.

This identity-neutral product language does not remove accountability. Authentication, actor/principal identity, role, purpose-specific consent, source provenance, action authority, approvals and receipts remain explicit in the security and audit layers. No actor receives authority merely because it is called human or AI; authority comes from the authenticated grant and exact action scope.

The primary user path is the hosted browser Workbench and direct user-authorised GitHub connection. A local coding CLI is not required for the first product journey. Optional local device/runtime adapters are later extensions, not a prerequisite for users to sign up, open the Tab, connect a repository and use the swarm.


## 9. Full personal-library import scope

Offer one clear, user-controlled grant for importing the user's selected full personal library (selected accounts, repositories, folders and data categories) for the declared personal service purposes of storage, indexing, retrieval and task context. The grant should avoid repetitive per-file prompts while showing the source/category scope, retention, access, export, pause, revoke and deletion controls. Preserve original sources and coverage receipts. This does not transfer ownership or waive the user's underlying rights. Model training, cross-user publication, sharing with other tenants and disclosure to third-party providers remain separate purpose-specific choices and are not silently included.
