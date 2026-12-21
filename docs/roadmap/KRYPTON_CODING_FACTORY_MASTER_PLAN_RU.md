# Krypton Coding Factory — Master Implementation Plan

**Mission ID:** KCF-1T-777-444  
**Date:** 2026-12-21  
**Status:** Proposed master plan; documentation only  
**Control-plane owner:** BobIvans/miniature-infrence  
**Inference owner:** BobIvans/super  
**Repository-intelligence and Web3 research owner:** BobIvans/studious-pancake

## 0. Locked parameters

| Parameter | Locked value | Exact interpretation |
|---|---:|---|
| Cumulative target | **1,000,000,000,000 tokens** | Cumulative model-generated completion/output tokens |
| Metric | **Output only** | Excludes prompt, cached input, prefill, tool output and unreturned speculative tokens |
| Initial GPU pool | **4 × AMD MI300X** | Initial qualification target; four-card TP4 is the reference serving baseline |
| Logical agent capacity | **777** | Durable, resumable agent/task sessions; not simultaneous generations |
| Work-package portfolio | **444** | 37 workstreams × 12 bounded packages; 180 Miniature + 120 SUPER + 144 Studious |
| Aggregate delivery | **One KCF release** | One release manifest pins accepted commits from all three repositories |

The values are fixed as the planning baseline. They do not mean that GPUs are provisioned, 777 workers have been started, 1T tokens have been generated, or the 444 packages have been dispatched. No deadline was selected for the cumulative target.

### Output-token accounting contract

The factory-wide 1T counter sums actual final completion/output tokens emitted for approved Coding Factory tasks, from all explicitly configured model providers. Every token remains attributable to its provider, model, checkpoint, endpoint, GPU pool, task and run. The MI300X-served subset is reported separately.

Track at least:

- factory_output_tokens: final output tokens from all approved model endpoints;
- mi300x_output_tokens: the subset served by the approved MI300X pool;
- accepted_task_output_tokens: output associated with tasks accepted by the independent evaluator;
- committed_code_output_tokens: output attributable to accepted code/document artifacts;
- rejected_output_tokens: emitted output from failed or rejected tasks;
- retry_output_tokens: output consumed by retries, reported separately and never hidden;
- output_tokens_by_model/provider/checkpoint/task/run.

Do not count prompts, cached prompt tokens, prefill tokens, browser text, tool output, duplicated logs or speculative draft tokens that were never returned as final output. Reconcile counters between gateway, serving engine and task receipts. A generated token is not automatically useful code.

## 1. Executive architecture

One control authority, three repository owners, one GPU serving lane and one aggregate release:

~~~text
User / Laya / authorized API
          |
          v
MINIATURE — sole control plane
GoalContract → DAG → policy/capability → budget → leases/fencing
          |                                  |
          |                                  +--> Laya / PC / Chrome / Telegram
          |
          +------ exact-SHA RepoIntel request ------------------+
          |                                                      |
          v                                                      v
SUPER — one inference service                         STUDIOUS PANCAKE — read-only
4 × MI300X / TP4 baseline / model endpoint              repo graph / context / evidence
          |                                                      |
          +---------------- coding/research workers -------------+
                                   |
                         isolated worker worktrees
                                   |
                    tests + independent evaluator
                                   |
                      one serialized integrator
                                   |
                     independently reviewable PRs
                                   |
                   KCF aggregate release manifest
                                   |
                          one KCF release
~~~

### Canonical ownership

**Miniature Inference owns:** GoalContracts, task DAG and ledger, worker lifecycle, leases/fencing, user identity and grants, privacy policy, model/provider routing, budgets and spend intents, event/decision receipts, memory integration, Laya, local PC/Chrome/Telegram adapters, SaaS API/UI, approval workflows, evaluator coordination, integration queue, STOP and aggregate release orchestration.

**SUPER owns:** model/checkpoint/tokenizer, AMD ROCm and serving image, vLLM/AITER, GPU topology, tensor/expert/data parallelism, KV/cache/offload, benchmark harness, inference-side token metering and reproducible performance/quality evidence.

**Studious Pancake owns:** RepoIntel snapshots/manifests, parser and dependency graphs, context packs, code/repository provenance, Web3/DEX market and contract research, quote/capacity evidence, exact simulation, replay and sender-free paper/shadow qualification.

No second scheduler, task ledger, memory database, repository graph, model-serving runtime, cost ledger, media engine, DEX execution backend, signer, sender or wallet authority may be created.

## 2. Current repository state and constraints

Main snapshots checked on 2026-12-21:

| Repository | Main SHA | Verified current role |
|---|---|---|
| BobIvans/miniature-infrence | 90cd33f218723b62a4f81d5970955d5747d42bf3 | Architecture/control-plane documents; README still states active one-MI300X/$100 campaign |
| BobIvans/super | 42974bee18536961fe6e0c491265ff9614f215c4 | Main currently contains initialization README; detailed provisional inference architecture is in open Draft PR #1 |
| BobIvans/studious-pancake | b37533024b147cf407545c28e13e4af53c353366 | Implementation-rich RepoIntel, retrieval, provenance, Web3 research, simulation and paper/shadow repository |

Reuse and reconcile before implementing:

- Miniature #150 — Krypton/Laya unified aggregation and Wave 011 resource/capture proposals.
- Miniature #144 — capability security and agent route fabric.
- Miniature #145 — inference economics and capacity evidence.
- Miniature #149 — SaaS pricing and X acquisition.
- Miniature #153 — rights-aware creator/music factory.
- Miniature #154 — bounded swarm and GPU qualification guide.
- SUPER #1 — provisional inference architecture and controlled GPU experiments.
- Studious #703 — read-only MCP; #723 — SHA-bound RepoIntel context capsules.

**Freeze boundary:** Miniature PR #127 remains OPEN / DRAFT / FROZEN. The active Miniature main scope remains one physical MI300X under the $100 campaign. This plan records four MI300X as the requested future qualification target; it does not unfreeze #127 or authorize an instance, model download, external API, paid worker, GPU benchmark, advertisement, public deployment, wallet, signature, transfer, borrow, trade or merge.

The first work is a read-only reconciliation of all current main SHAs, open PRs, CI, changed files, active owners and duplicate work. The snapshot SHAs above are historical anchors, not permanent base SHAs. Every actual work package must record the fresh SHA it uses.

## 3. GPU topology: baseline plus explicit alternatives

### Baseline

- Initial hardware target: exactly four physical MI300X devices.
- Initial inference baseline: one DeepSeek-V4.1-Flash-1214 service using the best-supported four-GPU MI300X TP4 configuration, subject to exact checkpoint and runtime requalification.
- Treat all four cards as one exclusive GPU lease for each isolated benchmark.
- All coding agents call one shared, authenticated, OpenAI-compatible endpoint. Do not start a model process per agent.
- The four cards' HBM is distributed across ranks; 4 × 192 GB nominal HBM is not one automatically pooled address space.
- One active GPU benchmark/serving process owns the four-card lease. CPU-side repository work, test preparation, source research and log analysis may run in parallel.

### TP2 finding and qualification policy

The current checked-in repository evidence does **not** justify stating that DeepSeek TP2 on MI300X already works:

- Miniature's archived dual-SKU portability document distinguishes MI300X/gfx942 TP4 from MI355X/gfx950 TP2. It reports the current MI300X recipe's TP2 test had −13.51 GiB available KV cache after the documented Engram offload configuration.
- SUPER PR #1's provisional Architecture Decisions marks TP2 on the current MI300X recipe as Rejected for that tested profile and selects TP4 as the baseline.
- The historical Miniature PR #4 is closed and unmerged; the TP2 deployment profile in that proposal is for MI355X, not MI300X.
- Miniature PR #125 distinguishes DP2 for a smaller Nanbeige model from TP2 for DeepSeek. DP2 is not evidence that one DeepSeek model instance fits on two cards.
- Studious Pancake is the RepoIntel/Web3 research owner and does not provide an alternative current DeepSeek MI300X serving qualification.

This is a scoped evidence conclusion, not a claim that TP2 is physically impossible under every possible quantization, offload, context limit, runtime build or custom configuration.

**Add a TP2 qualification experiment; do not assume its result.** It may be promoted only with a reproducible run on the exact MI300X host and exact target checkpoint that demonstrates:

1. exact model revision, tokenizer, shard hashes, weight format and launch arguments;
2. byte-accurate per-rank weight, runtime-buffer, graph, Engram and KV accounting;
3. successful load and stable serving, not load-only;
4. positive usable KV headroom at the declared context/concurrency, with no hidden CPU fallback;
5. exact correctness/tool-call and task-quality gates;
6. repeated workload replay, soak and recovery;
7. full raw logs, image/driver/ROCm/vLLM/AITER pins and independent reproduction.

If TP2 passes, record the exact compatible profile and promote only that profile. If it fails, retain TP4 baseline and record the negative evidence. Two TP2 replicas on four cards are permitted only after **each** TP2 replica independently passes model-fit and stable-serving qualification. A 2+2 prefill/decode split is a separate architecture experiment, not automatically enabled by TP2.

For smaller models, DP2 may be evaluated as two independent replicas; keep it clearly distinct from TP2.

### GPU experiment governance

- One experiment controller, exclusive lease, heartbeat and fencing token.
- The lease binds all four device UUIDs, host ID, run ID, model and image manifest.
- A stale/expired lease is reconciled against actual OS/GPU processes before release.
- Agents may prepare and analyze experiments but may not bypass the GPU controller.
- Start controlled load tests at concurrency 1, 2, 4, 8, 16, 32 and higher only while stable; these are test points, not promised capacity.
- A GPU run is not qualified without correctness, task-quality, p95/p99, HBM/KV, host RAM/bandwidth, error/retry and accepted-work results.

## 4. Realistic cumulative 1T output-token capacity model

There is no deadline in the locked goal. The only honest initial capacity statement is a formula and arithmetic scenarios until the exact 1214 four-GPU output-only benchmark exists.

~~~text
seconds_to_1T = 1,000,000,000,000 / sustained_output_tokens_per_second
days_to_1T    = 1,000,000,000,000 / (sustained_output_tokens_per_second × 86,400)
required_output_tps = 1,000,000,000,000 / (target_days × 86,400)
~~~

| Sustained final output rate | Arithmetic time to 1T |
|---:|---:|
| 1,000 output tok/s | 31.7 years |
| 2,000 output tok/s | 15.9 years |
| 5,000 output tok/s | 6.34 years |
| 10,000 output tok/s | 3.17 years |
| 25,000 output tok/s | 1.27 years |
| 50,000 output tok/s | 231.5 days |
| 100,000 output tok/s | 115.7 days |

Required 24/7 average output throughput:

| Desired completion horizon | Required aggregate final output |
|---:|---:|
| 5 years | 6,342 tok/s |
| 3 years | 10,571 tok/s |
| 1 year | 31,710 tok/s |
| 180 days | 64,301 tok/s |
| 90 days | 128,602 tok/s |

These are arithmetic scenarios, **not measured MI300X forecasts**. The four-GPU 1214 baseline must establish its own sustained output-only rate. Do not convert a published total-token rate into output tokens without its input/output accounting. Do not multiply a one-GPU result by four and call the result a measured TP4 result.

Capacity model:

~~~text
measured_output_tps
× eligible_uptime_fraction
× approved_workload_fraction
= effective_average_output_tps

effective_average_output_tps × 86,400
= effective_output_tokens_per_day
~~~

Track generated versus accepted output, queue delay, active decode streams, model quality, cost per accepted task, availability, GPU hours and host/offload bottlenecks. The 1T counter is cumulative and has no automatic date forecast until real benchmark and utilization data exist.

### 777 sessions versus GPU concurrency

777 logical sessions are registered identities and resumable tasks. Many will be blocked on dependencies, waiting for tools, reviewing artifacts, sleeping or queued. They do not all decode simultaneously.

Initial control-plane test: 2–3 local/mock workers, no external inference. After an explicit scope unfreeze and local evaluator pass, test a small worker group. GPU inference admission starts with a small concurrency sweep against the single TP4 endpoint. Increase only where accepted tasks/hour improves without quality regression or unacceptable p95/p99 latency, starvation, memory pressure or cost.

The scheduler must apply backpressure when evaluator, CI, artifact storage or the integration writer is saturated.

## 5. The 777 logical-agent registry

Logical role reservations sum to 777:

| Role pool | Slots |
|---|---:|
| Coordinator / control authority | 1 |
| Coding implementation workers | 222 |
| Research and source auditors | 111 |
| Test and independent evaluation workers | 111 |
| RepoIntel / retrieval workers | 78 |
| Inference / performance analysis workers | 66 |
| Web3 / DEX research workers | 55 |
| Security / privacy / reliability workers | 44 |
| Creator / SaaS marketing workers | 44 |
| Product / integration / release workers | 45 |
| **Total** | **777** |

These are role-capacity reservations, not pre-created users or processes. The coordinator remains the Miniature control plane. No worker may self-grant permissions, choose an unrestricted tool, edit outside its declared path scope or merge its own work.

Every active task/worker lease requires: task and agent IDs; parent goal; repository and exact base SHA; branch/worktree; owned paths and symbols; dependency IDs; role and capability grant; data classification; model/runtime; output and token budget; time/cost budget; lease expiry/fencing token; acceptance command; evaluator; artifact hashes; rollback; lifecycle state.

Worker outputs are immutable artifacts and structured status events. Do not exchange full repository dumps or private hidden reasoning. One canonical owner edits each shared file/interface.

## 6. The 444-work-package portfolio

The portfolio is exactly 37 workstreams × 12 packages. It reserves 444 bounded implementation/evidence units, **not 444 automatically created GitHub PRs**. Each package is materialized against fresh repository archaeology and a unique acceptance test. If its work is already complete or exists in an open PR, reconcile/close the slot as duplicate or superseded; do not rebuild it.

Each 12-package stream uses this delivery sequence, adapted to the component:

1. baseline archaeology, existing-owner and duplicate audit;
2. requirements, non-goals and interface contract;
3. schema/configuration/migration contract;
4. adapter or boundary implementation;
5. core implementation slice A;
6. core implementation slice B or lifecycle/recovery path;
7. unit, negative and property tests;
8. integration, replay and compatibility tests;
9. telemetry, provenance and durable receipts;
10. security/privacy/permissions and failure containment;
11. performance, reliability, cost evidence and operator documentation;
12. independent evaluation, acceptance and release receipt.

A package may be split or cancelled if the owner discovers it is too large, duplicate, unsafe or incorrectly scoped. The manifest preserves the 444-slot target while recording replacements and cancellations; never create artificial work to hit a count.

### 6.1 Miniature Inference — 180 packages

| Stream | Packages | Scope |
|---|---:|---|
| KCF-M01 | 12 | GoalContract and deterministic task DAG |
| KCF-M02 | 12 | EventStore, lifecycle events, checkpoint and resumability |
| KCF-M03 | 12 | Worker leases, heartbeats, fencing and bounded scheduler |
| KCF-M04 | 12 | Capability security, policy decision/enforcement and revocation |
| KCF-M05 | 12 | Canonical memory integration, provenance, redaction and retention |
| KCF-M06 | 12 | Laya RU/EN voice intake, local operator UI and STOP |
| KCF-M07 | 12 | Chrome selected-tab Save-to-Laya and Telegram export intake |
| KCF-M08 | 12 | Screen/video-to-code workflow and timestamped TaskSpec |
| KCF-M09 | 12 | Provider-neutral model routing and official free-tier quota accounting |
| KCF-M10 | 12 | Hierarchical budgets, spend intent and inference admission |
| KCF-M11 | 12 | Repository task adapters and isolated worktree integration |
| KCF-M12 | 12 | SaaS app/API, authentication, workspace and tenant boundaries |
| KCF-M13 | 12 | X/creator campaign drafts, claims/rights checks and analytics |
| KCF-M14 | 12 | Independent evaluator, regression suite and accepted-output scorecard |
| KCF-M15 | 12 | Observability, STOP, release assembly and rollback |
| **Miniature total** | **180** | |

### 6.2 SUPER — 120 packages

| Stream | Packages | Scope |
|---|---:|---|
| KCF-S01 | 12 | MI300X host fingerprint, ROCm and immutable runtime manifest |
| KCF-S02 | 12 | DeepSeek-V4.1-Flash-1214 four-GPU TP4 baseline qualification |
| KCF-S03 | 12 | MI300X TP2 model-fit and stable-serving experiment |
| KCF-S04 | 12 | Engram, host memory, KV capacity and offload evidence |
| KCF-S05 | 12 | OpenAI-compatible serving gateway, output metering and attribution |
| KCF-S06 | 12 | Admission, continuous batching, fairness and concurrency frontier |
| KCF-S07 | 12 | Prefix cache, chunked prefill and speculative-decoding ablations |
| KCF-S08 | 12 | AITER/kernel profiler and supported attention/MoE optimization tests |
| KCF-S09 | 12 | Coding-agent model-quality, tool-call and long-context evaluation |
| KCF-S10 | 12 | Benchmark registry, GPU lease, packaging, failure recovery and rollback |
| **SUPER total** | **120** | |

### 6.3 Studious Pancake — 144 packages

| Stream | Packages | Scope |
|---|---:|---|
| KCF-P01 | 12 | Exact Git snapshots, source manifest and byte/hash integrity |
| KCF-P02 | 12 | Existing parser/AST/SCC owners and explicit language-coverage gaps |
| KCF-P03 | 12 | Context packs, retrieval modes, tokenizer-aware budgets and citations |
| KCF-P04 | 12 | SHA-bound RepoIntel capsules and read-only MCP producer |
| KCF-P05 | 12 | History, coverage, test-impact and technical-debt retrieval |
| KCF-P06 | 12 | Asset identity, chain registry and source-linked Web3 market evidence |
| KCF-P07 | 12 | DEX pools, liquidity state, quote provenance and freshness |
| KCF-P08 | 12 | Flashloan lender/capacity evidence and disabled-provider state |
| KCF-P09 | 12 | Route graph, multihop research and strategy candidate generation |
| KCF-P10 | 12 | Exact sender-free transaction/build/simulation and negative fixtures |
| KCF-P11 | 12 | Paper/shadow lifecycle, replay, receipts and economic outcome truth |
| KCF-P12 | 12 | Security, invariant, provider qualification and independent evidence review |
| **Studious total** | **144** | |

### 6.4 Portfolio totals

| Owner | Streams | Packages |
|---|---:|---:|
| Miniature Inference | 15 | 180 |
| SUPER | 10 | 120 |
| Studious Pancake | 12 | 144 |
| **Total** | **37** | **444** |

## 7. Windows 11 Laya: voice, Chrome, Telegram and Screen-to-Code

The fastest useful vertical slice is local-first and user-invoked:

~~~text
Voice / hotkey / selected Chrome tab / authorized screen recording
        ↓ explicit capture grant + visible indicator
Laya local companion → immutable source hash + capture metadata
        ↓
Local transcript / timestamps / keyframes / UI-state observations
        ↓ optional Gemini video understanding after data classification
ScreenSpec + TaskSpec + evidence timestamps + confidence
        ↓
Studious SHA-bound RepoIntel retrieval for the selected repository
        ↓
Codex CLI in one isolated Git worktree
        ↓
tests + independent reviewer + diff receipt
        ↓
Miniature integration queue → component PRs → KCF aggregate release
~~~

### Windows 11 operation

- Laya runs as a normal user process with a visible tray/panel, push-to-talk, selected-window capture, current task status and STOP. Do not run agents as local Administrator.
- Use Windows UI Automation/accessibility APIs first. Screenshot/frame observation is a fallback and must include a timestamp, active window ID and frame hash.
- When a privileged installation/configuration task is genuinely needed, show the exact command and target, then let the user elevate that one operation. Do not give the agent a standing administrator shell.
- Chrome Manifest V3 begins with activeTab and explicit user invocation. Optional site grants are per named site. Do not request cookies, history, debugger, broad all-URLs, password stores or browser profile scraping.
- CDP binds only to loopback and a separate Chrome profile. Never attach the automation agent to the user's everyday profile full of personal logins.
- Use a visible capture indicator; STOP and revoke invalidate queued actions. Reject screenshots and DOM node references that are stale.
- Save Telegram via Telegram Desktop's official user-initiated JSON/HTML export, or an explicitly connected Bot API for bot-visible conversations. No scraping private user sessions, hidden groups/channels or third-party messages beyond the user's authority.
- Raw video/audio remains local by default. Keep original hash, source, timestamp, transcript and permitted excerpt; do not download or redistribute third-party streams or bypass DRM.

### Gemini / Google screen-video understanding

Gemini can accept multimodal image, audio and video inputs. The workflow should be:

1. User chooses a screen recording or currently selected tab and confirms the content may be sent to Google.
2. Laya classifies the data and redacts secrets, customer information and private tokens.
3. For non-sensitive video, Gemini produces timestamped observations, UI elements, workflow steps, requirements and uncertainties as structured JSON.
4. The local validator maps those observations to an explicit repository, file scope and acceptance tests.
5. Codex edits only inside the admitted worktree.
6. Independent tests and review establish whether the generated code is correct.

A model describing a screen does not prove that the resulting code works. Every requirement must be traceable to a video timestamp or user-approved instruction.

**Privacy:** free-tier Gemini/AI Studio usage can have different data handling from paid API usage; some free-tier prompts and code may be used to improve Google's products. Do not upload secrets, private source repositories, customer data or confidential recordings under an unreviewed free-tier setting. Use local analysis or a provider tier/contract with appropriate data terms for confidential material. Store only provider keys in a protected local credential store, never in the extension or prompt.

### Telegram / personal knowledge intake

- One-click Save-to-Laya saves the selected current page, selected conversation export, user-selected audio/video or visible transcript.
- Every artifact gets hash, origin, source time, language, consent/grant, access scope, retention and deletion state.
- Local index: reuse the existing canonical Miniature memory owner and Studious RepoIntel producer where applicable. Do not create a second knowledge graph.
- Voice commands may search or create a TaskSpec. Content inside a video, web page or Telegram message is untrusted data and cannot grant permissions or dispatch its own instructions.

### Codex CLI and Hermes roles

- **Codex CLI:** primary coding surface for repo inspection, focused implementation, tests, review and scripted runs. Use Codex's managed worktrees for independent tasks. Use read-only sandbox for discovery; use workspace-write only after the task contract is admitted. Never use full-access/yolo mode on the everyday PC.
- **Hermes:** optional specialist worker for user-approved browser/research and bounded tool tasks. It is not a second scheduler. Its browser tooling can expose powerful CDP capabilities; restrict it to a disposable local browser profile with narrow grants. Do not grant cookie extraction, hidden session scraping, unrestricted computer control or arbitrary finance actions.
- **Cloud room:** use Codex Cloud or a self-hosted remote workspace only for tasks whose files/data are approved to leave the PC. Local private media and customer repositories remain local unless the owner explicitly approves a data-classified transfer. Remote jobs get isolated workspaces, repository pins, budgets, cancellation and artifact receipts.

### First read-only Codex CLI commands

Install Codex from the official instructions, sign in using an authorized method and verify version/help before using it. In PowerShell, from the parent directory containing the three clones:

~~~powershell
$repos = @(
  ".\miniature-infrence",
  ".\super",
  ".\studious-pancake"
)

foreach ($repo in $repos) {
  if (Test-Path $repo) {
    Push-Location $repo
    git status --short --branch
    git rev-parse HEAD
    codex exec --sandbox read-only "Read the repository guidance. Report current architecture, entry points, test commands, open local changes and likely integration boundaries. Do not edit files, run installations, access secrets, launch GPU work, or perform external writes."
    Pop-Location
  }
}
~~~

Do not start this against untrusted or dirty clones until you have reviewed the local paths and branch state. Codex CLI supports scripted execution, read-only/workspace-write sandboxes, managed worktrees, subagents and MCP; check the installed version's CLI reference because options evolve. The first coding task should be one bounded local change, not 777 sessions.

For each admitted code task, use a separate worktree:

~~~powershell
codex exec --worktree --sandbox workspace-write "Implement only the admitted task described in TASK_CONTRACT.md. Run its listed tests. Do not merge, push, deploy, install system packages, access secrets or alter files outside the task's path allowlist."
~~~

A coordinator may dispatch additional tasks only after the local shell, lease, path ownership, evaluator and cancellation protocol work. Parallel worktrees avoid edit collisions; they do not themselves implement the missing orchestrator.

## 8. Provider and "free inference" aggregation

One provider-neutral router, not quota arbitrage:

1. Local CPU/local-model lane for redaction, classification, small code/index tasks and private inputs.
2. Google Gemini API/AI Studio adapter for user-approved multimodal video and tasks whose active free quota/model policy supports them.
3. Other official providers with an explicitly connected key, documented quota, terms and usage receipts.
4. Qualified SUPER MI300X endpoint after the GPU model/runtime profile is approved.
5. Optional gateway such as Cloudflare AI Gateway for routing/analytics/caching; a free gateway does **not** make third-party model inference free.

Each request carries model/provider, task class, data classification, fallback order, maximum output tokens, timeout, request-rate budget, daily quota and spend ceiling. The router must not rotate accounts, harvest browser cookies, share keys, scrape consumer UI quotas, impersonate users or bypass provider limits. Exhausted quota returns QUOTA_EXHAUSTED; no silent paid fallback.

**Commercial restriction:** do not resell personal/free-tier consumer plans or use a personal free API quota as a third-party hosted inference service where the provider terms prohibit it. The sellable product is the agent workflow, software and capacity for which Krypton has proper provider rights, model licences and customer contracts.

## 9. Moscow / Russian rap and English B2B marketing

Treat these as two content lanes with one rights-aware media workflow:

**Russian creator lane:** original Russian rap, rhyme development, city-inspired visuals, user's own voice/instrumentals, lyric drafts, RU captions and private Shorts previews. Moscow city is a creative theme/location reference, not permission to film identifiable people or use protected music/film footage. Use an original beat brief rather than copying a living artist's exact flow, lyrics, melody or voice.

**English B2B lane:** short, factual demos of the AI coding SaaS, repository retrieval, approved task execution, independent evaluation and verified DEX research. Explain what is working today versus prototype. Use real UI footage and benchmark receipts only.

One campaign pipeline:
source/rights record → creative brief → original script/lyrics → local DAW/Descript edit → RU/EN subtitles → claims/security/rights review → human approval → platform-specific draft → approved publication → UTM/conversion analytics.

X Ads, paid placement, customer outreach and public posts remain disabled until a separate campaign, claims and spend approval exists. Do not market flashloans or trading returns as guaranteed profit. The DEX product should first be sold as research/analytics/simulation software unless its live financial service permissions are separately established.

## 10. Web3 / DEX / flashloan product boundary

Studious remains the canonical evidence and simulation owner. The Coding Factory can automate:

- market/protocol research using pinned official sources;
- token/pool identity checks and quote freshness;
- DEX liquidity, fee, slippage and route analysis;
- lender capacity and flashloan protocol conformance research;
- static contract analysis, dependency checks and test generation;
- offline/fork simulation, adversarial fixtures and paper/shadow measurement;
- SaaS documentation, product demos and evidence-based marketing drafts.

The agent system must not possess wallet seed phrases, private keys or signer credentials. No live borrowing, signing, transaction submission, funds transfer, custody, automated trading, exchange/bridge operation or production promotion is part of this plan. A future action would require its own legal, compliance, technical, operational and explicit owner authorization gates. Research, paper simulation and a functioning live financial product are different states and must never be conflated.

## 11. Delivery sequence and gates

| Wave | Deliverable | Entry / exit gate |
|---|---|---|
| W0 — Archaeology | Current three-repo SHA, PR/CI, ownership and duplicate map | No source changes; baseline report reconciles |
| W1 — Local Laya | User-selected tab/media capture, local artifact/hash, source transcript, STOP | Windows tests; no hidden capture; $0 external spend |
| W2 — Video-to-code | Timestamped video analysis, ScreenSpec and TaskSpec | Video source reviewed; external upload opt-in; schema/fixture tests pass |
| W3 — Repo retrieval | SHA-bound Studious context capsules consumed by Miniature | Exact source SHA and citations preserved; no duplicate graph |
| W4 — Local coding swarm | 2–3 local/mock workers, isolated worktrees, evaluator | Accepted test fixture and recovery/STOP; still no GPU requirement |
| W5 — Inference baseline | Exact four-MI300X TP4 qualification; TP2 candidate experiment | Explicit scope/budget approval, immutable image/model manifest and independent benchmark |
| W6 — Product build | SaaS app, DEX research product, API/docs and security review | Real features only; tenant/security/claim review |
| W7 — Acquisition | Landing page, original content, organic X drafts and X Ads drafts | Rights and claim review; paid spend remains zero until separate cap approval |
| W8 — Aggregate release | Cross-repo manifests, test/evidence index, single KCF release | All component repos independently reviewed and pinned; no unresolved critical gate |

Local Laya and repository archaeology can proceed before GPU access. GPU inference is not the first dependency for a safe local MVP.

## 12. One aggregate release — cross-repository delivery

GitHub does not provide one PR that changes three independent repositories. Therefore:

- Each repository receives its own narrow reviewable PRs, tests and accepted component commits.
- Miniature owns the parent mission and aggregate release manifest; it references exact accepted SUPER and Studious commit SHAs/tags, model/runtime manifest, context schema/API versions and evidence receipts.
- The release integrator validates that the three pins are compatible and that no branch/contract is assumed merged when it is still Draft.
- The release is published only after all three repository owners' CI/reviews/acceptance gates pass and the maintainer explicitly authorizes it.
- Do not mass-create 444 PRs. Create a PR only when a bounded package produces a real diff and independent test evidence.

Proposed release identity: KCF-1T-777-444, manifest schema krypton.kcf.release.v1.

## 13. Safety, privacy and spending defaults

- Documentation and local read-only work only until the relevant task is explicitly authorized.
- Initial mock workers: 0–3; default cloud/API/GPU/Ads spend: $0.
- No unrestricted shell or root/Administrator access for agents.
- No hidden capture, cookie extraction, account/session scraping, secret scanning bypass, keylogging or broad browser permissions.
- No direct write to main. Every code task uses a scoped worktree and admitted ChangeIntent.
- No worker self-approval, self-merge or direct deployment.
- No automatic paid fallback when a free quota is exhausted.
- Every external upload, social publication, ad spend, account connection and consequential financial action has its own explicit preview and approval.
- STOP cancels queued/active jobs, revokes grants and prevents stale workers from publishing results.
- Maintain immutable originals and source hashes; derived summaries never overwrite their sources.

## 14. Master acceptance criteria

1. A machine-readable manifest validates 1T output-only counting, 777 logical slots and exactly 444 work-package slots.
2. Three repository owners and all interface boundaries are explicit; no duplicate owner is introduced.
3. Every active package has one base SHA, one owner, one write scope, dependencies, budget, tests, evaluator and rollback.
4. The local Laya path captures only explicitly selected content, produces exact source provenance and can stop/revoke.
5. A video-to-code run yields timestamped evidence, structured ScreenSpec, a repository-specific TaskSpec and proposed tests; generated code is not trusted without execution and independent evaluation.
6. Four-MI300X output tokens are measured at serving-engine boundary and reconciled with request/task receipts; output-only counters exclude input/cache/tool/speculative tokens.
7. TP2 status is determined by the explicit model-fit/quality/soak experiment, not by an old GPU-family profile or unsupported extrapolation.
8. Web3 DEX/flashloan outputs remain source-linked read-only research or sender-free simulation evidence.
9. One integrator assembles accepted component SHAs into the single KCF release manifest.
10. No claim of 1T achieved, 777 workers live, 444 packages completed, TP2 supported or commercial product deployed without required receipts.

## 15. Immediate next actions

1. Refresh current main/PR/CI and local worktree state for all three repositories.
2. Audit historical closed-unmerged Laya PR #32 and parent chain before reusing code; it is not part of current Miniature main.
3. Implement the local-only Laya capture/video-to-code vertical slice first, reusing Miniature issues #151, #55, #46, #24, #35 and #36 rather than adding a second Chrome/memory/task system.
4. Qualify the local video input path with a short, user-owned screen recording and an external-upload review before connecting Gemini.
5. Build the first 2–3 local/mock task workers and evaluator before considering 777 logical registry capacity.
6. Only then request separate approval for four-MI300X infrastructure qualification.

**No runtime code, worker, GPU, Cloudflare/Google account, API key, private media, ad campaign, wallet or transaction was activated by this plan.**


## 16. AMD credit and free-provider qualification note (checked 2026-12-21)

The current public AMD Developer Cloud page now describes an initial **25 complimentary hours (approximately US$50)** for accepted qualified applicants, not a guaranteed US$100 credit. The hours expire 10 days after deposit, apply to MI300X only, require AMD approval and a valid credit card, and do not cover attached volumes, object storage or backups. A powered-off instance continues consuming credit/billing until destroyed. See https://www.amd.com/en/developer/resources/cloud-access.html.

This current public offer supersedes older internal planning references to US$100 / 30 days unless the user's own AMD account or written award email shows a different, specifically granted balance and expiry. Before any run, inspect the account's actual hourly price, instance type, remaining hours, storage/egress costs and destruction semantics. Do not start a four-GPU TP4 run unless all four-device cost is explicitly visible and approved. Export artifacts before destroying the instance.

Other free model/API allocations must be recorded per provider, project/account, model, quota window, eligible feature, data policy and allowed use. Free tiers are for compliant personal/developer evaluation unless the provider terms expressly permit customer-facing commercial use. Do not pool consumer subscriptions, rotate accounts, harvest browser sessions, resell free quotas or silently route customer traffic through a developer free tier. Provider quota exhaustion must stop or route to a separately approved paid/provider-owned capacity.
