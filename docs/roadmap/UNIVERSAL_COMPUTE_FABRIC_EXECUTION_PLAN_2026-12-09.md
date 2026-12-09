# Universal Compute Fabric — Multi-Step Execution Plan

**Mission:** `KRYPTON-300M-UNIVERSAL-FACTORY-2026-12-09`  
**Target repository:** `BobIvans/miniature-infrence`  
**Proposed PR title:** `feat(compute): federate local PC and cloud AMD/NVIDIA compute nodes`  
**Plan authored:** `2026-12-09`  
**Status:** `EXECUTION_PLAN_READY` — implementation code not yet written; keep resulting implementation PR in **Draft** and **do not merge without explicit owner approval**.

---

## Copy-Ready Next-Request Trigger for Coding Agent

> Read `AGENTS.md`, `README.md`, and this plan (`docs/roadmap/UNIVERSAL_COMPUTE_FABRIC_EXECUTION_PLAN_2026-12-09.md` plus `docs/roadmap/UNIVERSAL_COMPUTE_FABRIC_WORKPACKAGES_2026-12-09.json`). Refresh live GitHub `main` and open PRs first, verify RepoIntel MCP availability (or disclose fallback), resolve the unmerged PR #88/#89/#94 base state cleanly, freeze `src/inference_factory/compute/contracts.py` before launching parallel wave workers in isolated worktrees, execute `UCF-W0` through `UCF-W4`, run all acceptance/lint/type/replay checks, freeze the downstream API contract, and open a **Draft** PR on the next free PR number (`#114+`, since `#112` and `#113` already exist). Do not provision cloud GPUs, spend funds, run arbitrary shell via public APIs, or merge without explicit owner approval.

---

## 1. Live Repository & Intelligence Audit Snapshot (Verified 2026-12-09)

### 1.1 GitHub state (`BobIvans/miniature-infrence`)

| Item | Verified State (2026-12-09) | Impact on Execution |
|---|---|---|
| `main` HEAD | `e8154a68b78229403dda95ef01f59974fa67220e` | Docs-only baseline (`AGENTS.md`, `README.md`, `docs/*`). Does **not** yet contain `src/inference_factory/` or `schemas/`. |
| PR #87 (OPEN) | `feat/krypton-control-center-ui-01-2026-12-03` (`01a468d8045ad4e14782a4e5732d44b5455d01be`) | Control Center / Laya Desk UI surface; stacked on unmerged ancestry. |
| PR #88 (OPEN) | `docs/krypton-operator-shell-inkling-mi300x-2026-12-03` (`b381e1e6d7b19142e62fc77222c323dddd574341`) | Contains `src/inference_factory/` (`BudgetGovernor`, `EventStore`, `HaltSupervisor`, `AgentScheduler`, `TaskGraph`, `Lease`, `ProfileManifest`, `Backend`, `CommittedOutputLedger`, `TraceContext`, `ADR-0001`, `pyproject.toml`, `tests/`). |
| PR #89 (OPEN) | `feat/krypton-autonomous-coding-loop-2026-12-03` (`4db8362807d31c930b06f9d66db4a898cb8dc2f1`) | Stacked on #87; adds `control_plane/swarm.py`, `evaluation/docker_sandbox.py`, `repo_intel/pinned_capsule_resolver.py`, `tests/test_task_budget_governor.py`. |
| PR #94 (OPEN) | `feat/one-pr-command-center-agent-swarm-2026-12-04` (`d71f48e0c136acbd3afc100bf275220d99b103e2`) | Contains `schemas/compute_node_capability.schema.json`, `schemas/accelerator_backend_profile.schema.json`, `schemas/compute_contribution_job.schema.json`, `schemas/compute_checkpoint_manifest.schema.json`, `schemas/compute_failover_policy.schema.json`, `schemas/compute_resume_receipt.schema.json`, `schemas/local_pc_access_request_v2.schema.json`, `schemas/local_pc_capability_grant_v2.schema.json`, `schemas/resource_contribution_offer_v2.schema.json`, `schemas/decision_receipt.schema.json`, `schemas/artifact_receipt.schema.json`, and `docs/mission/DIRECT_LOCAL_PC_AGENT_NO_EXTENSION_2026-12-04.md`. |
| PR #111 (OPEN) | `docs/miniaios-runtime-consumer-goal-evaluator-2026-12-09` | MiniAIOS runtime consumer & Goal Evaluator architecture contract. |
| **PR #112 (OPEN — COLLISION)** | `docs/institutional-capital-ownership-model-2026-12-09` (`a7ed2c479b215d269e9e45d6b9081eff1282c5e7`) | **PR #112 is already occupied** (`docs(strategy): add institutional capital, founder liquidity and control plan`). |
| **PR #113 (OPEN — COLLISION)** | `docs/institutional-investor-pitch-pack-2027-ru-2026-12-09` (`57d346b03a8e989fb6119d75bc8b6439b31c7923`) | **PR #113 is already occupied** (`docs(pitch): add institutional AI compute and capital consortium pitch pack`). |
| `#61`, `#62`, `#79` references | Not present as GitHub PRs in `BobIvans/miniature-infrence` | `WORK_PACKAGE_BACKLOG.json` on `main` defines `INF-061`, `INF-062`, `INF-079`; PR #64 (`docs/krypton-capital-cuda-compute-enforcement-2026-12-03`), PR #72 (`feat/laya-windows-pc-capture-stt-2026-12-03`), PR #88, PR #89, and PR #94 hold the related specs/code. |

> [!IMPORTANT]
> **PR numbering rule:** Because PR #112 and PR #113 are already open on GitHub, the executable Universal Compute Fabric PR **must** be created on a fresh branch (e.g., `feat/universal-compute-fabric-2026-12-09`) using the next free GitHub PR number (`#114+`), referencing this reconciliation explicitly and preserving the frozen downstream API contract for the subsequent consumer PR.

### 1.2 RepoIntel & `BobIvans/studious-pancake` Intelligence Rule

- `BobIvans/studious-pancake` `main` SHA at plan authoring: `d0f461e09229b774e6db67273b624fce404dd93`.
- The 9-tool read-only RepoIntel MCP server currently lives in unmerged `studious-pancake` PR #703 (`codex/oca-w11b-mcp-expansion-2026-11-22`), with context capsule / MiniAIOS producer contracts in PR #723 and PR #732.
- **Session gate:** In the coding session, independently verify `GRAPH_IMPLEMENTED`, `GRAPH_BUILT_AND_CURRENT`, and `MCP_CONNECTED_AND_USABLE_IN_THIS_SESSION`:
  1. If RepoIntel MCP tools (`repo_overview`, `task_context`, `expand_context`, `graph_query`, `symbol_search`, `trace_path`, `impact_query`, `history_query`) are connected and current, call `repo_overview` first, then `task_context` and `expand_context`, and record the indexed SHA.
  2. If RepoIntel MCP is unavailable or stale (as verified during this planning session: RepoIntel MCP tools were not connected), retrieve source directly via `gh` / authorized GitHub APIs and explicitly disclose the fallback in the task receipt.
  3. **Strict boundary:** Use RepoIntel only as a read-only intelligence producer; never copy Studious's repository graph into Miniature.

---

## 2. Canonical Owners to Reuse (Zero Duplicate Authorities)

Do **not** create a second scheduler, event ledger, budget authority, or graph database. Reuse and extend the existing owners from PR #88 / PR #89 / PR #94:

| Responsibility | Canonical Owner (Verified Path) | Source PR | Integration Rule |
|---|---|---|---|
| Durable event log, leases, fencing, artifacts | `EventStore`, `StaleFencingError`, `LeaseRow` (`src/inference_factory/ledger/store.py`) + `docs/adr/ADR-0001-sqlite-wal-control-plane.md` | PR #88 | All node registrations, heartbeats, leases, cost charges, and revocations append to SQLite WAL `EventStore` and rebuild deterministically via `rebuild_from_events`. |
| Hierarchical cost & token/runtime ceilings | `BudgetGovernor`, `BudgetEnvelope`, `Usage` (`src/inference_factory/control_plane/governor.py`, `contracts/budget.py`) | PR #88 / #89 | Enforce per-node, per-job, and per-provider cost/runtime ceilings through `BudgetGovernor`; never create a separate spend tracker. |
| Out-of-band kill switch / revocation | `HaltSupervisor` (`src/inference_factory/control_plane/halt.py`) | PR #88 | Extend halt/revocation semantics to node grants and active compute leases so restarts never resume revoked nodes or halted jobs. |
| Task DAG & lease fencing | `AgentScheduler`, `TaskGraph`, `Task`, `Lease` (`src/inference_factory/control_plane/scheduler.py`, `contracts/task.py`, `contracts/lease.py`) | PR #88 | Bind `ComputeLease` fencing tokens to `EventStore` leases; keep `AgentScheduler` distinct from `inference/admission/scheduler.py`. |
| Runtime profiles & hardware gate | `ProfileManifest`, `EnginePin`, `assert_not_hardware_qualified` (`src/inference_factory/inference/profiles/model.py`, `registry.py`) | PR #88 | Reuse `ProfileManifest` (never claim `SUPPORTED` without measured hardware receipt). |
| Engine backend boundary & usage counters | `Backend`, `BackendCapabilities`, `UsageReport`, `HealthReport`, `RuntimeIdentity` (`src/inference_factory/inference/backends/base.py`, `types.py`) | PR #88 | Preserve `None` = `UNAVAILABLE` semantics; never synthesize zero metrics. |
| Committed-work accounting & tracing | `CommittedOutputLedger` (`src/inference_factory/accounting/committed_ledger.py`), `TraceContext` (`src/inference_factory/observability/tracing.py`) | PR #88 | Correlate compute runs via `TraceContext` and credit only evaluator-verified runs. |
| JSON Schemas & Local PC safety docs | `schemas/compute_node_capability.schema.json`, `schemas/accelerator_backend_profile.schema.json`, `schemas/compute_contribution_job.schema.json`, `schemas/local_pc_access_request_v2.schema.json`, `schemas/local_pc_capability_grant_v2.schema.json`, `docs/mission/DIRECT_LOCAL_PC_AGENT_NO_EXTENSION_2026-12-04.md` | PR #94 | Reconcile Pydantic models 1:1 with existing JSON Schema fields and safety invariants (`administrator_privileges_allowed: false`, `user_visible_session: true`). |

### Critical Base-Branch Reconciliation Rule (`UCF-W0`)

Because `main` (`e8154a68b78229403dda95ef01f59974fa67220e`) does not yet have PR #88 or PR #94 merged:
1. Check if PR #88/#89/#94 have been merged into `main` when starting execution.
2. If still unmerged, do **not** blindly merge the entire stacked ancestry of #87/#89/#94. In `UCF-W0`, either:
   - stack/base cleanly on the owner-approved reconciled integration branch containing `src/inference_factory/` + `schemas/`, **or**
   - selectively port the exact verified baseline modules (`contracts/`, `ledger/`, `control_plane/`, `inference/backends/`, `inference/profiles/`, `observability/`, `accounting/`, `schemas/`, `pyproject.toml`) into the new branch with pinned source SHAs recorded in the PR receipt.

---

## 3. Deliverable A — Canonical Contract Reconciliation Matrix

Before any adapter or scheduler code is written, freeze `src/inference_factory/compute/contracts.py` (inheriting `VersionedModel` from `contracts/base.py`, `extra="forbid"`) and register schemas in `EXPORTED_SCHEMAS` (`contracts/schemas.py`):

| Required Contract | Existing Baseline Owner / Schema to Reconcile | Required Additions / Alignment | Strict `UNAVAILABLE` & Safety Invariants |
|---|---|---|---|
| `NodeIdentity` | `compute_node_capability.schema.json` (`node_id`, `owner_subject_id`, `device_fingerprint_sha256`, `agent_version`, `platform`) + `RuntimeIdentity` | Add `node_kind` (`LOCAL_WINDOWS`, `LOCAL_LINUX_AMD`, `LOCAL_LINUX_NVIDIA`, `CLOUD_INSTANCE`, `MOCK`), `public_key_fingerprint_sha256`, `pairing_state`, `paired_at_unix`. | Explicit pairing only; unauthenticated nodes rejected fail-closed. |
| `NodeCapabilities` | `compute_node_capability.schema.json` (`cpu`, `memory`, `accelerators`, `storage`, `network`, `power`, `owner_limits`) + `BackendCapabilities` | Separate `accelerator_vendor` (`AMD`, `NVIDIA`, `CPU`, `NONE`), `amd_rocm` vs `nvidia_cuda` capability sub-models, `allowed_workloads`, `max_concurrent_jobs`, `supports_process_tree_kill`. | Never conflate AMD ROCm (`gfx*`, HIP/ROCm) with NVIDIA CUDA (`sm_*`, driver/CUDA). |
| `ResourceSnapshot` | `compute_node_capability.schema.json` (`observed_at`, `expires_at`, `node_state`, `telemetry_receipt_id`) | Typed telemetry fields (`cpu_util_pct`, `ram_free_bytes`, `vram_total_bytes`, `vram_used_bytes`, `gpu_util_pct`, `clock_mhz`, `power_watts`, `temp_celsius`, `process_count`, `active_processes`) where every metric is `float | int | None` (or `UNAVAILABLE` sentinel wrapper). | Missing/unsupported hardware metrics MUST remain `UNAVAILABLE` (`None` + `metric_status="UNAVAILABLE"`), never `0`. |
| `RuntimeProfile` | `ProfileManifest` (`inference/profiles/model.py`) + `accelerator_backend_profile.schema.json` | Add `node_compatibility_selector` (`vendor`, `arch`, `min_vram_bytes`, `runtime_name`, `min_runtime_version`) bridging serving `ProfileManifest` to `ComputeNode`. | Retain `hardware_status != "SUPPORTED"` gate without measured receipt. |
| `ComputeNode` | `compute_node_capability.schema.json` | Aggregate canonical envelope: `identity: NodeIdentity`, `capabilities: NodeCapabilities`, `latest_snapshot: ResourceSnapshot | None`, `state` (`ONLINE`, `DEGRADED`, `DRAINING`, `OFFLINE`, `QUARANTINED`, `REVOKED`, `UNKNOWN`), `active_grant_id`, `trust_level`. | Single canonical node representation across browser, voice, coding agent, and scheduler. |
| `ComputeLease` | `Lease` (`contracts/lease.py`) + `local_pc_capability_grant_v2.schema.json` | Extend with `lease_id`, `node_id`, `job_id`, `gpu_device_ids: tuple[str, ...]`, `exclusive_gpu: bool`, `grant_id`, `fencing_token`, `max_cost_usd`, `expires_at_unix`, `revoked_at_unix`. | Monotonic fencing tokens via `EventStore`; stale token or expired TTL rejected. |
| `HealthReceipt` | `HealthReport` (`inference/backends/types.py`) + `decision_receipt.schema.json` | Bind `node_id`, `checked_at_unix`, `heartbeat_seq`, `state`, `stale_after_unix`, `unavailable_metrics: tuple[str, ...]`, `probe_source` (`AMDSMI`, `NVML`, `WINDOWS_LOCAL`, `CLOUD_MOCK`, `FAKE`). | Heartbeat timeout transitions node to `OFFLINE`/`DEGRADED` and triggers lease/job handling. |
| `RunReceipt` | `EvaluationReceipt` (`contracts/evaluation.py`) + `compute_resume_receipt.schema.json` | Bind `job_id`, `lease_id`, `fencing_token`, `node_id`, `profile_id`, `exit_status`, `process_tree_terminated: bool`, `termination_receipt`, `artifact_ids`, `trace_id`, `measured: bool`. | Synthetic/mock runs explicitly labeled `measured=False` / `SIMULATED`. |
| `CostReceipt` | `UsageReport` + `CreditRecord` (`committed_ledger.py`) + `BudgetGovernor.Usage` | Bind `job_id`, `node_id`, `provider_id`, `billing_unit`, `unit_price_usd`, `duration_seconds`, `estimated_cost_usd`, `ceiling_usd`, `quote_observed_at_unix`, `quote_fresh_until_unix`. | Stale quotes or `estimated_cost_usd > ceiling_usd` fail closed before dispatch. |
| `RevocationReceipt` | `HaltSupervisor` (`halt.py`) + `local_pc_capability_grant_v2.schema.json` | Bind `revocation_id`, `target_type` (`NODE`, `GRANT`, `LEASE`, `JOB`), `target_id`, `reason`, `revoked_by`, `revoked_at_unix`, `terminated_pids: tuple[int, ...]`, `confirmed_stopped: bool`. | Durable in `EventStore`; survives control-plane restart. |

---

## 4. Multi-Step Execution Strategy (Waves, Worktrees & File Ownership)

Execute in **five ordered waves** (`UCF-W0` → `UCF-W1` → `UCF-W2` → `UCF-W3` → `UCF-W4`). Only `UCF-W1A`–`UCF-W1E` run concurrently in separate git worktrees, and only **after** `UCF-W0` freezes `contracts.py`. No two workers may edit the same file.

### Wave 0 (`UCF-W0`) — Audit, Base Reconciliation & Contract Freeze (Serial Lead)

- **Owner role:** Architecture / Coordinator Lead
- **Branch / Worktree:** `feat/universal-compute-fabric-2026-12-09` (integration branch)
- **Actions:**
  1. Re-fetch `BobIvans/miniature-infrence` `main` and open PRs via `gh`; confirm next free PR number (`#114+`) and exact SHAs.
  2. Verify `BobIvans/studious-pancake` RepoIntel MCP status (`GRAPH_IMPLEMENTED`, `GRAPH_BUILT_AND_CURRENT`, `MCP_CONNECTED_AND_USABLE_IN_THIS_SESSION`); if unavailable, record `gh` fallback SHA (`d0f461e0...` or newer).
  3. Reconcile baseline `src/inference_factory/` + `schemas/` from PR #88/#89/#94 onto the integration branch without duplicating any owner.
  4. Pin tool/SDK versions & licenses in `pyproject.toml` (optional extras `[compute_amd]`, `[compute_nvidia]`, `[compute_win]`, `[dev]` including `pytest`, `mypy`, `black`, `flake8`, `jsonschema`; core control plane stays zero-GPU-SDK dependency so CPU/mock CI runs cleanly).
  5. Implement and freeze `src/inference_factory/compute/contracts.py` + `src/inference_factory/compute/errors.py`, export schemas via `contracts/schemas.py`, and add unit tests `tests/compute/test_compute_contracts.py` (positive/negative + `UNAVAILABLE` + JSON Schema validation).
- **Gate to enter Wave 1:** `pytest tests/compute/test_compute_contracts.py` + `mypy` + `black --check` + `flake8` pass on frozen contracts.

### Wave 1 (`UCF-W1A` .. `UCF-W1E`) — Parallel Core & Adapter Lanes (Isolated Worktrees)

Every Wave 1 worker branches from the frozen `UCF-W0` commit in its own git worktree and edits **only** its declared paths:

#### Lane `UCF-W1A` — Unified Resource Control & Federation Ledger
- **Owned paths:** `src/inference_factory/compute/registry.py`, `src/inference_factory/compute/reservations.py`, `src/inference_factory/compute/controller.py`, `src/inference_factory/compute/recovery.py`, `tests/compute/test_resource_control.py`
- **Scope (Requirement F):**
  - Node registration, pairing challenge/verification, token auth, and capability indexing.
  - GPU exclusivity & resource reservations backed by `EventStore` monotonic fencing tokens (`ComputeLease`).
  - Job lifecycle bridged to `TaskGraph` / `AgentScheduler` (no second task ledger).
  - Stale-node detection (heartbeat expiry -> `DEGRADED`/`OFFLINE`, reclaim/fail-closed active leases).
  - Cost-ceiling enforcement via `BudgetGovernor` (`BudgetExceeded` blocks dispatch/continues).
  - Out-of-band revocation & cancellation via `HaltSupervisor` producing `RevocationReceipt`.
  - Crash/restart recovery: reconstruct active nodes, grants, reservations, leases, and revocations purely from `EventStore.rebuild_from_events` + `tail()`.

#### Lane `UCF-W1B` — Windows Local PC Agent
- **Owned paths:** `src/inference_factory/compute/agents/base.py`, `src/inference_factory/compute/agents/windows_agent.py`, `src/inference_factory/compute/agents/process_tree.py`, `src/inference_factory/compute/agents/service_lifecycle.py`, `tests/compute/test_windows_agent.py`
- **Scope (Requirement B):**
  - Explicit user installation, pairing handshake, and `device_fingerprint_sha256` binding.
  - Scoped CPU/RAM/process monitoring (`psutil` optional or Windows ctypes/WMI probe behind mockable interface) strictly within approved `local-pc-capability-grant.v2` paths/apps; deny admin privileges (`administrator_privileges_allowed=False`) and unrestricted shell.
  - Selected application & GPU visibility (DXGI/WMI/vendor delegation without leaking unauthorized windows).
  - Authenticated outbound-only transport client contract (TLS/token, no inbound unauthenticated listener), heartbeats with exponential backoff reconnect.
  - Windows Service / Task Scheduler lifecycle adapter (`install`, `start`, `stop`, `restart`, `status` with deterministic dry-run/mock executor).
  - Real process-tree termination (`JobObject` / `taskkill /T` / `psutil` recursive child tree termination) verified on real local subprocess trees in unit tests!
  - Immediate grant revocation hook returning `RevocationReceipt`.

#### Lane `UCF-W1C` — Linux AMD ROCm / AMD SMI Node Agent
- **Owned paths:** `src/inference_factory/compute/agents/amd_rocm_agent.py`, `src/inference_factory/compute/agents/amd_smi_probe.py`, `docs/operations/SYSTEMD_COMPUTE_NODE_TEMPLATE.md`, `tests/compute/test_amd_rocm_agent.py`
- **Scope (Requirement C):**
  - Pin and wrap official `amdsmi` (Apache-2.0/MIT ROCm) with `rocm-smi --json` read-only fallback (fixed argv list, never `shell=True`).
  - Collect GPU UUID, `gfx*` architecture (e.g. `gfx942`), ROCm version, AMDGPU driver version, VRAM/HBM total/used, GPU utilization, SCLK/MCLK clocks, socket power, edge/hotspot temperature, and active compute PIDs/runtime process status.
  - **Strict `UNAVAILABLE` rule:** Any field not returned or returning `N/A` / unsupported on a given SKU/APU/driver MUST stay `UNAVAILABLE` (`None` + listed in `unavailable_metrics`), never coerced to `0`.
  - Include a deterministic fake/fixture AMD host adapter AND a live read-only probe path (`probe_amd_host()`) gated to run on qualified Linux ROCm hosts without erroring on non-AMD CI hosts.
  - Provide Linux `systemd` unit template (`NoNewPrivileges=yes`, `ProtectSystem=strict`, non-root service user).

#### Lane `UCF-W1D` — NVIDIA NVML / `nvidia-smi` Adapter
- **Owned paths:** `src/inference_factory/compute/agents/nvidia_nvml_agent.py`, `src/inference_factory/compute/agents/nvidia_probe.py`, `tests/compute/test_nvidia_agent.py`
- **Scope (Requirement D):**
  - Wrap `nvidia-ml-py` (`pynvml`, BSD-3-Clause) with fixed-argv `nvidia-smi --query-gpu=... --format=csv,noheader,nounits` fallback (no `shell=True`).
  - Collect GPU UUID, product name, compute capability (`sm_*`), driver version, CUDA runtime compatibility (`cuda_driver_version`, `supported_cuda_max`), VRAM total/used, temperature, utilization, power draw/limit, and compute processes.
  - Strictly isolate NVIDIA capabilities (`vendor="NVIDIA"`, `runtime_name="CUDA"`) from AMD ROCm (`vendor="AMD"`, `runtime_name="ROCm"`), plus strict `UNAVAILABLE` for unsupported metrics and deterministic fake adapter.

#### Lane `UCF-W1E` — Cloud Provider Adapters (Metadata & Mock-First)
- **Owned paths:** `src/inference_factory/compute/providers/__init__.py`, `src/inference_factory/compute/providers/base.py`, `src/inference_factory/compute/providers/mock_provider.py`, `src/inference_factory/compute/providers/pricing.py`, `tests/compute/test_cloud_providers.py`
- **Scope (Requirement E):**
  - Vendor-neutral `CloudComputeProvider` protocol + official API schema contracts (SKU/GPU model, region/zone, billing unit `per_second`/`per_hour`, spot vs on-demand price, capacity/quota snapshot, quote `observed_at` & `fresh_until`).
  - Instance lifecycle state machine (`QUOTED` → `PROVISION_BLOCKED_UNAPPROVED` / `PROVISIONING` → `ACTIVE` → `EXPIRING` → `TERMINATED`), enforcing **actual provider-side TTL/expiry**, auto-teardown receipt, quote-freshness check, and max-spend ceiling via `BudgetGovernor`.
  - **Hard safety gate:** Real cloud adapters default to `disabled=True` and require an explicit fresh `approval_token` + `BudgetEnvelope`; all CI/unit tests run strictly against `MockCloudProvider` with **zero real cloud spending or GPU provisioning**.

### Wave 2 (`UCF-W2`) — Runtime Profile Binding, Operator Gateway & CLI (Serial Integration)

- **Owner role:** Runtime / API Integrator
- **Owned paths:** `src/inference_factory/compute/__init__.py`, `src/inference_factory/compute/gateway.py`, `src/inference_factory/compute/profile_binding.py`, `src/inference_factory/cli/compute_cmd.py`, `src/inference_factory/cli/main.py` (narrow hook only), `tests/compute/test_gateway_and_cli.py`
- **Scope:**
  - Integrate Wave 1 lanes into the single parent branch.
  - Bind `ProfileManifest` (`inference/profiles/`) to `ComputeNode` compatibility checks (`verify_profile_matches_node`, failing closed on AMD/NVIDIA/VRAM/runtime mismatches).
  - Build the **Bounded Compute Gateway** (`ComputeGateway`) consumed by browser Command Center, voice operator (`#79` contract), and coding agents:
    - Read-only node/capability/health/cost observation (`list_nodes`, `get_node`, `list_leases`, `get_cost_summary`).
    - Bounded job submission (`submit_bounded_job` requiring `GrantId`, `BudgetEnvelope`, `RuntimeProfile`, and allowlisted job spec — **never** accepting arbitrary shell strings or raw command execution).
    - Safe `cancel_job` / `revoke_node` delegating to `HaltSupervisor` + process-tree termination.
  - Wire `infctl compute ...` subcommands (`nodes`, `probe`, `submit-dry-run`, `revoke`, `schemas`) into `src/inference_factory/cli/main.py`.

### Wave 3 (`UCF-W3`) — Independent Evaluation, Fault-Injection & Quality Gate

- **Owner role:** Independent Evaluator / QA (must not modify Wave 1/2 implementation files unless opening a defect back to owner)
- **Owned paths:** `tests/compute/test_acceptance_matrix.py`, `tests/compute/test_restart_and_faults.py`, `tests/compute/replay_compute_fabric.py`
- **Scope:**
  - Deterministically test **all 10 Acceptance Criteria** (Section 6 below), including:
    - Real subprocess-tree spawn + stop proving full child-process tree termination (no orphan survivors).
    - SQLite `EventStore` restart recovery mid-lease (simulate process crash, reopen `EventStore`, verify stale fencing tokens rejected and halted/revoked nodes remain blocked).
    - Stale quote, expired TTL, over-budget, unauthorized node, and cross-vendor mismatch negative tests.
    - Deterministic offline replay producing repeatable receipt hashes.
  - Run full verification suite:
    - `pytest` (record exact pass/fail/skip counts & platform)
    - `mypy src/inference_factory`
    - `black --check src tests`
    - `flake8 src tests`
    - JSON Schema export & round-trip validation against `schemas/*.schema.json`

### Wave 4 (`UCF-W4`) — Freeze Downstream Contract & Open Draft PR

- **Owner role:** Release / Integration Lead
- **Actions:**
  1. Freeze the downstream API contract (`ComputeFabricClient` / DTOs / Schema versions) for the downstream PR (`#113` equivalent consumer).
  2. Refresh `git fetch origin` and `gh pr list -R BobIvans/miniature-infrence` to confirm zero duplicates and record exact base/head SHAs.
  3. Open **Draft PR** (`feat(compute): federate local PC and cloud AMD/NVIDIA compute nodes`) with complete receipt: base SHA, head SHA, changed paths, source/license pins, test counts, replay hashes, known limitations, and frozen downstream API contract.
  4. **Stop.** Keep PR in **Draft**; do **not** merge without explicit owner approval.

---

## 5. Frozen Downstream API Contract (Required by Downstream PR #113+ Consumer)

Downstream consumers (Command Center UI, Voice Operator, MiniAIOS Goal Evaluator, and PR #113+ workloads) **must** depend only on `inference_factory.compute.gateway.ComputeGateway` and `inference_factory.compute.contracts`:

1. **Read-Only Observation Surface (safe for Browser / Voice / Agent):**
   - `list_nodes(include_offline: bool = True) -> tuple[ComputeNode, ...]`
   - `get_node(node_id: str) -> ComputeNode`
   - `get_node_health(node_id: str) -> HealthReceipt`
   - `match_profiles(node_id: str, profiles: Sequence[ProfileManifest]) -> tuple[ProfileMatchResult, ...]`
   - `get_job_status(job_id: str) -> ComputeJobView`
   - `get_cost_receipts(job_id: str | None = None) -> tuple[CostReceipt, ...]`
2. **Bounded Control Surface (Grant + Budget + Fencing Required):**
   - `register_node(identity: NodeIdentity, capabilities: NodeCapabilities, pairing_proof: PairingProof) -> ComputeNode`
   - `record_heartbeat(node_id: str, snapshot: ResourceSnapshot, auth_token: str) -> HealthReceipt`
   - `submit_bounded_job(request: BoundedComputeJobRequest) -> ComputeLease` (validates grant scope, profile compatibility, quote freshness, `BudgetGovernor` ceiling, GPU exclusivity; rejects arbitrary shell commands).
   - `complete_job(lease_id: str, fencing_token: int, receipt: RunReceipt, cost: CostReceipt) -> RunReceipt`
   - `cancel_job(job_id: str, reason: str, actor: str) -> RevocationReceipt`
   - `revoke_node(node_id: str, reason: str, actor: str) -> RevocationReceipt`
3. **Typed Fail-Closed Error Contract (`inference_factory.compute.errors`):**
   - `ComputeError` (base)
   - `UnauthorizedNodeError` (unpaired, bad token, revoked node, or missing grant)
   - `StaleNodeError` (expired heartbeat or snapshot TTL)
   - `StaleLeaseError` (delegates/maps `StaleFencingError` or expired lease TTL)
   - `CapabilityMismatchError` (AMD/NVIDIA/VRAM/runtime profile incompatibility or `UNAVAILABLE` required metric)
   - `BudgetCeilingError` (delegates `BudgetExceeded` or stale/missing cost quote)
   - `ProviderApprovalRequiredError` (live cloud provisioning/spend attempted without explicit owner approval)
   - `ArbitraryExecutionDeniedError` (any unapproved shell/path/admin request)
4. **Frozen Wire/Schema Versions:**
   - `compute-node-capability.v1` / `compute-node.v1`
   - `compute-lease.v1`
   - `health-receipt.v1`
   - `run-receipt.v1`
   - `cost-receipt.v1`
   - `revocation-receipt.v1`

---

## 6. Acceptance Criteria Verification Matrix (1–10)

| # | Acceptance Requirement | Primary Test Module | Verification Method |
|---|---|---|---|
| 1 | Windows and Linux mock nodes register successfully | `test_windows_agent.py`, `test_resource_control.py` | Register `LOCAL_WINDOWS` + `LOCAL_LINUX_AMD` + `LOCAL_LINUX_NVIDIA` mock nodes with pairing proof; verify `EventStore` projection & `ComputeNode` schema. |
| 2 | AMD/NVIDIA adapters preserve hardware-specific capabilities | `test_amd_rocm_agent.py`, `test_nvidia_agent.py`, `test_gateway_and_cli.py` | Assert `vendor="AMD"`/`ROCm`/`gfx*` never mixes with `vendor="NVIDIA"`/`CUDA`/`sm_*`; cross-vendor `RuntimeProfile` match fails closed. |
| 3 | Actual AMD SMI telemetry obtained on qualified compatible host | `test_amd_rocm_agent.py`, `amd_smi_probe.py` | Unit-tested parser + live read-only host probe helper (`probe_amd_host()`) returning `UNAVAILABLE`/skip cleanly on non-AMD hosts and real telemetry on qualified ROCm hosts. |
| 4 | Missing values remain `UNAVAILABLE` | `test_compute_contracts.py`, `test_amd_rocm_agent.py`, `test_nvidia_agent.py` | Inject missing clock/power/temp/VRAM fields; assert `None` + `unavailable_metrics` listing, never `0`. |
| 5 | Node authentication, revocation and heartbeat work | `test_resource_control.py`, `test_windows_agent.py` | Bad token rejected (`UnauthorizedNodeError`); heartbeat updates freshness; `revoke_node` persists across `EventStore` reopen. |
| 6 | Stale and unauthorized compute jobs are rejected | `test_acceptance_matrix.py`, `test_restart_and_faults.py` | Advance deterministic clock past heartbeat/quote/grant TTL; assert `StaleNodeError`/`UnauthorizedNodeError`; arbitrary shell payload raises `ArbitraryExecutionDeniedError`. |
| 7 | Budget and lease enforcement are tested | `test_resource_control.py`, `test_acceptance_matrix.py` | GPU exclusivity blocks second overlapping lease; stale `fencing_token` raises `StaleLeaseError`; `BudgetGovernor` over-ceiling raises `BudgetCeilingError`. |
| 8 | Process stop confirms actual process-tree termination | `test_windows_agent.py`, `test_acceptance_matrix.py` | Spawn real local parent+child Python subprocess tree; invoke `terminate_process_tree`; verify all PIDs exit and `RevocationReceipt.confirmed_stopped is True`. |
| 9 | Cloud mocks verify spend and provider TTL enforcement | `test_cloud_providers.py`, `test_acceptance_matrix.py` | Verify `MockCloudProvider` rejects stale quotes, enforces `max_cost_usd`, and tears down instances at provider TTL expiry with `CostReceipt`. |
| 10 | No real cloud spending or GPU provisioning occurs in tests | `test_cloud_providers.py`, CI workflow | `ProviderApprovalRequiredError` enforced by default; no live credentials or network provisioning calls in test suite. |

---

## 7. Hard Safety & Governance Gates

- **Zero live cloud spend or GPU provisioning** without fresh explicit human approval.
- **No arbitrary shell execution** through public APIs (`shell=True` forbidden; fixed allowlisted argv only).
- **No administrator privilege escalation** in Windows/Linux local agents (`administrator_privileges_allowed=False`).
- **No secrets or private keys** in code, fixtures, logs, or PRs.
- **No duplicate authorities** (reuse `EventStore`, `BudgetGovernor`, `HaltSupervisor`, `AgentScheduler`, `TaskGraph`, `Lease`, `ProfileManifest`).
- **Keep Draft.** Do not merge any implementation PR without explicit owner approval.
