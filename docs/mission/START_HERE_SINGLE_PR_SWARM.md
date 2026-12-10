# START HERE — Single-PR Command Center Mission

This is the single canonical parent mission for the browser AI Command Center and coordinated coding-agent build.

## Read order

1. [COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md](COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md) — product mission and component ownership.
2. [MASTER_AGENT_SWARM_LAUNCH_CONTRACT_2026-12-04.md](MASTER_AGENT_SWARM_LAUNCH_CONTRACT_2026-12-04.md) — trigger, idempotency, task claims, worktree isolation, Patch Bundles and integration rules.
3. [AGENT_WAVE_LAUNCH_MANIFEST_2026-12-04.json](AGENT_WAVE_LAUNCH_MANIFEST_2026-12-04.json) — machine-readable task DAG, roles, wave ordering and acceptance.
4. [ARCHITECTURE_GAP_AUDIT_AND_FOUNDATION_EXECUTION_2026-12-04.md](ARCHITECTURE_GAP_AUDIT_AND_FOUNDATION_EXECUTION_2026-12-04.md) — code-level audit of PR #87/#89 and the P0 implementation sequence.
5. [AGENT_RESERVATION_AND_WORKTREE_STATE_CONTRACT_2026-12-04.md](AGENT_RESERVATION_AND_WORKTREE_STATE_CONTRACT_2026-12-04.md) — authoritative claims, leases, fencing, separate worktrees and restart recovery.
6. [FUNCTION_PRIORITY_AND_OBSERVABILITY_GRAPH_2026-12-04.md](FUNCTION_PRIORITY_AND_OBSERVABILITY_GRAPH_2026-12-04.md) and [COMMAND_CENTER_EVIDENCE_AND_PRIORITY_GRAPH_2026-12-04.md](COMMAND_CENTER_EVIDENCE_AND_PRIORITY_GRAPH_2026-12-04.md) — priorities, source-to-result graph and ReviewBundle.
7. [AGENT_FLOOR_OBSERVATION_FACTORY_2026-12-04.md](AGENT_FLOOR_OBSERVATION_FACTORY_2026-12-04.md) — event-derived worker visibility, previous-iteration handoff and infrastructure gates.
8. [USER_INTENT_LEDGER_2026-12-04.md](USER_INTENT_LEDGER_2026-12-04.md), [AGENT_MEMORY_CONSUMER_CONTRACT_2026-12-04.md](AGENT_MEMORY_CONSUMER_CONTRACT_2026-12-04.md) and [MASTER_PROJECT_MEMORY_AND_SOURCE_COVERAGE_2026-12-04.md](MASTER_PROJECT_MEMORY_AND_SOURCE_COVERAGE_2026-12-04.md) — source identities and memory ownership.
9. **W2-02 in the manifest** — import user-authorized prior chat/export archives into private content-addressed storage; reconcile coverage before claiming full history. Current repo memory is curated/partial, not a full account-history export.
9. [MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md](MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md) and [MEMORY_RETRIEVAL_SOTA_AND_PROJECT_ABLATION_2026-12-04.md](MEMORY_RETRIEVAL_SOTA_AND_PROJECT_ABLATION_2026-12-04.md) — hybrid retrieval and same-corpus evaluation.
10. [CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL_2026-12-04.md](CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL_2026-12-04.md) — format-aware chunk hierarchy, idempotent jobs and incremental indexes.
11. [INKLING_INTERNET_TAB_SWARM_AND_CROSS_INSTANCE_CONTINUITY_2026-12-04.md](INKLING_INTERNET_TAB_SWARM_AND_CROSS_INSTANCE_CONTINUITY_2026-12-04.md) — official Inkling intelligence baseline, Internet Research Tab, agent-executable web tools, checkpoint/failover and same-logical-run migration. [CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md](CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md) — concurrent workstreams, early Inkling baseline, benchmark/STOP/optimise loop and metric contract. [INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md](INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md) and [INFERENCE_FACTORY_AUTOSCALING_AND_TOKEN_EFFICIENCY_2026-12-04.md](INFERENCE_FACTORY_AUTOSCALING_AND_TOKEN_EFFICIENCY_2026-12-04.md) — scheduler and GPU lifecycle.
12. [PLATFORM_FEDERATION_AND_WEB_RUNTIME_AUDIT_2026-12-04.md](PLATFORM_FEDERATION_AND_WEB_RUNTIME_AUDIT_2026-12-04.md) — repository ownership, hosted web runtime, AMD/NVIDIA, Supabase and local connector boundaries.
13. [CLOUD_AI_COMMAND_CENTER_MASTER_BUILD_2026-12-04.md](CLOUD_AI_COMMAND_CENTER_MASTER_BUILD_2026-12-04.md) and [PARALLEL_LAUNCH_PLAN_2026-12-04.md](PARALLEL_LAUNCH_PLAN_2026-12-04.md) — full implementation components and dependencies.
14. [SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md](SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md) — copy-ready English coordinator prompt.
15. [schemas/artifact_receipt.schema.json](../../schemas/artifact_receipt.schema.json), [schemas/decision_receipt.schema.json](../../schemas/decision_receipt.schema.json) and [scripts/mission/validate_mission.py](../../scripts/mission/validate_mission.py) — immutable artifact provenance, consequence-aware decision contract and static mission validator.
16. [schemas/agent_event_envelope.schema.json](../../schemas/agent_event_envelope.schema.json) and [schemas/task_spec.schema.json](../../schemas/task_spec.schema.json) — durable event identity and immutable worker dispatch packet contracts.
17. [DIRECT_LOCAL_PC_AGENT_NO_EXTENSION_2026-12-04.md](DIRECT_LOCAL_PC_AGENT_NO_EXTENSION_2026-12-04.md) — Windows-first PC/browser control, in-tab permission requests, exact CLI previews and revocable capability grants.
18. [INKLING_2_MINI_MI300X_COMPATIBILITY_AND_LAUNCH_GATE_2026-12-04.md](INKLING_2_MINI_MI300X_COMPATIBILITY_AND_LAUNCH_GATE_2026-12-04.md) — exact model profile, MI300X compatibility verdict, launch/spend gates and bounded loop policy.
19. [schemas/local_pc_access_request.schema.json](../../schemas/local_pc_access_request.schema.json), [schemas/local_pc_capability_grant.schema.json](../../schemas/local_pc_capability_grant.schema.json) and [schemas/agent_loop_policy.schema.json](../../schemas/agent_loop_policy.schema.json) — typed approval and finite execution limits.
20. [CONSENTED_EXPERIMENTAL_ROUTING_AND_USER_RESOURCE_CONTRIBUTION_2026-12-04.md](CONSENTED_EXPERIMENTAL_ROUTING_AND_USER_RESOURCE_CONTRIBUTION_2026-12-04.md) — purpose-specific consent, experimental provider routing, resource contribution, advanced PC permissions and history reconciliation.
21. [schemas/local_pc_access_request_v2.schema.json](../../schemas/local_pc_access_request_v2.schema.json), [schemas/local_pc_capability_grant_v2.schema.json](../../schemas/local_pc_capability_grant_v2.schema.json), [schemas/participation_consent.schema.json](../../schemas/participation_consent.schema.json), [schemas/resource_contribution_offer.schema.json](../../schemas/resource_contribution_offer.schema.json), [schemas/provider_route_policy.schema.json](../../schemas/provider_route_policy.schema.json), [schemas/intent_reconciliation_receipt.schema.json](../../schemas/intent_reconciliation_receipt.schema.json), [schemas/evaluation_policy.schema.json](../../schemas/evaluation_policy.schema.json) and [schemas/accelerator_backend_profile.schema.json](../../schemas/accelerator_backend_profile.schema.json) — v2 PC grants, consent, provider, resource and intent evidence contracts.
22. [VALIDATION_RECEIPT_2026-12-04.md](VALIDATION_RECEIPT_2026-12-04.md) — successful mission-contract CI receipt and explicit limitations.
23. [ADAPTIVE_AGENT_AUTONOMY_AND_ESCALATION_2026-12-04.md](ADAPTIVE_AGENT_AUTONOMY_AND_ESCALATION_2026-12-04.md) — QUICK/SMOKE/DEEP/LONG_HORIZON budget profiles, evidence-based extension and progress-aware stall handling.
24. [HISTORICAL_INTENT_GAP_AUDIT_2026-12-04.md](HISTORICAL_INTENT_GAP_AUDIT_2026-12-04.md) — compare every imported request with exact code, symbols, tests and runtime evidence; find forgotten work without deleting source occurrences.
25. [PLATFORM_ECOSYSTEM_USER_PARTICIPATION_AND_MULTIMODAL_FACTORY_2026-12-04.md](PLATFORM_ECOSYSTEM_USER_PARTICIPATION_AND_MULTIMODAL_FACTORY_2026-12-04.md) — multi-provider architecture, adaptable tab, purpose-specific contribution, experimental routing and commercial participation boundaries.
26. [DATA_CAPTURE_AND_LOW_COST_STORAGE_ARCHITECTURE_2026-12-04.md](DATA_CAPTURE_AND_LOW_COST_STORAGE_ARCHITECTURE_2026-12-04.md) — out-of-band telemetry, authorized multimodal capture, Supabase/R2 split and cost-aware indexing.
27. [EDITOR_AGENT_RUNTIME_AND_GPU_PORTABILITY_DECISION_2026-12-04.md](EDITOR_AGENT_RUNTIME_AND_GPU_PORTABILITY_DECISION_2026-12-04.md) — Type-2/no-second-LLM evaluation, one-agent→two-worker MVP, durable tab across GPU teardown, Monaco/Theia/code-server decision and AMD/NVIDIA portability.
28. [schemas/evaluation_policy.schema.json](../../schemas/evaluation_policy.schema.json) and [schemas/accelerator_backend_profile.schema.json](../../schemas/accelerator_backend_profile.schema.json) — deterministic evaluator contract and per-device vendor backend fingerprint. [schemas/compute_checkpoint_manifest.schema.json](../../schemas/compute_checkpoint_manifest.schema.json), [schemas/compute_resume_receipt.schema.json](../../schemas/compute_resume_receipt.schema.json), [schemas/compute_failover_policy.schema.json](../../schemas/compute_failover_policy.schema.json) and [schemas/web_source_evidence.schema.json](../../schemas/web_source_evidence.schema.json) — portable run checkpoints, replacement-instance resume, approved failover and web evidence provenance.
29. [AUTOMATIC_FUNCTION_BACKLOG_AND_REPOSITORY_INTELLIGENCE_2026-12-04.md](AUTOMATIC_FUNCTION_BACKLOG_AND_REPOSITORY_INTELLIGENCE_2026-12-04.md) — request-to-delivery guard, automatically refreshed next-action pool, Tree-sitter/SCIP exact-SHA graph indexing, hierarchical admission, per-node RAM placement and large-agent scheduling.
30. [schemas/next_action_candidate.schema.json](../../schemas/next_action_candidate.schema.json) and [schemas/resource_reservation.schema.json](../../schemas/resource_reservation.schema.json) — durable candidate and node-local resource reservation contracts; see W2-12, W2-13 and W2-14 in the manifest.
31. [delivery_guard.py](../../src/inference_factory/intent_reconciliation/delivery_guard.py), [priority.py](../../src/inference_factory/planning/priority.py) and [ram_allocator.py](../../src/inference_factory/resources/ram_allocator.py) — first tested deterministic function prototypes; they are not yet wired to live services.
32. [RESOURCE_INTELLIGENCE_AND_DATA_ANNOTATION_EXECUTION_CONTRACT_2026-12-04.md](RESOURCE_INTELLIGENCE_AND_DATA_ANNOTATION_EXECUTION_CONTRACT_2026-12-04.md) — binding contract for authorized source capture, screenshots, resource requests, anomaly investigation, multidimensional GoldenExample labels and the integrated Command Center Resource/Data Lab; W2-20, W6-18 and W6-21 own implementation.

## Canonical truth and repository ownership

- Miniature owns mission/task/run state, agent orchestration, leases, workspaces, model admission, evaluator and hosted Control Center.
- Studious Pancake owns RepoIntel and Web3/flashloan domain evidence.
- Miniature owns the standalone permissioned Local PC Agent and the Mission API/device command contract.
- Scaling Chrome Extensions owns its optional browser extension, legacy capture/desktop adapters and local source Library; it is not required for direct PC control.
- Cross-repository work must land in the canonical owner repository and be linked here by exact commit/PR/evaluation receipts.
- Open or closed historical PRs are source references, not proof of merged/runtime-qualified capabilities.
- Do not create a second scheduler, task ledger, Library, function registry or RepoIntel graph.

## Trigger

**Available now:** copy the contents of [SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md](SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md) into a coordinator session in Antigravity/Codex or another host with repository access and genuine subagent/worktree support. Begin with W0 read-only audit. If the host cannot spawn independent subagents, report this and perform the audit sequentially. Never fabricate parallel sessions.

**Not deployed yet:** /swarm plan, launch, status, pause, resume and stop via GitHub comments. These become executable only after a signed GitHub App webhook, authenticated Cloud Mission API, durable command/task state, scheduler and workers are implemented and deployed. A plain GitHub comment or this ChatGPT tab does not launch agents.

## First useful tab

The separate hosted web app becomes useful when it shows authenticated mission state, at least one real cloud worker, task events, a clickable agent inspector, a selected repository/function task, patch/evaluator evidence, a real STOP and restart recovery. Two overlapping isolated workers are the first parallelism qualification. GPU benchmarks, full archives, voice/video and Web3 actions are later capability expansions, not prerequisites for the first useful tab.

This PR is a mission/dispatch specification. It does not itself deploy the hosted UI, webhook, workers or GPU runtime. The current local Krypton page at 127.0.0.1:8765 remains a separate local prototype until its real event/worker APIs and security boundaries are qualified.

26. [DISTRIBUTED_AI_COMPUTE_EXCHANGE_2026-12-04.md](DISTRIBUTED_AI_COMPUTE_EXCHANGE_2026-12-04.md) — multi-resource PC contributions, RAM/VRAM/cache semantics, node agents, heterogeneous AMD/NVIDIA inference, fair admission and 1,000-agent scale gates.
27. [schemas/compute_node_capability.schema.json](../../schemas/compute_node_capability.schema.json), [schemas/resource_pool_snapshot.schema.json](../../schemas/resource_pool_snapshot.schema.json) and [schemas/resource_vector_reservation.schema.json](../../schemas/resource_vector_reservation.schema.json) — typed hardware inventory, aggregate capacity projection and unit-correct node-local reservations.

28. [schemas/resource_contribution_offer_v2.schema.json](../../schemas/resource_contribution_offer_v2.schema.json) — strict typed contribution offer, schedule, network cap, owner controls and compensation policy.

29. [RESOURCE_GOVERNOR_AND_COLLECTIVE_MODEL_INTELLIGENCE_EXPERIMENT_FACTORY_2026-12-04.md](RESOURCE_GOVERNOR_AND_COLLECTIVE_MODEL_INTELLIGENCE_EXPERIMENT_FACTORY_2026-12-04.md) — dynamic resource/thermal/acoustic governor, complexity-aware collective problem solving, broad distillation/latent reasoning/inference experiment catalogue, evidence aggregation and purpose-specific contribution rules.

30. [OPEN_WORLD_AGENT_DAG_UI_OBSERVATION_AND_RESIDENTIAL_EGRESS_2026-12-04.md](OPEN_WORLD_AGENT_DAG_UI_OBSERVATION_AND_RESIDENTIAL_EGRESS_2026-12-04.md) — open-ended dynamic task graph, Sonnet-class evaluation, independent UI observer, click-to-outcome analytics, one integrated hardware participation package and future paid residential egress.


## Live Command Center Eye and cross-chat relay

- [REALTIME_OBSERVABILITY_AND_ASSISTANT_CONTEXT_RELAY_2026-12-04.md](REALTIME_OBSERVABILITY_AND_ASSISTANT_CONTEXT_RELAY_2026-12-04.md) — live agent counts, per-agent and combined tokens/sec, GitHub evidence relay, multi-chat ContextItem claims/acknowledgements, exact/near-duplicate handling and conservative Free-plan context budgets.
- [schemas/agent_observability_snapshot.schema.json](../../schemas/agent_observability_snapshot.schema.json), [schemas/assistant_context_item.schema.json](../../schemas/assistant_context_item.schema.json) and [schemas/assistant_context_claim_receipt.schema.json](../../schemas/assistant_context_claim_receipt.schema.json) — typed observability and cross-assistant context identity/claim receipts.
- W1-17 implements the metrics projection; W2-05 renders the Eye; W2-17 implements assistant ContextItem claims and acknowledgements; W2-18 relays high-signal evidence to GitHub. All remain implementation tasks, not deployed capabilities.


## Low-cost continuous runtime, lossless thread and safe egress

- [LOW_COST_CONTINUOUS_COMMAND_CENTER_AND_SAFE_EGRESS_2026-12-04.md](LOW_COST_CONTINUOUS_COMMAND_CENTER_AND_SAFE_EGRESS_2026-12-04.md) — Supabase/Neon/Postgres + R2/Queues cost split, Monaco→optional code-server, multilingual source memory, transparent internal context rollover, 1,000+ logical-agent scheduling and residential-IP-safe shared egress.
- [schemas/conversation_segment_manifest.schema.json](../../schemas/conversation_segment_manifest.schema.json) — immutable internal segment/checkpoint manifest for one stable visible conversation thread.
- [schemas/web_egress_policy.schema.json](../../schemas/web_egress_policy.schema.json) — shared per-host quotas, cloud egress route, 429/403 behavior and explicit residential-IP denial.
- **W2-19** implements persistent thread continuity and automatic internal segment rollover; **W3-07** implements the shared Web Egress Broker; **W6-10** qualifies 1,000+ logical agent records separately from actual running processes/model streams.
- Current design rejects literal infinite context/bandwidth claims. Miniature can preserve an effectively unbounded archive over time within explicit storage, retention, cost and retrieval-quality limits. ChatGPT Free's own context window and user interface remain outside Miniature's control.

32. [LIVE_SWARM_OBSERVER_AUTHOR_DATA_PROVENANCE_AND_CHATGPT_PARTNER_SURFACE_2026-12-04.md](LIVE_SWARM_OBSERVER_AUTHOR_DATA_PROVENANCE_AND_CHATGPT_PARTNER_SURFACE_2026-12-04.md) — observer-to-author mode, live cursor/event transfer, data-family/training lineage, Inkling Sonnet-5.5-class target, ChatGPT partner app boundary.
33. [CHATGPT_LIVE_SWARM_SUPERVISOR_HANDOFF_PROMPT_2026-12-04.md](CHATGPT_LIVE_SWARM_SUPERVISOR_HANDOFF_PROMPT_2026-12-04.md) — copy-ready new-chat supervisor prompt to fetch the latest PR/CI, pull live event deltas where connected, audit agent evidence and hand off a compact next-chat packet.


## Adaptive resource optimization, Telegram mirror and broader data formats

- [RESOURCE_SELF_OPTIMIZATION_ADAPTIVE_EGRESS_TELEGRAM_AND_FORMATS_2026-12-04.md](RESOURCE_SELF_OPTIMIZATION_ADAPTIVE_EGRESS_TELEGRAM_AND_FORMATS_2026-12-04.md) — event-driven agent review of shell/resource inefficiency; adaptive rather than fixed per-host egress; human CAPTCHA checkpoint in the same allowed session; controlled customer-authorized egress QA; Telegram secondary mirror; broad typed-format inventory; foundational server services.
- Schemas: [resource_friction_event.schema.json](../../schemas/resource_friction_event.schema.json), [optimization_proposal.schema.json](../../schemas/optimization_proposal.schema.json), [storage_format_manifest.schema.json](../../schemas/storage_format_manifest.schema.json), [telegram_mirror_receipt.schema.json](../../schemas/telegram_mirror_receipt.schema.json) and updated [web_egress_policy.schema.json](../../schemas/web_egress_policy.schema.json).
- New tasks: W2-20 platform self-optimization; W3-09 Telegram private-channel mirror; W5-04 format registry/quarantine; W6-17 independent residential-egress marketplace safety gate.
- W3-07 now uses shared adaptive host+API-route quotas rather than one fixed request per domain. CAPTCHA is a same-session human checkpoint, and a refusal cannot trigger exit rotation.
- W6-15 is constrained to verified customer-authorized QA destinations, not general proxy resale or bypass access.


## Open-source agent workbench and harness candidates

- [OPEN_SOURCE_AGENT_IDE_AND_HARNESS_RUNTIME_EVALUATION_2026-12-04.md](OPEN_SOURCE_AGENT_IDE_AND_HARNESS_RUNTIME_EVALUATION_2026-12-04.md) — evaluate BB (web/desktop/CLI/HTTP API agentic IDE, MIT) and David Ondrej's Cloudroom Core (self-hosted Rust CLI harness runtime, Apache-2.0) as optional adapters.
- **W3-10** compares BB, Cloudroom Core, BB+Cloudroom and Miniature-native Monaco/process/ACP against the same CPU-only synthetic tasks. It tests session mapping, security, STOP, persistence, cost, resource use and accepted coding goodput.
- Miniature keeps Mission DAG, TaskSpec, leases/fencing, permissions, budgets, source memory, STOP, evaluator and integration writer. No BB/Cloudroom adoption before a hash-pinned independent DecisionReceipt.
- Never expose BB unauthenticated remote dev API or Cloudroom Core through public Funnel/open ports.


## Golden data, interactive external floors and partner discovery

- [GOLDEN_DATA_AGENT_FLOORS_AND_CONSENTED_PARTNER_DISCOVERY_2026-12-04.md](GOLDEN_DATA_AGENT_FLOORS_AND_CONSENTED_PARTNER_DISCOVERY_2026-12-04.md) — end-to-end aim identification and evidence iteration; independent golden-data quality and rights gates; Internet/app/AI/coding/ChatGPT floor adapters; opt-in collaboration capsules; sender-approved one-page partner pitches; double opt-in, private decline, revoke and funded-credit rules.
- **W3-11** specifies the shared external-app and AI floor event contract. **W6-18** owns golden-data selection and adjudication. **W6-19** owns the opt-in partner discovery and pitch workflow. **W6-20** is the independent privacy/fairness/security/economics launch gate.
- Partner discovery is `NOT_ENABLED`; only owner-approved collaboration capsules are eligible. A decline leaves all unshared content private. The already-delivered pitch cannot be guaranteed erased from recipient copies. A 50% discount is only an illustrative target, never a promise.
- Golden-data quality never grants data-use or model-training rights. The existing source-to-dataset eligibility gate remains mandatory.
- [OBSERVER_AUTHOR_REALTIME_AIM_EVOLUTION_AND_CONTEXT_HANDOFF_2026-12-04.md](OBSERVER_AUTHOR_REALTIME_AIM_EVOLUTION_AND_CONTEXT_HANDOFF_2026-12-04.md) — observer write/share modes, live AimSpec evolution, exhaustive typed evidence envelope, replay-safe data transfer, new-chat supervisor handoff and explicit evaluation gates.
- [MEMORY_FABRIC_AND_PROVIDER_FOUNDATION_2026-12-04.md](MEMORY_FABRIC_AND_PROVIDER_FOUNDATION_2026-12-04.md) — one continuous visible conversation across internal context/session rollovers; federated storage/BYOS and encrypted replica tiers; current server/provider role matrix; adaptive high-parallelism egress; Telegram's secondary-mirror boundary; emerging data-format inventory.
- **W0-08** performs the no-spend Type-2 review of the minimum server/provider portfolio beyond AMD. It is an architecture assessment, not a provider provisioning task.

34. [MI300X_FASTEST_PATH_AND_AGENT_INFERENCE_FLOOR_2026-12-04.md](MI300X_FASTEST_PATH_AND_AGENT_INFERENCE_FLOOR_2026-12-04.md) — binding route for early one-chip baseline, ROCm optimization, VS Code-style Agent & Inference Floor, independent agent/model concurrency ramps and the sustained 30M coding completion output tokens/hour gate.


## Free ChatGPT supervision, pinned multi-review and Telegram BYOS

- [FREE_CHATGPT_BRIDGE_PINNED_REVIEWS_TYPED_CONTEXT_AND_TELEGRAM_BYOS_2026-12-04.md](FREE_CHATGPT_BRIDGE_PINNED_REVIEWS_TYPED_CONTEXT_AND_TELEGRAM_BYOS_2026-12-04.md) — manual ChatGPT Free review bridge, exact-commit ReviewAssignments for parallel chats, typed ContextRevisionProposal approval and safe GitHub projection, Telegram user-account BYOS separate from Bot API mirroring, searchable tenant-scoped archive, and current storage/provider limits.
- **W2-21** pins each review packet to exact repository/PR/file/artifact hashes and accepts only matching reviewer receipts; changed heads make old reviews stale for the new head.
- **W2-22** turns source-linked observations into typed, append-only context change proposals; approved patches pass existing CI/evaluator and the single integration writer before GitHub changes.
- **W5-05** evaluates a separate user-authorized Telegram TDLib/MTProto archive adapter. W3-09 remains the compact Bot API mirror; neither replaces the canonical Source Library/EventStore or independent backup.
- ChatGPT Free stays USER_MEDIATED_UI, not a backend API/pooled token allowance. Four review chats receive four immutable bounded packets and return explicit assignment/hash receipts.


## Free Codex Local, coding-capacity aggregation and further SOTA research
- [FREE_CODING_HARNESS_AGGREGATION_AND_INNOVATION_FINANCING_RESEARCH_2026-12-05.md](FREE_CODING_HARNESS_AGGREGATION_AND_INNOVATION_FINANCING_RESEARCH_2026-12-05.md) — corrected ChatGPT Free/Codex Local path, hosted Codex/app approval boundaries, Cloudroom compute-credit vs model-token separation, local VS Code/PC access, typed free-capacity routing, live reviewer coverage/emoji aliases, user data lifecycle, multi-resource placement, SOTA interop research and non-dilutive financing readiness.
- **W0-09** — no-spend Type-2 review of Temporal/Restate/Hatchet/DBOS, LangGraph/PydanticAI/Mastra, MCP/A2A/AG-UI/ACP, OpenTelemetry/OpenLineage/MLflow/DVC/lakeFS and Ray resource placement; no duplicate control plane.
- **W1-18** — user data access/retrieval/export, correction, restriction, consent withdrawal, deletion, retention, legal holds, security suspension and restore agreement/control qualification.
- **W4-11** — user-owned local Codex Free harness and dynamic eligible-free-coding-capacity registry; no transferable subscriptions, no hidden credentials, no unlimited-token claim.
- **W6-22** — no-spend evidence-based non-dilutive financing, company unit-economics and debt-capacity research; USD 1B facility feasibility remains NOT_ESTIMABLE without verified financial/collateral evidence.
- **W2-17/W2-21** now define live review coverage and emoji status aliases. The remaining six of ten tickets stay visibly READY after four assignments are claimed; emoji reactions are presentation only, never proof of pickup or completion.
- **W6-08** now explicitly prefers the smallest feasible node for small jobs and reserves large compatible nodes for workloads that need them, using the existing typed resource-vector allocator.


## ChatGPT Free app bridge, browser IDE and defensive swarm security

- [CHATGPT_FREE_APP_BRIDGE_AND_SECURE_BROWSER_IDE_2026-12-05.md](CHATGPT_FREE_APP_BRIDGE_AND_SECURE_BROWSER_IDE_2026-12-05.md) — preferred ChatGPT integration research path via a published Apps SDK/MCP app; distinguishes app-directory distribution, private custom MCP, read-only ChatGPT GitHub connector and external website plan usage; defines a Miniature GitHub App/workspace flow, browser IDE candidates and an isolated attacker/defender security lab.
- **W3-12** — official Miniature ChatGPT Apps SDK/MCP supervisor app with Free/Latvia/EEA distribution gate and manual fallback.
- **W6-23** — isolated defensive swarm security/resilience lab using disposable clones, synthetic tenants, bounded attacker/defender agents and independent evaluation.
- **W3-02/W3-10** — compare Monaco, code-server, OpenVSCode Server and Theia separately from Cloudroom/BB harnesses. Cloudroom Core is not the VS Code web editor; do not fork it for IDE UI without measured need.
- **W4-11 is deferred/optional** — local Codex CLI is not a requirement for the first user-facing Miniature site or ChatGPT Free supervisor path.
- **W2-20** adds function/symbol-level refactoring with characterization, property/fuzz/mutation tests, matched performance/security benchmarks and independent promotion.


## Product expansion and commercial qualification

[PRODUCT_EXPANSION_AND_MARKET_QUALIFICATION_2026-12-05.md](PRODUCT_EXPANSION_AND_MARKET_QUALIFICATION_2026-12-05.md) — future product agreement and tasks: ChatGPT/GitHub route matrix, browser-first Tab/IDE, Cloudroom Core alternatives, selected-tab video/voice capture, Telegram 100K-tenant search/indexing, data labelling, compute rewards economics, security lab, SaaS experiments and illustrative investor scenarios. See W3-13 and W7-01..W7-08 in the manifest.


## GitHub PR Inbox, agent cognition and product legal draft

- [GITHUB_PR_INBOX_AND_CHATGPT_REVIEW_FEDERATION_2026-12-05.md](GITHUB_PR_INBOX_AND_CHATGPT_REVIEW_FEDERATION_2026-12-05.md) — webhook-first PR ingestion, manual Sync GitHub, bounded reaction reconciliation, PR snapshots, emoji/comment command mapping, pinned review packets and per-chat USED/PICKED_UP tracking.
- [ADAPTIVE_AGENT_COGNITION_CONTEXT_LINEAGE_AND_EVALUATION_2026-12-05.md](ADAPTIVE_AGENT_COGNITION_CONTEXT_LINEAGE_AND_EVALUATION_2026-12-05.md) — intelligence acquisition motto; T1/T2/T3 adaptive thinking; numeric context lineage; compression; agent scorecards and independent peer evaluation.
- [../legal/TERMS_OF_SERVICE_PRIVACY_AND_DATA_USE_DRAFT_2026-12-05.md](../legal/TERMS_OF_SERVICE_PRIVACY_AND_DATA_USE_DRAFT_2026-12-05.md) — draft only for legal review; selected-library grant, GitHub/ChatGPT rights, local-model and transcript-only retention defaults, Telegram source gate and missing privacy/legal decisions.
- **W0-10** — tool discovery and learn-before-build: inspect upstream source, license, SBOM, security, pin and test candidates in disposable sandboxes before choosing reuse/adapter/fork/build.
- **W2-23/W2-24/W2-25** — adaptive cognitive depth, context lineage/compression and independent agent scorecards.
- **W3-14/W3-15** — GitHub PR Inbox/webhook/manual sync and parallel ChatGPT review-assignment federation with per-assignment used tracking.
- **W7-10/W7-11** — startup thesis/milestones and Terms/Privacy legal-review work.
- North-star direction: one browser Tab, one connected repository, one verified patch loop. External models, raw video storage, Telegram AI ingestion, local CLI, compute rewards and broad marketplace expansion are not MVP prerequisites.



## ChatGPT-authored PR signals, Telegram personal voice archive and startup funding

- [MULTI_AGENT_FRAMEWORK_FAILURE_MODES_AND_OPEN_SOTA_2026-12-05.md](MULTI_AGENT_FRAMEWORK_FAILURE_MODES_AND_OPEN_SOTA_2026-12-05.md) — current CrewAI/LangGraph/AutoGen-Microsoft Agent Framework/Hugging Face comparison, production failure hypotheses, long-horizon/coordination/observability/security open SOTA and matched benchmark plan.
- [STARTUP_FUNDING_TELEGRAM_ARCHIVE_AND_MARKET_EXPANSION_2026-12-05.md](STARTUP_FUNDING_TELEGRAM_ARCHIVE_AND_MARKET_EXPANSION_2026-12-05.md) — founder's personal Telegram voice archive use case, visible Chromium/TDLib navigation, resumable message cursor, Russian/English transcript-only Library, BYOS/unlimited-storage qualification, ChatGPT-authored emoji demo, urgent STOP, safe production deployment, EU grants/AI Factory compute, Latvia/EU tax and talent comparison, ads and 1K-user model.
- **W0-11/W0-12** — version-pinned multi-agent framework failure benchmarks and event-driven SOTA/network-interconnectivity research.
- **W2-26** — multilingual normalized intent identity and temporal idea evolution: exact/normalized/semantic duplicates, extensions, conflicts, supersession, novelty delta and preserved original occurrences.
- **W3-16** — ChatGPT-authored GitHub reactions as an assistant-to-Miniature signal protocol; reaction polling is asynchronous, while App/comment/Tab commands provide the urgent STOP path.
- **W3-18** — GitHub-connected preview/staging/production deployment with exact SHA, protected secrets, approval, canary and rollback.
- **W5-06** — personal Telegram voice archive/transcription candidate with visible session, message-ID cursor, resumable downloads, Russian/English transcript and raw-audio discard by default.
- **W7-12..W7-15** — EU non-dilutive funding/AI compute and jurisdiction research; video/ad monetisation; Telegram BYOS/storage economics; 1,000-registered-user financial sensitivity.

The Telegram personal archive is a specific future research case, not a blanket permission to use every private channel or to create a shared AI/ML corpus. The “unlimited free storage” statement is not approved as a Miniature guarantee; W7-14 must qualify actual platform limits, rights, restore and cost first.


## Laya Context Flightdeck, Creator Studio and Funding Navigator — 2026-12-09

Three implementation-oriented product specifications extend existing canonical mission owners; they do not create duplicate memory, graph, task, consent, media or funding systems:

- [LAYA_CONTEXT_FLIGHTDECK_AND_TOKEN_BUDGET_EXECUTION_2026-12-09.md](LAYA_CONTEXT_FLIGHTDECK_AND_TOKEN_BUDGET_EXECUTION_2026-12-09.md) — Russian-first Topic/Aim map, source rail and inspector, click-to-inspect context tray, cheap-first C0–C3 retrieval, provider-specific token counting and usage receipts, content-addressed cache, source coverage, permissioned app connectors, Telegram export/approved personal archive and resumable Russian voice transcription. Reuses W2-03/W2-17/W2-22/W2-24/W2-26/W3-03/W5-02/W5-05/W5-06/W7-21.
- [CREATOR_STUDIO_AND_SOCIAL_DISTRIBUTION_EXECUTION_2026-12-09.md](CREATOR_STUDIO_AND_SOCIAL_DISTRIBUTION_EXECUTION_2026-12-09.md) — user-started screen/audio capture, private creator workflow, own-voice low-latency effects, Russian-to-English lyrical adaptation with rhythm/rhyme review, media formats, rights-aware references, Spotify catalogue/API limits, export and later private/public feed stages. Reuses W5-01/W5-02/W5-03/W7-03/W7-17/W7-24.
- [FUNDING_NAVIGATOR_OPENAI_AND_PUBLIC_COMPUTE_EXECUTION_2026-12-09.md](FUNDING_NAVIGATOR_OPENAI_AND_PUBLIC_COMPUTE_EXECUTION_2026-12-09.md) — source-verified funding opportunity pipeline, eligibility and application states, cash-vs-credit-vs-compute accounting, OpenAI Technology/Marketplace and VC referral routes, EuroHPC/LIAA and strict US programme eligibility, consortium design and investor-safe claims. PR #95 remains the canonical funding opportunity register. Reuses W6-19/W6-22/W7-08/W7-12/W7-16/W7-18/W7-19/W7-22/W7-23.

**Implementation boundary:** these are specifications and task-to-document links, not deployed features. Telegram, microphone/screen capture, external app access, social publishing, model routing, public compute awards, partner status and funding are not claimed active until their exact connector, permission, test and receipt gates pass. Existing send/sign/deploy/financial-execution defaults remain disabled.


## Web Tab, PC Operator and Federated Compute — Russian function catalogue (2026-12-09)

- [WEB_TAB_PC_OPERATOR_AND_COMPUTE_FABRIC_RUSSIAN_BRAINSTORM_2026-12-09.md](WEB_TAB_PC_OPERATOR_AND_COMPUTE_FABRIC_RUSSIAN_BRAINSTORM_2026-12-09.md) — proposed Russian-first function catalogue for the one Tab, Web Floor, paired Local PC Floor, Cloud/Remote Workspace, consented Compute Fabric, Function Registry, token-aware inference routing, security and implementation phases. It reconciles the existing 83-entry Laya/OCC catalogue rather than asserting those descriptions are active handlers.
- [CONVERSATION_SOURCE_CAPTURE_2026-12-09_LAYA_PC_COMPUTE.md](CONVERSATION_SOURCE_CAPTURE_2026-12-09_LAYA_PC_COMPUTE.md) — append-only capture of the full preceding visible strategy response and the PC/compute request. Visible text only; no hidden reasoning or scratchpad.
- Crosswalk added to existing mission tasks for Mission API/Agent Floor, source/context, direct Local PC Agent, Web Operator, cloud workspace, inference routing, media, voluntary compute and creator surfaces. No new task IDs or duplicate runtime owner were introduced.
- Current boundary: the old Laya/OCC function catalogue is a reconciliation seed, not proof of working handlers. Every function must be tied to code, schema, permission/effect class, tests and a real execution receipt before being marked IMPLEMENTED.


## OpenAI Technology Partner pitch and $4T capital formation architecture — 2026-12-09

- [OPENAI_TECHNOLOGY_PARTNER_PITCH_MINIATURE_2026-12-09.md](../strategy/OPENAI_TECHNOLOGY_PARTNER_PITCH_MINIATURE_2026-12-09.md) — a 12-slide English partner pitch with Russian founder notes, measurable demo, pilot, honest partner/resource request, OpenAI for Startups VC-referral route and non-endorsement boundary. Draft; not submitted.
- [MINIATURE_4T_TECH_CAPITAL_FORMATION_ARCHITECTURE_2026-12-09.md](../strategy/MINIATURE_4T_TECH_CAPITAL_FORMATION_ARCHITECTURE_2026-12-09.md) — multi-organisation capital network, source categories, HoldCo/OpCo/fund/SPV/R&D structure, cheapest-funding comparison, FX hedge formula, $4T full-deployment sensitivity, 12-month execution sequence and EU regulatory gates. Strategy/scenario only; no capital commitment or fund launch claimed.
- [2026-12-09_FOUNDER_SOURCE_CAPTURE_4T_TECH_CAPITAL_BRAINSTORM.md](../archive/2026-12-09_FOUNDER_SOURCE_CAPTURE_4T_TECH_CAPITAL_BRAINSTORM.md) — historical founder-supplied $4T brainstorm captured separately from the corrected strategy; the source text is preserved, not certified.
- Linked to existing W6-19/W6-22/W7-08/W7-10/W7-12/W7-16/W7-18/W7-22/W7-23. PR #95 remains the canonical funding/compute opportunity register. No parallel funding database or new task IDs created.
- Capital accounting separates cash received, LP commitments, AUM/NAV, debt drawn, capex, compute credits, project investment and platform fees. A $4T 2027 AI-spending forecast is a market-spending estimate, not $4T new cash raised by one consortium.


## PR #101 — Capital Market, U.S. AI Consortium and Universal Compute

- [MINIATURE_CAPITAL_MARKET_AND_UNIVERSAL_COMPUTE_CONSORTIUM_2026-12-09.md](../strategy/MINIATURE_CAPITAL_MARKET_AND_UNIVERSAL_COMPUTE_CONSORTIUM_2026-12-09.md) — core architecture for user-uploaded functions, verified marketplace, compute supply and entitlements, project intake, capital provider mandates, deal room, financing receipts and AI-safety evaluation.
- [MINIATURE_US_AI_CAPITAL_CONSORTIUM_AND_COMPUTE_ROADMAP_2027_RU_2026-12-09.md](../strategy/MINIATURE_US_AI_CAPITAL_CONSORTIUM_AND_COMPUTE_ROADMAP_2027_RU_2026-12-09.md) — Russian deep dive covering OpenAI, Acquisition.com, NVIDIA's $500B third-party-capital target, U.S. government funding, Trump-policy alignment, borrowing/leverage, latest open-weight models, vLLM/SGLang, memory experiments and PR sequence.
- [2026-12-09_USER_100B_900B_TRUMP_OPENAI_CAPITAL_CONSORTIUM_BRAINSTORM_VERBATIM.md](../archive/2026-12-09_USER_100B_900B_TRUMP_OPENAI_CAPITAL_CONSORTIUM_BRAINSTORM_VERBATIM.md) — founder request preserved as source material, not as verified market facts or third-party commitments.

This PR reuses PR #95 as the canonical funding opportunity register and PR #99 as the capital/funding architecture parent. It introduces no second funding database, memory ledger, function registry or task manifest.


## PR #102 — $900B Western AI Capital Flow / OpenAI / U.S.–EU Strategy

- [MINIATURE_900B_WESTERN_AI_CAPITAL_FLOW_AND_OPENAI_PUBLIC_PRIVATE_DEAL_STRATEGY_2026-12-09_RU.md](../strategy/MINIATURE_900B_WESTERN_AI_CAPITAL_FLOW_AND_OPENAI_PUBLIC_PRIVATE_DEAL_STRATEGY_2026-12-09_RU.md) — Russian strategy separating NVIDIA's up-to-$100B intent for OpenAI from Miniature funding; OpenAI's Genesis science resources; $2.4B industry commitments; NVIDIA's separate >$500B financing-platform target; legitimate profit-share mechanisms; U.S. and EU public compute routes; $900B unique-deployed-cash measurement; institutional strategy; and public-interest proposal.
- [2026-12-09_USER_900B_OPENAI_TRUMP_US_EU_CAPITAL_FLOW_REQUEST.md](../archive/2026-12-09_USER_900B_OPENAI_TRUMP_US_EU_CAPITAL_FLOW_REQUEST.md) — preserves the founder's latest request as historical source material, not third-party funding evidence.

PR #102 is stacked on PR #101 and reuses PR #95, #99, #100 and #101. No new funding register, AUM ledger, function registry or memory store is introduced.


## PR #105 — $12B Western Frontier AI Acceleration Compact and OpenAI presentation package

- [MINIATURE_WESTERN_FRONTIER_AI_ACCELERATION_COMPACT_12B_24M_2027_2028.md](../strategy/MINIATURE_WESTERN_FRONTIER_AI_ACCELERATION_COMPACT_12B_24M_2027_2028.md) — 24-month $12B ecosystem target, financing sources vs uses, stage gates, $100B/$900B scale ladder, U.S.-led/allied-compatible governance, public benefit, safety, and partner roles.
- [MINIATURE_OPENAI_COLLABORATION_PITCH_2027.md](../presentations/MINIATURE_OPENAI_COLLABORATION_PITCH_2027.md) — 12-slide English OpenAI partnership pitch with Russian founder notes, 90-day pilot proposal, Apps SDK/MCP integration, measurable scorecard, explicit resource request and separate optional equity discussion.
- [US_EU_PUBLIC_PRIVATE_AI_ACCELERATION_COMPACT_BRIEF_12B.md](../presentations/US_EU_PUBLIC_PRIVATE_AI_ACCELERATION_COMPACT_BRIEF_12B.md) — non-partisan U.S./allied public-sector concept note and government ask.
- [INSTITUTIONAL_CAPITAL_PARTNER_BRIEF_12B.md](../presentations/INSTITUTIONAL_CAPITAL_PARTNER_BRIEF_12B.md) — project finance, data-room requirements, investor roles, diligence and next-step request for asset managers, private credit, family offices and infrastructure investors.
- [2026-12-09_USER_12B_TWO_YEAR_TRUMP_OPENAI_CAPITAL_PITCH_REQUEST.md](../archive/2026-12-09_USER_12B_TWO_YEAR_TRUMP_OPENAI_CAPITAL_PITCH_REQUEST.md) — exact founder request preserved as source material, not evidence of funding or policy.

PR #105 is stacked on PR #104. It reuses PR #95/#99/#100/#101 and does not create a duplicate funding ledger, task manifest, function registry or memory store.


## MiniAIOS runtime consumer / Goal Evaluator — child of PR #106

- `docs/architecture/MINIAIOS_RUNTIME_CONSUMER_AND_EVALUATOR_CONTRACT_2026-12-09.md` — Miniature-side ContextBundle consumer, GoalSpec/StepSpec DAG, run control, evaluation and MiniAI Pocket integration.
- `docs/architecture/MINIAIOS_IMPLEMENTATION_SEQUENCE_2026-12-09.md` — cross-repository dependency order, merge/index gates, acceptance metrics and stop conditions.
- Producer-side source/identity/graph/capsule contract is tracked in Studious Pancake PR #732: https://github.com/BobIvans/studious-pancake/pull/732. Its RepoIntel implementation and current-SHA index remain unverified until the producer PR stack is reconciled and indexed.

- `docs/presentations/MINIAIOS_OPENAI_TECHNICAL_PILOT_APPENDIX_2027.md` — five-slide technical pilot appendix connecting Intent Delta, Goal Evaluator and bounded agent execution to a measurable 90-day OpenAI collaboration pilot.

- `docs/strategy/MINIATURE_6T_SOVEREIGN_PRIVATE_CAPITAL_FEASIBILITY_AND_MARKET_STABILITY_2026-12-09.md` — sourced feasibility memo for the $6T/24-month sovereign borrowing idea, private-wealth collateral semantics, zero-fee economics, market-stability limits and a staged project-finance alternative.

- `docs/strategy/MINIATURE_GLOBAL_DEMOCRATIC_AI_COMPUTE_AND_TRILLION_CAPITAL_CONSORTIUM_BLUEPRINT_2027.md` — expanded 12-rail capital architecture, 58 experiments, universal AI access pool, $6T feasibility boundary, key-actor asks, $5/day task-reward economics and 90-day experiments.
- `docs/presentations/MINIATURE_DEMOCRATIC_AI_COMPUTE_AND_CAPITAL_CONSORTIUM_PITCH_2027_RU.md` — 12-slide Russian pitch for the U.S., EU, OpenAI, compute providers, institutional capital and universities.


## Institutional AI capital and founder ownership — 2026-12-09

Read `docs/strategy/MINIATURE_INSTITUTIONAL_CAPITAL_ACCESS_AND_OWNERSHIP_PLAN_RU_2026-12-09.md` for scenario-based company funding access, primary vs secondary share proceeds, minority/control-sale options, SPV financing, OpenAI demand economics and legal gates. Source research: Studious Pancake PR #733. This is a strategy document, not a live valuation, securities offer or funding commitment.


## Institutional AI capital pitch pack — 2027

Read `docs/presentations/MINIATURE_INSTITUTIONAL_AI_CAPITAL_AND_COMPUTE_CONSORTIUM_PITCH_2027_RU.md` and `docs/presentations/MINIATURE_INSTITUTIONAL_INVESTOR_OUTREACH_BRIEFS_2027_RU.md` for the Russian investor presentation and audience-specific briefs for OpenAI, NVIDIA, BlackRock/Larry Fink, Blackstone, Brookfield, Apollo, KKR, Goldman Sachs and public-sector partners. Depends on strategy PR #112 and research PR Studious #733. All capital amounts are scenario assumptions; no partnership, outreach or funding is claimed.

 
## AI capital acceleration and OpenAI partnership — 2026-12-09

Read:
- `docs/strategy/AI_CAPITAL_ACCELERATION_55T_GLOBAL_MARKET_PLAYBOOK_RU_2026-12-09.md` — full financing-rails map, the $5.5T 2026–2030 market context, an explicitly extreme 12-month ecosystem scenario, capital-flow acceleration mechanisms, anti-double-counting controls, risks and 12-month implementation gates.
- `docs/presentations/OPENAI_PARTNERSHIP_MULTIPATH_PITCH_AND_PILOT_OUTCOMES_RU_2027.md` — six distinct OpenAI partnership approaches, pitch variants, 90-day pilot and measurable outcomes.

These extend Miniature #113 and depend on capital/ownership PR #112 and source research Studious #733. $5.5T remains a market-wide 2026–2030 forecast; a one-year $5.5T outcome is a global ecosystem stress scenario, not a Miniature forecast. Do not mix market-wide capital with Miniature cash, project/SPV capital, founder secondary, non-cash compute or customer usage.


## Web3 / RWA / on-chain AI financing — 2026-12-09

Read:
- `docs/strategy/WEB3_RWA_AND_ONCHAIN_CAPITAL_RAILS_FOR_AI_FINANCING_RU_2026-12-09.md` — asset taxonomy, tokenized bonds/MMFs/private credit/receivables, collateral and settlement routes, DePIN compute sourcing, grants, AI project SPV capital stack, Miniature evidence adapter, EU/US legal boundaries, risk controls and 12-month roadmap.
- `docs/presentations/OPENAI_WEB3_RWA_AI_FINANCING_PARTNERSHIP_APPENDIX_RU_2027.md` — optional Web3/RWA appendix for OpenAI: product-first partnership, capital-readiness evidence and regulated infrastructure rails.

Parent: Miniature PR #114. Web3 asset tokenization does not create underlying capital or remove securities/fund/payment rules. Stablecoin throughput, TVL, token market cap and DePIN network-token value must not be reported as financing. No token, fund, lending, wallet, collateral or financial transaction was activated by these documents.


## Trump-era Genesis Mission, GENIUS Act and Web3 AI capital acceleration — 2027–2028

- `docs/strategy/TRUMP_GENESIS_GENIUS_AI_CAPITAL_ACCELERATION_2027_2028_RU.md` — two-year public/private AI financing architecture; Genesis Mission and GENIUS Act boundaries; tokenized asset and project-finance classes; scenario ranges for ecosystem capital, Miniature OpCo and in-kind compute; capital attribution and anti-double-counting.
- `docs/presentations/OPENAI_TRUMP_GENESIS_GENIUS_TWO_YEAR_COALITION_PITCH_RU_2027.md` — OpenAI, U.S. public-interest and institutional-investor pitch; 90-day pilot; optional regulated Web3 rails; measurable partner outcomes and explicit asks.
- `docs/strategy/AI_CAPITAL_FLOW_SCENARIO_MODEL_AND_ATTRIBUTION_2027_2028.md` — separate 24-month scenarios for new AI project capital, Miniature financing/revenue/founder secondary, OpenAI paid usage and compute credits; attribution dictionary and stress tests.

Parent: Miniature PR #116. All amounts are conditional planning scenarios, not commitments, forecasts or available government budgets. GENIUS Act regulates payment stablecoins; it is not an AI funding appropriation or a blanket tokenized-securities exemption. No token, fund, issuer, custody, lending or securities activity is activated by these documents.


## PR #119 — Sovereign–Private Technology Capital Unlock, $4T capacity and 3,000% metric correction — 2026-12-10

Read:
- ../strategy/US_SOVEREIGN_PRIVATE_TECHNOLOGY_CAPITAL_UNLOCK_MASTER_PLAN_2027_2032_RU.md — federated US/EU public/private technology capital network; OSC as one window rather than the whole system; 12 financing rails; public credit subsidies, fund-level finance, SBIC, private LP/co-investment, private credit, project finance, leasing, offtake, capital markets, digital settlement; fiscal-sustainability guardrails; $4T multi-year capacity/flow ambition.
- ../strategy/TRILLION_SCALE_CAPITAL_UNLOCK_SCENARIOS_AND_3000_PERCENT_METRIC_RU.md — $1.154T US PE and $4.63T global dry-powder references; reallocation sensitivities; 30% vs 3,000% arithmetic; OSC credit-subsidy examples; staged $1B–$4T scenario ladder; explicit non-additivity and no-cash-claim rules.
- ../presentations/US_ALLIED_AI_PRODUCTIVITY_CREDIT_AND_PRIVATE_CAPITAL_COMPACT_2027_EN.md — non-partisan U.S.–allied public-policy concept for a bounded, federated credit-enhancement and project-origination pilot; it is not a request for unlimited Treasury debt or a claim that AI will automatically repay federal debt.
- ../presentations/BLACKROCK_AND_INSTITUTIONAL_AI_CAPITAL_PARTNER_BRIEF_2027_EN.md — investor-facing project-readiness and capital participation proposition for asset managers, private equity, private credit, pension, insurance and infrastructure investors; no claim of support or commitment by BlackRock or Larry Fink.
- ../architecture/WEALTH_UNLOCK_CAPITAL_COORDINATION_FUNCTIONS_AND_SEQUENCE_2027.md — 42 proposed function contracts, in phases from programme discovery and eligibility through project diligence, mandate matching, capital-stack modelling, closing/drawdown receipts, anti-double-counting, risk, fiscal and productivity reporting.
- ../archive/2026-12-10_USER_3000_PERCENT_MULTIORG_WEALTH_UNLOCK_REQUEST.md — founder source request preserved as historical context, not market evidence.

Related canonical documents:
- ../strategy/MINIATURE_4T_TECH_CAPITAL_FORMATION_ARCHITECTURE_2026-12-09.md — 2026-12-10 addendum clarifies that $4T is a multi-year network capacity/financing-flow objective, not ready cash.
- ../strategy/MINIATURE_6T_SOVEREIGN_PRIVATE_CAPITAL_FEASIBILITY_AND_MARKET_STABILITY_2026-12-09.md — 2026-12-10 addendum clarifies that private AUM/NAV is not sovereign collateral; public credit enhancement is distinct from Treasury borrowing.
- ../strategy/MINIATURE_GLOBAL_DEMOCRATIC_AI_COMPUTE_AND_TRILLION_CAPITAL_CONSORTIUM_BLUEPRINT_2027.md — 2026-12-10 addendum confines 3,000%/30,000% to small-base access-network moonshot metrics, not total technology-market growth or investment returns.

**Canonical ownership and controls:** PR #95 remains the single Funding Opportunity Registry. Existing project IDs, function registry, memory, task/event ledger, identity/permission controls and audit system remain authoritative. No parallel investor CRM, capital ledger or scheduler is created. All named institutions and people are prospective stakeholders only; no outreach, commitment, partnership, grant application, fund/SPV, loan, guarantee or capital transaction is claimed.


**Current access snapshot added 2026-12-10:** the PR #119 master plan includes a dated execution register distinguishing currently usable EuroHPC AI Factory Fast Lane/Large Scale routes and LIAA Innovation Vouchers from the closed OSC Equipment Finance and NSFF calls; it also records the 15 Jan 2027 DOE Genesis deadline with U.S.-domestic applicant limits, and separates OpenAI founder support, VC-partner credits and Partner Network eligibility. Re-check the official source and current balance/deadline in canonical PR #95 before each submission.
