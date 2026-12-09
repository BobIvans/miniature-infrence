# Miniature AI Coding Swarm + Chrome Inference Handoff

**Snapshot date:** 2026-12-09  
**Repository:** \`BobIvans/miniature-infrence\`  
**Purpose:** preserve the verified GitHub state and the shortest safe path to Gemini/Hermes coding agents and the existing Chrome Operator tab.

This file is a continuation handoff, not an authorization to merge, spend, provision GPUs, sign transactions, or enable unattended execution. **Keep every PR Draft until the owner explicitly approves its merge.**

## 1. Verified GitHub snapshot

Repository metadata was refreshed through the connected GitHub account \`BobIvans\`:

- Default branch: \`main\`
- Default branch SHA observed through current main-based PR bases: \`e8154a68b78229403dda95ef01f59974fa67220e\`
- Repository is public and the connected account has admin/push permission.
- No PR merge was performed in this session.
- GitHub PR listing showed the following selected PRs as **open + Draft + unmerged** at the snapshot time. Re-check each PR and SHA before every new write or merge.

| PR | Purpose | Base | Head SHA | Status |
|---:|---|---|---|---|
| [#88](https://github.com/BobIvans/miniature-infrence/pull/88) | Python runtime / MI300X / Hermes / Laya foundation | \`main\` | \`b381e1e6d7b19142e62fc77222c323dddd574341\` | Draft |
| [#94](https://github.com/BobIvans/miniature-infrence/pull/94) | Master command center / agent swarm mission | \`main\` | \`d71f48e0c136acbd3afc100bf275220d99b103e2\` | Draft |
| [#105](https://github.com/BobIvans/miniature-infrence/pull/105) | Chrome Audio Follow Mode extension | \`feat/telegram-export-memory-import-2026-12-09\` | \`0d74405d9194c9f8552ea5826e127b37202ddc27\` | Draft |
| [#115](https://github.com/BobIvans/miniature-infrence/pull/115) | Universal Compute Fabric execution plan | \`main\` | \`8af32e24a0e21fa1cd96bbfd7050fe3c4589a332\` before this handoff commit | Draft |
| [#118](https://github.com/BobIvans/miniature-infrence/pull/118) | Universal Compute Fabric implementation | PR #88 branch | \`d69652cb07609971836ea36b827b2e6238aab9c1\` | Draft |
| [#17](https://github.com/BobIvans/miniature-infrence/pull/17) | One-shot Hermes coding runner | PR #16 branch | \`d7b9b5b512468107be1b1317a5f00e54266e7e67\` | Draft |
| [#18](https://github.com/BobIvans/miniature-infrence/pull/18) | Hermes worker + leases/worktrees/EventStore | PR #17 branch | \`1ff07bf916b0db1364ab3096eb4cf9dc00af511c\` | Draft |
| [#19](https://github.com/BobIvans/miniature-infrence/pull/19) | Approval-gated MI300X live benchmark | PR #18 branch | \`33733ad11c68db981822acf5263a06d45a3407c2\` | Draft |

Capital/strategy documentation chain also remains separate and Draft:

- [#112](https://github.com/BobIvans/miniature-infrence/pull/112) → [#113](https://github.com/BobIvans/miniature-infrence/pull/113) → [#114](https://github.com/BobIvans/miniature-infrence/pull/114) → [#116](https://github.com/BobIvans/miniature-infrence/pull/116) → [#117](https://github.com/BobIvans/miniature-infrence/pull/117).
- [#115](https://github.com/BobIvans/miniature-infrence/pull/115) is a separate compute execution-plan PR.
- #112–#117 are strategy/pitch documents, not runtime compute or flash-loan execution.

The PR #118 description reports these receipts from its implementation branch: 58 compute tests passed; 484 full-suite tests passed with \`PYTHONPATH=src\`; replay exit 0 with hash \`638b415706dbb33055dd8166ea8102adc350ba6d154dbabf80fdb64c53567fb7\`; mypy 0 errors for the listed compute files; Black and Flake8 checks passed. These are PR-description receipts, **not an independently re-run CI result in this handoff session**. No current exact-head CI status was verified.

## 2. Critical implementation truth

### PR #118 is not yet a production-ready GPU scheduler

Its own PR description records these follow-up items:

1. Replace static \`fencing_token=1\` in \`ResourceController.submit_bounded_job\` with monotonic per-lease fencing tokens backed by the canonical EventStore/lease generation.
2. Charge \`BudgetGovernor\` inside \`complete_job\` and reject over-budget completion.
3. Enforce a strict executable + argv allowlist, not only shell-metacharacter filtering.
4. Pin optional AMD/NVIDIA/Windows/dev extras and their licenses/versions.
5. Keep real cloud provisioning disabled unless fresh, explicit provider approval is supplied.

Do not create a second scheduler, event ledger or budget authority. Reuse \`BudgetGovernor\`, \`EventStore\`, \`HaltSupervisor\`, \`TaskGraph\`, leases/fencing and runtime profiles.

### Current Chrome/Laya tab is a local operator surface, not a running GPU chip

Verified source in PR #88:

- \`tools/laya_desk/start-laya-desk.ps1\` builds a function catalogue against the exact local Git HEAD and opens \`http://127.0.0.1:8765/\`.
- It accepts \`LAYA_INFERENCE_URL\`, \`LAYA_INFERENCE_MODEL\`, \`LAYA_STT_URL\` and related settings.
- It binds the Laya server to loopback.
- \`desk.py\` explicitly accepts only \`http://127.0.0.1:<port>\` / localhost endpoints for inference and STT; it rejects direct remote URLs and credentials in URL strings.
- Its queue-submission path creates validated tasks and reports \`QUEUED_NOT_EXECUTED\`; it does not start a worker or GPU.
- The Chrome runbook under PR #94 says the Compute/Inference panel does not yet attest real GPU telemetry or a qualified MI300X. Do not label a local model endpoint as MI300X.

Therefore do not paste a public Gemini endpoint into \`LAYA_INFERENCE_URL\`. A future supported route is either (a) a first-class Gemini provider adapter in the control plane, or (b) a narrowly authenticated loopback OpenAI-compatible proxy which holds provider credentials server-side. Do not expose an unauthenticated inference endpoint publicly.

### Current Hermes runner limitations

Verified \`src/inference_factory/workers/hermes_runner.py\` on PR #88:

- Constructs Hermes CLI with \`--provider custom --base-url ...\`.
- Enables only the \`file\` toolset.
- Runs with \`shell=False\`, bounded turns/timeouts, a pinned detached worktree and path-scope checks.
- Requires a verified context window of at least 64K, \`hardware_status == "QUALIFIED"\`, a hardware evidence reference and a server-enforced output-token cap evidence reference.
- Produces an uncommitted candidate patch and usage/evidence receipt. It does not commit, push or open a PR.
- \`HermesWorker\` is capped at one active task per worker and delegates leases/heartbeat/budget to the existing control plane.

The current \`ParallelFlowManager\` has a default \`max_fanout=2\`, validates ownership/budget first and requires an injected executor for measured execution. Its orchestration receipt is deliberately SIMULATED; do not mistake it for completed coding work. For real bounded parallelism, register multiple worker instances with the existing scheduler, each with a separate worktree, lease and budget; overlapping path ownership must serialize or be denied.

## 3. Fastest safe Google Gemini + Hermes setup

Use Hermes' **native Gemini provider** first. Do not force Gemini through the Miniature runner's current \`custom\` OpenAI-compatible adapter until that runner gains a provider selector and tests.

1. Create a Gemini API key in Google AI Studio: https://aistudio.google.com/apikey
2. Store it locally in Hermes' private user config, not in this repository:
   - \`~/.hermes/.env\` (Windows: the corresponding \`%USERPROFILE%\\.hermes\\.env\` location used by the installed Hermes build).
   - Set either \`GOOGLE_API_KEY=...\` or \`GEMINI_API_KEY=...\`.
   - Do not put keys in a task prompt, source file, GitHub issue/PR, screenshot, command history or run receipt.
3. Run \`hermes model\`, choose Google/Gemini API key, then select a currently available Gemini model.
4. Run \`hermes doctor\` to validate the credential/provider before starting agent work.
5. Start with one read-only or documentation-scoped task. Then enable bounded implementation tasks only after the control-plane worker, worktree isolation, budget receipts and reviewer/test gates are confirmed.

Hermes' current Google guide recommends a billing-enabled Google Cloud project for sustained coding-agent sessions; free-tier quota can be too small because tool loops, retries, compression and auxiliary calls make multiple model requests per task. Set budget ceilings and cost alerts before extended runs.

Official setup references:
- https://hermesagent.com/docs/guides/google-gemini
- https://hermesagent.com/docs/integrations/providers
- https://hermesagent.com/docs/reference/environment-variables
- https://hermesagent.com/docs/getting-started/quickstart

### Gemini 503 note

The previously observed \`HTTP 503 / No capacity available for model gemini-4-hydrogen-high\` is a provider-capacity error for that model/region/time, not evidence that the API key is invalid or that tokens were exhausted. Check with \`hermes doctor\`; then choose another model shown by \`hermes model\` or retry later. Treat HTTP 429 quota/billing errors separately.

### Required Miniature follow-up before Gemini is controlled by its scheduler

Add a small provider-integration slice to the existing Hermes runner/worker owner (do not create a second agent runtime):

- Extend \`HermesRunConfig\` to select an allowlisted provider, model and optional base URL.
- Support native \`gemini\` provider mode without passing the key on argv; obtain secrets only from a named process environment variable or approved OS secret store.
- Keep provider secrets out of logs, prompts, receipts, patches and Git.
- Preserve HTTPS for remote providers, strict model/provider allowlists, per-task output caps, BudgetGovernor charging, bounded retries/timeouts and kill/halt propagation.
- Add mocked tests for key absence, key redaction, 401/403/429/503 mapping, provider fallback policy, usage receipts and budget exhaustion.
- Do not bypass the hardware qualification gate for MI300X-specific benchmark tasks. Cloud/API coding tasks and MI300X performance qualification are different task classes and must have separate evidence profiles.

## 4. Fastest Chrome Operator start path

The launcher is on PR #88's branch, not necessarily on \`main\` yet. From a clean local clone, after checking out/fetching the exact PR #88 head:

\`\`\`powershell
# In the Miniature repository root
py -3.12 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev,inference]"

# Configure only an already-running local OpenAI-compatible inference service.
# Example placeholders; replace with the local service's actual loopback URL/model.
$env:LAYA_INFERENCE_URL = "http://127.0.0.1:PORT/v1"
$env:LAYA_INFERENCE_MODEL = "YOUR_LOCAL_MODEL_ID"

# Optional: local STT adapter, if one is already running.
# $env:LAYA_STT_URL = "http://127.0.0.1:STT_PORT"

# Start read-only / dry-run Chrome operator.
Remove-Item Env:LAYA_ALLOW_SUBMIT -ErrorAction SilentlyContinue
.\\tools\\laya_desk\\start-laya-desk.ps1
\`\`\`

The example URL is a placeholder, not a known-running service. Without a local model/STT service the UI can still open and show local state, but inference/transcription actions will be unavailable. \`LAYA_ALLOW_SUBMIT=1\` only enables validated task queue submission; it still does **not** start a worker or GPU.

For Gemini-backed Laya planning, implement the provider adapter or a secure loopback proxy first. Keep native Hermes CLI as the fastest separate route to test a Gemini coding model now.

## 5. Recommended PR completion order

Reconcile existing PR dependencies instead of generating another backlog:

1. **Foundation / runtime:** review and reconcile PR #88 and PR #94 against their exact main-based bases. Resolve schema/ownership overlaps explicitly.
2. **Hermes execution chain:** reconcile #17 → #18 → #19 (including their #16/#10 ancestry) and verify that the chosen provider can run under the existing task, lease, worktree and evidence rules.
3. **Compute fabric:** finish #118 on top of the approved #88/#94 interface decisions. Close its fencing, budget charging, argv allowlist and optional-extra work before any GPU job admission.
4. **Chrome/voice UX:** reconcile #105 with its Telegram export/import parent and the #94 command-center surface; keep recording user-initiated and visibly indicated.
5. **Strategy/pitch track:** review #112 → #113 → #114 → #116 → #117 separately. These documents do not activate funds, token issuance, cloud spend or any external partnership.

Before each merge: refresh PR state, exact base/head SHAs, changed files, review threads, exact-head CI, and local reproducibility. Preserve Draft status until explicit owner approval.

## 6. Flash loans vs. inference tokens vs. compute

These are separate things:

- **Model/API tokens** are metered inference usage billed by a provider or included in a specific subscription allowance.
- **GPU compute** is hardware capacity, measured through qualified runtime telemetry and benchmarks.
- **Crypto tokens** are digital assets with their own market and legal risks.
- **Flash loans** are atomic on-chain borrowing primitives; they are not API credits, GPU capacity or a source of guaranteed profit.

Do not place live flash-loan execution on the critical path for finishing the coding swarm or qualifying the inference node. The Web3/RWA strategy document in PR #116 explicitly keeps flash loans, perpetuals and reflexive leverage outside the proposed funding rails. Any later flash-loan research should begin with offline fork/replay simulation, explicit loss/fee/slippage/gas constraints, independent review and no signing/production execution by default. **No wallet keys or transaction-signing capability belong in Hermes coding workers.**

## 7. Next-session instruction

Continue from this handoff and the linked PRs. First refresh GitHub, then select one small, non-overlapping task to complete the Hermes/Gemini provider integration and one task to harden PR #118. Use separate Git worktrees and bounded budgets. Run focused tests, full tests and replay receipts; update the existing PR branches only. Keep all PRs Draft and do not merge, provision cloud GPUs, spend provider funds, sign transactions or activate flash loans without explicit owner approval.
