# Resource Governor and Collective Model Intelligence Experiment Factory

**Mission:** CC-MASTER-2026-12-04  
**Owners:** M1-000 orchestration; M1-001 history/data; M1-003 retrieval; M1-004 device runtime; M1-005 Command Center; M1-007 inference/resources; M1-008 evaluation/privacy  
**Status:** future implementation and experiment contract. This document does not claim that thermal telemetry, training, experimental model routing, a distributed PC pool or a large live swarm is deployed.  
**Language:** implementation contracts and machine-readable records are English; user-facing collaboration may be Russian or the user's selected language.

## 1. Decisions that must not be lost

1. **Use high useful capacity, not unbounded maximum load.** A contributor PC should supply the greatest measured useful workload that stays inside its owner-defined comfort envelope, device-specific thermal/power limits, foreground reserve, uptime window and task deadline. Do not wait for a fan to become loud or for a thermal throttle event before reducing load.
2. **Measure and adapt per physical node.** Host RAM, GPU VRAM/HBM, RAM bandwidth, CPU, SSD/NVMe IOPS, network, power, temperature and uptime are separate typed resource dimensions. Aggregate pool totals are placement inventory, never one shared RAM address space.
3. **One live Command Center view, one canonical event/task truth.** All agents, routes, resource reservations, patches, evaluations and device health are visible in one UI projection over the existing Mission API/EventStore/Agent Floor. Do not create a second scheduler, event ledger, source Library or RepoIntel graph.
4. **Escalate reasoning by task complexity and evidence.** Hard problems may receive independent parallel research, candidate plans, implementations and adversarial verification. Fan-out must be useful, measured and admitted against real capacity, not a cosmetic count of agent cards.
5. **Keep the three internal Inkling passes unchanged.** They are the model's trained internal architecture, not an external agent loop. Bound the external loop separately with finite task-profile limits for model requests, tokens, tools, retries, children, wall time, cost and device authority. DEEP, LONG_HORIZON and EXPERIMENTAL work may receive larger finite budgets through an explicit extension receipt.
6. **Experiment before promotion.** Distillation, latent reasoning, model merges, new kernels, quantization and orchestration patterns are candidates in a reproducible offline experiment factory. Promote only when matched quality, safety, latency, memory, energy and cost measurements justify it.
7. **One contributor settings surface, purpose-specific grants.** A unified terms/settings page may explain the platform, but compute, RAM, storage, network egress, data capture, experimental-provider use, evaluation contribution and model training remain separately understood, affirmative, scoped and revocable purposes.

## 2. Dynamic PC resource and thermal governor

### 2.1 Resource policy: best sustainable envelope, not "100% until loud"

The scheduler must not interpret a user's willingness to contribute hardware as permission to run every device at its maximum rating. It should learn a safe, comfortable envelope for each paired node and continually adapt.

For a proposed workload, the admissible resource vector is bounded by the minimum of:

- the owner's explicit per-resource cap and schedule;
- the owner's foreground reserve and priority;
- the device/firmware-supported operating envelope and active power limits;
- measured thermal headroom and temperature trend;
- the user's acoustic/comfort setting and any "too loud" report;
- battery/AC state, energy budget and thermal/power sharing with other devices;
- free memory, paging pressure, disk health/space and I/O queue depth;
- measured network throughput, latency, loss and egress policy;
- workload class, checkpointability, deadline and task budget.

The controller should use device-specific sensor capabilities and documented vendor limits. It must not hard-code one universal temperature threshold for every laptop, desktop, GPU, SSD or ambient environment. Where the required sensor is missing or stale, mark it UNKNOWN and choose a conservative workload class; never manufacture a healthy reading.

Recommended state model:

UNPAIRED → CALIBRATING → AVAILABLE → DEGRADED → COOLING → PAUSED → REVOKED

Additional health reasons include THERMAL_HEADROOM_LOW, THERMAL_THROTTLE_ACTIVE, POWER_LIMIT_ACTIVE, BATTERY_POLICY, MEMORY_PRESSURE, DISK_PRESSURE, NETWORK_DEGRADED, SENSOR_UNKNOWN, USER_REQUESTED_QUIET, USER_REPORTED_NOISE and OWNER_FOREGROUND_ACTIVITY.

A node may remain available for small CPU-only or batch work while its GPU is cooling. Resource dimensions must degrade independently where the hardware adapter can isolate them; otherwise pause the whole workload safely.

### 2.2 Telemetry to collect

Collect only device-operational telemetry needed for scheduling, safety, metering and debugging. Avoid browsing history, keystrokes, unrelated processes, public IP disclosure or general personal-device surveillance.

| Area | Useful measurements | Scheduling use |
|---|---|---|
| CPU | Per-core/package utilization, effective clocks, temperature/thermal zones where exposed, power/energy, throttling flags, core count, SIMD, NUMA, load average and queue pressure | Bound CPU workers, parsing, builds, tests and local inference |
| Host RAM | Total/available/committed bytes, reserved bytes per worker, working set, page faults, swap/pagefile pressure, NUMA locality and measured bandwidth where available | Place local workers, model loads, batches, context preparation and CPU KV offload |
| GPU | Exact device/architecture, utilization, VRAM/HBM use, core/hotspot/memory temperatures where exposed, fan RPM or percentage, power, clocks, throttle reasons, ECC/errors and active contexts | Select compatible model/kernel jobs and shed GPU load before throttling |
| NPU/iGPU/codec | Per-device activity, memory/shared-memory pressure, supported runtime and encode/decode sessions | Route lightweight inference, embeddings, ASR and media preprocessing |
| SSD/NVMe | Device class, free/allocatable bytes, temperature/health where exposed, read/write throughput, IOPS, queue depth, latency and wear indicators where available | Model cache, build cache, indexes, checkpoints and temporary data |
| Network | Measured ingress/egress, transfer throughput, control-plane RTT, jitter, loss, NAT class and destination policy | Artifact movement, model transfer, result delivery and node selection |
| Power/availability | AC/battery, state of charge where permitted, power draw/limit, uptime, owner schedule, idle/foreground status and declared availability | Batch scheduling, best-effort service class and graceful drain |
| Acoustic comfort | User-selected quiet/normal/performance preference and explicit quiet/noise feedback | Lower cap or pause immediately without waiting for a thermal alarm |

Use vendor/OS APIs only when available and supported. Example adapter candidates include NVIDIA NVML/nvidia-smi and AMD SMI/ROCm SMI; their exposed sensor sets differ by board, driver, runtime and platform. Record capability/unsupported fields rather than assuming all devices expose fan RPM, memory temperature or CPU package sensors.

### 2.3 Feedback from loud cooling

A contributor-facing control should make it easy to report:

QUIET_OK, AUDIBLE_BUT_OK, TOO_LOUD, TOO_HOT, PAUSE_MY_DEVICE, RESUME_WITH_LOWER_CAP.

A TOO_LOUD or TOO_HOT report immediately lowers the node's admitted load and cancels or checkpoints preemptible work. It also creates a timestamped telemetry/owner-feedback event so the scheduler can correlate the report with temperature, fan speed, power, GPU/CPU load and workload type. Repeated reports lower the learned default cap for that device until the owner explicitly changes it.

Do not require microphone recording to detect this. Direct owner feedback is the default. Optional sound-level estimation from a microphone or external sensor requires a separate visible audio/sensor grant, must process locally where feasible, and should store only a coarse dBA bucket/comfort event rather than raw audio unless the user separately requests recording.

### 2.4 Control loop

1. Pair the node and read its owner reserve, explicit resource offer, hardware fingerprint and sensor-capability manifest.
2. Run a low-load baseline and a short, bounded capability benchmark. Do not begin with a maximum stress test.
3. Increase offered load in measured steps only while the device remains inside its owner and device envelope.
4. Evaluate both absolute values and trends (for example, sustained temperature rise, fan ramp, power, clock throttling, memory pressure and disk queue growth). Use hysteresis so the scheduler does not oscillate between admit and pause.
5. Reduce batch size, worker count, CPU/GPU share or model residency as headroom narrows; pause the affected resource before a critical threshold is reached.
6. On sensor uncertainty, stale telemetry, unexpected throttling, user complaint, battery transition or owner foreground activity, move to the predefined conservative state.
7. Before a pause/revoke, stop new admissions, checkpoint eligible work, cancel/reap the task process tree where required, release reservations under the current fencing generation and emit a verified receipt.
8. Resume only after fresh telemetry and the owner's active offer/consent are valid.

The governor must not silently alter BIOS/firmware fan curves, overclock, undervolt, change power-management settings or bypass OS thermal controls. Hardware protection remains the device/OS/firmware's responsibility; our governor is a workload admission layer.

### 2.5 Required metrics and tests

Record sensor timestamp/age, source adapter/version, capability state, sampling interval, sensor confidence/availability, resource vector, offered cap, admitted cap, actual use, temperature slope, throttle state, user comfort feedback, state transitions and checkpoint/recovery IDs.

Qualification must test: sensor missing/stale/implausible; sudden thermal rise; GPU hotspot or memory temperature warning where exposed; CPU/GPU throttling; fan ramp/noise complaint; foreground gaming/video call; AC-to-battery transition; SSD pressure; network loss; node disappearance; owner pause/revoke; restart; and a task that is not safely preemptible. A safety/thermal stop must not depend on an LLM response.

## 3. Shared Command Center: one screen of truthful state

The browser tab is a live projection of the canonical Mission API, EventStore and Agent Floor—not the source of truth. It should present:

- mission and task DAG, dependencies, priority and blockers;
- agent cards with actual run/session/process liveness, model/provider route, current step/activity, heartbeat age and budget remaining;
- per-agent and per-node resource reservations and actual measured utilization;
- model route/queue health, provider quota/policy state and latency;
- shared context/evidence bundles, files, patch diffs, test results and evaluator verdicts;
- node health, thermal/comfort state, RAM/VRAM/storage/network use, owner cap and contribution status;
- pause, resume, STOP and revoke actions with their actual authorization state;
- links from every claim to exact source messages, code commit/path/symbol, artifact hash, test and evaluation receipt.

The UI must distinguish QUEUED, DISPATCHED, RUNNING, LIVE_CONFIRMED, STALE, BLOCKED, CHECKPOINTING, STOPPING and terminal states. A task lease or chat thread does not prove a live process. Agent Floor events should drive the UI incrementally; do not make a model narrate every heartbeat or re-read the full library for every screen refresh.

Agents collaborate through bounded, immutable, source-linked artifacts:

- TaskContextCapsule: task goal, exact source locators, relevant repo graph nodes, files/tests, constraints, permissions, exclusions, prior attempts and context omissions.
- HypothesisBundle: distinct candidate explanations, supporting/contradicting evidence, confidence method and cheapest discriminating test.
- PatchBundle: base SHA, changed paths, patch/commit hashes, tests, artifacts, resource use and known limitations.
- EvaluationReceipt: independent deterministic/semantic verdict, checks, environment and evidence.
- IterationHandoff: previous attempt, current checkpoint, completed work, unresolved questions and next action.

Do not share hidden model chain-of-thought or use the shared screen as a raw prompt dump. Share concise structured decisions, hypotheses, evidence, tool receipts, artifacts and testable next steps.

## 4. Complexity-aware swarm and collective problem solving

### 4.1 Admission and fan-out

Begin with one worker unless task uncertainty, dependency depth, cross-repository scope, impact or independent-verification requirements justify fan-out. A useful progressive policy is:

| Profile | Typical strategy | Admission rule |
|---|---|---|
| QUICK | One worker, exact retrieval and deterministic check | No fan-out by default |
| STANDARD | One implementer plus optional independent test/reviewer | Add a second worker only where work is disjoint |
| DEEP | 2–4 independent investigators/planners, then 1–3 bounded implementers and an independent evaluator | Require separate hypotheses or path ownership; avoid duplicate prompts |
| LONG_HORIZON | Decompose into a DAG of small, resumable work packages and admit workers when dependencies clear | Checkpoint at each milestone; use finite extensions |
| EXPERIMENTAL | Parallel research/design/prototype/evaluation lanes with explicit uncertainty and rollback | Unusual requirements are not rejected merely for being unusual; use an EXPERIMENTAL budget and explicit capability grants |

Actual concurrency is limited by the smallest of task independence, path/interface ownership, available CPU/RAM/GPU/provider capacity, evaluator/integration capacity, tenant fairness, budget and consent. The scale programme may test 2, 4, 8, 16, 32, 64, 128 and beyond, but logical task count must remain distinct from live OS processes, containers and model streams.

### 4.2 Parallel roles for a hard problem

A complex task can be split into complementary roles:

1. **Problem framer:** convert the request into acceptance criteria, invariants, unknowns and non-goals.
2. **Repository cartographer:** trace exact symbols, callers, dependencies, tests, ownership and current SHA using the canonical RepoIntel graph.
3. **Researcher:** retrieve current primary sources, compare candidate technologies and attach dated references.
4. **Independent hypothesis workers:** generate genuinely different plausible approaches and the cheapest experiment that could disprove each.
5. **Planner:** decompose accepted requirements into a dependency DAG, assign path/interface ownership and estimate resource needs.
6. **Implementers:** create isolated worktrees and bounded Patch Bundles for disjoint work.
7. **Adversarial reviewer:** search for counterexamples, missing error paths, data loss, security and performance regressions.
8. **Test/evaluation worker:** build deterministic tests, property-based tests, fuzz cases, replay and benchmarks on a clean immutable patch.
9. **Integrator:** resolve interfaces and apply accepted patch bundles serially with expected-head SHA checks.
10. **Memory curator:** promote only verified reusable functions, techniques and lessons into the canonical function/knowledge graph.

The same agent should not author and independently approve its own output. A second LLM is optional; deterministic build/test/security/evaluation and evidence checks remain available when an external model is unavailable.

### 4.3 Reasoning and coordination experiments

The following are candidate orchestration strategies, not compulsory steps for every request:

- parallel independent hypothesis generation;
- decomposition into independently testable subproblems;
- map/reduce over files, symbols, messages, logs or benchmark cases;
- best-of-N candidate generation followed by an independent verifier;
- self-consistency across independently sampled solutions, calibrated against tests;
- critic/solver separation and adversarial counterexample search;
- model or role debate where participants contribute different evidence, not repeated opinions;
- tree-of-thought or graph-of-thought search with explicit branch costs and pruning;
- bounded Monte Carlo tree search for decision spaces with a reliable evaluator;
- beam search or candidate ranking for code transformations;
- plan → execute → observe → repair loops with a finite external TaskSpec;
- tool-augmented retrieval, compiler feedback and test-driven repair;
- test-first synthesis, property-based testing, metamorphic testing and differential testing;
- formal methods, type checking, SMT/SAT solving, symbolic execution and model checking for suitable invariants;
- program slicing, dependency/call graph traversal and impact-based test selection;
- independent clean-room reproduction of a claimed result;
- disagreement-triggered escalation rather than a fixed expensive multi-model pass;
- selective redundant execution for high-value or non-deterministic tasks;
- shared failure-case retrieval so a later agent sees the exact prior failure and the attempted fix;
- structured consensus based on source evidence and verifier outcomes, never raw majority vote.

### 4.4 Aggregation and reusable learning

Aggregate work in this order:

1. Normalize the task and preserve each original user-request occurrence.
2. Link exact source IDs, commit SHAs, symbols, artifacts and prior decisions.
3. Cluster semantically similar suggestions without deleting or rewriting their original sources.
4. Separate observations, hypotheses, verified facts, unsupported claims and conflicts.
5. Compare alternatives against acceptance criteria and failure modes.
6. Prefer executable evidence: build, tests, security checks, replay, benchmark and independent evaluation.
7. Select/merge candidate patches only when path ownership and interface contracts are compatible.
8. Record a concise DecisionReceipt with alternatives, evidence, verdict and rationale.
9. Extract reusable functions/skills only after independent tests and provenance checks.
10. Update the function-priority graph and next-action projection; autonomous dispatch still requires canonical TaskSpec admission and budget/permission checks.

A losing proposal may be stored as a rejected alternative with its failure evidence, because that information can prevent future agents from repeating the same dead end. Do not promote speculative agent commentary as a fact or save hidden chain-of-thought.

## 5. Model and agent intelligence experiment catalogue

This catalogue is deliberately broad. Each item is a candidate to evaluate on a named workload; it is not a claim that every technique will improve every model. Use W4-08 for online-serving and runtime optimisation; use W6-13 for offline training, distillation and latent-reasoning experiments.

### 5.1 Data quality, selection and curriculum

- exact-hash and near-duplicate removal;
- source/license/consent filtering and benchmark decontamination;
- data-quality scoring, provenance weighting and confidence labels;
- hard-example mining and failure-driven dataset construction;
- active learning and uncertainty sampling;
- diversity sampling and coverage-based selection;
- curriculum ordering by difficulty/dependency depth;
- replay buffers for rare regressions and historically difficult tasks;
- synthetic instruction generation with deterministic/independent filtering;
- self-instruct and task expansion from verified source examples;
- tool-use trajectory collection with successful and failed traces;
- code datasets paired with compiler/test outcomes rather than unverified code text;
- multi-lingual and multimodal alignment while preserving original content;
- counterexample generation, adversarial examples and mutation testing;
- quality-balanced mixture sampling and domain-specific dataset mixtures.

### 5.2 Knowledge distillation families

- response distillation: teacher answers become student targets;
- sequence distillation: full teacher-generated target sequences;
- token/logit distillation: soft probability targets, where the serving/training interface exposes them;
- feature/representation distillation: align intermediate representations;
- attention distillation: transfer attention patterns where architecture alignment permits;
- layer-wise or cross-layer distillation;
- multi-teacher distillation and teacher ensembles;
- teacher selection/routing by domain and measured reliability;
- online/on-policy distillation: teacher guidance on student-visited states;
- offline distillation from a fixed approved dataset;
- self-distillation across model snapshots or stronger/weaker configurations;
- tool-call and structured-action distillation;
- retrieval/query/re-ranking distillation;
- code planning, patch selection and test-generation distillation;
- process supervision and verifier-labelled intermediate milestones;
- outcome/reward distillation from accepted and rejected task results;
- compression of long context into a task-specific student/context representation;
- specialist student models for repository navigation, tests, summarization, ASR, routing or extraction;
- distillation into small local models/adapters for privacy-sensitive or low-latency tasks.

A teacher's output is not automatically licensed training data. Provider terms, user consent, source ownership, third-party rights, sensitive content and deletion/withdrawal lineage must be verified before an output enters any training or evaluation corpus.

### 5.3 Post-training, preference and reward methods

- supervised fine-tuning (SFT) and instruction tuning;
- continued pretraining/domain adaptation where the corpus and license permit it;
- LoRA, QLoRA, DoRA and adapter specialization;
- adapter composition/merging with regression checks;
- preference-pair training;
- DPO, IPO, ORPO, SimPO and KTO-style preference optimization;
- RLHF/PPO and RLAIF when the reward source is valid and auditable;
- GRPO/group-relative optimization and variants;
- rejection sampling followed by supervised fine-tuning;
- reward-model training and reward calibration;
- process reward models and outcome reward models;
- unit-test/compiler/verifier rewards for coding tasks;
- constraint-aware or tool-use reward shaping;
- continual learning with replay and forgetting checks;
- quantization-aware training and structured pruning/compensation.

Do not train against an unverified scalar judge score alone. Preserve holdout sets, track regressions and use deterministic outcome labels where possible.

### 5.4 Inference-time reasoning and verification

- adaptive reasoning effort/compute by task difficulty;
- small-model-first cascades with escalation to a stronger route when confidence/evidence is insufficient;
- best-of-N candidate sampling and verifier reranking;
- self-consistency with calibration and task-specific agreement measures;
- solver/critic and planner/executor separation;
- structured multi-agent debate and cross-model critique;
- tree-of-thought and graph-of-thought exploration;
- beam search and bounded search over explicit candidate states;
- Monte Carlo tree search when an evaluator can score branches;
- verifier-guided generation and repair;
- process- and outcome-based reward selection;
- code execution feedback, test repair and compiler-guided synthesis;
- retrieval-augmented reasoning and graph-RAG over exact repository symbols;
- reflection over explicit failures and prior artifact/evaluation receipts;
- counterexample search and adversarial testing;
- formal verification, symbolic execution, SMT/SAT and proof checking where suitable;
- iterative refinement with a finite no-progress detector;
- dynamic context expansion only when the current evidence capsule is insufficient;
- independent replication for high-consequence technical results.

No strategy may silently turn Inkling's fixed three internal passes into an unbounded recurrence. These are external orchestration choices, separately governed by the TaskSpec.

### 5.5 Latent-space and neural program research

The user specifically asked to preserve the idea of representing/programming solutions through learned numerical latent representations rather than emitting every intermediate step as ordinary text. Treat this as a research track, not a production assumption.

Candidate experiments:

- latent program networks that learn a compact space of implicit programs and search that space at inference time;
- continuous latent reasoning/refinement with a small recurrent reasoner and a frozen language-model decoder;
- latent action/state representations for repeated tool workflows;
- neural program induction and program-by-example synthesis;
- learned domain-specific latent instruction spaces;
- differentiable search or test-time optimization over latent program variables;
- vector-quantized skill/codebook representations;
- latent summaries or task-state vectors as a candidate to complement—not replace—source-grounded text and code;
- hybrid symbolic/neural execution where the latent proposal is converted into explicit code and verified by a compiler/test harness.

The 2025 NeurIPS paper *Searching Latent Program Spaces* and the 2026 EMNLP Findings paper *Latent Recurrent Thoughts* are research anchors for different approaches. Neither proves that an arbitrary application can be safely represented as a vector or that latent reasoning beats token-space reasoning for repository engineering. Compare against identical tasks, decoder, prompts, training budget and verification.

The user-mentioned "Astra/DeepSeek numbers and iteration" is retained as a research lead, not mapped to an unverified product claim. W6-13 must first resolve the intended source/technique, pin the model and harness, and reproduce the benchmark before adopting a method.

### 5.6 Inference, memory and serving efficiency

- weight quantization: FP8, FP4/NVFP4, INT8 and INT4; compare quality and actual kernel support;
- post-training quantization and quantization-aware training;
- GPTQ/AWQ and other calibration-based quantizers;
- structured/unstructured pruning and sparse kernels;
- GQA/MQA/latent-attention architecture comparisons;
- FlashAttention/FlashInfer and fused attention/GEMM kernels;
- paged KV allocation and fragmentation control;
- KV cache quantization, eviction, compression and tiered offload;
- GPU HBM → host RAM → local NVMe → remote cache/object store hierarchy;
- prefix caching and compatible semantic/result caching;
- continuous batching, dynamic batching and request coalescing;
- chunked prefill and prefill/decode disaggregation;
- speculative decoding using draft models, n-gram/suffix speculation or multi-token prediction heads such as EAGLE-family approaches where supported;
- early exit and confidence-aware layer skipping where validated;
- CUDA/HIP graphs, compiler fusion, Triton and hardware-specific kernels;
- CPU/GPU overlap, pinned-memory and transfer scheduling;
- NUMA-aware worker placement and measured RAM-bandwidth optimization;
- model warm pools, lazy loading, checkpoint reuse and content-addressed weight caches;
- adapter caching and workload-specific model residency;
- tensor/pipeline/expert/data parallelism only with compatible hardware and interconnect;
- placement by model size, VRAM/HBM, host RAM, bandwidth, queue and source locality;
- request routing by capability, policy, health, quality and accepted goodput.

Do not apply a technique merely because it appears on a benchmark leaderboard. For consumer PCs, independent compatible model replicas and whole-request routing are the default. Cross-node tensor/pipeline parallelism or KV transfer is a separate low-latency-fabric experiment, not an assumption.

### 5.7 Repository and context intelligence

- exact-ID/path/symbol lookup before semantic retrieval;
- Tree-sitter incremental structure and SCIP/native compiler definitions/references from the canonical RepoIntel producer;
- multi-scale repository graph, call graph, dependency graph and impact analysis;
- hybrid FTS/BM25/entity/graph/vector retrieval with paired ablations;
- hierarchical chunking and parent-child retrieval;
- late chunking, multi-vector indexing and reranking;
- query-aware extractive compression and bounded context packing;
- source-linked task capsules and previous-failure recall;
- temporal indexes across commits, messages, tasks and decisions;
- cache/reuse test discovery, build layers, index generations and embeddings by hash;
- selective re-indexing and invalidation on changed symbols/dependencies;
- retrieval recall/precision/cost measurements on a fixed corpus.

Miniature consumes the single canonical RepoIntel graph; it must not fork a second parser/indexer graph.

### 5.8 Evaluation dimensions

Every experiment records at least:

- task-specific correctness and acceptance;
- pass@1/pass@k where meaningful, solve rate and regression rate;
- compile/build/type/security/test verdicts;
- hallucinated or unsupported claim rate and source-grounding coverage;
- human correction/rework and time to accepted result;
- input/output/cached tokens and wasted duplicate work;
- queue wait, time to first token, inter-token latency, p50/p95 task duration and throughput;
- peak host RAM, VRAM/HBM, KV-cache size, storage IOPS and network bytes;
- GPU/CPU energy or power where exposed, and thermal/throttle events;
- total provider/GPU/energy/storage/network cost per accepted task;
- failure, retry, cancellation, checkpoint and recovery rates;
- calibration and confidence interval across repeated runs.

Use an ALEM-style view—Accuracy, Latency, Energy and Memory—alongside accepted task goodput and cost. Raw tokens/second is a diagnostic metric, not the optimization objective.

## 6. Experiment receipt and promotion protocol

Every experiment must be reproducible and independently reviewable. The experiment record should include:

- experiment ID, hypothesis, owner, task IDs and source/decision references;
- exact model/provider/checkpoint/revision, tokenizer, prompt/renderer, adapter and licence;
- dataset and split hashes, source lineage, consent IDs and exclusions;
- runtime/container/driver/compiler/kernel/backend SHAs and full hardware fingerprint;
- all changed knobs, baseline configuration, random seed and repetitions;
- task budget, wall time, model/tool calls, tokens, cost and resource reservations;
- raw metric artifacts and aggregate statistics;
- deterministic tests, independent evaluator receipt, limitations and negative results;
- verdict: PROMOTE, REPEAT, REJECT, BLOCKED or INCONCLUSIVE;
- reviewer and concise rationale.

Experiment discipline:

1. Freeze a baseline and holdout set before changing the system.
2. Change one primary variable at a time; use factorial or interaction tests only after individual effects are understood.
3. Run paired baseline/candidate trials on the same task set, hardware class and budget.
4. Repeat enough times to estimate variance; report confidence intervals and failures, not only the best run.
5. Reject quality regressions hidden by faster token throughput.
6. Promote only a reproducible Pareto improvement or a deliberate, documented trade-off approved by the owner.
7. Keep rejected/failed experiment receipts so agents do not repeat them blindly.
8. Roll out behind a feature flag/canary and keep an immediate rollback route.
9. Never auto-change production model, data-use policy, provider, spend or user resource caps solely from an LLM recommendation.

## 7. Participation, experimental models and commercial terms

A single contributor agreement/settings page may explain how the platform works and show one plain-language summary. It must not hide many independent uses inside one blanket "accept". Each optional purpose requires its own visible state, scope, policy version and revocable receipt:

- route my requests to named experimental models/providers;
- use selected text/code/output to evaluate model quality;
- use selected text/code/output to train or distil our models;
- contribute CPU/GPU/NPU/host RAM/RAM bandwidth;
- contribute SSD/NVMe cache/storage;
- contribute declared network bandwidth to named first-party destinations;
- capture selected screen/tab/audio/video sources;
- share/publish selected artifacts or datasets with other users.

All optional uses default OFF. Refusing model training must not prevent use of an experimental model. Refusing hardware contribution must not block the core app. Experimental inference consent is not training consent; audio capture is not screen capture; RAM contribution is not network-egress consent.

Where a supported provider offers a connected-plan/OAuth flow, use only its official integration and the authenticated user's own permitted requests. Do not scrape consumer AI websites, reuse session cookies, pool/transfer one person's subscription or token allowance to another user, rotate accounts or bypass provider limits. A user's manual ChatGPT/Gemini/Grok work is not automatically captured into our library; import only through an explicitly selected official connector, user-supplied export or direct user action.

Commercialisation must be explicit: disclose which resource/data is contributed, where it is used, how metering is verified, compensation/credits and fees, expiry, withdrawal, deletion limits, dispute process and whether the contribution can benefit a paid product. Obtain EU/Latvia privacy, consumer, employment, intellectual-property, tax and network-abuse review before enabling commercial training, revenue share or residential egress. This document is an engineering contract, not legal advice or a launch-ready contract.

## 8. Cheapest reliable way to record data and create machine-readable memory

Reuse the existing DATA_CAPTURE_AND_LOW_COST_STORAGE and CHUNKED_INGESTION contracts:

1. Preserve an authorized original once as immutable bytes with SHA-256, byte length, source ID, timestamp, locale, owner/tenant ACL and purpose/consent ID.
2. Append operational events as typed JSONL/EventEnvelope records; do not ask an LLM to narrate telemetry.
3. Store large media/binary objects in private content-addressed object storage; Git receives schemas and sanitized projections only.
4. Parse text, HTML, JSON, chat exports, code, PDF/Office tables and logs deterministically before calling a model.
5. Use JSONL for append-only event streams and small interchange; use Parquet/Arrow for analytical telemetry and batch experiments; compress archives with a supported lossless codec such as Zstandard.
6. For code, retain exact Git blobs/commit SHAs and index symbols/tests through canonical RepoIntel.
7. For audio/video, keep the original compressed source and derive timestamped transcript, diarisation, scene boundaries and sparse frames only when authorised and needed.
8. Keep original-language text immutable; English translation, summaries, embeddings, tags and latent features are separately versioned derivatives.
9. Generate embeddings only for selected chunks when a same-corpus benchmark justifies their storage and compute cost.
10. Keep training eligibility distinct from retrieval eligibility; a source can be searchable for its owner but excluded from model training.
11. Maintain per-source coverage, parser errors and attachment omissions. A partial export must never become "all history".
12. Preserve deletion/withdrawal lineage to derived chunks, embeddings, cache replicas and future training manifests. Explain when an already-trained checkpoint cannot be reliably unlearned without rebuilding.

Never persist hidden chain-of-thought. Persist user messages, authorized transcripts, factual observations, tool receipts, source-grounded summaries, hypotheses, code artifacts, benchmark metrics and concise reviewed decisions.

## 9. Required mission task mapping

The manifest tasks are the executable backlog; this document does not create a parallel scheduler:

- **W2-10** — mine every successfully imported authorised conversation/source occurrence and map requested/saved/deferred functions and ideas to exact repo evidence; keep incomplete history PARTIAL/UNKNOWN.
- **W2-15** — complexity-aware swarm, parallel hypotheses, role assignment, evidence aggregation and shared Agent Floor view.
- **W4-08** — existing continuous inference optimisation loop; evaluate serving, memory, batching, routing, kernel and token-efficiency variants.
- **W5-02** — existing all-format authorized ingestion and machine-readable derivatives.
- **W6-04 / W1-15** — single contributor settings surface over purpose-specific consent receipts.
- **W6-06** — rights, training/evaluation eligibility, provenance and withdrawal.
- **W6-07 / W6-08** — paired node telemetry, capability registry and capacity-aware resource admission.
- **W6-13** — offline distillation, post-training, latent program/reasoning and student-model experiment factory.
- **W6-14** — thermal, power and acoustic-comfort-aware dynamic resource governor.

## 10. Research anchors checked 2026-12-04

These are starting points for the experiment registry. Pin exact versions/commits and re-check compatibility before implementation:

- NVIDIA NVML: https://developer.nvidia.com/management-library-nvml
- AMD SMI CLI and metrics: https://rocm.docs.amd.com/projects/amdsmi/en/latest/how-to/amdsmi-cli-tool.html
- AMD SMI Python API: https://rocm.docs.amd.com/projects/amdsmi/en/latest/reference/amdsmi-py-api.html
- vLLM supported serving features: https://docs.vllm.ai/en/latest/
- NVIDIA Dynamo disaggregated serving: https://docs.nvidia.com/dynamo/latest/user-guides/disaggregated-serving
- I/O for LLM inference: a survey of storage and memory bottlenecks (2026): https://link.springer.com/article/10.1007/s10462-026-11651-1
- On-device large language models: a survey of model compression and system optimization (2026): https://link.springer.com/article/10.1007/s10462-026-11538-1
- Searching Latent Program Spaces (NeurIPS 2025): https://proceedings.neurips.cc/paper_files/paper/2025/hash/95738b4062a7fed00bb9db468475ae53-Abstract-Conference.html
- Latent Recurrent Thoughts (EMNLP 2026 Findings): https://aclanthology.org/2026.findings-emnlp.578/
- Combining On-Policy Optimization and Distillation for Long-Context Reasoning (2026): https://arxiv.org/abs/2605.12227
- OpenAI Sign in with ChatGPT terms: https://openai.com/policies/sign-in-with-chatgpt-terms/revisions/2026-11-04/



## 11. Platform self-optimization council

W2-20 formalizes the observer's continuous improvement loop: canonical resource-friction events → root-cause hypotheses → matched experiments → independent evaluator → single-writer integration. It covers scheduler, worker placement, storage, WAL/backups, retrieval, model memory, inference routes, egress, formats, workspace and sandbox transformations. It must compare accepted goodput, quality, cost and failure rate, not optimize raw tokens/sec in isolation. Agents may author a proposal and a sandbox patch, but cannot approve their own changes, raise authority/budgets, change data purpose or modify production access policies without owner approval.

Unknown formats remain preserved in the W5-04 registry; new adapters are benchmarked and security-tested before broad ingestion.
