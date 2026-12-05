# Resource Intelligence, Anomaly Investigation and Golden Data Annotation

**Mission:** CC-MASTER-2026-12-04  
**Canonical PR:** BobIvans/miniature-infrence#94  
**Status:** execution contract; implementation is not implied by this document  
**Language contract:** repository artifacts, schemas, task manifests, agent instructions and code are English; user-facing conversation is Russian. Preserve original source language; English normalization is an additional derivative only.

## 1. Product outcome

Build one connected Resource Intelligence and Data Intelligence layer inside the existing browser Command Center. It observes authorized sources and actual platform activity, explains resource demand, investigates unusual patterns, and converts independently verified outcomes into well-provenanced labels and datasets for controlled model experiments.

This extends canonical owners. It does not create another EventStore, source Library, consent registry, scheduler, task DAG, resource allocator, agent floor, function registry or training-eligibility service.

**Authorized source/activity → immutable evidence and canonical events → resource measurement/request → investigation and adjudication → verified task outcome → multidimensional annotation → rights/consent gate → versioned dataset → controlled experiment → held-out evaluation.**

## 2. Canonical ownership

Reuse:
- W1-02: durable source/artifact metadata and private object storage.
- W1-04: Command Center shell and inspector surfaces.
- W1-09, W1-11, W1-13: worker events, authenticated observer APIs/SSE and projections.
- W1-15: purpose-specific consent, grants and withdrawal.
- W1-17: measured inference usage projections.
- W2-09: bounded budgets, extension requests, checkpoints and resume.
- W2-20: ResourceFrictionEvent, optimization proposals and self-optimization council.
- W3-06: privacy-aware interaction telemetry tied to verified outcomes.
- W3-11: authorized external-floor/integration event normalization.
- W6-08: resource-pool snapshots and node-local admission.
- W6-16: source-to-dataset provenance and training eligibility.
- W6-18: GoldenExample selection, annotation, adjudication and dataset releases.
- W6-21: integrated Resource and Intelligence Command Center surfaces.

Reuse the existing DATA_CAPTURE_AND_LOW_COST_STORAGE_ARCHITECTURE, CONSENTED_EXPERIMENTAL_ROUTING_AND_USER_RESOURCE_CONTRIBUTION, CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL, ADAPTIVE_AGENT_AUTONOMY_AND_ESCALATION and GOLDEN_DATA_AGENT_FLOORS_AND_CONSENTED_PARTNER_DISCOVERY contracts.

The canonical EventStore remains the source of event truth. Large screenshots, traces, recordings, documents, logs, patches and datasets remain private content-addressed artifacts; events carry references, hashes, byte lengths and access metadata rather than large payloads.

## 3. Authorized source observation and capture

Connectors and local/cloud observers may automatically append events only inside a source scope and purpose the user or system owner has explicitly authorized. A durable grant can prevent repetitive consent prompts for that exact scope, but it does not authorize unrelated sources or purposes.

Evidence families:
- Chat/assistant exports: conversation/message identity, order, source cursor, attachment refs and coverage.
- Integrations: GitHub, Notion, official provider APIs, MCP endpoints and other authorized connectors; record connector identity, scopes, sync cursor, source revision and last successful sync.
- Repositories: repository and exact commit SHA, file/symbol, patch, test and evaluation refs.
- Browser/UI: page/source URL, selected tab or authorized cloud browser session, accessibility snapshot, relevant DOM projection, screenshot, Playwright trace and verified backend outcome.
- Agent activity: task/run/session/lease identity, tool name and bounded argument metadata, exit/status receipt, checkpoint, patch and evaluator outcome. Do not retain full prompts or hidden model reasoning as telemetry.
- Model/provider usage: model/provider revision, route, request identity, actual usage counters where available, latency, queue state, errors and policy-version reference.
- Hardware/resources: supported CPU, RAM, GPU/VRAM, NPU, storage, IOPS, network, power, temperature/throttling and availability measurements with units, sensor age and device fingerprint.
- Audio/video/screen: original media and timestamped derivatives only under separate explicit capture permissions with a persistent visible indicator.

Screenshot rules:
1. Capture task-relevant before/after states, explicit user-requested captures, material UI transitions, errors and verification states—not every frame or unrelated desktop changes.
2. Store the original screenshot as a private artifact with source, session, event, timestamp, hash, dimensions, capture policy and ACL.
3. Link screenshots to the relevant UI observation/action and, where possible, a verified backend outcome. A screenshot alone does not prove success.
4. Redact secrets and sensitive form values before secondary indexing or sharing; preserve a protected original only where the grant and retention policy allow it.
5. The interface visibly shows active screen/audio/video capture and exposes pause, stop and revoke.
6. No hidden keylogging, clipboard collection, password/cookie capture, covert recording or arbitrary full-DOM collection as ordinary analytics.

Collection completeness must be reported honestly. Missing sources, inaccessible history, unsupported formats, parser omissions and partial screenshots remain coverage gaps; do not label them complete.

## 4. Resource request and investigation workflow

Every request for additional capacity becomes an immutable, idempotent request linked to canonical TaskSpec, run, attempt, budget and resource-pool snapshot.

Typed request dimensions include agent steps, model calls, input/output tokens, tool calls, wall time, cost, CPU cores/time, host RAM, RAM bandwidth, GPU VRAM/compute/time, NPU, disk, IOPS, network and codec capacity. Physical-node resources remain node-local; aggregate capacity is inventory, not shared address space.

Lifecycle:
1. REQUESTED — requested delta, consumed/remaining budget, progress, checkpoint, strategies tried, reason, side effects, risk and rollback.
2. MEASURED — join real provider/engine counters, resource telemetry, queue state, node capability, consent/offer and current reservations. Preserve UNKNOWN when data is absent.
3. TRIAGED — compare with task complexity, same-task baseline, similar accepted tasks and resource compatibility.
4. INVESTIGATING — record competing root-cause hypotheses and the smallest discriminating checks.
5. DECIDED — classify expected complexity, legitimate scale-up, capacity shortfall, provider quota, configuration error, inefficient agent loop, usage mismatch, policy/security concern or insufficient evidence.
6. RESOLVED — link approved/denied/partial alternative, actual allocation/consumption, recovery/checkpoint and independently verified outcome.

An extension request is not automatically anomalous. Resource approval is separate from anomaly classification. A worker cannot approve its own extension, increase its budget or alter permissions. User approval or a narrowly pre-authorized policy creates a new immutable TaskSpec/attempt generation. No automatic spend or infrastructure provisioning is introduced.

### ResourceAnomalyCase

W2-20 creates an idempotent ResourceAnomalyCase for material friction events and repeated or contradictory resource requests. Link trigger events, request IDs, measured samples, baseline refs, node/provider/task identity, hypotheses, investigator, confidence, decision, reviewer and resolution evidence.

Suggested workflow: OPEN → TRIAGED → INVESTIGATING → NEEDS_HUMAN_REVIEW → RESOLVED. Terminal classifications: EXPECTED_COMPLEXITY, CAPACITY_SHORTFALL, PROVIDER_LIMITATION, CONFIGURATION_ERROR, USAGE_MISMATCH, FALSE_POSITIVE, CONFIRMED_POLICY_VIOLATION, UNKNOWN or QUARANTINED. Security enforcement and user-impacting restrictions remain behind existing authorization and independent review gates.

Use non-punitive classifications. A repeated request, large token count, language, geography, accessibility need, expensive task or unusual work pattern is not proof of abuse. A confirmed violation requires evidence of the exact applicable policy, scope and event plus independent adjudication. Keep confidence and evidence coverage explicit; UNKNOWN is not a negative label.

## 5. Golden annotation taxonomy

W6-18 supports versioned, multi-axis labels. One example can carry multiple labels from different dimensions. Each label records vocabulary version, source/evidence refs, annotation method (rule, model-assisted or human), confidence/UNKNOWN, annotator/reviewer, timestamp and adjudication state.

### Task and intent
- TASK_TYPE: CODING, RESEARCH, DEBUGGING, UI_AUTOMATION, PLANNING, DATA_PROCESSING, OPERATIONS, OTHER
- TASK_COMPLEXITY: QUICK, STANDARD, DEEP, LONG_HORIZON, EXPERIMENTAL
- TASK_DOMAIN: REPOSITORY, WEB, WEB3, INFERENCE, DATA, PRODUCT, INFRASTRUCTURE, OTHER
- INTENT_CLARITY: CLEAR, AMBIGUOUS, CONFLICTING, INCOMPLETE
- INPUT_MODALITY: TEXT, CODE, IMAGE, SCREEN, AUDIO, VIDEO, MULTIMODAL
- DEPENDENCY_DISCOVERY: NONE, MISSING_API, MISSING_DATA, MISSING_TOOL, MISSING_PERMISSION, MISSING_INFRASTRUCTURE

### Agent and tool performance
- PLAN_QUALITY: EFFECTIVE, PARTIAL, INEFFECTIVE, UNVERIFIED
- TOOL_SELECTION: APPROPRIATE, SUBOPTIMAL, INCORRECT, UNAVAILABLE
- TOOL_CALL_EFFICIENCY: EFFICIENT, REDUNDANT, LOOPING, INCONCLUSIVE
- CONTEXT_RELEVANCE: HIGH, PARTIAL, LOW, STALE, UNKNOWN
- SOURCE_GROUNDING: VERIFIED, PARTIAL, UNSUPPORTED, CONFLICTING
- UNCERTAINTY_CALIBRATION: CALIBRATED, OVERCONFIDENT, UNDERCONFIDENT, APPROPRIATE_ABSTENTION, UNKNOWN
- ERROR_RECOVERY: RECOVERED, PARTIAL_RECOVERY, NOT_RECOVERED, NOT_APPLICABLE
- HANDOFF_QUALITY: COMPLETE, PARTIAL, INSUFFICIENT

### Resource intelligence
- RESOURCE_REQUEST_REASON: TASK_COMPLEXITY, OOM, CONTEXT_LIMIT, QUEUE_DELAY, PROVIDER_QUOTA, TOOL_LIMIT, DEADLINE, RETRY, STORAGE_LIMIT, OTHER
- RESOURCE_REQUEST_JUSTIFICATION: JUSTIFIED, PARTIALLY_JUSTIFIED, NOT_JUSTIFIED, UNKNOWN
- RESOURCE_BOTTLENECK: CPU, HOST_RAM, RAM_BANDWIDTH, GPU_VRAM, GPU_COMPUTE, NPU, KV_CACHE, STORAGE, IOPS, NETWORK, PROVIDER, EVALUATOR, INTEGRATOR, NONE, UNKNOWN
- RESOURCE_ALLOCATION_QUALITY: UNDERALLOCATED, APPROPRIATE, OVERALLOCATED, INCOMPATIBLE, UNKNOWN
- RESOURCE_REQUEST_OUTCOME: APPROVED, PARTIALLY_APPROVED, DENIED, ALTERNATIVE_ROUTE, WAITLISTED, UNKNOWN
- RESOURCE_EFFICIENCY: ACCEPTED_WORK_PER_COST, ACCEPTED_WORK_PER_WATT, ACCEPTED_WORK_PER_GB_SECOND, NOT_MEASURABLE
- CAPACITY_PREDICTION: UNDER_ESTIMATED, CALIBRATED, OVER_ESTIMATED, INSUFFICIENT_DATA

### Failure and recovery
- FAILURE_CAUSE: HALLUCINATED_SOURCE, WRONG_TOOL, STALE_CONTEXT, MISSING_DEPENDENCY, CONTEXT_OVERFLOW, OUT_OF_MEMORY, PROVIDER_RATE_LIMIT, PERMISSION_DENIED, NETWORK_FAILURE, INFINITE_RETRY_PATTERN, INCORRECT_PATCH, TEST_REGRESSION, STORAGE_FAILURE, UNKNOWN
- FAILURE_DETECTABILITY: DETECTED_EARLY, DETECTED_LATE, MISSED, UNKNOWN
- RECOVERY_ACTION: RETRIEVE_CONTEXT, CHANGE_TOOL, CHANGE_STRATEGY, REQUEST_RESOURCE, CHECKPOINT_RESUME, ROLLBACK, HUMAN_INTERVENTION, NONE
- RECOVERY_RESULT: VERIFIED_SUCCESS, PARTIAL, FAILED, NOT_RUN

### Outcome and feedback
- TASK_OUTCOME: ACCEPTED, PARTIALLY_ACCEPTED, REJECTED, BLOCKED, CANCELLED, UNKNOWN
- VERIFICATION_LEVEL: DETERMINISTIC_TESTED, INDEPENDENTLY_REPRODUCED, HUMAN_ACCEPTED, SOURCE_GROUNDED_ONLY, UNVERIFIED
- USER_FEEDBACK: EXPLICIT_ACCEPTANCE, EXPLICIT_CORRECTION, EXPLICIT_REJECTION, EXPLICIT_PREFERENCE, NO_FEEDBACK
- PRODUCT_FRICTION: PERMISSION_DENIAL, RETRY_REQUIRED, FLOW_ABANDONED, ACCESSIBILITY_BARRIER, MISSING_INTEGRATION, LATENCY, OTHER, NONE

### Evidence quality and dataset state
- EVIDENCE_QUALITY: GOLD_ADJUDICATED, SILVER_WEAK_LABEL, SYNTHETIC_VERIFIED, UNVERIFIED, CONFLICTING_EVIDENCE, CHALLENGE_HELDOUT, QUARANTINED, EXCLUDED
- DATASET_SPLIT: TRAIN, VALIDATION, TEST, CHALLENGE, NOT_ASSIGNED
- LABEL_METHOD: DETERMINISTIC_RULE, MODEL_ASSISTED, HUMAN, HUMAN_ADJUDICATED, IMPORTED_LICENSED_ANNOTATION

W6-18 defines allowed values, null/unknown semantics, label dimensions, evidence requirements, transitions and compatibility policy in a machine-readable taxonomy. Labels are append-only revisions; correcting one preserves who changed it, why and which previous value it superseded.

## 6. GoldenExample structure and quality gates

Preserve immutable lineage:

Source/ArtifactVersion → TaskSpec → authorized observations/tool receipts → resource request and measured usage → patch/output artifact → independent EvaluationReceipt → annotation records → adjudication → dataset version.

A GoldenExample includes stable ID and tenant/ACL; source IDs/hashes and source locators; task/run/attempt/agent/model/provider revisions where available; event, screenshot, trace, patch, test, resource request and anomaly refs; measured resource vectors/units/provenance; task outcome and independent evaluation; multidimensional labels/history; evidence coverage, confidence and disagreement; dataset split/contamination checks; and separate training-eligibility/purpose/rights refs.

Preserve distinct source occurrences even when bytes match. Exact storage deduplication must not delete provenance occurrences. Semantic near-duplicates are review candidates, not automatic merges.

Prioritize accepted patches with passing tests; bug/fix/counterexample pairs with verified root causes; tool-use and browser workflows tied to backend outcomes; resource requests with measurable predictions and outcomes; corrected hypotheses; successful recovery/resume; explicit human corrections with purpose grant; and licensed, dated research/benchmarks with exact revisions and harnesses.

Do not store or train on hidden chain-of-thought, secrets, credentials, unknown-rights content or unapproved third-party output. Preserve concise plans, observations, tool invocation/exit receipts, source-grounded summaries, patches, evaluator results and short decision rationales.

## 7. Independent rights, privacy and safety gates

Evidence quality and data-use eligibility are independent axes. GOLD_ADJUDICATED never means TRAINING_APPROVED. Compute contribution, provider connection, screenshot permission or retrieval grant does not silently authorize model training or cross-tenant sharing.

At capture, import, indexing, retrieval, model-routing, export, dataset-build and experiment boundaries enforce tenant ACL, source scope, purpose, retention, rights and current consent. Unknown rights stay blocked from training. Withdrawal/deletion creates traceable exclusion work for source derivatives, chunks, embeddings, caches, dataset releases and future experiments. Report checkpoint-unlearning limits honestly.

Operational telemetry can be collected out-of-band from authorized runtime hooks. Do not capture arbitrary keystrokes, passwords, cookies, hidden form values, clipboard contents or hidden chain-of-thought. Screen/audio/video collection must be separately authorized and visibly active.

## 8. Command Center surfaces

W6-21 integrates six authenticated surfaces over the existing Mission API, EventStore, resource services and provenance services:

1. **Activity & Sources:** searchable source registry, new-event feed, connector status/cursors, artifact previews, source coverage, screenshots/traces and replay. Show source, time, hash, permissions and retention.
2. **Integrations & Resources:** connected providers, repositories, apps, MCP endpoints and devices; granted scopes, health, measured capacity, quotas, last sync and revoke controls.
3. **Resource Requests:** requested/consumed/remaining budgets, requested versus available resource vectors, evidence, approval history, alternative route and checkpoint/resume state.
4. **Anomaly Investigations:** severity, case status, baseline, trigger events, competing hypotheses, evidence timeline, confidence, reviewer, false-positive resolution and approved action.
5. **Intelligence Data Lab:** candidate examples, multidimensional labels, evidence browser, label disagreement, adjudication, consent/rights status, holdout split and dataset release lineage.
6. **Intelligence Improvement:** frozen baseline versus candidate experiment, held-out quality, accepted task goodput, resource efficiency, cost and promotion/rejection receipts.

Role-based access hides data the current user cannot access. Read-only observers cannot approve grants, change budgets, launch work, alter training eligibility or invoke STOP. Existing authenticated approval and STOP surfaces remain authoritative.

## 9. Learning and evaluation

W6-13 experiments may consume only examples that pass W6-16 provenance/training eligibility and W6-18 dataset release gates. Compare frozen baseline and candidate using the same task set, harness, model/runtime settings and budget. Keep challenge/test splits held out, check contamination and report confidence/variance where applicable.

Measure accepted task/patch success and regressions; source recall/grounding and retrieval quality; tool calls, retries, recovery and handoff quality; resource prediction error/allocation efficiency; cost per accepted task, latency and resource consumption; annotation agreement, adjudication and evidence completeness; withdrawal/exclusion propagation and contamination findings.

Do not promote a candidate because it generates more tokens, uses more agents, produces more labels or wins only on its training data. Preserve negative results and rollback evidence.

## 10. Required acceptance tests

- New events append once under idempotent ingestion and remain linked to source/artifact hashes and cursors.
- Connector reconnect resumes from a verified cursor without missing or duplicating committed items.
- Unauthorized source/screenshot/audio/video capture is blocked; authorized capture shows active state and can be paused/revoked.
- Tenant ACLs apply to source previews, screenshots, hashes, search, events, anomaly cases and GoldenExamples.
- Repeated resource requests are triaged against real telemetry and task complexity; a legitimate complex task is not automatically marked suspicious.
- Missing counters/sensors remain UNKNOWN; fabricated zero or synthetic live values are rejected.
- ResourceAnomalyCase deduplication, lifecycle, false-positive handling, independent adjudication and audit history are tested.
- Resource extension uses existing approval/TaskSpec-generation flow; no worker can self-escalate or auto-spend.
- Every GoldenExample label has a vocabulary version and evidence refs; label edits create history and preserve disagreement/adjudication.
- Gold quality does not bypass W6-16 rights/consent; withdrawn, secret and unknown-rights material is excluded from training releases.
- Held-out/challenge data cannot leak into training; dataset release is reproducible and hash-pinned.
- Screenshot/click alone never proves completion; outcomes require backend or independent evaluation evidence.
- UI reads canonical services and does not create duplicate ledgers or direct-write privileged state.
- All screens distinguish PLANNED, IMPLEMENTED, VERIFIED, STALE, UNKNOWN and BLOCKED truthfully.

## 11. Execution map and status discipline

- W2-20: event-driven friction detection, ResourceAnomalyCase investigation, matched optimization experiment and rollback.
- W6-18: machine-readable label taxonomy, GoldenExample extensions, annotation/adjudication and dataset release.
- W6-21: authenticated Command Center UI surfaces and end-to-end integration.
- W1-15/W6-16 remain mandatory independent consent, provenance and eligibility gates; W2-09 remains budget authority; W6-08 remains resource-admission authority.

Report implementation status separately for schemas, services, tests, UI, deployment and real runtime evidence. A manifest entry or passing documentation/contract CI is not proof that capture, live integrations, anomaly investigation, datasets, model training or UI runtime is deployed.
