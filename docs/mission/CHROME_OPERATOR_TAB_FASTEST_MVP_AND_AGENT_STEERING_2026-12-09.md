# Chrome Operator Tab — Fastest MI300X + Agent Control MVP

**Date:** 2026-12-09  
**Parent:** Miniature PR #94 — CC-MASTER-2026-12-04  
**Code implementation candidates:** PR #88 (Krypton Control Center / Laya Desk on main-based branch); PR #19 (MI300X benchmark and AMD SMI); PR #89 (bounded coding-loop source candidate, stacked on #87).  
**Decision:** do not create another competing web app, scheduler, EventStore, GPU controller or benchmark harness. Extend the existing Krypton Control Center and its typed backend contracts.

## 1. Executive decision: one existing tab, one real control path

The fastest path is to turn the existing **Krypton Control Center → Compute / Inference** view into the first useful Chrome Operator Tab, while connecting its **Coding Swarm**, **Trace / Evidence** and mission controls to the same canonical task/event system.

Start from the existing code candidate in PR #88:
- `tools/laya_desk/krypton.html`
- `tools/laya_desk/krypton.js`
- `tools/laya_desk/krypton.css`
- `src/inference_factory/laya/desk.py`

These files already provide the browser shell, tab navigation, same-origin API calls, task list and function catalogue. PR #87 contains the same Krypton UI source files on an older stacked branch; PR #89 adds an autonomous coding-loop source candidate on top of #87. Do not have separate agents independently rewrite those same files. M1-000 must pin the selected code base and path claims before integration.

PR #94 remains the parent mission/manifest. PR #88 is the current code integration candidate for the existing Control Center surface. PR #19 remains the benchmark/AMD SMI code owner. Keep code ownership in those existing PRs unless an audit proves a new focused PR is strictly necessary.

## 2. Current implementation truth — what exists and what is missing

The current PR #88 Laya Desk handler already has:
- GET /api/state, /api/functions and /api/tasks;
- same-origin checks for POST requests;
- POST routes for Laya draft, validate and submit, plus media import/translation;
- a loopback-only HTTP server and a restrictive same-origin Content Security Policy;
- an existing EventStore and AgentScheduler integration.

The submit route returns QUEUED_NOT_EXECUTED and explicitly says no worker/GPU was started. The current Compute / Inference view explicitly says output tokens/sec and GPU memory/bandwidth are not measured and that there is no device telemetry adapter. The browser JavaScript currently refreshes state/functions/tasks by ordinary GET requests; it does not yet consume a durable live event stream.

Therefore the first vertical slice must add real event/agent/GPU/benchmark adapters. Do not relabel the existing task queue as an active swarm or the existing local inference URL as an attested MI300X.

## 3. Minimal operator experience

Keep the existing single-page Krypton UI and add the following working surfaces before spending time on a full IDE/workbench redesign.

### A. Top status bar

Display:
- control-plane connection and authentication state;
- MI300X Node Agent connection, last heartbeat and sensor freshness;
- exact physical GPU identity (UUID + PCI BDF/socket), gfx target, driver and ROCm version;
- current accelerator/memory partition profile and visible logical partitions, or UNKNOWN;
- serving model/checkpoint/runtime identity and profile;
- active physical-GPU lease owner and expiry;
- STOP state and any blocked launch/preflight reason.

### B. Coding Swarm / Agent actions

Show actual agent processes/sessions derived from canonical EventStore events and host supervisor observations:
- agent/session ID, worker type, model/harness route, current TaskSpec/Aim, repository SHA and worktree;
- QUEUED / STARTING / RUNNING / WAITING_FOR_APPROVAL / STALE / STOPPING / STOPPED / FAILED / COMPLETED;
- last heartbeat, current step, current tool/action, budget use and last artifact/evaluation;
- task dependencies, path/interface lease and fencing generation.

Expose only typed actions: create/queue TaskSpec, set task priority, pause admission, resume admission, cancel a task, stop a mission, request checkpoint, handoff/retry a failed task, inspect logs/artifacts and submit an Aim change proposal. Distinguish a logical agent record from an observed live process. Never display a task row as a live agent without heartbeat/process evidence.

### C. Compute / MI300X controls

Show:
- physical MI300X health and SPX/DPX/CPX topology;
- physical-card power/thermal/PCIe constraints and child partition metrics separately;
- HBM used/free, GFX/UMC activity, clocks, temperatures, throttling and sensor age where AMD SMI supports them;
- serving engine health, model identity, process identity, queue depth, active sequences, max sequences, batch-token profile, KV occupancy and OOMs;
- current GPU lease and benchmark lock.

Typed commands only:
- PREFLIGHT / COLLECT_GPU_SNAPSHOT;
- START_BENCHMARK_SMOKE (requires a valid approval/budget receipt and physical-GPU lease);
- DRAIN_ENGINE / STOP_JOB / REAP_PROCESS_TREE;
- PAUSE_MISSION / RESUME_MISSION / STOP_MISSION.

No raw shell command, arbitrary executable/argv, BIOS/clock/voltage/overclock, GPU reset, driver reload, partition-mode mutation or remote root access is exposed in the browser.

### D. Benchmark / optimization observer

Display separate time series and summary cards:
- delivered coding-task output tokens/s (primary target counter);
- all-workload generated output tokens/s;
- accepted/committed output tokens/s;
- uncached prefill tokens/s;
- cache-served logical input tokens and cache-hit rate;
- mixed processed tokens/s (diagnostic only);
- code-artifact tokens and accepted coding goodput;
- TTFT, TPOT/ITL, p50/p95 latency, queue wait and failure/cancel/retry rate;
- GPU/host HBM, CPU/tokenizer/scheduler, power/thermal and memory pressure;
- exact model/runtime/config hashes, workload mix, concurrency, sample timestamp and evidence source.

The one-second trace is an EARLY_SIGNAL chart. It is not a promotion or qualification verdict. If the engine cannot produce trustworthy in-window monotonic counters/token events, show UNSUPPORTED/INCONCLUSIVE; never estimate token counts from SSE chunk count. The existing PR #19 completion/drain benchmark remains the longer qualification path.

### E. Optimization candidate board

Every candidate has a typed record:
- hypothesis and suspected bottleneck;
- exact model/runtime/hardware/config identity;
- code/profile patch and owner;
- expected effect and uncertainty;
- matched baseline and experiment manifest;
- correctness/quality result, latency, throughput, memory, cost and energy evidence;
- PASS / FAIL / INCONCLUSIVE / BLOCKED / NOT_RUN;
- promotion and rollback state.

Agents may propose candidates. The deterministic benchmark coordinator measures them. M1-008 or the configured independent evaluator judges correctness/quality. The proposing agent may not approve its own optimization.

## 4. Architecture and API contract

The browser is never connected directly to AMD SMI, ROCm, GPU process control or a privileged GPU host socket.

Required topology:

Chrome Operator Tab → authenticated Miniature Control API → canonical Mission DAG / TaskSpec / EventStore / leases / Decision Inbox → outbound-authenticated MI300X Node Agent → AMD SMI + pinned inference server.

The Node Agent initiates an authenticated outbound channel to the Control API (or an approved private transport). Do not expose an unauthenticated GPU-control HTTP port on the public network. Local loopback Laya Desk may remain a development adapter; it is not the remote production trust boundary.

Minimum typed read API:
- GET /api/v1/operator/snapshot
- GET /api/v1/agents
- GET /api/v1/nodes/{node_id}/snapshot
- GET /api/v1/benchmarks/{run_id}
- GET /api/v1/events?cursor={durable_cursor} as Server-Sent Events with reconnect/replay

Minimum typed command API:
- POST /api/v1/missions/{mission_id}/commands
- POST /api/v1/tasks/{task_id}/commands
- POST /api/v1/nodes/{node_id}/actions

Each command includes actor, mission/task/node IDs, idempotency key, exact resource/lease generation, requested typed action, authorization receipt, budget profile, expiry and expected state/version. Reject stale fencing generations, stale approvals, duplicate commands and actions outside the granted capability.

The event stream is a projection of the existing canonical EventStore, not a second telemetry DB. Persist cursor, event identity, request/run/agent/node IDs, physical GPU identity, timestamp, source and payload schema version. Use the existing W1-11 snapshot/SSE and W1-17 inference observability owners.

## 5. Node Agent and AMD SMI

The MI300X Node Agent is installed on the actual GPU host and owns hardware observations/process lifecycle. It does not own mission/task state or human permission.

Use the version-pinned AMD SMI Python API. Collect device-wide GPU metrics from the primary partition where exposed, and partition-scoped XCP metrics for child partitions. Record physical socket/BDF identity and map every logical partition to that one physical GPU. Sensor fields unsupported by the driver/VM remain UNKNOWN with source and age; they are not zero.

Minimum node evidence:
- physical GPU socket/BDF, ASIC/product, UUID and gfx target;
- accelerator/memory partition mode and child partition IDs/UUIDs;
- GFX/UMC activity, HBM capacity/usage, clocks, temperatures, socket power and violation/throttle data where available;
- ROCm, driver, AMD SMI, OS, Python, vLLM/SGLang/ATOM build and container digest;
- model/checkpoint/tokenizer hashes and server process identity/start time;
- durable run/benchmark receipts and verified process-tree STOP.

The Node Agent accepts only allowlisted typed profiles/actions. It must not accept arbitrary shell text from the browser or a model. A STOP must propagate even when Chrome disconnects. The host supervisor must confirm process-tree reaping; a missing heartbeat is UNKNOWN, not STOPPED.

AMD references:
- https://rocmdocs.amd.com/projects/amdsmi/en/latest/conceptual/partition.html
- https://rocmdocs.amd.com/projects/amdsmi/en/latest/reference/amdsmi-py-api.html
- https://instinct.docs.amd.com/projects/amdgpu-docs/en/latest/gpu-partitioning/mi300x/overview.html

## 6. Aim steering after inference capacity is sufficient

The operator must be able to steer agents from "optimize the inference engine" to other declared product Aims without rebuilding the scheduler.

Implement a configurable Capacity Gate with:
- metric: delivered coding-task output tokens/s (never prefill/cache/mixed tokens);
- target: operator-configurable; 100M/hour corresponds to 27,777.78 output tokens/s;
- observation: one-second early-signal plus rolling 60-second windows;
- stability: default proposal condition is three consecutive 60-second windows at/above the selected threshold;
- quality gates: minimum evaluator pass rate, maximum regression/retry rate, maximum p95 latency and zero unresolved OOM/fatal errors, all explicitly configured per profile;
- formal qualification: a continuous 3,600-second window with exact source counters and a complete receipt.

When a stability condition is met, create a Decision Inbox proposal:
"Capacity target met for the configured windows. Reprioritize the swarm toward Aim X?"
The default is MANUAL_APPROVAL_ONLY. After approval, update the canonical Aim/Task DAG priorities and bounded queue shares; preserve active lease/fencing and an explicit inference reserve. Do not kill current tasks, alter hardware partition modes, raise budgets or enable paid providers automatically.

The UI must let the operator:
- inspect active and queued Aims;
- choose the next Aim and define its objective/acceptance;
- set an inference capacity floor and reserved share;
- preview the exact task DAG and resource allocation changes;
- approve or reject the reprioritization;
- inspect the resulting DecisionReceipt and rollback to the prior Aim.

## 7. Optimization MVP: what to implement before tuning

No flag or software optimization is guaranteed to increase Inkling 2 Mini output TPS on every ROCm/runtime revision. The reliable "works now" layer is measurement, control, reproducibility and quality-preserving scheduling. The following list is a starting matrix, not a promised speedup.

### Baseline / first profiles

1. Pin exact model, checkpoint, tokenizer/template, serving fork/full commit, ROCm/driver/PyTorch/container and physical GPU. Warm the model and graph capture before each measured run.
2. Keep one model server with its native continuous-batching scheduler as the first baseline. Multiple coding agents submit requests to a bounded shared inference queue; do not duplicate full model weights per agent.
3. Measure concurrency and max batched-token budget independently (start from the exact published profile only after its complete pins are reproduced; then sweep a model-specific matrix).
4. Keep identical prompt prefixes byte/token exact. A/B prefix caching with warm, cold and changed-prefix controls. It can save repeated prefill; it does not magically accelerate target-model decode.
5. Profile tokenizer, scheduler, CPU threads, queueing, cancellation and backpressure. Keep the GPU fed without admitting requests beyond measured HBM/KV and latency limits.
6. Run a matched A/B with AITER only when the exact MI300X/gfx942 serving fork, ROCm version and kernels support the model. Generic AITER support is not proof of Inkling support.
7. Test chunked prefill and graph capture as separate variables; retain only changes that improve the measured coding workload without harming output quality or tail latency.

### Conditional experiments — never default-on without exact evidence

- FP8 KV and Octave k3v3: exact Inkling attention dimensions/loop-cache semantics, supported kernels, memory and coding-quality checks.
- DSpark/speculative decoding: exact draft checkpoint/runtime acceptance, rejected-token waste and aggregate throughput at each concurrency.
- DPX/CPX replicas, multi-process packing, P/D disaggregation, ATOM/Mooncake/MORI-IO, DP/EP: exact runtime/connector/partition fit and total physical-card measurement. Partitions are not independent GPUs.
- LMCache/DRAM/NVMe: transfer, serialize/restore, bandwidth, eviction and CPU overhead measured against recompute.
- SGLang and alternate engines: exact Inkling Mini + gfx942 compatibility, not generic AMD support.
- Hyperloom: use as a research proposer/optimizer only after version-pinned compatibility and sandbox review; its published gains on other models are not Inkling results.

Hyperloom's current AMD matrix lists MI300X and ROCm 7.2.x with SGLang/vLLM, but this only qualifies the optimizer/framework environment, not this exact Inkling checkpoint:
https://rocm.docs.amd.com/projects/hyperloom/en/latest/compatibility.html

## 8. Fast implementation order and code ownership

1. **UI shell:** reuse PR #88 Krypton Control Center HTML/CSS/JS and the existing Compute / Inference view. Do not create a second React app, dashboard, task list or agent registry.
2. **Control API:** expose the existing Mission/EventStore/lease/supervisor state through authenticated typed snapshot, command and SSE adapters. The local-only Laya Desk endpoints remain local-dev only.
3. **Node Agent:** extend the existing W4-02 lifecycle owner with outbound authentication, AMD SMI health/snapshot, pinned profile start, stop/drain/reap and verified receipts.
4. **Live observer:** feed W1-11 event cursors and W1-17 inference usage projections into the tab; retain raw receipt drill-down.
5. **Aim steering:** implement the Capacity Gate and Decision Inbox proposal using the existing W2-12/W2-14/W2-20 owners; no parallel scheduler.
6. **Optimization board:** connect W4-08 and PR #19 experiment receipts. Agents can prepare offline candidates in parallel; physical GPU tests remain serialized by one physical-card lease.

### Definition of done for the first useful Chrome tab

- Chrome opens one authenticated Operator Tab and sees actual connection state, current mission, agent heartbeat/process evidence, task/lease, physical GPU attestation, model/runtime profile and STOP state.
- Operator can issue typed preflight, queue/priority, pause/resume/stop and bounded benchmark-smoke actions; API returns command IDs and the UI observes their terminal receipts.
- Agent and GPU events stream from the canonical EventStore with cursor replay after browser reload.
- GPU metrics show AMD SMI source, timestamp, physical identity and partition mapping; unsupported values stay UNKNOWN.
- Benchmark chart separates coding output, all output, prefill, cache-served input and accepted goodput.
- The one-second signal and 60-second windows are visible; formal 100M/hour acceptance still requires the 3,600-second receipt.
- Capacity Gate can propose a next Aim; an operator must approve before reprioritization.
- STOP/reap works if the Chrome tab disconnects.
- Fixture/simulation data is visibly labelled SIMULATED; no test claims the chip is connected when it is not.

**Safety defaults:** no unapproved spend/model download/GPU provisioning/deployment; no raw shell from browser; no auto partition changes; no auto-merge; live_enabled=false, sign_enabled=false, send_enabled=false, execution_authority=NONE.
