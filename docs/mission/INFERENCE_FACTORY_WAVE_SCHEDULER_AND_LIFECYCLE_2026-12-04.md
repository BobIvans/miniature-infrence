# Inference Factory Wave Scheduler, GPU Lifecycle and Throughput Policy

**Version:** 1.0.0  
**Date:** 2026-12-04  
**Owner:** Miniature control plane / inference admission  
**Related mission:** COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md  
**Related launch:** PARALLEL_LAUNCH_PLAN_2026-12-04.md  
**Current active hardware campaign:** one physical MI300X (gfx942), existing $100 AMD Developer Cloud credit scope, no launch/spend without owner approval.

## 1. Executive policy

The browser Control Center is the operator surface and live observability client. The canonical Miniature control plane owns task admission, wave planning, worker leases, run state, inference admission, budgets, GPU lifecycle policy and independent evaluation.

Use event-driven orchestration, not continuous model polling.

- UI updates immediately from task/worker/runtime events.
- Deterministic schedulers react to ready tasks, released leases, failures, resource availability and budget changes.
- LLM planning is invoked only at meaningful decision boundaries: new goal, completed wave, changed dependency, unresolved blocker, changed architecture evidence, budget escalation or explicit user request.
- GPU instances are not kept alive to serve a mostly empty queue.
- A task backlog can contain millions of logical tasks, but only ready, dependency-satisfied and budget-admitted work enters an execution wave.
- Optimize for verified accepted work per dollar and per GPU-second, not maximum logical agent count or raw output tokens alone.

## 2. How often should the Control Center coordinate?

These are initial configuration defaults to validate with load tests, not hard protocol guarantees.

| Loop / channel | Initial cadence | What it does | Model call? |
|---|---:|---|---|
| UI state | push on every event over SSE/WebSocket | Agent cards, task status, selected screen, trace and budget update | No |
| Safety / permission / budget enforcement | every tool boundary and every state mutation; out-of-band halt immediately | Reject revoked, stale, over-budget or out-of-scope actions | No |
| Task scheduler | event-triggered; fallback wake every 1–2 seconds while work is pending | Admit ready tasks, release leases, schedule retries and evaluate backpressure | No |
| Inference admission | event-triggered for each request; refresh queue/health every 1–2 seconds under load | Reserve decode slots, KV/HBM headroom, batch budget and cancellation capacity | No |
| GPU/node telemetry | every 2–5 seconds while serving; 15–30 seconds when idle | Utilization, HBM, RAM, temperatures, queue depth, latency and faults | No |
| Cloud instance reconciliation | every 30–60 seconds and on provider lifecycle events | Detect actual SKU, billing state, instance drift and teardown completion | No |
| Strategy / wave planner | on goal change, wave boundary, material blocker, repeated failure, resource/quality shift or explicit request | Propose the next highest-value work packages | Yes, only when needed |
| Project summary | after a wave and optionally daily | Summarize progress, blockers, cost and next recommended wave | Optional, not a control dependency |

Do not call the strongest model every second to ask what the scheduler should do. The deterministic control plane already knows task state, quotas, lease state, file conflicts, policy and actual resource limits. A model proposes strategy; deterministic admission decides whether a proposal may run.

Use one event stream and read projections in the UI. Do not have every agent poll every other agent or repeatedly request the full repository state.

## 3. Wave steering: one mission, bounded waves

The Coordinator should maintain one versioned GoalContract and a dependency graph of work. Each wave is a set of independently admissible tasks, not a burst of unbounded recursive agents.

### Wave 0 — Truth and owner map

- Read current HEAD and open PR state for all three repositories.
- Audit canonical component owners, exact commits, tests, capability flags and real-vs-mock evidence.
- Build a function/capability inventory and dependency graph.
- Mark every function and package PLANNED, IMPLEMENTED, TESTED, VERIFIED, SIMULATED, BLOCKED, UNKNOWN or NOT_IMPLEMENTED.
- Find duplicates by semantic identity, but preserve function versions and provenance.
- No GPU instance is required.

**Exit:** current owner map and dependency DAG; no duplicate scheduler, event store, Library or RepoIntel graph proposed.

### Wave 1 — Durable history and context recovery

- Import source archives in bounded, restartable batches.
- Preserve immutable originals, source IDs, message IDs, order and account provenance.
- Build English normalized topic/idea records while preserving original-language text.
- Deduplicate derived ideas using links/aliases, never by deleting source occurrences.
- Compile context packs by exact source IDs, topic IDs and repository SHAs.
- Prove re-import idempotency, interruption recovery, hash verification and coverage reporting.

**Exit:** retrieve a message by ID, retrieve a topic with all source links, stop/restart import and resume from a verified checkpoint.

### Wave 2 — Real command-center vertical slice

- One browser app subscribes to the canonical runtime API/event stream.
- One actual worker session appears in the UI.
- Clicking an agent shows its task, tools, event stream, terminal output, permitted workspace frames, diff, tests and budget.
- Pause, redirect, approve/deny and STOP work against the real worker lease.
- Select one repository function and create a SHA-bound Task Contract.
- Worker returns a real isolated patch; independent evaluator checks it.

**Exit:** end-to-end task survives runtime restart and has a replayable event/artifact trail. Do not begin large-scale fan-out before this passes.

### Wave 3 — Inference platform qualification

- Start with one physical MI300X only under the current approved credit/budget envelope.
- Verify device fingerprint, ROCm, container digest, runtime build, model revision and weight hashes.
- Smoke-test a compatible control model before the target.
- Test Inkling 2 Mini as the first small-model candidate on MI300X; do not mark it supported until the exact gfx942 launch and real workload pass.
- Benchmark prefill/decode, context lengths, batching, caching, active decode streams, queueing and failure recovery.
- Record committed output, code-output, reasoning-output, input, cache-hit, prefill and rejected speculative tokens separately.

**Exit:** reproducible model-serving profile and a matched benchmark receipt; otherwise preserve BLOCKED/EXPERIMENTAL.

### Wave 4 — Parallel agent scaling

- Start with 3–5 focused implementation workers, one coordinator and one independent evaluator.
- Expand toward 4–8 workers only after isolated worktrees, unique leases, non-overlapping ownership and stable evaluator/integration throughput are demonstrated.
- Test concurrent model generation separately from logical agent session count.
- Run concurrency sweeps at 1, 2, 4, 8, 16, 32 and 64 active decode streams where memory/runtime permits.
- Compare solo vs swarm using the same tasks, repository SHA, budgets and acceptance criteria.
- Increase fan-out only when accepted-task goodput improves without unacceptable latency, regressions or budget overrun.

**Exit:** demonstrate at least two genuinely overlapping workers and an independently evaluated improvement over the single-worker baseline.

### Wave 5 — Domain expansion and continuous improvement

- Route selected Studious Pancake functions/tasks through the same command center using exact-SHA RepoIntel capsules.
- Expand research/flashloan function coverage without granting wallet signing, sending, borrowing, live trading or deployment authority.
- Improve context compression, retrieval, model routing, caches and kernels by matched ablation.
- Promote a reusable skill only after repeated task-class evidence and independent evaluation.
- Archive or make optional components DORMANT only after dependency checks; never delete active functions or evidence because they look semantically similar.

## 4. How the Control Center should steer every function

Maintain a function/capability record with:

- function_id, repository, commit SHA, file path, qualified symbol and signature;
- canonical owner and role;
- purpose, inputs/outputs and typed contract;
- callers, callees, dependencies and related tests;
- task IDs, PRs, run IDs and evidence receipts;
- lifecycle state and implementation/evaluation status;
- usage count and last-used time (unknown if not measured);
- failure, latency, resource and accepted-result data;
- duplicates/aliases with explicit relation type;
- next suggested task, prerequisites, estimate and acceptance commands.

For each function, the Coordinator selects one of:

1. REUSE — already qualifies for the task.
2. VERIFY — code exists but evidence or current wiring is missing.
3. REPAIR — known failure or regression.
4. IMPLEMENT — capability is missing.
5. OPTIMIZE — matched measurement identifies a bottleneck.
6. CONNECT — function exists but is not wired into the composition root/UI/runtime.
7. DORMANT — optional and unused in its applicable task classes; keep version and restore path.
8. DEFER — dependency, evidence, budget or permission is missing.

Priority score should be an explainable deterministic projection of goal impact, blocker leverage, urgency, probability of acceptance, estimated cost/time, file-conflict risk and dependency readiness. LLM relevance/risk estimates may be inputs, but cannot override deterministic budget, permission, ownership or test gates.

No silent delete. A function used by a runtime, another function, a task, skill, artifact or receipt remains addressable. Similar names do not prove duplicate implementation.

## 5. Agent-scale scheduling

Keep these quantities separate:

- logical agents/sessions admitted;
- active workers executing CPU/browser/tools;
- model requests queued;
- active model generations / decode streams;
- evaluator slots;
- integration-writer slots;
- GPU replicas and physical accelerators.

A worker waiting for tests or an HTTP response is a logical live session, but not an active decode stream. Do not reserve a whole GPU generation slot for an agent that is waiting for tools.

Use bounded queues, lease/heartbeat/fencing, per-role concurrency and per-provider token/rate limits. Reserve capacity for tests, review, recovery and the coordinator. Cancel stale duplicate tasks and release leases immediately.

Initial wave admission:
- one accountable owner per task;
- isolated worktree per implementation worker;
- no overlapping canonical-file writers;
- exact base SHA;
- declared path/symbol scope;
- acceptance commands and independent evaluator;
- per-task input/output tokens, wall time, GPU time and cost ceiling;
- inherited root/epic budget and stop condition.

Never create millions of running agents from a million-task backlog. Generate tasks lazily from the roadmap, group repeated work into parameterized task templates and dispatch only ready work.

## 6. Token, context and data efficiency

### Retrieval before prompting

1. Exact IDs, repo SHA, function IDs and task dependencies first.
2. Deterministic metadata filters and SQLite FTS/BM25 next.
3. Repo graph neighbors and prior task/evaluation receipts next.
4. Optional embeddings/semantic ranking for uncertain matches.
5. Strong-model synthesis only for the small retrieved evidence set.

Never send full repositories, every conversation, all logs or the entire backlog to every agent.

### Keep stores separate

- Original raw source blobs: immutable, content-addressed and encrypted when private.
- Message/topic/idea metadata: indexed and provenance-linked.
- Repository source: remains in Git and canonical RepoIntel owners.
- Task/decision/run ledger: Miniature's single authoritative execution record.
- Screen/video/audio artifacts: object storage with access policy and source/run IDs.
- Embeddings and summaries: rebuildable projections, never the canonical original.
- Prompt/KV working state: ephemeral, cache-aware and never the only durable record.

Use compressed cold storage, bounded hot caches, incremental ingestion, stable prompt prefixes and exact cache identity. Store large artifacts once and pass references/hashes rather than copying text through agents. Keep full raw payload capture opt-in and redact secrets before derived indexing.

### Metrics

Per source/import:
- bytes read, stored, compressed and deduplicated;
- rows/messages seen, imported, rejected and missing;
- parser/transcript coverage and exact omission count;
- import bytes/sec and resume/checkpoint time;
- retained bytes and quota projection.

Per model/run:
- input, cached-input, prefill, committed output, code output and reasoning output;
- rejected draft tokens reported separately;
- TTFT, TPOT/ITL and p50/p90/p95/p99;
- active decode streams and queued requests;
- GPU HBM/host RAM/PCIe traffic and utilization;
- tool calls, retry count, accepted tasks and regressions;
- cost or UNPRICED.

Promote a context/memory/optimizer change only if matched tasks show lower cost/time per accepted result without violating retrieval fidelity, code quality, security or cache behavior.

## 7. Model routing policy — Inkling 2 Mini first, Pro only when justified

### Local candidate: Inkling 2 Mini

Upstream model facts as checked on 2026-12-04:
- released 2026-11-20;
- Apache-2.0;
- one checkpoint around 20 GB in mixed NVFP4/MXFP8;
- 26.4B total parameters, 3.4B active, 5.4B effective active parameter-equivalents per token due to looping;
- multimodal text/image input, text output, up to 1M context;
- upstream lists Hugging Face, SGLang, vLLM, TokenSpeed and other frameworks; other GPU platforms are possible with 32 GB+ VRAM recommended.

Use it first for:
- context triage and bounded extraction;
- ordinary coding tasks;
- tool-use workers;
- local research synthesis;
- low-cost concurrent sessions.

Do not use it as the sole authority for high-stakes architecture constraints, security policy or financial decisions. The upstream report shows it can trail larger models on multi-turn chat with many constraints and on harder reasoning tasks. Enforce constraints through deterministic contracts and independent evaluators, not through model prompting alone.

### Strong model escalation

Use a configurable provider/model registry and route to a strong model only for:
- architecture conflicts;
- repeated evaluator failures;
- cross-repository owner or interface changes;
- security findings and high-risk reviews;
- multi-step strategy synthesis;
- unresolved evidence conflicts.

DeepSeek official API currently lists:
- deepseek-flash → DeepSeek-V4.1-Flash-1017;
- deepseek-v4-pro → DeepSeek-V4-Pro-0813;
- 1M context, up to 384K maximum output;
- off-peak per 1M tokens: Flash $0.15 input cache-miss / $0.003 input cache-hit / $0.60 output; Pro $0.66 / $0.022 / $1.98;
- peak rates double in the published UTC windows.

At those current published output rates, 30M output tokens would be $18 on Flash or $59.40 on Pro off-peak, before input and other costs. This is API pricing, not an estimate of GPU rental or local Inkling cost. Re-check the live provider rate card and account quota at execution time. Never assume a "Pro" API route is free or has unlimited quota.

Keep the default route cheap/local, and spend premium inference on a narrow question/task packet with exact evidence. Strong models propose; deterministic policy admits; independent evaluation accepts.

## 8. Output-rate targets and qualification

| Goal | Required committed output TPS | Status |
|---:|---:|---|
| 30M tokens/hour | 8,333.33 | USER TARGET — UNMEASURED |
| 60M tokens/hour | 16,666.67 | USER STRETCH TARGET — UNMEASURED |
| 100M tokens/hour | 27,777.78 | FUTURE EXPERIMENT — UNMEASURED |
| 300M code-output tokens/hour | 83,333.33 | EXISTING RESEARCH PACKAGE — UNQUALIFIED |
| 500M total output tokens/hour | 138,888.89 | EXISTING RESEARCH NORTH STAR — UNQUALIFIED |

Never conflate:
- aggregate coding-token allowance;
- output tokens/hour;
- code-output tokens/hour;
- reasoning-output tokens/hour;
- total input+output throughput;
- accepted coding patches/tasks/hour.

The existing 300M_TOKEN_BUDGET_PLAYBOOK.md describes an aggregate budget envelope. It is not proof of billions of granted tokens, a context window or a generation-rate guarantee. Actual service quota/entitlement must be read from the account/provider. Until verified, record the available token allowance as UNKNOWN.

For Inkling 2 Mini on MI300X:
1. verify model card revision/license/checkpoint SHA;
2. pin vLLM/SGLang version, ROCm, PyTorch and container;
3. prove model load, tool-calling correctness and stable generation;
4. run warmup, one stream then 2/4/8/16/32/64 stream sweeps;
5. separate prefill and decode, cache-hit and cache-miss, short and long context;
6. measure sustained output and quality on the same coding corpus;
7. publish raw artifacts and a reproducible receipt.

If exact 30M/hour cannot be reached without quality loss, report achieved output TPS and bottleneck. Do not increase concurrent agents just to inflate a peak benchmark.

## 9. GPU instance lifecycle and no-waste policy

### Required durable/ephemeral split

Before instance launch, identify:
- exact provider, SKU, GPU count, region and quoted hourly rate;
- credit balance, expiry and any payment method;
- persistent volume, snapshots, object storage, egress and backup costs;
- model/checkpoint cache location and checksum;
- data that must survive termination;
- maximum runtime/spend and authorized teardown method.

Keep canonical source archives, task/decision ledger, model manifests, container digests, code, test receipts, run receipts and final artifacts outside ephemeral VM storage. Use a separate durable storage/object-store owner if approved and encrypted.

### Lifecycle state machine

ABSENT → PROVISION_REQUESTED → OWNER_APPROVED → PROVISIONING → HEALTH_CHECK → READY → SERVING → DRAINING → ARTIFACTS_FLUSHED → DESTROY_REQUESTED → DESTROYED

Exception states: PROVISION_FAILED, UNHEALTHY, BUDGET_STOP, DESTROY_PENDING, DESTROY_UNCONFIRMED.

### Auto-idle teardown proposal

Default configuration proposal:
- while active: monitor queue, leases, model load, budget and health;
- if no admitted/queued GPU work and no active lease for 5 minutes, mark node IDLE_CANDIDATE;
- if the queue remains empty for another 5 minutes, do not immediately destroy if evaluation/recovery artifacts are pending;
- checkpoint and flush logs, receipts, object hashes and any required durable data;
- verify artifacts from durable storage;
- destroy the instance, not merely power it off;
- reconcile provider state until DESTROYED is confirmed;
- alert the operator if destroy cannot be confirmed.

Idle grace is configurable and must be matched to real cold-start/model-load costs. A preauthorized policy may allow automatic teardown. A new paid instance, increased GPU count, changed region/SKU or spend beyond the approved cap requires fresh owner authorization. No automatic provisioning merely because agents want more capacity.

AMD Developer Cloud public guidance states that a powered-off GPU VM may still incur charges until destroyed, and that data access can be lost when complimentary credit expires or is exhausted. Therefore never use "power off" as the billing-stop action. Confirm provider-specific terms again before each campaign.

## 10. Spend and budget governance

- Current active Miniature scope is one physical MI300X under the documented $100 credit campaign; it is not an approval to use two GPUs or pay-as-you-go.
- Third-party GPU aggregators show variable MI300X offers, including occasional ~$1.99/GPU-hour listings. These are not an AMD guaranteed rate, do not prove availability or SLA, and exclude possible storage/network charges.
- Two separately rented single-GPU instances do not automatically provide one coherent 384 GB memory pool. Multi-GPU execution requires supported topology, interconnect and a qualified distributed serving profile.
- No paid instance launch, scale-up, provider API spend or model download without a preauthorized budget envelope and owner approval.
- The budget governor reserves resources for independent evaluation, integration and recovery. A suggested 10% reserve is already in the existing budget playbook; tune from actual campaign evidence.
- At budget exhaustion or a hard stop, stop new dispatch immediately, cancel or checkpoint running work and preserve artifacts.

## 11. Acceptance tests for the wave and resource controller

1. UI updates from an event without polling an LLM.
2. One ready task starts only after dependencies, lease and budget are verified.
3. A million-record backlog does not create a million workers.
4. Duplicate/overlapping work is deduplicated or serialized.
5. A task waiting on browser/CI is not counted as an active decode stream.
6. Strong-model calls occur only at configured escalation/milestone boundaries.
7. GPU metrics show actual provider/node data or UNKNOWN, never fabricated values.
8. No new instance can start without the required grant.
9. Idle teardown flushes and re-hashes artifacts before destruction.
10. A powered-off-but-billable VM is not treated as cost-stopped.
11. Destroy is confirmed by provider reconciliation; failure remains DESTROY_PENDING.
12. Token budget counters distinguish aggregate allowance, input, cache, output, code and reasoning.
13. 30M/hour is marked UNMEASURED until exact single-node, sustained evidence supports it.
14. Two-worker overlapping execution is demonstrated before advertising parallel swarm.
15. Promotion of a larger wave requires higher accepted-task goodput, not just higher raw output TPS.

## 12. Sources checked 2026-12-04

- Thinking Machines Lab, Inkling 2 Mini release (2026-11-20): https://thinkingmachines.ai/news/inkling-2-mini/
- Inkling 2 Mini model card: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- DeepSeek official model/pricing page: https://api-docs.deepseek.com/quick_start/pricing/
- AMD Developer Cloud and billing FAQ: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- Existing Miniature active scope: docs/roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md
- Existing Miniature benchmark contract: docs/benchmarking/BENCHMARK_CONTRACT.md
- Existing Miniature model/runtime task: docs/roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md

External prices, model support, account quotas, available SKUs and hardware compatibility must be re-verified at execution time.
