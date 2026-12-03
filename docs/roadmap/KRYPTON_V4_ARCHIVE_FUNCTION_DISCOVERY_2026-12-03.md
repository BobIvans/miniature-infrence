# Voice AgentOS V4 — historical function inventory discovery

Date of reconciliation pass: 2026-12-03  
Source snapshot date: 2026-10-03  
Consumer/control-plane PR: [Miniature PR #85](https://github.com/BobIvans/miniature-infrence/pull/85)

## Source fingerprint

- Private source: `VOICE_AGENTOS_ALL_IDEAS_FUNCTIONS_MASTER_V4_RU_2026-10-03.zip`
- Bytes: 1,031,233
- SHA-256: `64feaf8f8456ef6645b661bf53f053be836f59b524430d3f1dd2c48869155dae`
- The source is a saved working archive, not an official ChatGPT export and not the full account history.
- Raw messages, private URLs, original ZIP contents and personal details are not copied into this repository.

## Verified inventory

| Inventory | Count | Interpretation |
|---|---:|---|
| Visible messages | 45 | 16 user + 29 assistant messages from one saved conversation snapshot |
| User text segments | 47 | Preserved fragments; not 47 conversations |
| Normalized user-idea cards | 86 | Editorially structured ideas, not proof of 86 independent functions |
| Unique function names | 377 | Historical function-name inventory; none independently requalified here |
| Inherited legacy function records | 273 | Legacy proposals; not verified as installed features |
| Assistant-origin function proposals | 96 | Suggestions, not user-approved requirements |
| Additional roll-up-only function entries | 8 | Source lineage needs inspection before admission |
| Function mentions | 748 | Repeated mentions across materials; not unique features |
| R&D directions | 78 | 24 were added in this V4 archive |
| Workflow specifications | 42 | Design specs, not executable native workflows |
| Reference-code function definitions | 160 | Functions in archived reference code, not installed product capabilities |
| Implementation milestones | 12 | Historical plan structure |
| Open questions | 18 | Unresolved historical questions |

## Crosswalk against the frozen 2K baseline

The current CAND-0001…CAND-2000 source contains 100 CAP/function keys. The 377-name V4 inventory has zero exact string-key matches against those 100 keys. This result is lexical only: naming differences, decomposed workflows, aliases and semantic overlap are not resolved by exact string matching.

The source inventory does **not** justify automatically assigning CAND-2001…CAND-4000:
- 273 inherited records are eligible for a review queue only after original source-span, deduplication and current-owner checks.
- 96 assistant-origin proposals stay in a separate suggestion lane until independently accepted as user requirements.
- 8 roll-up-only entries remain provenance-pending.
- Workflow specs are compositions of functions, not new functions by themselves.
- Reference-code functions are not proof of an installed or shipped product capability.

The raw 2K catalog also contains historical repository routing: 1,760 records specify `BobIvans/scaling-chrome-extensions`; 240 specify `BobIvans/studious-pancake`. The current integration map assigns the OCC product/control-plane role to `BobIvans/miniature-infrence`, but each candidate still needs a current path/owner mapping. Do not silently rewrite historical ownership.

## Next admission pipeline

1. Keep CAND-0001…CAND-2000 immutable and preserve its source hash.
2. Normalize the 273 inherited functions into a review index with original FN/legacy IDs and exact source spans.
3. Keep the 96 assistant proposals and 8 roll-up-only entries separate from user-origin requirements.
4. Deduplicate all function names against the 100 CAPs, the other historical Laya catalogs, action definitions, workflow definitions, backlog/tasks, current code, open issues and PRs.
5. For each surviving requirement, record one canonical repository owner, current base SHA, path/symbol evidence, dependencies and independent acceptance test.
6. Admit a CAND record only for a distinct, testable requirement or engineering gap. Multiple slices are allowed only when each slice has independent acceptance evidence.
7. If fewer than 2,000 new candidates survive, publish the true count and leave unused IDs empty. Never pad the catalogue to reach 4,000.

## Status at this pass

- New source archive fingerprinted: yes.
- Function-name inventory parsed: 377 unique names.
- Exact lexical overlap with existing 100 CAP/function keys: 0.
- Semantic deduplication completed: no.
- Current code/owner-path audit completed: no.
- Independently confirmed new code gaps: 0.
- CAND-2001…CAND-4000 records admitted: **0**.

All historical records remain untrusted input. Keep `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.
