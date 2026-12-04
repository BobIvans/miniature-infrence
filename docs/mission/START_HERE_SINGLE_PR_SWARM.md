# START HERE — Single-PR Command Center Mission

This is the single canonical parent PR for the browser AI Command Center build campaign.

## Read order

1. `COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md` — product mission and architecture.
2. `MASTER_AGENT_SWARM_LAUNCH_CONTRACT_2026-12-04.md` — text trigger, concurrency, PR integration and runtime acceptance.
3. `AGENT_WAVE_LAUNCH_MANIFEST_2026-12-04.json` — machine-readable task DAG and priorities.
4. `FUNCTION_PRIORITY_AND_OBSERVABILITY_GRAPH_2026-12-04.md` — what to build first and how to measure it.
5. `USER_INTENT_LEDGER_2026-12-04.md` and `AGENT_MEMORY_CONSUMER_CONTRACT_2026-12-04.md` — source/idea/decision identities and retrieval rules.
6. `MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md` — retrieval quality and token efficiency qualification.
7. `INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md` and `INFERENCE_FACTORY_AUTOSCALING_AND_TOKEN_EFFICIENCY_2026-12-04.md` — scheduling, models, GPU lifecycle and throughput.
8. `ARCHITECTURE_GAP_AUDIT_AND_FOUNDATION_EXECUTION_2026-12-04.md` — verified code gaps in PR #87/#89, lease/fencing/budget findings and the P0 implementation sequence.
8. `PLATFORM_FEDERATION_AND_WEB_RUNTIME_AUDIT_2026-12-04.md` — current PR topology, three-repository ownership, hosted web runtime, AMD/NVIDIA and Supabase boundaries.
9. `COMMAND_CENTER_EVIDENCE_AND_PRIORITY_GRAPH_2026-12-04.md` — source-to-result graph, explainable priorities and ReviewBundle for ChatGPT/other authorised reviewers.
10. `MEMORY_RETRIEVAL_SOTA_AND_PROJECT_ABLATION_2026-12-04.md` — Mem0/Zep reference points and the fixed same-corpus project benchmark.
11. `SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md` — copy/paste coordinator prompt for Antigravity/Codex or another host with real subagent support.
12. `CLOUD_AI_COMMAND_CENTER_MASTER_BUILD_2026-12-04.md` and `PARALLEL_LAUNCH_PLAN_2026-12-04.md` — full implementation components and engineering workstreams.

## Canonical truth

- This PR is the one mission entrypoint in Miniature.
- Studious remains the canonical source owner for RepoIntel and Web3/flashloan domain evidence.
- SCE remains the optional browser/desktop connector owner; no local component is required for cloud mode.
- Miniature owns mission/task/run state, agent orchestration, remote workspaces, tool registry, inference, evaluator and Control Center UI.
- Closed specification PRs #90–#93 are historical source references; their useful requirements are consolidated here. PR #92 and #93 branches remain preserved for inspection.
- Open code-bearing PRs #87 and #89 remain selective source candidates for W0 audit; their code is not merged into main or automatically accepted.
- One PR does not span repositories. External repository code changes require a separate repository integration/PR, tracked from this parent mission.

## Trigger

**Available now:** copy `SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md` into the coordinator session of Antigravity/Codex or another coding-agent host that already has repository access and can spawn independent subagents. The first instruction is W0 read-only audit. The host must report if true subagents/worktrees are unavailable; never simulate parallel workers.

**Not deployed yet:** `/swarm plan|launch|status|pause|resume|stop` via GitHub comment. These commands become executable only after the authenticated Cloud Mission API, signed GitHub App `issue_comment` webhook, durable scheduler and worker/provider environment are deployed. A plain GitHub comment or this ChatGPT conversation tab does not launch agents.

## First useful tab

The separate hosted web app becomes useful when it shows authenticated mission state, at least one real cloud worker, task events, a clickable agent inspector, a selected repository/function task, patch/evaluator evidence, a real STOP and restart recovery. Two overlapping isolated workers are the first parallelism qualification. GPU benchmarks, full archives, voice/video and Web3 live actions are later capability expansions, not prerequisites for the first useful tab.

This PR is a mission/dispatch specification. It does not turn the current ChatGPT conversation tab into the deployed product and does not by itself deploy the hosted UI, webhook, workers or GPU runtime. The existing local Krypton page on `127.0.0.1:8765` remains a separate read-only prototype until the code branch is integrated and real event/worker APIs are qualified.

9. `AGENT_RESERVATION_AND_WORKTREE_STATE_CONTRACT_2026-12-04.md` — authoritative task claims, leases, fencing, separate worktrees and restart recovery.
10. `CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL_2026-12-04.md` — source-aware chunk tree, multiple retrieval indexes, incremental processing and benchmark policy.
11. `scripts/mission/validate_mission.py` — dependency-free contract lint used by GitHub Actions.

12. `schemas/decision_receipt.schema.json` — portable, evidence-linked decision record; `validate_mission.py` checks the required fields and rejects untyped hidden-reasoning fields.

13. `VALIDATION_RECEIPT_2026-12-04.md` — current successful GitHub Actions mission-contract lint receipt and its explicit runtime limitations.
