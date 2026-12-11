# MiniAIOS: Intent-to-Verified Intelligence and Universal Aim Evaluation

**Mission:** `CC-MASTER-2026-12-04`  
**Date:** 2026-12-05  
**Status:** Product/architecture requirement and research agenda; not an implementation or runtime-readiness claim.  
**Canonical repository:** `BobIvans/miniature-infrence`  
**Naming:** `MiniAIOS` and `MiniAI in your pocket` are proposed working names only. Miniature remains the current project/product identity until an explicit branding decision. “OS” means an AI workspace/control shell, not a new kernel or replacement for Windows, Android or iOS.  
**Source handling:** This is a public, machine-readable distilled projection of a user request received in the current ChatGPT conversation. It is not a verbatim transcript or raw capture. The raw conversation, private chat/share URLs, credentials, personal archives and attachments must remain in an authorised private source store. Do not mark this projection as CAPTURED. Its current source state is `DISTILLED_ONLY / RAW_SOURCE_NOT_ARCHIVED`.

## 1. Shortest durable definition

**MiniAIOS is a permissioned, source-preserving intelligence workspace that turns any authorised Aim, conversation, file, browser selection, repository or agent result into a verified capability or an evidence-backed next action.**

Its central loop is:

`Capture → Preserve → Understand → Reconcile → Research → Plan → Estimate → Authorise → Execute → Evaluate → Learn`

The system must preserve originals, evolve the identity of knowledge, show temporal changes, estimate the information and execution cost, retain conflicts, identify implementation gaps, turn new requirements into tasks and verify delivered outcomes independently.

**Intent Delta Compiler (IDC)** is the central semantic change detector. It must explain not only what the system remembers, but what changed since the previous known state. **Verified Delivery** is the only basis for saying that an implementation or requested action has actually been delivered.

The novelty score determines prioritisation and additional reasoning effort, never whether an authorised source is allowed to be preserved. A summarizer, embedding model or deduplicator cannot delete, overwrite or silently replace an original source occurrence.

## 2. Exactly two top-level priorities

Do not create a new database, graph, task ledger, scheduler, permission authority, agent framework or competing product runtime. Compose and extend the canonical Mission DAG, EventStore, Library/source owners, Context Relay, Function/RepoIntel graph, consent service, TaskSpec, evaluator, Agent Floor and integration writer already specified by PR #94.

### Priority 1 — Intent-to-Verified-Capability Pipeline

Make a user request, idea, source file, selected browser passage or shared conversation link flow through one recoverable pipeline:

1. **Capture and permission:** resolve source, owner, purpose, scope, ACL and expiry; obtain the exact required grant.
2. **Immutable source:** save the authorised original or a source pointer plus a verifiable acquisition receipt before any LLM extraction or novelty filtering.
3. **Atomic intent extraction:** produce source-linked Aim, Topic, Idea, Constraint, Function, Question, Evidence, Decision and Blocker candidates with original-language spans.
4. **Intent Delta Compiler:** compare against canonical ideas, previous versions, repository functions, decisions and active tasks.
5. **Historical reconciliation:** classify the relationship and implementation state without collapsing source occurrences.
6. **Capability/task planning:** compile an AimSpec, acceptance/evaluation contract and dependency DAG; route work to the owning repository and existing task owner.
7. **Execution and verification:** create a scoped TaskSpec, execute in an isolated workspace, preserve action/artifact/test receipts, independently evaluate and use DeliveryGuard.
8. **Learning:** promote only verified, rights-eligible and independently evaluated functions, reusable prompts, adapters, skills and failure lessons.

The request-to-feature UX should work from one Miniature Tab. A user may request a new capability, integration, intelligence function, action or change to the AI shell. The system retrieves the relevant organisation/project context, existing functions, current code, previous conversations and dated SOTA evidence, then prepares a proposed implementation path.

**Progressive clarification:** accept partial answers and continue compiling a draft AimSpec. Ask only questions that can materially change scope, safety, permissions, acceptance or cost. Maintain a visible unresolved-assumptions list. Do not ask a question again when its answer is already present in an authorised source. Do not create an endless questioning loop. Safe, reversible defaults may be proposed and labelled as assumptions; missing high-impact requirements block the affected action.

**Permission is not inferred from intent.** The system may discover which access would help, explain why, prepare a least-privilege request and show the exact target and consequences. Only the authorised user or policy owner can grant it. Agents cannot silently grant themselves repository, PC, browser, organisation, provider, financial or production authority.

### Priority 2 — Universal Aim Benchmark and Adaptive Intelligence Lab

Every Aim must carry a measurable definition of success and a method for deciding whether the system made progress. The platform should identify the best available technologies for that Aim, compare alternatives, estimate the execution graph, select the least costly adequate reasoning configuration and validate the result.

The lab runs matched experiments over retrieval methods, compression policies, models, runtimes, tools, agent topologies, context-sharing methods, code transformations and supported latent/test-time adaptation methods. It keeps baselines, holdouts, negative results, provenance, independent evaluation and rollback. Promotion is evidence-based; no model, prompt, function, shell or production policy can improve itself merely by declaring its own result successful.

These two priorities are the product's core. Device sharing, ads, student rewards, compute exchange, browser capture, cross-provider chats, latent-adaptation research and the 34-function catalogue are subordinate capabilities or experiments, not additional top-level platforms.

## 3. AimSpec and the universal evaluation contract

An `Aim` is a desired outcome, not yet an implementation plan. Compile each Aim into a versioned `AimSpec` containing:

- aim_id, parent/related aim IDs, author and source occurrence IDs/hashes;
- user/customer and intended beneficiary;
- desired outcome and explicit non-goals;
- scope, owning organisation, repositories, products, devices and external systems;
- known constraints, assumptions, dependencies, risks and permission requirements;
- current-state baseline and evidence freshness;
- acceptance criteria and an evaluation strategy;
- planned deliverables, candidate approaches and alternatives;
- compute, storage, network, token, time and monetary budgets;
- consequence/reversibility classification and human approval gates;
- expected source coverage and unresolved gaps;
- versioned task DAG and benchmark/evaluation profile.

### 3.1 Decomposition and step estimation

Build a typed Aim DAG, not a flat checklist. Nodes may represent research, design, implementation, integration, migration, permission, test, evaluation, deployment, documentation or user decision. Edges represent prerequisite, data flow, shared interface, evidence dependency or mutually exclusive alternatives.

For each node, estimate a distribution rather than a false-precision number:

- minimum / likely / maximum actionable work units;
- critical-path depth and expected elapsed-time range;
- uncertainty and novelty;
- external waiting and human-approval time;
- token/model-call/tool-call and resource-vector estimates;
- testability and availability of an objective evaluator;
- expected rework and rollback cost.

Store **planned steps**, **observed state transitions**, **verified completed units**, **failed/repeated units** and **rework** separately. An agent message, model token or heartbeat is not automatically a completed step. Count durable, idempotent task-state transitions and independently accepted deliverables.

Calibrate estimates against historical tasks of similar type and scope. Report confidence intervals and prediction error. Do not compare the raw step count of unrelated aims as if it were a universal difficulty scale. Use calibrated dimensions and reference classes.

Suggested complexity dimensions:
- impact and consequence;
- dependency count/depth and critical-path structure;
- novelty and evidence uncertainty;
- cross-repository / cross-organisation / external integration scope;
- irreversibility and rollback difficulty;
- evaluator/test-oracle availability;
- external waiting, permissions and human decisions;
- data/compute/network footprint;
- historical failure and rework rates.

### 3.2 Aim Benchmark Contract

Every Aim receives a versioned `AimEvaluationPlan`. It selects the appropriate evaluator family rather than forcing one universal test:

- software: build, types, unit/integration/property/fuzz/mutation/security tests, API compatibility, performance and clean-base replay;
- research: source recency, provenance, citations, counterevidence, uncertainty and reproducibility;
- memory/retrieval: source recall, novelty-delta recall, false merges/splits, conflict recall, ACL isolation and answer quality;
- workflows/UI: end-to-end user journey, accessibility, action correctness, permission boundaries and recovery;
- model/runtime: held-out task quality, tool success, calibration, latency, throughput, memory/VRAM, energy and cost;
- business/product: verified demand, activation, retention, support burden, gross margin, payback and claims substantiation;
- data/compute: integrity, rights, consent, availability, capacity and independently metered delivery.

The plan defines baseline, candidate, control variables, dataset and code hashes, repetitions, seeds, holdout, evaluator, pass/fail/inconclusive thresholds and promotion policy. It records both quality and economics. It must detect benchmark contamination and model/version drift.

Core measurements include:

| Metric | Purpose |
|---|---|
| Source occurrence recall | Confirm that accepted original source records were preserved |
| Novelty-delta recall | Detect new requirements, constraints, evidence and assumptions |
| False merge / false split | Prevent conflating distinct ideas or fragmenting one idea |
| Conflict detection | Find incompatible claims and decisions |
| Provenance completeness | Link every extracted result to exact source spans and hashes |
| Context tokens per accepted task | Measure context consumed by an independently accepted result |
| Rework rate | Measure corrections caused by lost or misunderstood information |
| Cost per accepted task | Measure actual economic efficiency |
| Step-estimation error | Compare estimated with observed verified work units |
| Critical-path prediction error | Compare planned with actual completion and blocking time |
| Evaluation reliability | Measure repeatability, false pass, false fail and inconclusive rates |
| SOTA improvement delta | Compare candidates with a pinned, current and reproducible baseline |

No claim such as “90% fewer tokens”, “better than model X”, “unlimited intelligence” or “SOTA” is permitted without a same-task, same-budget, version-pinned benchmark and an independent result receipt.

## 4. Intent Delta Compiler — canonical function contract

IDC is a deterministic orchestration pipeline with optional model assistance, not one opaque LLM call.

### 4.1 Input and output

Inputs: immutable source occurrences, source spans, current AimSpecs, existing canonical idea versions, decision/evidence receipts, code/function indexes and task graph snapshots.

Outputs: append-only `IntentFrame`, `IntentRelation`, `NoveltyDeltaReceipt`, unresolved candidate links and NextActionCandidates. The compiler does not delete source records, create an independent backlog or dispatch a worker.

An `IntentFrame` describes subject, action, object, constraints, desired outcome, scope, time horizon and evidence requirements.

A `NoveltyDeltaReceipt` records:
- old and new intent/version IDs;
- exact source occurrence and span IDs/hashes;
- changed semantic requirements;
- added/removed constraints, numbers, negations, targets or assumptions;
- new evidence, counterevidence, code, tests or upstream changes;
- temporal state: revival, supersession, validity change or new iteration;
- affected aims, functions, tasks and dependencies;
- classification, confidence, policy/retrieval version and reviewer status.

### 4.2 Reconciliation vocabulary

Use the existing W2-26 relation set:

`EXACT_DUPLICATE | NORMALISED_DUPLICATE | NEAR_DUPLICATE | RELATED_EXTENSION | CONFLICT | SUPERSEDES | REOPENED | UNRELATED`

Map into the existing canonical statuses:

`NEW | EXISTING | REVIVAL | EVOLUTION | CONFLICT | SUPERSEDED | UNKNOWN`

Keep each original sentence/message/file occurrence. Exact byte-identical blobs may be physically deduplicated only inside a lawful storage/ACL boundary; the occurrence identity and provenance remain distinct. Semantic similarity only proposes a link. Ambiguous matches, different constraints, meaningful numbers, negations, actors, targets or time horizons require a review candidate. Distinct functions are identified by repository, exact commit SHA, path, qualified symbol and signature—not by name or embedding alone.

### 4.3 Efficient processing

Use deterministic computation before LLM calls:
1. exact IDs/hashes and source locators;
2. locale-aware Unicode/whitespace/punctuation normalisation while preserving numbers, negation, entities and code identifiers;
3. FTS/BM25 and alias/entity/symbol lookup;
4. repository/task dependency graph expansion;
5. optional multilingual embeddings for paraphrase recall;
6. bounded reranking and Type-2 review only for ambiguous or high-impact cases;
7. bounded Context Capsule generation with exact source links and omission report.

Do not store a separate durable row for every repeated word. Keep original bytes/text and exact spans; word, phrase, embedding and token indexes are rebuildable projections. The working context may omit repeated wording and carry only the delta plus source pointers, while preserving the ability to rehydrate authorised originals.

## 5. Cross-repository and organisation-wide capability graph

IDC must connect different topic/domain branches without creating one cross-repository mega-PR or a second global task database.

Use one logical Aim/Task DAG with exact owner-specific references:
`Aim → Intent/Idea → Capability → TaskSpec → Repository + base SHA → PatchBundle → Tests → EvaluationReceipt → Decision`

Each repository retains its own code ownership, branch protection, secrets and PR/merge authority. Miniature coordinates and links by repository identity, commit SHA, path, symbol, TaskSpec and receipt. Cross-repository tasks have explicit dependency edges and integration contracts; changes are committed through the owning repository's own PR/receipt. A single Miniature integration writer controls changes to the Miniature parent PR.

The system may inspect and research multiple connected repositories only under their explicit grants. It must keep organisations, tenants, workspaces, audiences and source ACLs separate. A shared idea ID or identical content hash never implies that one organisation may read another organisation's source or private derivative.

## 6. Collaborative agents and large-context experiments

A coordinator should choose a single worker, a pair, or a larger bounded team based on expected marginal benefit—not default to a swarm.

**Two-agent collaboration candidate:**
- Coordinator: owns AimSpec, task DAG, context selection, budget, dependencies and final integration.
- Agent A: independent research / hypothesis / counterexample / prior-art investigator.
- Agent B: implementation / structured solution candidate.
- Independent evaluator: receives immutable candidate evidence and does not author the patch.

Workers communicate through a durable, source-linked shared workspace: ContextBundle IDs, claims, questions, evidence, artifacts, checkpoints and task events. They do not need to paste the same entire transcript to each other. Each model retains its own real context window and private inference state. A persistent shared memory or blackboard does **not** magically combine two model context windows into a single 2M-token attention window.

If a selected provider genuinely offers a 2M-token context, record the exact model/version, usable input/output limits, tokenizer, cache rules, latency, truncation behaviour and cost. Benchmark:
- one agent with one context;
- two agents with separate task-scoped context capsules and a shared evidence workspace;
- two agents each using the qualified long-context model;
- coordinator + two specialists + independent evaluator;
- bounded shared-summary/blackboard and evidence-reference handoff.

Compare same tasks and baselines for correctness, evidence diversity, recall, context duplication, coordination tokens, latency, accepted goodput, rework and total cost. Shared context is an external durable data structure with ACL and versioning, not a claim that the workers share hidden activations or model state.

## 7. Adaptive intelligence and latent-state research

The user describes experimental systems that alter or refine latent representations while solving a task. Treat this as a research lead, not an already-established feature or guaranteed advantage.

W6-13 owns controlled experiments involving test-time training/adaptation, recurrent latent refinement, learned latent state/action, latent program/reasoning methods, activation/feature steering, model editing and symbolic-neural hybrids. Compare each with frozen-weight inference and ordinary retrieval/context adaptation. Pin exact paper, implementation, license, model, data, hardware, runtime and evaluation version.

Experiments must:
- use isolated research checkpoints/sandboxes and approved training/evaluation data;
- preserve frozen held-out tasks and avoid benchmark contamination;
- include matched baseline, changed variables, seeds, repetitions and uncertainty;
- measure quality, robustness, calibration, regressions, latency, tokens, VRAM/RAM, energy and cost;
- distinguish temporary test-time adaptation from persistent weight updates;
- retain rejected experiments and rollback receipts;
- never modify production model weights, provider routing, permissions or safety policy without independent evaluation and authorised promotion.

Inkling's existing internal three-pass architecture remains a separately pinned model/runtime property. External agent loops, number of workers, model calls, tools, retries and budgets remain controlled by the canonical runtime; do not conflate internal model passes with external agent steps.

## 8. Anomaly detection and trustworthy system observation

The anomaly system observes the authorised platform/runtime, not a person's entire private computer activity.

Allowed evidence includes:
- unusual task-step loops, repeated identical actions, stalled progress and duplicate side effects;
- abrupt token/cost/latency/queue/resource changes against a task/model-specific baseline;
- permission-grant, source-scope, repository or provider changes;
- unexpected tool, filesystem, network-egress or external-action attempts;
- stale/replayed credentials, lease/fencing violations, tenant/ACL denials and event gaps;
- storage/import/restore failures, unusual data volume, corruption or retention mismatch;
- contradictory evaluator outcomes and unexplained implementation/evidence changes.

Create an append-only anomaly case with source events, baseline, measured deviation, confidence, competing explanations, reviewer and disposition. Distinguish expected complexity, capacity shortfall, provider limitation, configuration error, measurement gap, false positive, confirmed policy violation and unknown. High usage, task novelty, repeated clarification or a request for more budget is not proof of abuse. No automatic punitive action from an anomaly score alone. Security containment must be scoped, reversible where possible and independently reviewed.

Do not introduce hidden keylogging, global clipboard monitoring, invisible screen recording or unrelated user surveillance. User-device capture requires its own visible, scoped and revocable grant. Agent operational telemetry should be recorded out-of-band by the host, without prompting the model to narrate it or collecting hidden chain-of-thought.

## 9. Conversation links, browser handoff and Prompt Manager

Agents need a durable, observable source reference for a conversation without pretending that a URL grants access to the contents.

Provide a user-triggered **Save Conversation Link / Save Current Tab** action:
- the user explicitly selects or copies the current conversation/share URL;
- store the URL, source owner, platform, timestamp, audience, intended task/Aim, access/expiry state and permission receipt in the private source store;
- a connector or isolated browser may test whether the user-authorised shared page is reachable and report OPENABLE, LOGIN_REQUIRED, EXPIRED, UNSUPPORTED or UNKNOWN;
- capture only content made available through an approved official connector, official export or explicit user-mediated selection/share flow;
- the agent receives a source reference and bounded Context Capsule only when ACL and platform rules permit;
- a public GitHub PR contains a source ID/receipt reference, not a private share URL, cookie, login token or raw conversation.

The browser may open a user-provided/shared link in a selected, isolated and explicitly authorised browser session. It must not silently inspect every tab, attach to a personal profile, collect unrelated page text or treat a copied link as consent to scrape a service. A link remains a locator, not proof of source completeness.

For ChatGPT, use official exports, explicit user-mediated selected content or supported official app/context-transfer routes. Never scrape private chat DOM, hidden conversation IDs, cookies or consumer-account history. Re-check the platform's dated terms and approved integration capabilities at implementation time.

Miniature's first-party Prompt Manager can save submitted prompts as authored occurrences. Draft autosave is a distinct opt-in. Clipboard is one-shot user action/paste, never a global history watcher.

## 10. MiniAI in your pocket, storage and private organisation memory

“MiniAI in your pocket” is a proposed responsive/PWA/mobile companion to the same Miniature account, Aim graph, conversations, task DAG, Library and Agent Floor. It must not create a second scheduler or memory authority.

Provide:
- continuous visible conversation threads with internal, lossless segment rollover;
- project/Aim-specific assistant conversations, tasks, agents, evidence and function requests;
- authorised phone share-sheet ingestion for selected text, links and files;
- voice capture only under a visible, revocable microphone grant;
- local/offline states and explicit sync/coverage receipts;
- organisation spaces with per-tenant, per-project, per-source and per-recipient ACLs.

“Unlimited memory”, “unlimited chats” or “free storage for a year” must not be advertised unless capacity, provider terms, funding, restore, retention, deletion, support and per-user cost are contractually and technically established. A UI can support many/continuous threads while archive bytes, media, retrieval indexes, context windows, retention and free-tier allowances remain explicitly bounded. Use a user-controlled BYOS/private object-store option where appropriate.

### 10.1 Encryption and agent access

Design a private vault with envelope encryption, tenant/workspace/source-scoped keys, strong key separation, rotation, backups, audit and revocation. Keep raw source objects and private share links out of public Git, prompts by default, ordinary telemetry and model training.

A true end-to-end encrypted archive where only the user's devices hold plaintext keys cannot also be transparently processed by a cloud agent or external model. When the user authorises processing, use an explicit just-in-time capability to release the minimum selected content into an isolated worker or to a named provider. Record recipient, purpose, fields/source IDs, expiry and result receipt; revoke future access and propagate deletion/withdrawal through derived indexes and datasets. Be precise about which system can see plaintext; do not market server-readable cloud processing as zero-knowledge E2EE.

Telegram or another messaging service may be an optional transport/BYOS mirror, not the canonical Library, task ledger or sole archive copy. Do not imply that a private channel alone provides the platform's required key management, evidence integrity, tenant isolation or agent policy enforcement.

## 11. Compute contribution, student rewards and advertising claims

The user proposes a student-facing “MiniAI in your pocket” campaign and asks whether participating students might earn approximately $3–$4/day or $120/month by contributing residential IP/phone resources.

Treat these amounts as **unverified hypotheses, not current earning claims**. Do not sell or rent access to a student's residential IP as a general-purpose proxy or let third parties browse the internet through volunteer devices. If a contribution marketplace is researched, focus on separately opted-in, metered and sandboxed compute/storage workloads, with owner-defined limits, battery/thermal/data caps, pause/revoke, integrity checks, transparent telemetry and verified demand. Network egress is a distinct high-risk capability and is not included by a compute grant.

A payout claim requires observed paid workload demand, accepted-work receipts, uptime/utilisation, device and network costs, operator fees, taxes, ISP/mobile-plan terms, payout thresholds, fraud/chargeback and net earnings distribution. Publish median and percentile realised net earnings from a qualified pilot, not a theoretical maximum or guaranteed daily amount. No background mining or resource use without consent.

Do not claim access to free or subsidised US, EU, Latvian, Russian or other government compute until a specific programme, applicant eligibility, jurisdiction, hardware/model restrictions, export/sanctions rules, award, time window and available capacity have been verified. A grant application, credit programme or public supercomputer is not the same as free production compute.

### 11.1 Advertising and model-performance claims

A provisional safe positioning is:

> **MiniAI in your pocket — keep your project context connected, ask for new capabilities, coordinate AI coding assistants and verify what actually gets built.**

A Christmas/student promotion may advertise a real product trial or a clearly defined free-tier quota once available. It must not promise:
- $3–$4/day or $120/month earnings before verified pilot data;
- unlimited free storage or inference;
- “cheaper than Sonnet 5.5” or “more intelligent than Sonnet 5.5” without current version-pinned matched benchmarks;
- government-funded tokens/compute without an awarded, eligible programme;
- OpenAI/Anthropic/Microsoft/Hugging Face endorsement or sponsorship without an actual agreement;
- a live MiniAIOS/mobile/agent capability that has not passed its runtime qualification.

Maintain a marketing-claim evidence register with exact wording, audience/jurisdiction, evidence source, baseline/version, date, limitations, approver, expiry and allowed channels. Product advertisements must be separated from model responses and agent decisions.

## 12. Talent and partnership research boundary

The question of whether a named public technology executive (including Mira Murati) would join, advise or partner with the lab is an unverified talent/partnership research question. Do not assert personal interest, availability, willingness or a personal “buyout price”. Research only public professional information and defensible role-based compensation/partnership structures; distinguish salary, bonus, equity, advisory fee, acquisition consideration and company financing. Any real approach or offer requires founder approval and current legal/financial advice.

## 13. Existing repository ownership and task links

This specification extends existing tasks; it does not create duplicates:

| Capability | Existing owner task(s) |
|---|---|
| User consent, source purpose and revocation | W1-15 |
| Immutable import and coverage | W1-02, W2-02, W5-02 |
| Source-linked context and token packing | W1-03, W2-03, W2-24 |
| Historical intent/code reconciliation and delivery | W2-10, W2-12, W7-05 |
| Multilingual intent identity and temporal novelty | W2-26 |
| Aim intake and continuous Intelligence Iteration Tab | W7-02 |
| Complexity-aware planning and agent topology | W2-15, W2-23 |
| Persistent threads and provider/session handoff | W2-17, W2-19 |
| Independent evaluation and receipts | W2-07, W2-11 |
| Out-of-band observation, anomalies and optimisation | W2-20, W1-17, W6-21 |
| Latent/test-time adaptation experiments | W6-13 |
| Mobile companion and consented resources | W7-09 |
| Advertising, sponsorship and free/paid economics | W7-13 |
| Storage/BYOS and “unlimited” claim qualification | W7-14 |
| Cross-repository and ChatGPT/App integrations | W3-03, W3-11, W3-12, W3-13 |

Cross-repository work remains in each owning repository. Miniature's PR cannot merge code into Studious Pancake or Scaling Chrome Extensions. Exchange exact source, repository, branch, commit and evaluation receipts through the existing relay.

## 14. Two launch gates — no speculative 90-day schedule

Only these two top-level gates define the next product direction:

**Gate A — End-to-end intent delivery:** one authorised Aim/source can be captured with provenance, reconciled by IDC, compiled into an existing TaskSpec, implemented in an isolated workspace and independently accepted with a Verified Delivery receipt. Coverage remains PARTIAL/UNKNOWN until all declared input scopes have complete import receipts.

**Gate B — Aim/Intelligence benchmark loop:** the platform can compare one-worker and bounded multi-agent strategies, context/retrieval alternatives and at least one model/runtime optimisation on a pinned held-out workload; estimate vs actual steps, quality, latency, resources, rework and cost are reported. Experimental latent adaptation remains research-only until it beats a frozen baseline and passes independent evaluation.

No swarm launch, production promotion, external ad campaign, compute-contributor payment, broad permission grant or paid infrastructure purchase follows merely from this specification.

## 15. Required truth states

Use explicit, independently tracked states:

- `CAPTURED`: original bytes/text or an exact source object are durably stored and hash-verified.
- `DISTILLED`: a derived intent/specification exists and links to the source occurrence.
- `INDEXED`: the relevant source version is queryable through a named, versioned index.
- `RECONCILED`: links to prior ideas, conflicts, tasks, functions and evidence have been reviewed to the stated scope.
- `IMPLEMENTED`: exact code/artifact exists at a pinned repository commit and symbol/path.
- `RUNTIME_VERIFIED`: the capability was exercised in the declared runtime and has an independently validated receipt.
- `UNKNOWN_COVERAGE / PARTIAL`: any declared source, attachment, repository, index, range or runtime scope remains missing, unsupported, stale or unresolved.

These are not interchangeable. This public architecture document is `DISTILLED`; it does not prove that the user's entire message archive was captured, that the proposed product is implemented, that a model is SOTA, or that mobile contributors can earn any amount.
