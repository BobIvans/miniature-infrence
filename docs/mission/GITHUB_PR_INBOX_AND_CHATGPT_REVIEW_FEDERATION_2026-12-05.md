# GitHub PR Inbox, ChatGPT Review Federation and Emoji Workflow

**Mission:** CC-MASTER-2026-12-04  
**Added:** 2026-12-05  
**Status:** Future implementation contract. No PR inbox service, webhook consumer or review-chat orchestration is claimed deployed.

## 1. Aim

Miniature must continuously turn GitHub work into a durable, reviewable stream of evidence:

GitHub repositories → PR Inbox → verified PR snapshot → bounded ReviewBundle → parallel assistant/agent assignments → structured findings → defender/implementation tasks → tested PatchBundle → approved GitHub response.

The product owner can open one Miniature Tab, press **Sync GitHub**, or let verified webhooks refresh connected repositories. Miniature discovers the latest pull requests from only the repositories the user connected, identifies what changed, ingests relevant evidence, and prepares work for the agent swarm. The user can then open parallel ChatGPT conversations and say: “I have PRs from the agents; prepare the latest pinned reviews and mark each assignment as picked up.” Each conversation receives a unique assignment and exact source revision.

This must reuse the canonical Mission DAG, EventStore, Source Library, ReviewAssignment/Context Relay, leases, budget, approvals, evaluator and M1-000 integration writer. Do not build a second task queue or second PR database.

## 2. GitHub connection and minimum permissions

The user installs the Miniature GitHub App on selected repositories or connects via the supported OAuth/App flow. Store the installation/user identity, selected repository IDs, permission set, token expiry and revocation receipt in the existing secret broker and connection registry.

Read-only initial scope:
- Pull requests: read metadata, files, commits, reviews, review comments and review threads.
- Issues: read issue/PR comments, labels and PR-level reactions.
- Checks/Actions: read check runs, check suites and workflow run summaries when explicitly enabled.
- Contents: read files only when a bounded review packet needs source context.
- Metadata: read repository identity and default branch.

Write scope is separate and disabled until explicitly granted: create branches/commits/pull requests or add comments/labels/reactions. A ChatGPT GitHub connector is not this authorization and is not the Miniature write grant.

Every received item is bound to tenant_id, connection_id, installation_id, repository_id, PR number, source event ID, sender, timestamp, permission snapshot and source hash. The GitHub sender is authenticated by webhook signature and checked against the Miniature user/tenant allowlist before any command can be accepted.

## 3. Webhook-first, manual sync, low-cost reconciliation

### Primary path: GitHub webhooks

Subscribe only to the events required by connected repositories:
- pull_request
- issues (especially labeled/unlabeled)
- issue_comment
- pull_request_review
- pull_request_review_comment
- pull_request_review_thread where supported
- check_run and check_suite
- workflow_run
- installation and installation_repositories for grant changes/revocation

Verify X-Hub-Signature-256, delivery ID, installation ID, repository allowlist, event type and payload schema. Store the raw signed delivery envelope only where retention is justified; otherwise retain a bounded redacted payload and its exact hash. Deduplicate deliveries by delivery ID and event identity. A webhook is a signal to fetch the canonical current GitHub resource; it is not itself the final source of truth for a PR's current head.

GitHub publishes webhook events for PRs, labels, comments, reviews, review comments and workflow/check activity. The current documented webhook event catalogue does not expose a distinct reaction-added/reaction-removed event. Therefore reaction changes cannot be assumed to arrive through an event webhook.

### Manual path: Sync GitHub

Place an explicit Sync GitHub button in the Miniature PR Inbox. It:
1. synchronizes the selected repositories or selected PRs;
2. requests only changed or missing snapshots;
3. checks the latest head SHA and selected state fields;
4. fetches only changed comments/reviews/files/checks;
5. polls reactions only for selected watched PRs when the user requested reaction sync;
6. reports new, changed, unchanged, stale, blocked and rate-limited counts.

Do not force a full repository download to refresh the PR Inbox.

### Scheduled fallback

Webhooks are primary. Use scheduled polling only as a reconciliation backstop or for reactions, because reaction updates have no separate webhook event in the documented GitHub event catalogue. Initial benchmark defaults:
- active PR with pending ChatGPT/agent review: check the PR metadata and reaction delta around every 10–15 minutes;
- inactive watched PR: every 60 minutes;
- repository-wide incremental PR listing: only when needed, at a slower configurable interval;
- user button: immediate bounded sync, subject to GitHub rate-limit/backoff.

These are initial engineering hypotheses, not a GitHub guarantee. Tune them using observed event delay, API budget and product freshness needs. Store ETag and Last-Modified values; send conditional authenticated GET requests and treat 304 Not Modified as a successful no-change result. Maintain an updated_at cursor with an overlap window, because updates may arrive out of order. Queue requests per installation/repository and serialize where practical. Respect Retry-After, X-RateLimit-Remaining and X-RateLimit-Reset; back off exponentially after secondary rate limits.

The sync scheduler must stop or lengthen intervals for disconnected installations, quiet repositories, rate-limited accounts and unchanged PRs. Never ask an LLM to poll GitHub continuously.

## 4. What to ingest for each PR

Create a hash-pinned PRSnapshot:
- repository owner/name and immutable repository ID;
- PR number, node ID, URL, title, body, author, labels, draft/open/closed/merged state;
- base branch and exact base SHA;
- head branch and exact head SHA;
- merge-base SHA when available;
- commits and changed paths;
- per-file status, additions, deletions and bounded patch excerpts;
- PR conversation comments;
- review decisions and review comments/threads;
- check runs, check suites and workflow status;
- GitHub reactions for the PR and relevant comments when enabled;
- timestamps, cursor/ETag, source event IDs and fetch receipt;
- canonical content hashes and byte counts.

Fetch only the bounded source context needed for review. PR file listing can be paginated and GitHub documents a 3,000-file maximum for that endpoint; large PRs require explicit chunked batches and a completeness receipt. Never claim a complete review when patches were truncated, omitted, unavailable or too large. Do not copy secrets, .env files, private keys or unrelated source trees into a review bundle. Run existing secret scanning/redaction and preserve the original source locator without exposing the secret value.

A PR is re-snapshotted when its head SHA, base SHA, changed-file set, review state, comments or checks change. Any review tied to an older head becomes STALE_FOR_CURRENT_HEAD; the earlier review remains in history.

## 5. PR Inbox state model

Use the canonical EventStore and explicit state transitions:
- DISCOVERED
- FETCH_PENDING
- INGESTED
- CONTEXT_READY
- ASSIGNMENT_READY
- CLAIMED
- PICKED_UP
- REVIEWING
- REVIEW_RETURNED
- EVALUATION_PENDING
- VERIFIED
- ACTION_REQUIRED
- PATCH_PREPARED
- APPLIED
- BLOCKED
- STALE
- SUPERSEDED
- CLOSED

The PR's state and each ReviewAssignment's state are separate. A PR must not be globally marked “used” just because one ChatGPT conversation read it. Consumption is scoped to the tuple: tenant, repository ID, PR number, exact head SHA, ReviewAssignment ID and reviewer-session label. One PR may receive separate security, architecture, test, performance and product reviews. Duplicate assignment of the same role and packet is blocked unless a reviewer explicitly requests a second independent review.

## 6. Emoji controls: useful signal, not authority

GitHub issue/PR reactions can be listed through the REST reactions endpoints. The documented GitHub reaction values are a finite set: +1, -1, laugh, confused, heart, hooray, rocket and eyes. These are not arbitrary Unicode state tokens.

Suggested Miniature conventions:
- eyes: queue the exact PR head for review and prepare a ReviewBundle;
- rocket: request a swarm plan for the exact PR head; dispatch still requires TaskSpec admission and budget/capability approval;
- +1: positive review signal only; not merge permission;
- -1: rejection/negative signal requiring an explicit reason before a task is discarded;
- heart/hooray: favorite or celebrate only;
- laugh/confused: non-executable feedback only.

Only a connected GitHub actor explicitly allowed in the tenant/repository may issue a control signal. Reactions from bots or other users are observations, not authority. The PR head SHA must be rechecked before a reaction maps to a task.

Because there is no distinct reaction webhook in the current GitHub webhook catalogue, reaction-based control is discovered by:
1. the user pressing Sync GitHub;
2. a scheduled, low-frequency reconciliation of only watched PRs;
3. an authenticated Miniature action that explicitly requests a one-PR reaction refresh.

For near-real-time actions, prefer signed webhook-backed labels and comments. Example comment grammar:
- MINIATURE REVIEW: prepare assignment for this PR head
- MINIATURE PLAN: create a bounded, reviewable plan; do not dispatch
- MINIATURE DISPATCH: request admission of assignment <id> under the approved budget
- MINIATURE PAUSE: request pause for mission/task <id>
- MINIATURE STOP: request stop for mission/task <id>
- MINIATURE STATUS: return latest verified snapshot

Comments with these commands are delivered through issue_comment. The parser must be versioned, idempotent and strict. A command never overrides tenant permissions, approvals, budgets, lease/fencing, security rules or human approval. A plain emoji or comment from an unapproved actor cannot launch destructive work, change security policy, incur spend or merge a PR.

## 7. Parallel ChatGPT review packets and “used” tracking

The PR Inbox has a **Prepare ChatGPT Reviews** action. It selects a batch of newly ingested or materially changed PRs and creates bounded immutable ReviewAssignments. The user can split assignments across parallel ChatGPT chats, for example:
- Chat A: architecture and requirement coverage;
- Chat B: security and authorization;
- Chat C: correctness and regression tests;
- Chat D: performance, resource cost and maintainability.

Every packet contains:
- assignment ID and reviewer role;
- tenant/repository/PR identity;
- exact base/head SHA and diff hash;
- relevant file/blob hashes and bounded source excerpts;
- prior related reviews and open questions;
- test/check status and source provenance;
- explicit task objective, expected output schema and budget;
- omission/completeness report.

The ChatGPT user can paste a copy-ready packet into a Free chat or invoke the published Miniature App when available. The response is imported as a ReviewerReceipt that must echo the assignment ID, packet hash, reviewed head SHA and evidence anchors. The Miniature UI displays USED_BY_CHAT_A, USED_BY_CHAT_B, etc. only after explicit PICKED_UP acknowledgement. Merely exporting or reading a packet does not mark it used.

Use the existing expiring claims/leases and monotonic fencing generation. If a chat does not acknowledge the packet, it remains READY. If the lease expires without a return, it can be reissued while preserving the original assignment. If the PR head changes, every old packet is marked STALE and new assignments are generated. Do not assume ChatGPT exposes a private chat ID; use a user-supplied reviewer label or official app connection ID.

## 8. End-to-end demo scenario

Demo using a synthetic repository and a PR opened by a test coding swarm:

1. Worker A opens PR #42 at head SHA H1. GitHub sends pull_request opened/synchronize.
2. Miniature verifies the webhook and adds PR #42 to the PR Inbox as DISCOVERED, then fetches its metadata, selected file patches and checks.
3. The user presses Sync GitHub. Miniature confirms no duplicate work and displays the exact head SHA, CI state and completeness.
4. A reviewer or user adds the eyes reaction to PR #42. Since reactions do not have a dedicated webhook event, the user presses Sync GitHub (or the scheduled watched-PR reconciler finds it). The Inbox changes to ASSIGNMENT_READY.
5. The user clicks Prepare ChatGPT Reviews. Miniature emits four bounded assignments pinned to H1, one each for architecture, security, tests and performance. Each receives a unique assignment ID and packet hash.
6. The user opens four separate ChatGPT conversations and pastes their respective ReviewBundle. Each conversation returns a structured receipt; the user imports it. The coverage board shows exactly which assignments have been PICKED_UP and which have returned. It never silently marks all four as consumed.
7. Miniature merges the review findings into an evidence graph, deduplicates exact findings by source/hash, preserves disagreements and opens bounded remediation candidates.
8. Defender agents prepare patches in isolated worktrees, run tests and return PatchBundles. The independent evaluator checks the changes.
9. Miniature posts a concise status/review summary to the source PR or creates a separate follow-up PR in the owning repository when explicitly approved. In the canonical Miniature parent mission, the existing single integration writer still serializes accepted bundles; no child PR fan-out is created inside that same parent branch.
10. A new review of head H2 requires a new pinned assignment. Old H1 reviewer packets remain in history but are not treated as reviews of H2.

The demo proves the whole loop with exact source and action receipts. It does not claim that ChatGPT Free has a hidden API, that the GitHub read-only connector can write, or that a reaction alone authorizes execution.

## 9. Metrics and acceptance

Track:
- webhook delivery-to-Inbox latency;
- manual-sync duration and API calls;
- unchanged-response 304 ratio;
- rate-limit and retry counts;
- changed PR detection lag;
- completeness of files/comments/checks fetched;
- stale review percentage;
- duplicate assignment rate;
- assignment pickup/return time;
- useful findings per reviewer token;
- accepted remediation rate and false-positive rate;
- cost per accepted PR improvement.

Acceptance requires: webhook signature/dedup/replay tests; manual button E2E; ETag/304 tests; reaction polling scoped to watched PRs; GitHub rate-limit/backoff tests; repository revocation tests; stale-head invalidation; four-chat assignment fixture; no duplicate claims; one PR review fully ingested and returned; and independent evaluation. Do not report the PR inbox as complete when any source collection is truncated or missing.

## 10. Official references checked 2026-12-05

- GitHub webhook events and payloads: https://docs.github.com/en/webhooks/webhook-events-and-payloads
- GitHub REST pull requests (list PRs and changed files): https://docs.github.com/en/rest/pulls/pulls
- GitHub REST reactions: https://docs.github.com/en/rest/reactions/reactions
- GitHub REST issue comments: https://docs.github.com/en/rest/issues/comments
- GitHub REST API best practices (webhooks, ETag/304, sequential requests and backoff): https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api

The current webhook catalogue includes pull_request, issue_comment, pull_request_review and pull_request_review_comment events, but no reaction event. Reactions are obtained through REST list-reactions endpoints and therefore need user-triggered or scheduled delta reconciliation.


## 11. Assistant-authored reaction bridge (the intended demo)

Correction to the earlier framing: the primary intended author of PR emoji signals is **ChatGPT or another authorised external assistant**, not the user manually clicking the reaction. The assistant reads a pinned PR, decides a bounded next action, then posts a GitHub reaction through its authorised write integration. Miniature reads the reaction from the connected GitHub App and translates it into a typed Mission event. This is a lightweight mailbox while a direct ChatGPT-to-Miniature app connection is not yet available.

The Miniature ChatGPT App can later expose the same workflow as official tools. When the ChatGPT App calls Miniature, the Miniature backend should post through its own least-privilege GitHub App installation. GitHub displays the Miniature App/bot account; internal provenance records the ChatGPT App actor and exact request/assignment. The built-in ChatGPT GitHub connector is read-only and cannot create reactions. Do not spoof an end-user identity.

Use:
- 👀 = assistant reviewed this exact PR head; queue/prepare a pinned review;
- 🚀 = request a bounded plan for this exact head;
- 👍 = positive signal on a pinned review/finding;
- 👎 = request revision, never STOP;
- 😕 = missing context;
- ❤️ = bookmark;
- 🎉 = verified-completion celebration only.

GitHub only accepts its standard reaction values (+1, -1, laugh, confused, heart, hooray, rocket, eyes). There is no native stop reaction and the documented webhook catalogue has no separate reaction event.

For urgent STOP, use the future Miniature ChatGPT App request_stop tool, the Miniature Tab Stop button or a signed issue_comment command such as “🛑 MINIATURE STOP mission=<id> task=<id>”. Issue-comment webhooks can initiate the urgent path. Reaction-only updates are read by explicit or low-frequency watched-PR reconciliation and must not be described as immediate. STOP success requires a supervisor observation of the child-process tree exiting and a receipt that prevents future work admission.

The demonstration is:
ChatGPT reads pinned PR → ChatGPT posts 👀 → Miniature reads reaction → Mission assignment created → swarm returns patch/evaluation → ChatGPT posts 🚀 or 👎 → next bounded iteration → authenticated STOP comment/tool when needed.


## 12. Optional ChatGPT Work PR event trigger
OpenAI's current GitHub app documentation describes event-triggered ChatGPT Work tasks for eligible users on selected GitHub PR activity (opened, ready, closed, and depending on trigger, reviews/comments/commits/merges). Qualify whether this can launch a ChatGPT review automatically for the actual Free-plan and Latvia account before promising it. The GitHub app remains read-only: this trigger does not grant GitHub writes, does not create reactions, and does not authorize Miniature task execution. A Miniature Apps SDK action is a separate connection and must carry its own Miniature OAuth identity and GitHub App scope. Keep manual and webhook-based PR review as fallbacks.


## 13. Preferred in-chat flow versus manual ReviewBundle fallback
The preferred demo is not to paste a ReviewBundle into every ChatGPT conversation. When the published Miniature ChatGPT App is available and the user has connected their Miniature account, ChatGPT should call the App for a bounded PR snapshot and selected evidence at an exact head SHA, reason over that context, then invoke a scoped signal tool to post an emoji/reaction or create a review/plan request. The Miniature App uses its own tenant-bound GitHub App installation to post the reaction; the GitHub identity shown is the Miniature App/bot, and the internal receipt identifies the initiating ChatGPT App actor.

Candidate in-chat tools: get_pr_snapshot(owner, repo, number, expected_head_sha), get_pr_review_context(snapshot_id), submit_pr_signal(snapshot_id, signal, rationale_summary), propose_swarm_plan(snapshot_id, objective), request_pause(mission_or_task_id), request_stop(mission_or_task_id), get_signal_receipt(request_id). Read tools return bounded, provenance-aware context. Write tools verify actor, tenant, repository grant, exact head SHA, capability scope and idempotency. High-impact actions remain separately approved.

ChatGPT Work GitHub event-triggered tasks may be an additional way to start a ChatGPT review for selected PR activity, subject to current account, plan, region and Work eligibility. The built-in GitHub app remains read-only. The Miniature ChatGPT App is the write/action bridge. A pinned copy/paste ReviewBundle is retained only as a fallback when the App route, repository access or event trigger is unavailable; it must not be the compulsory main interaction when the direct App path works.
