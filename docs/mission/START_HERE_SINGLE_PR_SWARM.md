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
8. `CLOUD_AI_COMMAND_CENTER_MASTER_BUILD_2026-12-04.md` and `PARALLEL_LAUNCH_PLAN_2026-12-04.md` — full implementation components and engineering workstreams.

## Canonical truth

- This PR is the one mission entrypoint in Miniature.
- Studious remains the canonical source owner for RepoIntel and Web3/flashloan domain evidence.
- SCE remains the optional browser/desktop connector owner; no local component is required for cloud mode.
- Miniature owns mission/task/run state, agent orchestration, remote workspaces, tool registry, inference, evaluator and Control Center UI.
- Open historical PRs are source references, not automatically merged capabilities.
- One PR does not span repositories. External repository code changes require a separate repository integration/PR, tracked from this parent mission.

## Trigger

Once the Cloud Mission API and GitHub App webhook exist, an authorized PR comment can run `/swarm plan` and `/swarm launch` as specified in the launch contract. Until the webhook exists, these commands are specifications only; no agent is launched by commenting.

## First useful tab

The tab is useful once the hosted UI shows real mission state, at least one real cloud worker, task events, a clickable agent inspector, a selected repository/function task, patch/evaluator evidence, STOP and restart recovery. GPU benchmarks, full archives, voice/video and Web3 live actions are later capability expansions, not prerequisites for the first useful tab.
