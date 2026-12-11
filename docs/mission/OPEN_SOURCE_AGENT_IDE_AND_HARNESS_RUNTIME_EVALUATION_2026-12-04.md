# Open-Source Agent IDE and Harness Runtime Evaluation: BB + Cloudroom Core

**Mission:** CC-MASTER-2026-12-04  
**Status:** Candidate evaluation contract. Neither upstream project is adopted as a production dependency or deployed by this document.

## 1. Correct identification

The project likely meant by the user is not a traditional Visual Studio Code fork. The relevant open-source components are:

- **BB (get-bb/bb)** — a web/desktop/CLI/HTTP-API agentic IDE. It organizes work in threads that can be followed live, steered and handed to another agent. It uses existing provider CLIs/agent harnesses. The repository declares an MIT license. It is actively developed; Windows/Linux packaging and workflows may still be alpha/evolving.
- **Cloudroom Core (davidondrej/cloudroom-core)** — an Apache-2.0 self-hostable Rust service for running coding-agent CLIs (Codex, Claude Code, Pi, OpenCode, Hermes and others) on a Linux machine, persisting session history and exposing a token-authenticated HTTP API. The project is related to a Cloudroom GUI built on BB.
- **Cloudroom app** — a client that connects to Cloudroom Core and supports moving/handoffing a running agent session between local and cloud contexts. Treat session portability as a candidate feature to test, not yet as Miniature's durable checkpoint contract.

Primary upstream evidence:
- BB: https://github.com/get-bb/bb
- BB license: https://github.com/get-bb/bb/blob/main/LICENSE
- Cloudroom Core: https://github.com/davidondrej/cloudroom-core
- Cloudroom: https://github.com/davidondrej/cloudroom
- Cloudroom setup/security: https://github.com/davidondrej/cloudroom-core/blob/main/docs/setup.md and https://www.cloudroom.dev/security

## 2. Proposed division of responsibilities

Do not replace Miniature with BB or Cloudroom. Evaluate them as optional adapters:

| Concern | Canonical owner | Candidate contribution |
|---|---|---|
| Product/tab navigation, Mission Eye, Memory, settings | Miniature | BB UI patterns or selected web components after an integration spike |
| Agent thread UI, live follow/steer/handoff | Miniature thread/Agent Floor APIs | BB thread UI/client adapter |
| Mission DAG, TaskSpec, dependencies, task IDs | Miniature | None; Cloudroom/BB cannot own a competing task graph |
| Task leases, path reservations, fencing, budget | Miniature | None; these remain admission authority |
| User approvals, capability grants, STOP/revoke | Miniature policy plane | Harness receives only pre-authorized scoped capabilities |
| Actual CLI harness execution | Miniature WorkerAdapter | Cloudroom Core and/or ACP/CLI process adapters |
| Durable task/event/source/artifact history | Miniature Postgres/EventStore + private object store | Cloudroom session history is an execution transcript/source feed, imported by receipt and hash |
| Evaluation and patch integration | Miniature M1-008 / M1-000 | BB/Cloudroom can produce patch/session artifacts; they cannot self-approve |
| GPU model serving | Miniature inference router | Independent provider/local serving adapters |

The core principle: **Miniature remains the control plane; BB may be the operator workbench; Cloudroom may be one isolated process/harness runtime.** The same TaskSpec, lease, capability, event, artifact and evaluator contracts must apply whether a worker is started by Miniature's native process adapter, Cloudroom Core or another harness.

## 3. Security findings that change the integration design

### BB

- Its README describes production telemetry as anonymous usage events; it documents an opt-out using the environment variable BB_TELEMETRY=false. A deployment must either disable this for the evaluation build or document exact data/consent behavior and verify that the environment reaches every process.
- The documented dev:remote and start:worktree-remote modes bind listeners to all IPv4 interfaces. The README warns that the server API is unauthenticated and allows command execution/file reads. These modes must never be exposed to a public or untrusted network. Use loopback + an authenticated private tunnel/reverse proxy, restrictive firewall and explicit origin controls.
- BB is in active development; pin the exact commit, package lock, runtime and build artifact. Review dependencies/SBOM, telemetry, extension/plugin trust, update mechanism and workspace storage before shipping.

### Cloudroom Core

- Upstream states its HTTP API uses a secret token and listens on localhost unless explicitly put behind HTTPS. Its setup docs recommend private Tailscale Serve and explicitly warn not to expose Core with Tailscale Funnel.
- Upstream says agents run as a separate Linux user without sudo, and cannot read Core token/history files. Preserve and test that boundary in the exact pinned release.
- Core's README states agents run without approval prompts and suggests a separate machine per trusted user. Therefore **do not treat Cloudroom's internal command guard as Miniature's permission system**. Miniature must pre-authorize each worker's exact TaskSpec, workspace, network scope, tool capability, secret references, budget and expiry before the harness is launched.
- The hosted Cloudroom product describes each thread as an isolated sandbox, where the agent may have admin inside its own sandbox. Do not equate that hosted isolation claim with a self-hosted Core deployment; test the actual deployment and OS/container boundary.
- History on a local disk is not the Miniature canonical archive. Export/import it through a bounded, hashed receipt; verify it survives Core upgrade/restore and GPU VM destruction.

### Non-negotiable boundary

A BB thread or Cloudroom harness session may request work, but cannot:
- create or elevate its own Mission permission grant;
- bypass the canonical scheduler/TaskSpec/lease/fencing/budget authority;
- read provider secrets outside a scoped secret broker;
- access another tenant/workspace or the host filesystem;
- publish a patch directly to the parent PR or approve its own output;
- activate GPU spend, residential egress, live Web3 transactions or an external mutation.

## 4. Architecture choices to benchmark

### Option A — Miniature-native minimal MVP

- Miniature web shell + Agent Floor + Monaco editor.
- Existing workspace API and bounded terminal.
- Native process/ACP/CLI harness adapters.
- Supabase/Postgres EventStore + private object store; a CPU worker host; a shared Chromium pool.
- Advantages: smallest dependency surface and full control over the unified product.
- Risk: more UI/thread and harness integration must be built by Miniature.

### Option B — BB as the agent workbench

- Keep Miniature as mission/control/data authority.
- Run a pinned BB web/HTTP-API service as an optional workbench surface behind authenticated access.
- Map BB thread IDs to Miniature mission/task/run/worker IDs; mirror events and patches by receipt.
- Use BB for live steer/follow/handoff and multi-provider UI if its extension/API surfaces can be safely integrated.
- Do not let BB's own data store become the canonical project library or task ledger.

### Option C — Cloudroom Core as an execution adapter, BB as UI candidate

- Run one Cloudroom Core per trusted worker security boundary or isolated machine/sandbox pool; do not share one broad machine across mutually untrusted tenants.
- Miniature claims a task, compiles the TaskSpec and capability grants, then launches a Cloudroom harness session with a bounded workspace and scoped credentials.
- Worker heartbeats, process observations, tool/action records, terminal output, checkpoint and final patch are converted to Miniature EventEnvelope/ArtifactReceipt records.
- Miniature owns STOP: it cancels/reaps the Cloudroom child process tree and independently observes exit.
- Session teleport/handoff may be used for interactive operator convenience only after equivalence tests; durable recovery still uses Miniature checkpoint schemas, source hashes and fencing generations.

### Option D — Full VS Code-compatible environment

Keep code-server/OpenVSCode Server or Eclipse Theia as a separate optional IDE service. Compare it with BB on extension compatibility, web footprint, language-server integration, collaboration and maintainability. It is not required for the first useful tab.

## 5. Required spike and measurements

Pin exact upstream commit SHAs and lockfiles before a code-bearing integration. The W3-10 spike must run only with a synthetic repository and non-sensitive test credentials on an isolated CPU-only worker; no AMD GPU spend or private repo access is required.

Compare Option A, BB, Cloudroom Core and BB+Cloudroom with the same bounded task set:
- cold start and warm start latency;
- idle/active CPU, RAM, disk growth, open file descriptors and process count;
- worker spawn/stop/restart and child-process reaping;
- streaming event latency, missed/duplicate event recovery and session identity mapping;
- live follow/steer/handoff correctness and race handling;
- workspace/worktree isolation, path allowlist and network policy enforcement;
- exact source/patch hashes and import of session history into Miniature;
- browser refresh, worker host reboot and GPU-instance loss recovery;
- API auth, origin/CSRF, cross-tenant IDOR, secret exposure, localhost/all-interface bind and Tailscale exposure tests;
- license/SBOM, plugin/extensions trust, anonymous telemetry and opt-out verification;
- measured accepted coding goodput, rework, evaluation pass rate and cost per accepted task.

A spike must publish a signed/hashed decision receipt with rejected alternatives and unresolved gaps. Do not adopt a component merely because its demo UI looks more complete.

## 6. Foundational services beyond AMD

Minimum CPU/control infrastructure should remain deliberately small:

1. One canonical Postgres/EventStore and Auth plane.
2. One private S3-compatible object store for immutable archives, artifacts and checkpoints.
3. One lightweight API/webhook/queue delivery layer (Workers/Queues may be candidates; queues do not own durable task state).
4. One or more CPU worker/workspace nodes running rootless containers or a qualified microVM boundary.
5. One shared isolated Chromium/Playwright pool.
6. One model/provider registry and inference router; GPU nodes are optional workers, not the control plane.
7. Secret broker, least-privilege connector registry and private admin network.
8. OpenTelemetry-compatible events/metrics/logs plus dashboard and independent evaluator.
9. GitHub CI/build registry for signed or hash-pinned worker images and SBOMs.
10. Optional BB/Cloudroom adapter only after W3-10 qualifies the preceding security and portability criteria.

Start with Docker Compose on one small CPU node for the pilot; add Kubernetes/Kueue and Ray Serve LLM only when real multi-node admission, workload scheduling and model-parallel benchmarks justify the operational cost. Preserve Miniature's own canonical Mission scheduler and ledger regardless of the runtime chosen.

## 7. Implementation task

**W3-10 — Open-source Agent IDE and Harness Runtime Qualification**

Owner: M1-005 UI with M1-004 browser/runtime adapter; independent evaluator M1-008.

Acceptance:
- perform a read-only upstream audit of BB, Cloudroom and their pinned dependency/licence/telemetry/security surfaces;
- create a synthetic-repo spike using BB's HTTP API/thread UI and Cloudroom Core's token-authenticated CLI harness API;
- compare against Miniature-native Monaco + process/ACP adapter and code-server/OpenVSCode Server where useful;
- prove that only Miniature Mission APIs can create tasks, lease work, grant capabilities, set budget or authorize writes;
- test unauthenticated BB remote mode is blocked by deployment policy and Cloudroom Core never becomes public through Funnel/open ports;
- verify the selected Cloudroom Core OS/user boundary, process STOP, per-worker isolation, history export/hash and restart recovery;
- map every external thread/session to canonical Miniature mission/task/run/attempt/session/worker IDs with immutable event/artifact receipts;
- measure latency, CPU/RAM/disk, concurrency, accepted goodput, quality, cost, operator UX, lock-in and maintenance;
- publish a DecisionReceipt: ADOPT_BB_UI, ADOPT_CLOUDROOM_WORKER_ADAPTER, ADOPT_BOTH_WITH_BOUNDARIES, KEEP_MINIATURE_NATIVE or DEFER, with exact evidence;
- keep the spike CPU-only and no-spend; no private data, account credentials, GPU provisioning or production deployment.

Do not globally add a new UI/runtime dependency until the receipt demonstrates a material improvement over the native MVP without weakening Miniature's control plane.


## Addendum — Codex Local and Cloudroom economics (2026-12-05)
Cloudroom and Codex must be evaluated as distinct layers:

- **Codex Local:** OpenAI currently documents Codex availability across ChatGPT plans including Free, with plan-specific limits. Codex CLI and IDE extension can sign in with ChatGPT for local work. Codex Cloud is not included with Free/Go.
- **Cloudroom Core:** open-source self-hostable session/workspace runtime. Harnesses use the user's own provider logins and call model providers directly.
- **Cloudroom Cloud Credits:** pay for active cloud sandbox compute. Current Cloudroom documentation describes 1,000 monthly credits for the Free plan; idle/waiting/local threads and model-token charges are separate. Treat the credit amount and rates as dated provider data, not a permanent guarantee.
- **Model entitlement:** remains owned by the user/provider account. Cloudroom does not aggregate users' ChatGPT/Claude subscriptions into a common token pool.

The Miniature adapter must preserve the owner and route type for every harness. For Codex Free, the first route is a locally paired user's Codex CLI, not an unofficial ChatGPT API, not Codex Cloud and not hosted App Server auth. Use exact worktrees, codex exec --json, a scoped workspace sandbox and on-request approvals. Map operational events to Miniature's existing EventEnvelope and preserve credentials on the user's device.

Sources:
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- https://learn.chatgpt.com/docs/cli/reference
- https://www.cloudroom.dev/docs/harnesses
- https://www.cloudroom.dev/docs/cloud-credits
- https://github.com/davidondrej/cloudroom-core


## Addendum — the first user product is the browser IDE, not a local CLI (2026-12-05)

Cloudroom Core is evaluated as an optional harness/session runtime. It is not the VS Code browser editor. The IDE comparison is Monaco versus code-server versus OpenVSCode Server versus Eclipse Theia. Do not fork Cloudroom for editor UI; keep the editor and coding harness separately replaceable but joined by exact Miniature workspace/task/session IDs.

The first user pilot is a Miniature browser workspace with connected GitHub repositories, editor, Git diff, terminal, tests, Agent Floor and task swarm. Local Codex CLI is deferred and optional, not a requirement to access the site or use ChatGPT Free for in-product reasoning through an eligible published Miniature ChatGPT app.

The Miniature ChatGPT app must use official Apps SDK/MCP distribution, explicit OAuth/tenant authorization and scoped tool calls. Private custom MCP connection and published app directory distribution have different availability. Verify Free and Latvia/EEA access; keep manual bundles if it is not available. ChatGPT's built-in GitHub connector is read-only; Miniature's GitHub App controls writes.

See CHATGPT_FREE_APP_BRIDGE_AND_SECURE_BROWSER_IDE_2026-12-05.md and mission tasks W3-12, W3-02, W3-10, W4-11 and W6-23.
