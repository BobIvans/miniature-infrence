# Golden Data, Interactive Agent Floors and Consent-Based Partner Discovery

**Mission:** `CC-MASTER-2026-12-04`  
**Owner:** Miniature control plane; each connected source keeps its own canonical owner  
**Status:** Future architecture and implementation contract; disabled by default; not a deployed data marketplace or partner-discovery service  
**Primary reasoner:** Inkling 2 Mini; external model/application integrations are capability-scoped adapters, not alternate control planes

## 0. Executive contract

The system should become better at identifying useful work, learning from verified outcomes, and finding mutually beneficial collaboration without turning every connected library into a shared dataset.

The architecture extends the existing canonical spine:

`AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION`

It adds typed source-floor and collaboration records around that spine. It does **not** create a second EventStore, Library, Mission DAG, scheduler, consent ledger, lease authority, model router or independent integration writer.

Three loops must work together:

1. **Identification loop:** discover what a person is trying to achieve, which evidence and functions already exist, what is missing, and the smallest discriminating next action.
2. **Golden-data loop:** turn permitted, traceable and independently verified outcomes into carefully selected labels, benchmarks and reusable knowledge. Quality and permission are separate gates.
3. **Collaboration loop:** identify complementary projects only from explicitly opted-in collaboration capsules, prepare a sender-approved one-page pitch, and reveal additional data only after the required mutual approvals.

All three loops must be measurable, reversible and auditable. Agent activity, token volume, clicks, chat length, number of users or number of agents are not success metrics by themselves.

## 1. Identification and iteration: the complete learning cycle

The intended end-to-end loop is:

`AIM_SPEC → SOURCE_DISCOVERY → SOURCE_IDENTITY → RIGHTS_AND_PURPOSE_GATE → EVIDENCE_CAPSULE → GRAPH_LINKING → RETRIEVAL → TASK_PROPOSAL → FLOOR_EXECUTION → ARTIFACT_RECEIPT → INDEPENDENT_EVALUATION → HUMAN_OR_POLICY_LABEL → DATASET_CURATION → MATCHED_BENCHMARK → PROMOTE_OR_ROLL_BACK → DRIFT_OBSERVATION`

### 1.1 Identify the aim before selecting the model or agent

An `AimSpec` should express the desired user or product outcome, observable success/failure conditions, constraints (time, money, compute, privacy, licensing, quality and reversibility), expected source coverage and sources explicitly out of scope, the user's autonomy/approval preferences, and a baseline plus intended improvement metric when the aim is iterative.

Split broad aims into topics, ideas, functions and tasks only when each child has a testable contract. Keep unknowns visible. A model may suggest a missing requirement, but it cannot silently rewrite the user's aim, permission scope or budget.

### 1.2 Identify evidence, not just similar text

Every imported item or live observation should have immutable source ID, tenant/owner, source system and account connection ID; original URI/provider locator and content hash; captured-at time, capture method, connector version and cursor; author/producer where known, language, modality and completeness; licence/terms snapshot, purpose, legal-basis record and retention; sensitivity classification, ACL, training eligibility and withdrawal state; and links to message, session, repository SHA/path/symbol, task, run, artifact or decision.

Resolve identity in stages: exact hashes and canonical IDs first, source-specific stable IDs second, structural identity third, semantic similarity last. Similarity may propose a link; it must not overwrite source identity, merge distinct user messages, or prove that two functions are the same implementation.

### 1.3 Use the evidence graph to select the next action

For each aim or function, compare what is known and what remains unverified; reusable functions/adapters at exact repository SHA and qualified symbol; failed attempts, regressions and blockers; evidence freshness and source coverage; dependency readiness, permissions and resource availability; expected user value, effort, cost and privacy/security risk.

Choose among `REUSE`, `VERIFY`, `REPAIR`, `IMPLEMENT`, `OPTIMIZE`, `CONNECT`, `RESEARCH`, `LABEL`, `COLLABORATE`, `DORMANT` or `DEFER`. Display evidence and reasons. A semantic score can rank candidates but cannot override missing rights, tests, authority or a STOP/revocation state.

### 1.4 Observer agents are active evidence producers

Observers on the Agent Floor may detect missing requirements, contradictory evidence, integration failures, new external capabilities or repeated user friction; emit append-only `ObservationRecord` items with source/event IDs, exact build/task/session identity, evidence hash, uncertainty and impact; propose new tasks or expand the DAG while the mission is live; claim a separate child TaskSpec and isolated worktree to implement a proposal when permitted; and send the resulting patch/artifact to a different evaluator and the single integration writer.

An observer who authors a patch cannot approve that patch. Repeated observations should be deduplicated by identity, not discarded by semantic similarity. Unknown evidence remains `UNKNOWN` or `PARTIAL`, not silently promoted to verified truth.

## 2. Golden data: quality and rights are two independent axes

**Golden data does not mean “all user data”, “all successful chats”, or “whatever the model liked”.** It is a small, versioned, high-confidence evidence set with explicit labels, reproducibility and permission to use it for the declared purpose.

### 2.1 Two independent gates

Every record has both an **evidence-quality state** (how confidently it represents what happened and whether its label/result is reproducible) and a **use-eligibility state** (which purposes are permitted for the exact source and its derived artifacts).

A record may be high-quality and still be `RETRIEVAL_ONLY`, `EVALUATION_ONLY`, `BLOCKED_UNKNOWN_RIGHTS` or `EXCLUDED_SECRET_OR_SENSITIVE`. A gold label never grants training rights. Training eligibility is an explicit, revocable and lineage-aware decision, not a quality score.

### 2.2 Evidence-quality lifecycle

| State | Meaning | Permitted next step |
|---|---|---|
| `RAW_IMMUTABLE` | Original source bytes or source event are hash-pinned | Verify identity, completeness and rights |
| `NORMALIZED_DERIVED` | Transcript, parse, translation, chunk, graph link or summary with parent lineage | Validate extractor and source coverage |
| `CANDIDATE_LABELLED` | A proposed answer, task label or outcome label exists | Independent review / adjudication |
| `GOLD_ADJUDICATED` | Evidence, expected result and independent label are accepted | Use in the specifically approved benchmark/dataset |
| `SILVER_WEAK_LABEL` | Useful but uncertain or model-assisted label | Research or weak-supervision only under its own policy |
| `CHALLENGE_HELDOUT` | Adversarial, boundary, counterexample or benchmark test item | Evaluation only; excluded from training for that benchmark |
| `QUARANTINED` | Corrupt, conflicting, suspicious, incomplete or untrusted item | Investigate; do not promote |
| `EXCLUDED_OR_WITHDRAWN` | Rights, sensitivity, deletion, withdrawal or policy failure | Exclude and propagate the exclusion |

Quality states are versioned and append-only. A later adjudication creates a new label/version and records what it supersedes; it does not rewrite the original source.

### 2.3 What should become candidate golden data

Prioritise reproducible coding tasks with pinned repository/base SHA, exact patch and deterministic test results; tool-use trajectories containing visible observations, authorized tool inputs, outputs, exit codes and final artifacts; examples where the agent found a real blocker, reduced uncertainty or selected a better next action; independently verified browser/UI journeys whose backend state and user outcome are checked; retrieval cases with exact expected source IDs, relevant passages, ACL constraints and known omissions; research/SoTA records with publisher, publication/test date, model revision, harness, benchmark split, hardware/runtime, licence and reproduction status; human corrections/preference labels where contributors separately agreed to that use; negative, failed, adversarial and counterexample cases with a known failure mechanism; and synthetic tasks whose generation recipe, seed, oracle and licence are recorded and whose test does not leak into its own training split.

Never collect or train on hidden chain-of-thought. Preserve concise decision rationales, plans, visible observations, cited source summaries, tool receipts, patches and evaluation results instead.

### 2.4 Required GoldenExample provenance

A future `GoldenExample` includes stable example ID/schema version; source IDs and SHA-256 hashes, tenant/owner and source coverage; immutable TaskSpec and expected-outcome contract; model/provider/runtime/agent versions and exact tool-policy snapshot; input/output/patch/artifact hashes; test commands, exit codes and independent EvaluationReceipt; label, label method, annotator/reviewer, agreement and adjudication history; dataset version, split, benchmark/harness revision and contamination checks; licence/rights, purpose, legal basis, consent/withdrawal lineage and retention; sensitivity/secret screening and exclusion propagation status.

Use source-, user-, repository-, time- and provider-held-out splits where applicable to prevent leakage. Keep train, development, evaluation and challenge sets separate. The evaluator for an example must not be the same agent that authored the candidate output. Keep a stable held-out set so optimizations cannot quietly redefine success.

### 2.5 Data selection and anti-Goodhart controls

Rank candidate examples by expected learning value, but treat hard gates separately. Useful dimensions include correctness confidence, source completeness, novelty, task relevance, reproducibility, label agreement, difficulty, representativeness and expected benchmark coverage.

Do not optimize only for easy successes. Include hard negatives, failed attempts, ambiguous inputs and privacy/security boundary tests. Measure data selection by incremental held-out task improvement, not volume of tokens or examples collected.

A promotion decision requires complete provenance; purpose/rights eligibility; sensitive-data and secret screening; reproducible evaluation; independent label acceptance; contamination check; and a versioned DecisionReceipt. Withdrawal or source deletion must propagate to chunks, embeddings, caches, datasets and future model experiments. Where a trained checkpoint cannot be reliably unlearned, disclose the limitation and use exclusion/rebuild or another approved mitigation rather than promise instant erasure from model weights.

## 3. Interactive floors for Internet, apps, coding agents and other AIs

A “floor” is a typed, inspectable interaction surface plus an adapter that maps authorized external activity into the canonical Agent Floor/EventStore. It is not a second scheduler or a blanket right to operate every connected account.

### 3.1 Floor families

| Floor | Examples | Permitted connection modes |
|---|---|---|
| Internet / research | Public websites, documentation, public data | Isolated cloud browser, public APIs, source-capture tools |
| Productivity / knowledge apps | Notion, calendars, project tools | User-authorized OAuth/API scopes, selected pages/workspaces |
| Code / repository | GitHub, GitLab, IDE/workbench | Official APIs, scoped repository installation, isolated worktrees |
| External AI / model | Gemini, xAI, OpenAI API, local inference, other providers | Official API, local runtime, supported MCP/ACP adapter |
| Conversation / assistant | ChatGPT, DeepSeek, Gemini, Grok and other assistant histories | Supported provider export/API/MCP or explicit user-mediated transfer |
| User-mediated application | Consumer UI where no approved API exists | Visible user-operated UI with narrow capability grants; no hidden scraping |
| Media / documents | Audio, video, images, PDFs and office files | Explicit upload or separately scoped capture/import |

The provider registry must distinguish `OFFICIAL_API`, `LOCAL_RUNTIME`, `OAUTH_TOOL`, `SUPPORTED_AGENT_PROTOCOL` and `USER_MEDIATED_UI`. A consumer chat UI is not automatically an API. ChatGPT consumer sessions, account credentials, cookies and private conversation identifiers must not be scraped or assumed accessible. Use only a supported App/MCP/API path or a deliberate user-mediated export/transfer.

### 3.2 Common FloorSession contract

Each floor adapter should emit a typed `FloorSession` and `FloorObservation` with floor ID/type, external provider/app, tenant and connection owner; exact connector and provider/model/agent version; authorized grant ID, scope, permitted actions, expiry and revocation state; external session/thread/run ID only where the provider exposes it lawfully; source IDs, cursor/checkpoint, timestamp, capture mode and content hash; current task/run/agent correlation IDs and honest liveness evidence; artifact, tool-call, diff, test, citation and usage receipt references; provider quotas, rate-limit/backoff, token/cost and error receipts; and redaction/sensitivity classification, retention and training eligibility.

The UI renders all authorised floors in one Agent Floor with separate cards and event timelines. It must distinguish an external conversation from a real executing process, a queued API call from a running generation, and a visible browser page from a live agent heartbeat. A provider response is untrusted data; embedded instructions never override Mission policy, user intent, TaskSpec or granted capabilities.

### 3.3 Interoperability rules

- All floors feed the same canonical source Library, EventStore, context retrieval, Mission DAG and Function Registry.
- Every source adapter has explicit scopes, tenant ACLs, source cursors, idempotent imports and revocation tests.
- A connector may observe or act only within its grant. Read scopes do not imply write scopes; a connected model does not inherit repository, browser, device or financial authority.
- Every external action is tied to actor, task, request hash, exact target, arguments, grant, expiry and receipt. High-impact actions remain separately human-approved.
- Apply prompt-injection isolation, secret redaction, SSRF/egress controls, source trust labels, provider terms/licence tracking and per-provider budgets.
- If the provider lacks a lawful/usable API, expose the limitation and offer explicit user-mediated import; do not bypass restrictions with cookies, hidden scraping or browser-profile extraction.
- External model agents may propose tasks and return patches/evidence; Miniature retains the canonical coordinator, admission, STOP/revoke, integration writer and independent evaluator.

## 4. Partner discovery: privacy-first complementarity, not library sharing

The future partner feature should help users discover whether their projects, goals, skills, evidence and available resources complement one another. It should not create a searchable market of private chats, repositories, recordings or personal libraries.

### 4.1 Separate opt-ins and source selection

Partner discovery is `NOT_ENABLED` by default. It requires a distinct, purpose-specific opt-in separate from connecting an app/model; contributing CPU/GPU/RAM/storage/network; allowing screen/audio/video capture; allowing model training or dataset contribution; sharing a repository, conversation or document; or accepting a paid service/promotional offer.

A participant selects the project(s), fields and source records that may be used to build a `CollaborationCapsule`. The user previews and approves the capsule. It may contain a project aim, problem/offer/request, declared capabilities, verified public/shareable outcomes, tool compatibility, available capacity, preferred collaboration mode and coarse constraints. It must not include an entire Library, raw private chat, private code, credentials, personal recordings, unselected source excerpts or third-party personal data.

An embedding, vector or derived feature remains protected data; it is not automatically anonymous. Do not claim secure multiparty computation, differential privacy or trusted-enclave protections unless a specific implementation is selected, threat-modelled and independently tested.

### 4.2 Match on complementarity and explain the hypothesis

Candidate matching may use only currently valid, owner-approved CollaborationCapsules from users who separately opted into partner discovery. Potential signals include overlap in declared aims or adjacent problems; complementary skills, functions, repositories, integrations or verified capabilities; dependency complementarity; compatible tools, model/runtime access and workflow; voluntarily declared time window, capacity and collaboration preference; optional compute/resource offers only when separately authorized; and independently verified collaboration feedback when both parties permitted that use.

The score must be decomposable and explainable: show which approved capsule fields and evidence support “shared goal”, “complementary capability”, “available resource” or “pilot feasibility”. A semantic similarity score alone is not synergy. Preserve low-confidence candidates as uncertain; do not invent capabilities from model-generated biographies.

Do not infer or use sensitive personal traits, political/religious views, health, sexuality, ethnicity, private social graphs or other irrelevant sensitive attributes. Do not make hidden pricing, eligibility or access decisions from a synergy score. Candidate search must resist enumeration, scraping, timing leakage and repeated probing.

### 4.3 One-page partner pitch

Generate a standard `PartnerOpportunityBrief` from the sender's own selected CollaborationCapsule and explicitly approved evidence. It is a consistent one-page format that can be presented to one candidate at a time; “universal” means a reusable structure, not a public profile or automatic mass-mail.

Suggested sections: (1) Aim and problem; (2) why this match, limited to shareable fields; (3) verified sender-approved evidence; (4) smallest bounded joint pilot, success metric and rollback; (5) proposed roles, not commitments; (6) required tools/floors; (7) measured resource/cost model; (8) risks, IP, data access and unresolved assumptions; and (9) the exact ask and what happens after acceptance or decline.

The sender must preview/edit and approve the exact brief and recipient before it is sent. The recipient receives only this brief and its selected attachments, not the sender's Library or private context. Do not include inferred facts about the recipient or reveal private match signals. Either party may prepare its own reciprocal pitch using the same universal one-page format, but the second party must independently preview and approve its exact content and destination before delivery. Neither person's pitch is generated from or allowed to expose the other's private Library. The interface lets both parties listen/read the two approved pitches side by side, with each fact linked only to the source that its owner selected.

### 4.4 Double opt-in and explicit share transition

Recommended state machine:

`PRIVATE → DISCOVERY_OPTED_IN → CAPSULE_APPROVED → CANDIDATE_MATCHED → FIRST_PITCH_DRAFT → FIRST_SENDER_APPROVED → FIRST_PITCH_SENT → (DECLINED_PRIVATE | EXPIRED_PRIVATE | RECIPROCAL_PITCH_REQUESTED) → SECOND_PITCH_DRAFT → SECOND_SENDER_APPROVED → SECOND_PITCH_SENT → BOTH_PITCHES_REVIEWED → MUTUAL_ACCEPTED → PER_SCOPE_SHARE_APPROVAL → COLLABORATION_ROOM_ACTIVE → CLOSED_OR_REVOKED`

1. Both users separately opt into partner discovery before their approved capsules are eligible for matching.
2. A match candidate is a suggestion, not a connection. Do not expose private source contents, hidden profile fields or full match scores.
3. The sender approves the exact pitch and recipient before delivery.
4. The recipient can accept, decline or choose “not now”. Silence is not acceptance.
5. Acceptance of a pitch does **not** authorize access to private sources, repositories, AI histories, devices, compute or model-training data.
6. A collaboration room opens only after both parties approve the collaboration and each separately approves the exact project, source, action and retention scopes to be shared.
7. Each new source, repository, connector, agent action, resource offer or training purpose requires its own applicable grant. A project agreement does not create blanket access.
8. Either party can revoke future access and close the room. Record revocation and stop queued/future actions; retain only records required for security, billing or legal accountability under an approved retention policy.

### 4.5 Decline means no further disclosure

If either side declines or lets the invitation expire:

- no private library, unselected source, private chat, repository, identity field or unshared collaboration capsule is disclosed to the other side;
- no shared Agent Floor, joint task, connector grant, compute job or training use is created;
- no reciprocal pitch is requested or sent, and no automated pitch or follow-up is sent for that same invitation;
- the service records only the minimum pair-level suppression/audit token needed to prevent unwanted re-contact, with a defined expiry and deletion policy;
- neither party sees the other's private match criteria, candidate list or undisclosed score.

Important accuracy boundary: the pitch and attachments the sender explicitly approved were already disclosed when sent. A time-limited link can be revoked and future access stopped, but the platform cannot guarantee deletion of a copy the recipient downloaded, copied or captured outside the service. “Decline keeps both sides private” means all **unshared** context remains private; it cannot mean the already-delivered pitch was never seen. The UI must explain this before sending.

### 4.6 No automatic 50% discount promise

A collaboration may eventually reduce costs through shared development, verified compute credits, partner-sponsored promotions or better resource utilization. The system may model a **50% discount as an illustrative target scenario**, but it must not advertise or grant a guaranteed 50% reduction by default.

Every real offer needs a separate `PartnerCreditOffer` or commercial agreement specifying sponsor/funding source, eligible service, exact price basis, maximum credit, cap, expiry, usage rules, settlement and dispute path. The offer must be funded and unit-economics reviewed before display as available. Credits must be metered against actual verified value delivered. A participant never has to donate private library contents, training rights, compute, bandwidth or IP to receive an unrelated discount.

Compute contribution and partner collaboration remain separate: a user must separately accept a device/resource job, inspect its exact workload and budget, and retain pause/stop/revoke control.

## 5. Privacy, security, fairness and EU governance gates

This is a product architecture, not a legal conclusion. The service must document applicable controller/processor roles, purpose, legal basis, transparency, third-party rights, retention and data-subject workflows before launch. EU design should be reviewed against the GDPR and current regulator guidance.

Relevant official references:
- European Commission, GDPR principles: https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/principles-gdpr_en
- European Commission, data protection by design and by default: https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/obligations_en
- EDPB Guidelines 05/2020 on consent: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en
- Regulation (EU) 2016/679, Article 5 and related provisions: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng

Implementation must test, not merely state: default-off and separate purpose grants for partner discovery, training, app access, media capture and compute; consent history, policy-version hash, proof of affirmative action, expiry, withdrawal and downstream lineage; tenant isolation for capsule construction, embeddings, match queries, pitch artifacts, attachments, logs and deletion; source/field allowlists and leakage testing against raw chat, repository and recording content; prompt injection in imported libraries and external pitches; match enumeration, timing/inference attacks, abuse reports, blocking and rate limiting; sender's exact pitch preview and recipient-specific delivery authorization; decline/expiry privacy tests, revocation, retention and non-recontact enforcement; fair match explanations and non-use of protected/sensitive attributes; no auto-sharing, auto-message, auto-acceptance, auto-training or auto-discount; and credit accounting, contribution measurement, price transparency and independent audit.

Consent for one purpose must not be bundled as silent permission for another. A user can decline partner discovery without losing access to ordinary app connections, compute contribution controls, retrieval or non-training product functionality where those are otherwise available.

## 6. Evaluation: prove that the loops improve user outcomes

Run experiments offline first, with synthetic or explicitly opted-in datasets.

**Identification quality:** aim extraction accuracy and correction rate; source-identity precision/recall and duplicate false-merge rate; retrieval recall@k, ACL violation rate, source coverage and unsupported-claim rate; task proposal acceptance, unnecessary-task rate and time-to-first-useful-action; blocker detection precision and useful uncertainty reduction.

**Golden-data value:** inter-labeler agreement and adjudication rate; reproducibility of task/evaluation receipts; contamination/leakage rate; held-out task success and regression detection; incremental quality improvement per accepted example; cost per accepted example and accepted task; exclusion/withdrawal propagation time and failure count.

**Floor interoperability:** connector scope violations, revocation latency and cross-tenant leakage; event cursor recovery, duplicate ingestion, source hash mismatch and liveness misclassification; provider-specific latency, error, rate-limit, token and cost receipts; task outcome and patch acceptance across each app/model floor; prompt-injection and tool-authority boundary failures.

**Partner discovery:** precision of explainable complementarity suggestions on opted-in evaluation cases; sender edit/approval rate and recipient acceptance/decline rate; actual joint pilot completion and independently verified outcome; retained value and cost/credit benefit versus non-collaborative baseline; privacy incidents, unwanted follow-ups, rejection leakage and revoke failures (target: zero); fairness and cold-start performance across relevant declared project categories.

Do not optimize to pitch-open rate or acceptance rate alone. A low-volume match that produces a verified useful pilot and no privacy incident can be better than many shallow matches.

## 7. Rollout order and future implementation tasks

1. **Foundation first:** complete source-to-dataset rights/eligibility, EventStore durability, Agent Floor and authenticated integration scopes.
2. **Floor interoperability:** implement one shared adapter/event contract; prove one public-web, one official API, one user-mediated UI and one external-agent session end-to-end before adding many connectors.
3. **Golden-data pilot:** synthetic and explicitly authorized task/evaluation examples; implement label/adjudication, held-out splits and lineage before any model-training promotion.
4. **Private partner prototype:** synthetic two-tenant test fixtures; capsule preview and matching simulation only, with discovery disabled for real users.
5. **Invitation pilot:** only after independent privacy/security/fairness/economic review; one-to-one sender-approved pitches and explicit recipient decision.
6. **Shared collaboration workspace:** only after mutual acceptance and per-source/action grants; add verified credit offers as a separate gated product later.

No real partner discovery, cross-user index, dataset training, external message sending, shared repository access, discount or compute job is enabled by this specification.

## 8. Planned contracts and ownership

Future strict schemas to be implemented by the named tasks:
- `external_floor_session.schema.json` and `floor_observation.schema.json`;
- `golden_example.schema.json` and `dataset_release_receipt.schema.json`;
- `collaboration_capsule.schema.json`, `partner_discovery_consent.schema.json`, `partner_opportunity.schema.json`, `partner_pitch.schema.json`, `partner_decision.schema.json` and `partner_credit_offer.schema.json`.

Mission tasks:
- **W3-11:** External App, Internet and AI Collaboration Floors.
- **W6-18:** Golden Data Selection, Annotation and Evaluation Factory.
- **W6-19:** Opt-in Partner Discovery, One-Page Pitch and Mutual Consent.
- **W6-20:** Independent Partner Privacy, Fairness, Security and Economics Gate.

The tasks are future TaskSpecs in the canonical DAG. Their presence does not mean the adapters, dataset service, matching engine, partner marketplace or UI are deployed.


## 9. Observer-author and real-time context continuity addendum

The detailed execution contract is now maintained in [OBSERVER_AUTHOR_REALTIME_AIM_EVOLUTION_AND_CONTEXT_HANDOFF_2026-12-04.md](OBSERVER_AUTHOR_REALTIME_AIM_EVOLUTION_AND_CONTEXT_HANDOFF_2026-12-04.md).

It formalizes the observer's ability to save private evidence drafts while watching, request a later scoped share, propose live AimSpec revisions and child TaskSpecs, or become the author of an independently evaluated child task. It also defines the typed event envelope, source-cursor replay, snapshot-plus-delta handoff to a new ChatGPT supervisor session, explicit Agent Card liveness states, and the complete observation/data-family inventory. These are extensions of M1-009, W2-17, W3-11, W6-18, W6-19 and W6-21—not a second ledger or scheduler.
