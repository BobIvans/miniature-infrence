# Open-World Agent DAG, UI Observation and Residential Egress Product

**Mission:** CC-MASTER-2026-12-04  
**Status:** architecture and implementation contract; no dynamic swarm runtime, product analytics service or residential-egress marketplace is claimed deployed.  
**Owners:** M1-000 orchestration; M1-002 intent/function registry; M1-003 retrieval; M1-005 UI; M1-007 inference/resources; M1-008 evaluation/security.

## 1. The manifest is a seed plan, not an intelligence ceiling

The current 67-task mission manifest is a versioned starting map of known work. It is not a maximum task count, maximum DAG depth, maximum project scope, or closed list of permitted solution types.

The runtime must use an Open-World Dynamic DAG:

- Static manifest tasks are initial known work packages and interfaces.
- Newly discovered user requirements, repository defects, missing tests, broken integrations, performance bottlenecks, UI failures, provider changes and experiment results can create new task candidates.
- A candidate may recursively propose child tasks, alternative approaches, research tasks, test tasks, implementation tasks and independent verification tasks.
- The canonical coordinator admits and persists approved TaskSpecs in the existing mission DAG/EventStore. It must not create another scheduler or a second task database.
- Unknown or unusual task types use a general extensible TaskSpec capability contract and a reviewer-selected execution profile; they are not rejected merely because the type is absent from the initial manifest.
- Task IDs and graph versions remain unique, append-only and source-linked. Superseded, rejected, blocked and cancelled candidates remain traceable rather than being silently deleted.

There is no global hard cap on the number of tasks ever discovered or the number of sequentially resumed milestones. Capacity controls apply to concurrent active work, per-attempt model/tool/token/time/cost budgets, device authority, provider quotas and user-approved spend. Long-horizon work can checkpoint and continue as a new immutable attempt/budget revision; it is not truncated merely because one attempt ended.

The external Loop Governor is a resource/authority control, not a creativity filter. It detects repeated unchanged actions, no-progress loops, duplicated work and exhausted per-attempt budgets. New evidence, eliminated hypotheses, successful reproductions, narrowed failures and dependency resolution count as progress even before a code diff exists. A legitimate unusual request can request an EXPERIMENTAL or LONG_HORIZON profile and continue from a checkpoint after an approved extension.

Inkling's trained three internal passes remain unchanged. The system may fan out external research/implementation/evaluation tasks, but it does not turn those three internal passes into an unbounded recurrence.

## 2. Open-world task generation and admission

### 2.1 Candidate sources

Refresh task candidates from meaningful events, not by repeatedly asking an LLM to reread the entire library:

- a newly imported user message, attachment or explicit request to save/build/integrate/automate/research/benchmark;
- a newly observed code symbol, dependency or RepoIntel graph delta;
- a commit, PR change, failed test, CI incident, security finding or runtime regression;
- a UI observer finding, failed user journey, accessibility issue or verified abandonment pattern;
- a model/provider/runtime/driver/terms/price/capability change;
- a resource-node health/thermal event, capacity shortfall, queue tail or contributor feedback;
- an accepted/rejected experiment, patch, evaluation, decision or recurring failure pattern.

Each candidate preserves original source/message/span IDs, author type, source hash, repository and exact SHA where applicable, discovery trigger, evidence, uncertainty, impact and relationships to prior tasks.

### 2.2 Candidate to runnable task

DISCOVERED → NORMALIZED → LINKED → CANDIDATE → REVIEWED → ADMITTED → CLAIMED → CHECKPOINTED / EVALUATED → ACCEPTED / REJECTED / BLOCKED / SUPERSEDED

Before admission, generate a compact proposal containing:
- goal and acceptance criteria;
- parent task and source/evidence references;
- candidate child tasks and dependencies;
- alternatives and expected information gain;
- affected repositories, paths, interfaces and exact SHAs;
- required capabilities, resource vector, data class and permissions;
- proposed QUICK/STANDARD/DEEP/LONG_HORIZON/EXPERIMENTAL profile;
- attempt budget, cost envelope, deadline, checkpoint and rollback plan;
- independent test/evaluator plan.

Admission checks dependency closure, tenant/ACL, path/interface ownership, real available resources, provider/data policy, consent/contract scope, fairness and current budget. The system may automatically persist a candidate and its reasoning summary. Actual execution is separately admitted. High-impact or externally visible work follows its approval gate.

No finite manifest task count may prevent the coordinator from proposing a missing capability. No worker may dispatch arbitrary child processes outside the canonical TaskSpec/DAG and lease authority.

## 3. Sonnet-class capability is an evaluation target, not a task-count property

A larger DAG does not by itself make a weak model as capable as Claude Sonnet 5.5 or another frontier model. Model quality, context selection, tools, runtime reliability, task decomposition, verifier quality, and measured iteration all matter.

The platform must qualify itself against a versioned task suite that includes:
- unfamiliar requirements with multiple valid approaches;
- long-horizon multi-repository changes;
- underspecified tasks requiring careful discovery;
- unusual but legitimate user requirements;
- tool/browser interaction and UI state changes;
- failures that require debugging and strategy change;
- independent research, evidence reconciliation and counterexample discovery;
- tasks where a correct answer is to report uncertainty or a blocker.

Compare a single strong model/worker baseline with the same model under the swarm, and separately compare cheaper/smaller routes. Report task acceptance, correctness, regression, human rework, elapsed time, cost, source grounding and recovery. Do not claim Sonnet-level equivalence from agent count, tokens/second or a narrow coding benchmark.

## 4. Independent implementation observer and function analytics

A UI builder must never be its own sole verifier. The Command Center needs independent observer and product-evidence roles.

### 4.1 Agent roles

1. **UI/function builder:** implements a feature from a source-linked FeatureSpec and owns the patch.
2. **Browser observer / QA agent:** receives the immutable FeatureSpec and deployed build SHA, not the builder's self-report. It opens a clean browser/test workspace and independently verifies the actual rendered UI and backend behaviour.
3. **Interaction instrumentation agent:** ensures semantic UI events are emitted with stable feature/control IDs and actual action outcomes. It does not record arbitrary keystrokes or field contents.
4. **Product evidence analyst:** aggregates automated runs and appropriately disclosed production interaction telemetry. It measures completion and friction, not only clicks.
5. **Independent acceptance evaluator:** compares user intent, FeatureSpec, real UI/API state, tests, accessibility and outcomes; it can reject or request a new task without changing the builder's evidence.

The observer and evaluator have read-only access to the build under test and cannot edit/approve their own patch. A second LLM is optional; Playwright, browser accessibility snapshots, API receipts, deterministic assertions and test accounts are sufficient for many checks.

### 4.2 Automated observation

For each feature, generate a test journey from the acceptance criteria:
- discover the screen/control;
- test normal, empty, invalid, delayed, disconnected, permission-denied and error states;
- click and submit controls in the actual browser;
- verify resulting UI state and canonical backend/task/event change;
- reload/reconnect and verify durable state;
- check keyboard access, accessible names, focus, contrast and responsive layouts;
- capture screenshots, accessibility tree/DOM snapshots and Playwright traces as test artifacts;
- verify that STOP, pause, revoke and permission prompts actually change system authority.

A click is not a successful function. A success requires an asserted outcome such as a persisted setting, created task, verified artifact, completed journey or explicit user-visible result. A test observer must distinguish UI-only mock response from real API/backend completion.

### 4.3 Semantic interaction telemetry

Use small structured events with stable IDs, for example:

- FEATURE_EXPOSED
- CONTROL_ACTIVATED
- ACTION_SUBMITTED
- ACTION_SUCCEEDED
- ACTION_FAILED
- OUTCOME_VERIFIED
- HELP_OPENED
- FLOW_ABANDONED
- PERMISSION_REQUESTED
- PERMISSION_GRANTED
- PERMISSION_DENIED
- RETRY_OCCURRED

Each event may include feature/control ID, UI release/build SHA, experiment cohort, pseudonymous session/tenant reference, event time, task/run ID where relevant, latency, result class, error code and source route. Do not collect raw text-field values, passwords, API keys, clipboard contents, arbitrary keystrokes or screen/microphone recordings as click analytics. Screen replay and media capture remain separate, visible features.

Operational events required to run/secure the service are kept distinct from optional product-research analytics. Use the applicable legal basis, clear privacy notice, minimization, retention and access controls. Analytics do not silently authorize model training.

### 4.4 Useful product measures

Report:
- feature exposure → first action → successful completion funnel;
- completion rate and verified outcome rate;
- time to complete and time to first useful result;
- retries, errors, permission denials, abandonment and support requests;
- repeat use, successful task return and user correction/rework;
- failure breakdown by UI release, model route, tool adapter, device and task class;
- accessibility and responsive test pass rate;
- compute/token/cost per verified completed function.

Do not optimize for raw clicks or time-on-screen. More clicks may signal friction; fewer clicks may mean a better experience or hidden failure. Correlate UI actions with backend outcomes and user value.

## 5. One ChatGPT-accessible tool surface and one native Tab

Expose the same canonical Mission/Function APIs to:
- the standalone Command Center Tab;
- authorized local/browser agents;
- external AI assistants connected by a supported MCP/App integration.

Do not build another function registry or scheduler for ChatGPT. The MCP/App adapter is a thin presentation/authentication layer over the canonical API.

Candidate tool surface:
- mission.get_status, mission.propose_expansion, mission.plan, mission.launch, mission.pause, mission.resume, mission.stop;
- agent.list, agent.inspect, agent.replay, agent.request_budget_extension;
- repository.search, repository.get_symbol, repository.trace_dependencies, repository.create_patch_task;
- function.search, function.inspect, function.propose, function.verify, function.promote;
- artifact.get, artifact.compare, artifact.verify;
- evaluation.run, evaluation.compare, evaluation.explain;
- ui.observe, ui.replay_test, ui.funnel_report;
- resource.inspect, resource.preview_placement, resource.request_contribution;
- experiment.catalog, experiment.compare, experiment.get_receipt;
- device.preview_command, device.request_grant, device.revoke;
- residential_egress.request_quote only when the future paid feature is explicitly enabled.

Writes require TaskSpec, authenticated identity, budget/authority and appropriate approval. ChatGPT Apps SDK/MCP can expose tools and an interactive UI when connected and supported by the user's ChatGPT workspace/plan; it does not automatically grant the Tab access to private ChatGPT internals or make individual subscription quotas a transferable shared API. A user-authorized selected browser tab remains a distinct UI automation capability governed by the Local PC Agent grant.

## 6. One readable agreement and one integrated compute package

The product should not force users through many repetitive modals or require one consent dialog per hardware component.

Design:
- one Platform User Agreement explaining the Tab, agents, data flows, resource contribution, use of contributed capacity, compensation and withdrawal;
- one Shared Compute Participation package with one primary ACCEPT_AND_ENABLE action for the coherent purpose of contributing idle device capacity to approved platform workloads;
- inside that same agreement/package, plainly disclose the resource classes that may be used together (CPU, GPU, NPU, host RAM, RAM bandwidth, local storage/cache and declared first-party transfer bandwidth), scheduling/owner priority, limits, metering, workloads, recipients, compensation, retention and stop/revoke behavior;
- show a single high-level enabled/paused state in the Tab; expose detailed resource limits in an expandable settings view without forcing a separate consent dialog for CPU, GPU, RAM and SSD when they are part of the same participation purpose;
- keep a backend grant/receipt that identifies the accepted package version, included resource vector, device, caps, policy revision, time and withdrawal state.

This is a product/contract design, not a claim that one blanket checkbox can lawfully authorize every independent purpose. Processing necessary to provide the requested core service, participation in the shared-compute package, model-training contributions, optional screen/audio/video capture and a future paid residential-egress service may have different purposes and legal bases. The interface should be simple; legal purpose mapping must remain accurate. Where consent is the legal basis, do not bundle unrelated purposes in a vague consent. A single page and one primary click can still record the required purpose-specific legal state without repeated pop-ups.

For model training, provider evaluation, screen/microphone/camera recording and cross-user publication, disclose the actual purpose and data scope. A contribution to compute does not automatically authorize training on all private chat/code content.

## 7. Residential egress: a future on-demand paid access product

The intended product is not the sale or transfer of ownership of an IP address. It is a separately approved, controlled, metered session for verified customer-authorized testing of customer-owned or explicitly authorized destinations (for example geographic QA, availability or ad-rendering validation). It is not a general-purpose proxy or a way to bypass a third party's anti-bot controls, rate limits, CAPTCHA or access refusal.

Product behaviour:
- residential egress is not the default route for the swarm, model inference, ordinary browsing or background telemetry;
- keep the feature NOT_ENABLED until a customer-facing use case, contributor terms, ISP/telecom review, security design and abuse-response process are approved;
- only when an authenticated customer explicitly requests and pays for a residential-egress capability should the scheduler seek a matching, eligible, consenting and online contributor node;
- the participant's offer controls schedule, maximum sessions, bytes, destinations/use classes, rate, compensation, duration and immediate pause/revoke;
- the service records customer, task, contributor offer, node/session fingerprint, time window, byte counters, routing result, complaints and settlement receipts;
- customers receive access to a temporary, policy-bound egress session only for the approved destination scope; they do not acquire, own or permanently control the participant's IP address;
- a 403, 429, CAPTCHA or explicit site refusal never triggers automatic exit rotation; stop or pause the session, honor Retry-After or request human action in the same authorized session where permitted;
- an exit node is not available for arbitrary anonymous public relay, scraping evasion or bypass use. Customer identity/account, proof of destination authorization, task purpose, destination allowlist, rate caps and abuse controls are part of the commercial product;
- include pre-activation reputation checks, ongoing coarse IP reputation/health signals, rate/anomaly limits, complaint handling, rapid quarantine, cooldown and contributor/customer dispute flow;
- IP reputation is not a permanent property or guarantee: ISP reassignment, shared/CGNAT conditions, previous users and external blocklists can affect it. Report measured status and replace/quarantine unhealthy exits rather than promising a universally clean IP;
- do not inspect arbitrary content payloads or record users' browsing history as a reputation mechanism. Keep network-security/billing metadata minimal and retention-limited.

The DSA's intermediary-service categories and Article 4 mere-conduit conditions depend on technical functionality; they should be assessed against the actual access/relay service, not the marketing label. Article 8 prohibits imposing a general monitoring obligation. If the platform initiates transmissions, selects recipients or modifies content, the applicable legal analysis may differ. The ePrivacy Directive also addresses confidentiality and retention/processing of traffic data for covered electronic communications providers. Do not assume the same classification for a compute node, a controlled residential egress session and a public internet-access provider.

This feature needs a documented Latvia/EU legal, ISP-contract, privacy, security and abuse review before first paid session. This is a future launch gate, not a reason to block the current Tab or ordinary compute contributions. Do not activate residential egress merely because a computer has a residential IP.

## 8. Required new mission tasks

- W2-16: Open-World Dynamic DAG expansion and resumable admission; no manifest-count ceiling, with per-attempt authority/budget and canonical persistence.
- W3-05: independent browser UI observer and acceptance agent for features built by other agents.
- W3-06: semantic interaction telemetry, function completion funnels and evidence-based product analytics.
- W6-15: future on-demand residential-egress product, IP reputation hygiene, abuse/complaint response, contributor settlement and legal/ISP activation gate.

Existing W2-09 remains the external loop/budget governor. Existing W1-15 remains the single canonical consent/purpose registry. Existing W3-03 remains the single integration registry/MCP gateway. Existing Mission API, EventStore, Agent Floor and Task DAG remain authoritative.

## 9. Research anchors

- EDPB Guidelines 05/2020 on consent: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en
- European Commission explanation of valid consent: https://commission.europa.eu/law/law-topic/data-protection/information-individuals_en
- Digital Services Act, Regulation (EU) 2022/2065, especially Articles 3, 4 and 8: https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng
- ePrivacy Directive 2002/58/EC: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32002L0058
- Latvia Law on Information Society Services: https://likumi.lv/ta/en/id/96619-law-on-information-society-services
- Latvia rules on electronic communications service contracts: https://likumi.lv/ta/en/en/id/335942-regulations-regarding-an-electronic-communications-services-contract
- OpenAI Apps SDK: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- Connecting custom MCP servers in ChatGPT: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- Anthropic Claude Sonnet 5.5 model overview: https://platform.claude.com/docs/en/models/sonnet-5-5/overview


## 7A. Adaptive web concurrency and challenge handling

The shared Web Egress Broker does not enforce one fixed request per domain globally. It coordinates all agents using a shared per-host+route budget. It starts conservatively, respects published/API ceilings, gradually raises concurrency after stable success and rapidly backs off on latency or 429. A CAPTCHA can become a visible human checkpoint in the same authorized session; the system does not solve it automatically or switch to another IP to evade it. Other domains and non-network work continue independently.
