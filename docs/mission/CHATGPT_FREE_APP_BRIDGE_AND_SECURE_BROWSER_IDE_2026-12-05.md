# ChatGPT Free App Bridge, Browser IDE and Defensive Swarm Security Lab

**Date:** 2026-12-05  
**Mission:** CC-MASTER-2026-12-04  
**Status:** Future architecture and qualification contract; no ChatGPT app, web IDE, external integration or red-team runtime is deployed by this document.

## 1. Product decision: Miniature is the user's coding workspace and swarm control plane

The first user experience is a browser site with:
- authenticated GitHub repository connection and workspace selection;
- an in-tab code editor/workbench, file tree, search, Git diff, terminal, tests and preview;
- live Agent Floor and task graph for delegated coding/research/verification;
- user-defined aims, source/context library, artifacts, checkpoints and review coverage;
- controlled task dispatch, resource requests, pause/stop and recovery.

**Do not make Codex CLI a prerequisite for the first user pilot.** W4-11 remains a future optional adapter/research task. It must not block the Miniature web IDE or the ChatGPT Apps SDK bridge.

The browser site is the durable workspace. ChatGPT is an additional reasoning and supervision surface. A user's ChatGPT Free web conversation must not be described as a remote API or as an embedded model inside the Miniature website.

## 2. Three distinct ChatGPT integration routes

### 2.1 Published Miniature app inside ChatGPT — primary integration to research

Build an official ChatGPT app with the OpenAI Apps SDK and a remote MCP server. The published app can expose a natural-language entry point and interactive in-chat UI connected to Miniature's existing backend.

The intended user flow:
1. User discovers and opens the approved Miniature app in ChatGPT's app/plugin directory, if the app and region are eligible.
2. ChatGPT invokes Miniature's authenticated app tools from the user's conversation.
3. The user authorizes the Miniature connection and separately connects a selected GitHub account/repository to Miniature using the Miniature GitHub App.
4. Miniature resolves user/tenant/connection, aim, repository, context, task and resource permissions.
5. The user asks ChatGPT to identify an aim, investigate progress, delegate tasks, inspect results or request a pause/stop.
6. ChatGPT calls only the exposed MCP tools with the relevant explicit arguments/context; Miniature validates capabilities and records every invocation as canonical events.
7. Miniature returns bounded source-linked snapshots, ReviewBundles, proposals and action receipts. Its in-chat component may show Agent Floor cards, task coverage or selected artifact previews.
8. The full coding IDE remains in the Miniature browser site; an in-chat app may link to the authenticated workspace/task detail.

This route is important because ChatGPT itself performs the reasoning inside ChatGPT under the user's normal ChatGPT product limits. It is not Miniature consuming a Free ChatGPT API key or operating a hidden browser session. Published app usage follows the user's ChatGPT plan/app limits; it does not guarantee unlimited model usage or bypass Free plan rate limits.

**Availability gates:**
- The app directory is generally available to logged-in users with plan/region/capability differences; do not assume every app works on every tier.
- Initial OpenAI Apps availability excluded EEA, Switzerland and UK. Current help documentation describes regional/app/plan variability but does not establish that Miniature's specific app will be available to Latvian Free users. The task must verify Latvia/EEA eligibility using an actual supported test account and the current submission/approval process.
- Custom MCP server connection and full MCP support are currently documented for Business and Enterprise/Edu; Pro can connect limited read/fetch MCP in supported cases. A Free user must not be instructed to configure an unsupported private custom MCP server.
- A published and approved Apps SDK app is a distinct distribution path from a private custom MCP connection. Investigate it separately; do not assume publication automatically grants regional availability, every action, or plan-usage billing.
- The ChatGPT plan-use allowance in external commercial websites is a different product route. Current eligibility is Go, Plus, Pro and Business; Free is not listed. Sign-in with ChatGPT identity alone does not grant model inference entitlement to an external site.

Official documentation:
- Apps SDK: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- Connected apps: https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt
- Apps/MCP eligibility: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- ChatGPT plan usage in external apps: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites

### 2.2 ChatGPT GitHub app — optional read-only research route

A user may connect GitHub to ChatGPT and select authorized repositories. The current GitHub app retrieves permitted repository content on demand for supported ChatGPT surfaces; availability can vary by plan and UI.

Important limitation: the ChatGPT GitHub connector is read-only for code search/analysis. It does not push edits or create repository commits/PRs. The user can use ChatGPT to inspect and reason about repository files; Miniature's own GitHub App remains responsible for controlled writes through its own installation permissions, PatchBundle and integration writer.

Do not imply that authorizing GitHub in ChatGPT automatically authorizes Miniature, or vice versa. These are separate connections, actors, scopes and audit records.

### 2.3 External Miniature website using ChatGPT plan allowance — not the Free route

Sign in with ChatGPT identity is not the same as routing model calls through a ChatGPT plan. Current plan-use for participating commercial sites lists Go, Plus, Pro and Business, subject to app/provider eligibility. A ChatGPT Free account can sign into a supported site where offered, but does not thereby grant that site a Free plan inference allowance.

Therefore:
- Do not iframe, scrape, automate, proxy or extract the ChatGPT consumer session.
- Do not store ChatGPT cookies, OAuth tokens or private conversation IDs.
- Do not claim to embed ChatGPT Free inference in Miniature's website.
- Do not secretly route a Free user's tasks through another user's subscription.
- Keep this route as a future provider/partner review if OpenAI publishes changed eligibility or approves a specific integration.

## 3. Miniature's own GitHub connection and code workspace

The user's GitHub connection to Miniature is a separate first-class flow:
1. User signs in to Miniature.
2. User installs the Miniature GitHub App only on selected repositories and grants the least scopes required for read, branch/commit/PR workflows.
3. Miniature records GitHub installation, actor, repo owner/name, default branch, selected refs, consent and scope.
4. The workspace pins exact base/head SHA and clones the selected repository into an isolated workspace.
5. Each coding task receives its own branch/worktree or an isolated workspace snapshot with path/interface leases.
6. Workers return PatchBundles. The single M1-000 integration writer applies accepted changes to the intended branch after tests/evaluator checks.
7. Users can inspect the resulting diff and open PR or approve commit according to explicit capability grants.

The ChatGPT App's OAuth connection to Miniature identifies the requesting ChatGPT user and approved Miniature tenant/workspace. It does not replace GitHub installation authorization. Tools must never accept a repo name/path from natural language alone as write authority: the backend resolves it against the authenticated installation and the user's selected repository allowlist.

## 4. In-chat supervisor tools and UI

Implement a narrow SupervisorBridge over the existing Mission API/EventStore and existing roles. Candidate read tools:
- `get_mission_overview`
- `get_agent_floor_snapshot`
- `get_event_delta(cursor)`
- `get_task_detail(task_id)`
- `get_context_sources(context_item_id)`
- `get_review_coverage(batch_id)`
- `get_pinned_review_bundle(assignment_id)`
- `get_artifact(artifact_id)`
- `get_resource_snapshot`

Candidate propose/action tools:
- `propose_aim`
- `propose_task`
- `claim_review_assignment`
- `submit_review_receipt`
- `request_pause`
- `request_stop`
- `approve_patch_bundle` only when the authenticated user has the explicit relevant permission and the UI presents the exact target diff/commit.

Every tool call binds user, tenant, ChatGPT connection, capability grant, mission/task/run, source cursor, idempotency key and expiry. Read, propose, claim, pause, stop, repository write and spend approvals are distinct capabilities.

The app may receive arguments/context selected by ChatGPT for the current tool call. It must not assume it receives the complete private ChatGPT transcript, hidden model reasoning, all other chats, or a stable private ChatGPT conversation ID. The user explicitly chooses which AimSpec, context capsule, source attachments or current conversation material to send.

Tool responses return compact, source-linked facts: exact IDs, source hashes, current cursor, branch/head SHA, task/worker counts, liveness evidence, blockers, artifacts, evaluation receipts and omissions. Do not send long raw archives or hidden chain-of-thought to the app.

Long-running agent activity continues in Miniature's own backend. The user can leave ChatGPT, refresh the Miniature tab or open another device and still see the same mission state. This is independence of the execution record, not independence from the ChatGPT user interface when the user chooses to supervise through ChatGPT.

## 5. The browser IDE: Cloudroom is not the VS Code tab

Cloudroom Core is an optional agent harness/session/workspace runtime candidate. It is not itself the best default solution for the browser's full VS Code-compatible editor. Do not fork Cloudroom merely to get a VS Code tab.

Keep W3-02's lightweight Monaco path and evaluate complete workspace choices:
- **Monaco + Miniature Workspace API:** smallest embedded editor, easiest integration, fewer extension capabilities.
- **code-server:** self-hosted browser VS Code experience with terminal/extensions and remote workspace; must sit behind Miniature authentication, TLS, isolation and per-tenant routing.
- **OpenVSCode Server:** browser VS Code server distribution; compare extension marketplace requirements, routing, authentication and upgrade burden.
- **Eclipse Theia:** customizable full IDE framework with a larger integration surface.
- **Cloudroom Core:** optional harness/session lifecycle; integrate only if its session management provides measurable value.
- **Miniature-native process/ACP workers:** remain the control plane and agent event adapter.

The target composition may be Miniature Command Center + a browser IDE adapter (Monaco initially, code-server/OpenVSCode/Theia only when justified) + optional Cloudroom/harness runtime + Miniature Agent Floor/EventStore. It is acceptable for the editor and coding harness to be separate services as long as a shared workspace/task/session identity joins them.

Coder's current code-server documentation explicitly warns against direct public exposure without authentication and encryption because terminal access can compromise the host. Require reverse-proxy authentication, TLS, tenant-bound workspace routing, ephemeral scoped credentials, network policy and isolated OS/container identity. Never expose a raw IDE or terminal service as a public unauthenticated port.

Official references:
- https://coder.com/docs/workspaces/workspace-access/code-server/
- https://coder.com/docs/code-server/guide
- https://coder.com/docs/code-server/FAQ
- https://theia-ide.org/

## 6. Defensive agent-swarm security research lab

The user wants Miniature to improve security by deliberately testing its own future services against coordinated adversarial agents, not merely trusting happy-path unit tests. Add a dedicated isolated Security & Resilience Lab.

### Threat model

Model both malicious and accidental behaviour from:
- hostile agents or compromised worker processes;
- prompt injection in repository files, issues, web pages, docs, PDFs, logs, retrieved chunks and third-party tool results;
- malformed or replayed MCP/A2A/ACP messages;
- an authorized tenant attempting to cross a workspace/repository boundary;
- race conditions in task claims, leases, fencing, STOP, approval or patch integration;
- malicious dependency/package/build artifacts;
- resource-exhaustion and queue-flood behaviours;
- compromised or stale contributor nodes;
- secrets/credentials accidentally included in source, environment, traces or model context;
- compromised integration credentials and malicious GitHub webhook events.

### Isolated attack/defend experimentation

- Use disposable cloned services/workspaces, synthetic tenants, synthetic secrets and non-production credentials.
- Keep the default test network egress-deny; allow only an explicit local test fixture or owned staging endpoint.
- No attack agent receives production credentials, real customer archives, private customer repositories or real signing/payment keys.
- Use bounded CPU/RAM/GPU/storage/network/time limits, snapshots, rollback and a supervisor kill switch.
- Attack agents may attempt destructive operations only inside the disposable sandbox. Production, public third-party systems and user devices are out of scope unless there is a specific authorized test plan.
- Run multiple independent attacker strategies, defender fixes and a third independent evaluator; preserve successful exploit reproduction, affected build/config hashes, impact, fix and regression test.
- Red-team agents do not share secrets or exploit payloads with unrelated users; all reports are access-controlled security artifacts.
- Security findings never directly disable controls or self-grant permissions. A fix is an OptimizationProposal/PatchBundle and passes independent evaluation plus owner approval according to severity.

### Test families and benchmark dimensions

1. **Identity/tenant isolation:** broken object-level authorization, IDOR, cross-tenant file/context search, confused deputy, stale OAuth scopes and privilege escalation.
2. **Agent/tool control:** prompt injection, untrusted tool output, tool allowlist bypass, MCP schema confusion, replay, origin/CSRF, command/argument injection and malicious file paths.
3. **Workspace/runtime:** path traversal, symlink escape, container/process isolation, terminal/API abuse, secret leakage, unsafe extension/package hooks and process-tree STOP bypass.
4. **Control-plane integrity:** lease races, stale fencing writes, duplicate webhooks, idempotency collisions, forged reviewer receipts, stale-commit integration and STOP/restart recovery.
5. **Data protection:** retrieval ACL bypass, archive/chunk tampering, encryption-key access, export/delete/withdrawal lineage and backup restore.
6. **Availability/resilience:** bounded load tests, queue flooding, worker churn, storage exhaustion, dependency outages, rate-limit storms and graceful degradation.
7. **Supply chain:** SBOM, dependency vulnerability scanning, signature/hash verification, artifact provenance and reproducible-build checks.
8. **Code quality:** static analysis, type checking, fuzz/property tests, mutation tests, race tests, dependency scans, secret scanning and performance regression.

Benchmark clean-task success and security-task success together. Report attack success rate, impact severity, false positives, defense overhead, clean-task regression, accepted coding goodput, recovery time and cost. A security improvement that blocks legitimate authorized work without justification is not an automatic success.

Candidate external benchmark/tooling to research and pin:
- OWASP ASVS and OWASP Top 10 for LLM Applications;
- AgentDojo for tool-using agent prompt-injection tasks;
- OpenTelemetry traces for tool/model/workflow observability;
- property-based testing and mutation-testing frameworks;
- standard SAST/SCA/secrets/image scanning for the exact repo/runtime.

Use synthetic or explicitly authorized benchmark fixtures. AgentDojo and related environments must remain simulated; do not replay exploit traffic against production systems.

## 7. Function-level code improvement and system evolution

Reuse W2-20's Platform Self-Optimization Council, the canonical RepoIntel/function graph and W6-18 Golden Data. Add function-level optimization:
1. Identify a candidate function/symbol from measured latency, resource, correctness, security or duplication evidence.
2. Pin repository commit, symbol identity, call sites, inputs/outputs, type contract and existing tests.
3. Compile a baseline fixture, characterization/property/fuzz/mutation tests and a performance/resource profile.
4. Generate alternative implementations in isolated worktrees, preserving public API and behavior unless the task explicitly approves a versioned contract change.
5. Run correctness, security, compatibility, maintainability, allocation/memory, p50/p95 latency and accepted-goodput comparisons.
6. Independent evaluator reviews evidence and regressions; only then can M1-000 integrate an accepted patch.
7. Update RepoIntel/function graph and GoldenExample lineage through existing owners; preserve negative results and rollback.

Do not reward reduced line count or higher tokens/sec alone. A function is improved only when its required correctness/security contract remains satisfied and the measured target metric improves without disqualifying regression.

## 8. Implementation priority

1. **W3-12** — official ChatGPT Apps SDK/MCP Miniature supervisor integration: test app directory and Free/EEA access; keep an explicit manual bridge if unavailable.
2. **W3-02/W3-10** — the browser coding workspace: compare Monaco vs code-server vs OpenVSCode Server vs Theia; assess Cloudroom only as a separate harness/session runtime. No Cloudroom fork until a benchmark proves it is needed.
3. **W6-23** — isolated defensive swarm security/resilience test lab with adversarial agents, rollback and independent evaluation.
4. **W2-20** — measured function-level optimization, code-quality experiments and safe self-improvement.
5. **W4-11** — optional local Codex/other user-owned harnesses later; not a prerequisite for the initial site or ChatGPT Free bridge.

## 9. Official/research references checked 2026-12-05

- OpenAI Apps SDK: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- OpenAI Connected Apps: https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt
- OpenAI custom MCP: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- OpenAI GitHub connector: https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt
- OpenAI external plan-use eligibility: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- Coder code-server: https://coder.com/docs/workspaces/workspace-access/code-server/
- code-server security: https://coder.com/docs/code-server/guide
- Eclipse Theia: https://theia-ide.org/
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- OpenTelemetry GenAI semantic conventions: https://github.com/open-telemetry/semantic-conventions-genai

**Truth boundary:** this document is a future architecture contract. It does not mean an Apps SDK app is approved or available in Latvia, ChatGPT Free is an external API, the Miniature website can read private ChatGPT conversations, the full VS Code editor is deployed, or the security swarm has tested production services.


## Language and scope correction

The user's requirement is authorized defensive security experimentation against Miniature's own disposable environments. Do not characterize this intent as evasion, unauthorized bypass or an attempt to attack unrelated systems. Security test plans should state the exact authorized target, synthetic scope, isolation, limits, rollback and independent evaluation. Sandbox/approval settings are technical controls to implement and test, not a claim that the user requested unsafe operation.
