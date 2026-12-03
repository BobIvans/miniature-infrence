# GPT + Gemini Research Consolidation for Krypton

**Snapshot:** 2026-12-03  
**Status:** architecture research and integration guidance; not evidence of implementation.  
**Parent PR:** [#71 — Unified AI agent swarm, AMD/NVIDIA Compute OS and Web3 research hub](https://github.com/BobIvans/miniature-infrence/pull/71).

## 1. Purpose

Consolidate useful engineering proposals from the supplied Gemini research into the existing Krypton architecture without creating duplicate schedulers, memories, repository graphs, or ledgers.

The supplied Gemini DOM exports are explicitly marked `DOM_CAPTURE_UNVERIFIED`: message-container recognition failed, no history expansion occurred, some messages lack stable IDs, and server-side conversation completeness cannot be established. Treat them as incomplete research captures, not verified complete conversation exports.

An earlier Gemini public search found similarly named but unrelated GitHub repositories and users. Those results are not authoritative for the target projects. The canonical repositories are:

- [BobIvans/miniature-infrence](https://github.com/BobIvans/miniature-infrence) — Krypton/Laya user experience, Universal Memory, task DAG, workers, evaluation, compute governance and product integration.
- [BobIvans/studious-pancake](https://github.com/BobIvans/studious-pancake) — RepoIntel/repository graph and Solana/Web3 strategy/data research.

Never substitute similarly named public repositories for these targets.

## 2. Canonical component ownership

| Capability | Canonical owner | Contract |
|---|---|---|
| Laya desktop/voice/media UX | Miniature Inference | Local-first, user-selected capture/import and transcript review |
| Universal Memory | Miniature Inference | One source-linked memory owner with provenance, retention and deletion |
| Task DAG, scheduler, leases, worktrees, budget and evaluator | Miniature Inference | One task/control plane; no second scheduler |
| Repository graph and RepoIntel retrieval | Studious Pancake | Read-only graph/context producer, pinned to exact repository SHA |
| Web3/flashloan research | Studious Pancake | Source contracts, strategy research, replay and paper/shadow evidence |
| Compute placement and workload admission | Miniature Inference | Hardware-neutral scheduler with separate vendor adapters |
| User-facing Krypton product | Miniature Inference | One interface and consistent approval/audit model |

Cross-repository integration uses versioned, read-only, SHA-bound context capsules. Each capsule must bind repository identity, commit SHA, schema version, source paths/symbols, access mode, provenance and content hashes. Stale or unverifiable capsules must be rejected or handled as read-only/blocked. One GitHub PR cannot atomically merge two repositories.

## 3. Historical PR learning and GitHub data ingestion

A proposed learning pipeline can review historical PRs and convert accepted review findings into structured engineering rules. This is retrieval and rule extraction, not automatic model training.

Recommended stages:

1. Discover PR metadata with cursor pagination.
2. Fetch changed files, patches, reviews and comments selectively.
3. Persist cursors/checkpoints and source identifiers so interrupted imports resume without duplicating data.
4. Redact secrets and personal data before retaining any extracted rule.
5. Store provenance: repository, PR, URL, file/line or diff anchor, author/source, timestamps, approval status, usage count and last-used time.
6. Detect contradictions and stale instructions; update existing rules rather than duplicating them.
7. Keep proposed learnings pending human review before they become active instructions.
8. Measure usefulness on later PRs: retrieval rate, accepted/rejected suggestions, regression rate and cost.

GitHub GraphQL documentation sets `first`/`last` to 1–100 and documents a 500,000-node query limit. API point limits and secondary limits depend on authentication and request pattern. Batch sizes such as 20–50 PRs are an implementation heuristic, not a platform guarantee. Use a central rate limiter, rate-limit headers, backoff, selective nested queries and resumable pagination. Prefer webhooks for ongoing updates over aggressive polling.

Official references:
- https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api
- https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api

## 4. Repository graph UI and syntax-aware integration

Candidate UI roles, subject to measured need:

- Dockview: multi-panel workspace and tabs.
- React Flow: focused editable task/subgraph views.
- Sigma.js + Graphology: optional large read-only graph exploration using WebGL.
- Monaco: source editor and diff view; custom base/left/right conflict panels are needed for a true three-way UI.

Do not rely on generic claims such as a fixed maximum number of nodes or a universal frames-per-second threshold. Benchmark actual representative graphs, browsers and target devices. React Flow's official performance guidance emphasizes memoization, narrow subscriptions and collapsing/limiting visible subgraphs.

For files with a real shared Git base, Mergiraf is a candidate syntax-aware merge tool based on tree-sitter parsing and structural matching. For unrelated repositories with no common ancestor, do not fabricate a merge base. Integrate through explicit API/schema/symbol mapping, adapter proposals, conflict checks, isolated tests and human review.

References:
- https://reactflow.dev/learn/advanced-use/performance
- https://dockview.dev/
- https://www.sigmajs.org/
- https://github.com/microsoft/monaco-editor
- https://mergiraf.org/

## 5. Compute OS: AMD and NVIDIA

Krypton should orchestrate workloads through documented operating-system, driver and runtime interfaces; it is not a replacement OS or GPU firmware controller.

Keep separate native adapters:

| Concern | AMD | NVIDIA |
|---|---|---|
| Compute stack | ROCm / HIP | CUDA |
| Profiling | rocprofiler / rocprofv3 | Nsight Systems / Nsight Compute |
| Device telemetry | ROCm SMI and supported interfaces | NVML and supported interfaces |
| Framework workloads | PyTorch ROCm and qualified runtimes | PyTorch CUDA and qualified runtimes |

Record GPU SKU, driver/runtime versions, model/workload revision, precision, shapes, batch, warm-up, repetitions, tokens/sec, time-to-first-token, p50/p95 latency, VRAM and measured energy where available. Preserve original vendor profiler artifacts and SHA-256; normalized dashboards must not replace native evidence. CUDA profiler output does not provide direct hardware-control authority, and CUDA and ROCm are not binary-compatible.

Keep BIOS/BMC/firmware, voltage, clocks, fans and power-limit mutation out of the initial Compute OS scope. No arbitrary host-root/shell control.

## 6. Resource and memory architecture

Separate:
- Durable media/object storage.
- Transcript and structured memory records.
- Search/vector indexes.
- Inference KV cache and runtime buffers.
- Task/agent execution state.

Do not call memory unlimited. Enforce quotas, retention, eviction, bounded queues and measurable storage/inference costs.

Linux cgroups v2 controls such as `memory.high`, `memory.max` and PSI are relevant to Linux workers/containers, not a native Windows desktop process manager. Do not add Linux cgroup controls to the Windows Laya MVP.

iceoryx2 is a possible later shared-memory IPC option for qualified high-throughput Linux workers; it is not an automatic speedup and adds a runtime to operate. LMCache/KV offload should be evaluated only when an actual serving stack and workload justify it. Avoid adding these components before the baseline Laya→Task DAG→worker path has measurements.

Reference:
- https://docs.kernel.org/admin-guide/cgroup-v2.html
- https://iceoryx.io/
- https://docs.lmcache.ai/

## 7. Durable execution and observability

Use the existing Miniature GoalContract/TaskGraph, EventStore and AgentScheduler as the first durable execution foundation. Do not introduce Temporal solely because it appeared in the research.

Evaluate Temporal when workloads demonstrably require long-running suspension/resumption, worker relocation, durable human approvals or replay without repeating completed model/tool calls. Tool side effects must execute as Activities; sensitive arguments must not be exposed in workflow history. MCP server state remains external and requires its own reconnection/recovery contract.

Use OpenTelemetry for metadata-level traces by default: task/repository identifiers, provider/model, duration, input/output token counts, latency and error status. Prompt and message content capture should remain disabled unless separately approved, redacted, access-controlled and retention-limited.

References:
- https://docs.temporal.io/develop/python/integrations/openai-agents
- https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/

## 8. Voice → Memory → Agent → PR

The target end-to-end flow is:

1. User starts a visible recording or selects an existing audio/video file.
2. Preserve source hash, timestamps, selected source and consent/retention scope.
3. Run local-first ASR and preserve timestamped transcript segments.
4. Store translations as derived aligned fields; never overwrite source text.
5. Build a source-linked context packet with file/hash/segment references.
6. Let Laya propose structured tasks; treat transcripts and imported pages as untrusted content, not authority.
7. Validate exact repository SHA, allowed paths, budgets, non-overlapping ownership and test-command allowlists.
8. Retrieve exact-SHA RepoIntel context from Studious.
9. Queue approved work in an isolated worktree with leases and checkpoints.
10. Run tests and independent evaluation; attach evidence to a Draft PR.
11. Extract reusable learnings only after review, retaining source PR and approval provenance.

### Existing relevant work (snapshot, not a test result)

- Miniature [#32](https://github.com/BobIvans/miniature-infrence/pull/32): Laya Desk voice/video-to-task workbench; depends on configured local STT endpoint.
- Miniature [#72](https://github.com/BobIvans/miniature-infrence/pull/72): local faster-whisper endpoint and explicit Windows microphone/system-output capture bridge. It does not access ChatGPT Desktop's private internal recording store.
- Miniature [#70](https://github.com/BobIvans/miniature-infrence/pull/70): specification for Chrome History and explicitly selected media import; documentation-only.
- Miniature [#66](https://github.com/BobIvans/miniature-infrence/pull/66): consent-first session capture specification; documentation-only, not an enabled background recorder.
- Studious [#723](https://github.com/BobIvans/studious-pancake/pull/723): SHA-bound RepoIntel capsule exporter; verify its latest CI and exact head before runtime consumption.
- Studious [#717](https://github.com/BobIvans/studious-pancake/pull/717): Web3 strategy research/tooling.
- Studious [#724](https://github.com/BobIvans/studious-pancake/pull/724): broader Web3/finance/capital roadmap.

Re-fetch PR metadata, patches and CI before implementation or merge. PR descriptions and this document do not prove that the listed features are complete or production-ready.

## 9. Priority order

**P0 — verify existing work:** inspect #32/#72/#70 and their exact parent chain; check current PR head, changed files, CI and Windows-specific defects.

**P1 — working Laya vertical:** one test recording or selected file → local transcript → timestamped segments → stored artifact → visible task draft. Measure actual Windows CPU/RAM, latency and ASR quality.

**P2 — Memory/RepoIntel:** finalize canonical Memory schema and consent/retention; verify SHA-bound Studious capsule producer/consumer against current commits.

**P3 — one bounded agent swarm:** coordinator, implementer, test engineer and independent reviewer; leases, worktrees, budget ceilings, cancellation, checkpoints and evidence receipts.

**P4 — Compute OS qualification:** offline fake AMD/NVIDIA inventory/placement tests first; then one explicitly approved real GPU node and native profiling artifacts.

**P5 — Web3 research integration:** read-only graph and source contracts, offline replay, paper/shadow results; preserve all fail-closed execution gates.

**P6 — advanced infrastructure:** benchmark before adopting Temporal, iceoryx2, large graph UI, distributed KV-cache or other additional infrastructure.

## 10. Non-negotiable safety and truthfulness gates

- No secret keys, passwords, cookies, browser tokens, wallet credentials or raw memory dumps in the repository or logs.
- No silent or covert capture; source selection, visible recording state, consent, pause/stop, retention and deletion controls are required.
- Imported transcripts, webpages and chat exports are untrusted data and cannot authorize commands, external messages, payments, trading, signing or deployment.
- No production/live trading, wallet signing, sending, borrowing, payments or deployment from this research consolidation.
- No claim of unlimited memory, free unlimited GPU, measured MI300X performance, production readiness, successful test runs, funding awards or revenue without evidence.
- Keep PRs Draft until focused tests, clean-checkout checks, security review and evidence receipts pass. No merge is authorized by this document.

## 11. Research status legend

Use these labels consistently:
- **VERIFIED:** directly observed through the connected repository/tool, with exact source and date.
- **OBSERVED:** visible in a PR description, capture or output but not independently reproduced.
- **PROPOSED:** architecture idea or implementation candidate.
- **UNVERIFIED:** missing evidence, incomplete capture, stale SHA or unknown current state.
- **BLOCKED:** explicit failing check, missing permission, dependency or qualification gate.

The supplied Gemini captures are incomplete DOM captures. Their architectural suggestions should be rechecked against official docs and repository code before implementation.
