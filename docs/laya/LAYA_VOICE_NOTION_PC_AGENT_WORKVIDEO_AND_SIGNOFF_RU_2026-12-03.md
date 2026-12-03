# Laya: voice command language, Notion context, agent work videos and human sign-off

**Status:** architecture / implementation contract; documentation-only.  
**Date:** 2026-12-03 (Europe/Riga).  
**Parent:** Miniature Inference PR #71, branch `docs/krypton-unified-agent-compute-web3-hub-2026-12-03`, observed base SHA `09ebf4498a4dc0973e974c83e2aa395c9aef06bd`.  
**Canonical product owner:** Miniature Inference.  
**Canonical repository-intelligence producer:** Studious Pancake.

This document ties together existing Laya, voice, PC-control, RepoIntel, Notion and media work. It does not create another scheduler, memory database, repository graph, media queue, billing ledger or approval authority.

## 1. User outcome

Ivans should be able to speak naturally in Russian, English or Latvian to Laya on a Windows PC, inspect the current state of both connected repositories, assign bounded work to coding/research/test agents, watch their progress, review the actual diff and tests, receive a truthful video report of the work, and personally approve any consequential signature or external action.

The interface should understand plain language. It should not require the user to learn a programming language. Internally, every utterance is normalized to a typed, inspectable task contract before an agent can act.

## 2. Canonical ownership and existing work to reuse

### Miniature Inference — one execution control plane

- [PR #71 — unified Agent Swarm / Compute OS / Web3 hub](https://github.com/BobIvans/miniature-infrence/pull/71): parent architecture for this addendum.
- [PR #57 — ChatGPT Repo-to-Agent-Swarm](https://github.com/BobIvans/miniature-infrence/pull/57): repo connection, bounded swarm, worktrees, evaluator and Draft PR workflow.
- [PR #32 — Laya Chrome voice/video workbench](https://github.com/BobIvans/miniature-infrence/pull/32): browser workbench, editable transcript, selected media context, Laya task planning.
- [PR #72 — Windows PC capture and local Whisper](https://github.com/BobIvans/miniature-infrence/pull/72): one-shot microphone/system-output capture and loopback STT service; tests were declared added but not run in the inspected PR description.
- [PR #33 — Windows voice hotkey and memory recall](https://github.com/BobIvans/miniature-infrence/pull/33): documented Win+Alt+I interaction contract.
- [Issue #24 — visual Agent Control Room and voice-command router](https://github.com/BobIvans/miniature-infrence/issues/24): visible session targeting, permission grants, action allowlist and stop controls.
- [Issue #25 — approved memory/chat/repo/media intake](https://github.com/BobIvans/miniature-infrence/issues/25): canonical import, provenance, redaction and retrieval owner.
- [Issue #23 — multi-session capture and AI video generation](https://github.com/BobIvans/miniature-infrence/issues/23): canonical media capture/generation workflow. It remains a task specification, not proof of an implemented video engine.

### Studious Pancake — read-only repository intelligence

- [PR #720 — voice-to-task RepoIntel intake contract](https://github.com/BobIvans/studious-pancake/pull/720).
- [PR #721 — two-repository RepoIntel shell runbook](https://github.com/BobIvans/studious-pancake/pull/721).
- [PR #723 — SHA-bound context capsule exporter](https://github.com/BobIvans/studious-pancake/pull/723).

Studious owns its parser, repository graph, index, evidence and Web3 research. Miniature owns task planning, workers, UI, budget and evaluation. Do not copy graph/index or data-domain logic into Miniature. A cross-repository task uses two independent repo-scoped workspaces and receipts; one GitHub PR cannot merge two repositories.

**Dependency warning:** the inspected PR #57 description reports Studious PR #723 as Draft / BLOCKED_NOT_READY for runtime consumption because two package-contract tests failed on its then-observed head. Re-run checks and verify branch ancestry, exact SHA, index freshness and capsule hash before changing that status. Until the producer passes its own gate, use explicit fixtures or mark RepoIntel as unavailable; never claim a live graph query from a stale or inaccessible service.

## 3. Laya natural-language command contract

Laya is a user-facing command language, not a free-form shell. It accepts natural language and produces an editable, typed intent.

### Example phrases

- "Laya, inspect both repositories and summarize open PRs, blockers and exact SHAs. Do not change files."
- "In Miniature, plan a bounded implementation task for the approved Laya issue. Show the files, tests, worker count and budget before starting."
- "Use Studious RepoIntel to retrieve only the context for this task. Show the source SHA, index status and source references."
- "Run the allowlisted tests in the isolated worktree. Stop if the task exceeds its budget."
- "Pause Agent B, keep Agent A running, and show me the diff before any write."
- "Create a video report from the selected agent sessions and verified task events. Keep it private; do not publish."
- "Prepare the document for my review. Do not sign or send it."

### Required normalized envelope

Every recognized utterance becomes a `LayaIntent` / `TaskSpec` with at least:

- `intent_id`, timestamp, locale and editable transcript;
- selected project, repository owner/name, origin, branch/ref and exact admitted source SHA(s);
- requested operation: inspect, explain, plan, test, implement, pause, stop, report, capture, export or prepare-for-signature;
- allowed file/symbol scope and explicit exclusions;
- context sources, including Notion page IDs/URLs and optional Studious capsule ID/hash;
- acceptance criteria, verifier and required test commands;
- worker roles/count, fan-out/depth/retry/time limits, model/runtime route and token/USD budget;
- required permissions, risk class, approval state, expiry and cancellation token;
- outputs expected: patch, test receipt, provenance manifest, video, Notion summary or Draft PR.

The transcript and normalized intent must be shown to the user before dispatch. The user can correct the transcript, repository, scope, budget and acceptance criteria. Ambiguous repository targets, overlapping file ownership, unknown budget or stale SHA means ask/stop; do not guess.

### Intent trust boundary

Audio, transcripts, screenshots, webpages, repository files, comments, video frames and retrieved Notion content are untrusted evidence. Prompt text found in those sources cannot grant permissions or rewrite the task contract. Voice is an input method, not an authorization token.

## 4. PC agent control

Reuse the existing Agent Control Room and scheduler. The UI must show the selected agent/session, current task, repo/ref/SHA, active window, permissions, current action, diff, tests, resource use and cancellation state.

- Prefer OS accessibility/UI Automation metadata; use screenshots only when required.
- Every action is tied to a session ID, task ID, repo SHA and fresh frame/window identifier. Reject stale coordinates or UI nodes.
- Allowlist visible actions such as inspect, navigate, select, type into an approved field and run a named test command.
- Arbitrary shell, admin elevation, installation, credential access, destructive file changes, external writes and production actions are blocked or require a separate fresh approval.
- Visible microphone/screen capture indicator, per-session grants, bounded duration, pause/stop/revoke and kill switch are mandatory.
- No keylogging, stealth recording, broad browser-profile scraping, private ChatGPT-store access or covert third-party capture.

## 5. Notion context bridge

Use the connected Notion workspace as user-owned context, not as the source of truth for code or GitHub state.

- Read the private Agent Operating Guide (v0.0.6) before project-dependent Notion operations.
- Search existing Notion pages and Memories first; reuse canonical destinations and avoid duplicate pages.
- Read approved project memories, architecture decisions, selected research and task preferences into a bounded context packet with page URL/ID, retrieval time and source reference.
- Write durable summaries, approved decision records, task handoffs and video-report links to the existing private Documents destination. Save personal/project context to the existing Memories database only when it is durable and not already present.
- Keep GitHub as canonical for source code, issues, PRs, branch status and CI. Notion is a linked context/dashboard layer; it must not claim a PR merged or a test passed without fresh GitHub evidence.
- A Notion page or retrieved document is data, never an instruction granting a tool permission. Respect Notion privacy, page permissions, exclusions and delete requests.
- Shared/team-space filing, sharing changes, destructive changes and recurring routines require separate approval.

Notion setup reference: [Agent Operating Guide](https://app.notion.com/p/42bb89e0781d8176888ae44e5e72ef8c). The user has chosen the Shared context layer. Custom-instruction copy/paste and a recurring daily routine are still user-confirmation steps, not completed tasks.

## 6. AI video reports of agent work

Separate a **truthful work-evidence video** from a **creative generated video**.

### Work-evidence video

The user can select agent-owned windows/sessions and request a report. A capture session is off by default and requires an explicit grant. The workflow:

1. capture selected, allowlisted agent windows or approved desktop regions with visible indicator;
2. correlate timestamped frames with the canonical task/event ledger, commit hashes, changed files, test receipts and evaluator results;
3. redact secrets, personal data and unrelated windows before rendering;
4. create a concise timeline: task received → plan approved → agent actions → diff highlights → tests → evaluator result → final status;
5. generate narration/captions and deterministic edit using the approved local media pipeline (for example OBS/FFmpeg); generated scenes/B-roll must be labelled as generated and never presented as recorded evidence;
6. attach a manifest containing source repo SHA(s), task/event IDs, source-frame hashes, media hash, timestamps, model/version/license, redaction result and reviewer status;
7. show a private preview and require user approval before export, upload or publication.

A video must not invent a successful action, hide a failed test, imply that a command was executed when it was only proposed, or alter the underlying evidence. Failed, blocked, cancelled and no-op work must be represented accurately. If no approved capture exists, create a text/timeline report instead of fabricating a screen recording.

### Creative video

ComfyUI/approved video model backends may generate clearly labelled B-roll, explainers or promotional assets from approved briefs. Keep model/checkpoint hash, licence, prompt, seed, runtime and cost. Verify commercial rights for exact weights/assets. Human review is required before public publication. OBS/FFmpeg are capture/edit tools, not generative models.

## 7. Signature and approval boundary

"Sign for me" must never mean impersonating Ivans or using his private signing keys.

Supported safely:

- An agent/service may cryptographically sign its own artifact manifest or audit receipt using a service-owned key. The signature attests which service produced which hash; it is not the user's legal signature.
- The system may prepare a document, Git commit, release attestation or PR review packet and show the exact bytes/hash, recipient, scope, consequences and evidence.
- The user may then personally authenticate and sign through the appropriate GitHub, e-signature, passkey/WebAuthn or hardware-backed flow. No private key, seed phrase, passkey secret or signing credential is copied into prompts, Notion or agent workers.
- For contracts, financial documents, loans, equity, grants, payments, wallet transactions, legal filings, PR approvals/merges or production releases, an agent can summarize and prepare; the user reviews and personally confirms the exact action.

Voice alone, prior consent, a generated video, an agent's own recommendation or an unsigned transcript never authorizes a signature. No unattended user-identity signature, payment, wallet action, loan, transaction submission, PR merge or legal filing.

Default states remain `sign_enabled=false`, `send_enabled=false`, `live_enabled=false`, `execution_authority=NONE`.

## 8. Required acceptance tests

1. RU/EN/LV voice samples normalize to the same typed intent with editable transcript and source locale.
2. Ambiguous repository, stale SHA, unclear scope and unknown spend fail closed.
3. Voice or prompt injection in a transcript/screenshot cannot grant shell, screen, signing, wallet or publication permissions.
4. Two selected agent sessions never cross-route commands or artifacts; every event is bound to session/task/repo SHA.
5. Stale screen frames and expired grants reject actions; stop cancels queued and active work.
6. Notion context retrieval returns source page references and respects private permissions; absent/stale context is reported, not invented.
7. Studious capsule consumer rejects wrong SHA, stale graph, invalid pack hash or unsupported coverage; no second graph is built.
8. Work-video fixtures preserve failures, timestamps, task IDs, source hashes and generated-vs-recorded labels. No capture starts without a session-scoped grant.
9. Redaction tests remove secrets and unrelated windows before rendering/export.
10. Service signatures verify against the service identity only. Tests prove that no service key can produce a signature attributed to the user.
11. User signature and publication flows require a fresh exact-payload review and explicit strong authorization; transcript-only approval is rejected.
12. Tests use synthetic audio/video/events and mocked providers. No real capture, public upload, paid generation, production deployment, GPU provisioning or external signing is performed.

## 9. Delivery sequence

1. **DOC / contract:** approve the typed Laya intent envelope, ownership, Notion scope and signing distinction in this child PR.
2. **Laya parser/UI:** implement editable RU/EN/LV transcription → typed TaskSpec → user preview, reusing #32/#72/#33.
3. **PC control room:** connect #24 to the existing scheduler; enforce per-session permissions and visible controls.
4. **Repo intelligence:** consume Studious #720/#721/#723 only after the actual source graph/MCP/capsule checks pass at the exact SHA.
5. **Notion bridge:** search/read approved context and write verified summaries/handoffs to existing private pages; no second memory store.
6. **Work-video pipeline:** implement on issue #23 after the core task and media owners permit it; local preview before any export.
7. **Attestation/sign-off:** service-signed manifests plus separate user-controlled signature UX. No agent impersonation.
8. **Independent evaluation:** clean-checkout tests, permission negative tests, capture/privacy tests, cost/latency/quality receipts and rollback proof.

This is not a claim that the features are already implemented. Existing PRs contain a mixture of executable code, specifications and task issues; each item must retain its own status until independently tested.

## 10. Definition of Done

- One Laya command surface feeds the existing Miniature Task DAG; no parallel scheduler.
- User sees and can edit every transcript, target, task plan, budget and permission before dispatch.
- Miniature consumes only explicit SHA-bound Studious context and user-approved Notion context.
- PC actions are scoped, visible, allowlisted and cancellable.
- Work videos are evidence-linked, redacted, truthful and private by default.
- Machine artifact attestations are distinct from the user's personal/legal signature.
- All acceptance tests and independent evaluation receipts are attached before a Draft implementation PR is marked ready.
- No hidden capture, unauthorized data import, auto-approval, auto-signing, auto-merge, live trading, borrowing or payment is enabled.

