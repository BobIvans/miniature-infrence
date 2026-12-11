# Platform Federation and Existing-System Audit

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature control plane  
**Status:** Audit contract and known baseline; all SHAs must be refreshed in W0 before implementation.  
**Language:** English in repository, code, contracts, logs and agent context. User conversation remains Russian.

## 1. Purpose

This document makes the master mission explicit about the four infrastructure groups requested for the one-tab Command Center:

- AMD and NVIDIA compute nodes;
- Supabase as an optional cloud data-service layer;
- the existing Library / legacy Laya Desk / desktop/browser components;
- the web runtime that lets the user observe and operate the system.

It does not authorise a new cloud project, GPU rental, paid API, migration or personal-computer access.

## 2. Current baseline and PR topology

Miniature main baseline last verified in this audit: e8154a68b78229403dda95ef01f59974fa67220e.

The relevant open/closed PR state was checked on 2026-12-04:

| PR | State at audit | Base → head | What it is | Integration treatment |
|---|---|---|---|---|
| #87 | Open Draft | feat/laya-chrome-agent-workbench-2026-12-03 → feat/krypton-control-center-ui-01-2026-12-03 | Existing Krypton/Control Center UI and Laya Desk extension | Audit its code selectively; it is not merged into main |
| #89 | Open Draft | #87 head → feat/krypton-autonomous-coding-loop-2026-12-03 | Bounded autonomous coding loop and budgets | Audit worker, evaluator and isolation implementation; not merged |
| #90 | Closed Draft | main → cloud mission design | Earlier mission design | Historical source; current canonical content is in this PR |
| #91 | Closed Draft | main → memory/control-center mission | Mission, wave scheduler, typed-memory retrieval plan | Historical source; current canonical content is in this PR |
| #92 | Open Draft | closed #91 branch → platform audit | Earlier AMD/NVIDIA/Supabase/browser integration specification | Historical source; this document consolidates its requirements |
| #93 | Open Draft | main → codex/unified-agent-system-single-pr-2026-12-04 | Oversized alternative consolidation | Duplicate candidate; do not use as a second integration writer |
| #94 | Open Draft | main → this branch | Canonical single parent mission | Keep as the one Miniature integration PR |

The #87 base branch is itself 127 commits ahead of main; #87 head compared with main is 143 commits ahead. #89 head compared with main is 196 commits ahead. This is why the coordinator must not blindly merge the complete stacked ancestry. Review the actual changed paths and selectively reuse tested components.

PR #93 compared with main was 212 commits ahead with 213 changed files, including an approximately 89,900-line generated function inventory. It is not the canonical branch for this mission.

The exact status above is a point-in-time audit, not a promise that later branch updates have not happened. Re-fetch the live PRs and SHAs before every integration decision.

## 3. Canonical ownership across repositories

The mission is coordinated from Miniature, but a GitHub pull request belongs to exactly one repository. A Miniature PR cannot merge changes into Studious or Scaling Chrome Extensions.

| System | Canonical owner | Must reuse |
|---|---|---|
| Mission/task/run ledger, leases, worker supervisor, model admission, evaluator, Command Center API/UI | BobIvans/miniature-infrence | Existing EventStore, task contracts, scheduler, agent loop, Knowledge Studio and Control Center surfaces after exact-code audit |
| Web3/flashloan domain, strategy evidence, RepoIntel graph and context capsule producer | BobIvans/studious-pancake | Existing src/intelligence graph/snapshot owners and PR #723 capsule contract |
| Standalone Local PC Agent, Windows UIA/CDP adapters, device pairing and command grants | BobIvans/miniature-infrence | Mission API, TaskSpec, EventEnvelope and supervisor; no browser extension dependency |
| Chrome extension, optional legacy desktop/capture adapters and existing local source Library | BobIvans/scaling-chrome-extensions | Existing content-lab, local-agent, one-click-context and desktop owners; optional integration only |

Related source anchors last inspected in the earlier audit:
- Studious main: 0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54.
- Scaling Chrome Extensions main: 2bda32d0b3b51ceb98db09fb1591100a843fabff.

Refresh these values in W0. Never infer freshness from the existence of a PR link.

Cross-repository changes must be delivered to the owner repository through its own accepted commit/PR and then recorded as a SHA-bound receipt in the parent mission. The one-PR rule applies to the Miniature implementation campaign: workers use isolated task branches, and one integrator serializes accepted changes into this PR. Do not invent a cross-repository mega-PR.

## 4. Browser Command Center: cloud first, personal PC as optional connector

The first product surface is a real hosted web application. It must remain useful without the user's PC connector or a rented GPU.

Separate the planes:

1. Web frontend: mission graph, agent cards, inspector, function explorer, event timeline, resource view and command input.
2. Control API: authenticated Mission API backed by Miniature's canonical task/run/event ledger.
3. Remote workspace: isolated cloud checkout, editor, terminal, browser and test environment.
4. Miniature Local PC Agent: optional, separately installed Windows process, paired outbound to the Mission API. It uses CDP for a granted browser target and Windows UIA for selected desktop controls; it requires no browser extension or Scaling Chrome Extensions runtime.
5. Optional Scaling adapter: extension-specific capture and legacy browser/desktop integrations only; never required for direct device control.
6. Inference nodes: remote model-serving endpoints, never trusted based only on a dashboard label.

A normal hosted web page cannot silently control the local operating system. The Miniature Local PC Agent must use user-initiated authenticated outbound pairing, device identity, short-lived revocable capability grants, explicit target selection and visible STOP. Do not expose an unauthenticated localhost port to a hosted origin. Browser CDP and Windows desktop UIA are separate capabilities; screen/audio capture and raw input injection require separate grants.

The existing Krypton prototype is useful but is not the completed hosted product. Its initial UI is served by a loopback-only Laya Desk server and reads /api/state, /api/functions and /api/tasks. It does not yet prove a hosted agent command API, real worker event stream, real remote shell, full task mutation path, or authenticated local-PC bridge. Re-audit PR #87 source and tests before reusing exact endpoints.

## 5. Compute federation: AMD and NVIDIA are separate providers

Create one provider-neutral ComputeNode / InferenceEndpoint capability contract, with distinct vendor adapters.

### Common node registration

Every node must declare:
- provider and hardware vendor;
- exact GPU SKU, architecture, physical GPU count, memory and device fingerprint;
- host CPU/RAM, interconnect and topology where measurable;
- OS, kernel, driver, runtime, engine and container digests;
- supported model/checkpoint revisions, quantization and context limits;
- health, queue depth, concurrency, utilisation and memory telemetry;
- measured prefill/decode, TTFT, TPOT and committed output throughput;
- task and cost attribution plus source/evidence timestamp;
- provisioning, lease, drain, checkpoint and destruction capability.

Unavailable values must be UNKNOWN or NOT_CONNECTED, never fabricated zeroes.

### AMD adapter

The current active qualification scope is one physical MI300X under the existing credit campaign. Its documented profile is ROCm/vLLM/AITER, but exact Inkling 2 Mini gfx942 compatibility and sustained throughput remain unqualified until an actual model/runtime/device receipt proves them.

Do not infer that a general model card or a separate large-Inkling TP4 recipe proves Inkling 2 Mini support. The GPU must not be rented or provisioned by this PR.

### NVIDIA adapter

Implement a separate CUDA capability adapter. Choose vLLM, Triton Inference Server or NVIDIA NIM only after the exact GPU/model/runtime combination and required credentials/licensing are audited.

NVIDIA GPU Operator and NIM Operator are optional deployment tools for an actual Kubernetes/NIM requirement. They are not required for the first local web vertical slice. No CUDA driver installation, cluster build, GPU rental, NIM licence or paid endpoint is authorised by this mission.

### Important separation

A common request gateway does not mean shared VRAM, shared HBM, identical kernels, cross-vendor batching or interchangeable model deployments. AMD and NVIDIA nodes publish separate compatibility receipts. Model routing chooses a specific qualified endpoint.

## 6. Supabase: optional auth and cloud metadata, not a second source of truth

Supabase is a candidate cloud adapter, not an assumed existing deployment.

Recommended responsibilities:
- Auth: application identity and tenant sessions.
- Postgres: structured source/message/topic/idea metadata, sync cursors, permission metadata and stable references.
- pgvector: rebuildable embeddings linked to source IDs and embedding-model version.
- Storage: user-approved private originals and selected artefacts only after cost, region, retention, encryption and backup policy are accepted.
- Realtime: notification/projection updates to the browser.
- Miniature EventStore: remains authoritative for missions, tasks, leases, runs, worker events, commands and evaluation receipts.

Supabase must not become a second scheduler or overwrite the canonical local Library without a verified migration plan. Local-first/mock integration must pass before any real Supabase project is selected.

Security requirements:
- inspect the current Supabase changelog and current docs at implementation time;
- enable RLS for every exposed table and test cross-tenant isolation;
- use explicit ownership predicates, including both USING and WITH CHECK for updates;
- never ship service_role or secret keys to browser code or NEXT_PUBLIC variables;
- do not use user-editable user_metadata as an authorization source;
- distinguish Supabase login OAuth from Google Drive/Gmail content scopes;
- keep storage private and signed URLs short-lived;
- do not upload private chat archives, voice/video or workspace files before explicit data-scope approval.

The 2026-10-30 Data API rollout means a new public-schema table is not automatically exposed just because it exists; grants and RLS are separate configuration checks. Verify the current platform behavior before creating migrations.

## 7. Library owner and English-first projections

W0 must prove the current owner of each real data store before choosing one canonical Library. Existing code and proposals mention:
- Scaling Chrome Extensions content.sqlite3 with SQLite/FTS and immutable source capture;
- Miniature Knowledge Studio / context database;
- Studious RepoIntel and evidence snapshots.

These are not interchangeable stores. Decide ownership by inspecting the live DB schema, writer functions, callers, migration tests and retention behavior. Until then, keep them as separate documented owners and do not write duplicate source records into a new store.

For every source:
- preserve original bytes/text and original language;
- create English title, summary, tags and search projection as derived, versioned data;
- preserve immutable source/message occurrence IDs and hashes;
- maintain explicit source/topic/idea/function/task relationships;
- keep translations and embeddings rebuildable;
- preserve completeness, omitted ranges and import receipts.

The typed decision ledger remains canonical truth. Semantic retrieval can suggest aliases, but cannot delete messages, evidence or different function versions.

## 8. Required integration sequence

1. W0 audit: refresh SHAs, inspect exact code, tests, dependencies and PR ancestry for all three repositories.
2. Contract freeze: define MissionCommand, TaskClaim/Lease, WorkerSession, PatchBundle, ComputeNode, ContextCapsule, EventEnvelope and EvaluationReceipt.
3. Web task loop: authenticated browser → create validated task → real worker → event stream → agent inspector → patch → independent evaluation → STOP → restart recovery.
4. Direct local PC control: implement the Miniature-owned Windows Local PC Agent after the authenticated Mission API, TaskSpec gate, observer and STOP path exist. Qualify CDP and UIA separately; no SCE dependency.
5. Optional SCE adapter: integrate extension-specific capture or legacy browser functions only when W0 evidence proves a concrete benefit and its own permission/device tests pass.
6. Library adapter: connect the canonical Library by versioned read APIs; migrate only with hash-verified export, idempotent import, rollback and coverage receipts.
7. Supabase: local mock and RLS tests first; real project only after explicit owner selection and approval.
8. GPU federation: node contract and mock tests first; qualify the current AMD campaign separately; NVIDIA remains NOT_CONNECTED until a real node receipt exists.

## 9. Acceptance gates

Do not mark platform federation complete until:
- a browser session is authenticated and tenant-isolated;
- a real worker session and actual event stream appear in the inspector;
- one task can be selected, run, stopped, evaluated and recovered after restart;
- the Local Runtime has a real device receipt or is explicitly BLOCKED_DEVICE;
- each GPU node displays exact hardware/runtime/model evidence or NOT_CONNECTED;
- Supabase remains optional, with no frontend secret, and RLS isolation tests pass before cloud use;
- originals remain source-linked and intact through Library sync;
- external-repository changes are linked by exact accepted commit and PR receipts.



## 10. Consolidation close-out (2026-12-04)

After consolidating the specification into Miniature PR #94:
- PR #92 was closed as a duplicate platform specification. Its branch and commits are preserved.
- PR #93 was closed as an alternative oversized parent-mission consolidation. Its branch and commits are preserved for read-only W0 audit and selective code reuse; it is not an integration writer.
- PR #94 is the canonical single-parent mission PR.
- PR #87 and PR #89 remain open Draft code-bearing source candidates for W0 audit and selective integration. They are not merged into main and do not yet prove their runtime/device claims.
- PR #90 and PR #91 had already been closed. Their useful requirements are incorporated into the parent mission.

Closing a PR does not delete its source branch or commits. The coordinator must keep exact SHA references and must not merge a full stacked branch merely to obtain one UI or worker feature.
