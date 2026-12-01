# MVP Repository Brick Matrix

Reviewed 2026-11-29. This is a selection guide, not blanket approval to vendor every repository.

## Decisions

| Function | Repository | Decision | Fit and boundary |
|---|---|---|---|
| AMD model serving | [vLLM](https://github.com/vllm-project/vllm) | **P0 baseline** | Primary baseline candidate: Seekr FP8 + ROCm vLLM, pin commit `391877c0f3` and HF `seekr-org/Inkling-2-Mini-FP8-ROCm`; locally UNQUALIFIED until reproduced. Mature serving API, batching, prefix cache and current AMD model recipes. Pin the exact ROCm image, commit and model. |
| AMD kernels | [AITER](https://github.com/ROCm/aiter) | **P0 kernel layer** | AMD operator library used by AMD serving stacks; Triton, CK and assembly backends. It is not a separate inference server. |
| AMD alternative engine | [ATOM](https://github.com/ROCm/ATOM) | **P1 comparison** | AMD-specific lightweight vLLM-like engine, plus a vLLM integration route. Benchmark as a separate backend. Do not mix multiple engines in one replica or assume native 1017 support without a pinned recipe. |
| Agentic serving alternative | [SGLang](https://github.com/sgl-project/sglang) | **P1 challenger** | Sequential challenger lane (after the primary Seekr-FP8-vLLM lane). Agentic serving, prefix sharing and cache-aware scheduling. Exact Mini/gfx942 support UNQUALIFIED (cookbook lists gfx950; #53100 is Inkling-2-Small). The V4.1 ROCm recipe uses a preview image; the V4.1 backend has batch-composition nondeterminism and does not expose a deterministic-inference switch. Run a separate quality comparison. |
| Multi-GPU transport / memory | [MoRI](https://github.com/ROCm/mori) | **P2** | RDMA/GPU transport, expert parallel collectives, KV transfer and UMBP. Not required for one GPU and not extra local HBM. |
| Shared KV store | [Mooncake](https://github.com/kvcache-ai/Mooncake) | **P2** | Consider only after measurement shows repeated prefill or cross-replica KV movement is a bottleneck. Remote KV adds transfer and correctness constraints. |
| Coding worker runner | [multi-agents](https://github.com/BichengWang/multi-agents) | **P0** | Solo/review/best/plan topologies, isolated Git worktrees, CLI and OpenAI Agents SDK harnesses, run-level token/time/cost records. It labels itself Alpha. Its SDK can call an OpenAI-compatible local endpoint; custom-model pricing may be unpriced and the SDK harness has no permission sandbox. |
| Live agent awareness | [AgentSync](https://github.com/dipakkr/agentsync) | **P0** | MCP presence, task claims, overlap checks, chat and append-only event log. Important: overlap is warned about, not hard-blocked by Git. Keep worktrees, pre-push checks and a protected merge queue. |
| Multi-language parser | [Tree-sitter](https://github.com/tree-sitter/tree-sitter) | **P1** | Incremental parser generator/runtime. Extend the existing Studious parser interface for unsupported languages; Tree-sitter is not itself a knowledge graph. |
| Temporal knowledge memory | [Graphiti](https://github.com/getzep/graphiti) | **P2 optional** | Temporal facts, source provenance and incremental context graphs. It is a framework; the operator still supplies a graph database and service layer. Studious already has an evidence/retrospective plane. |
| Alternative code-agent SDK | [OpenHands Software Agent SDK](https://github.com/OpenHands/software-agent-sdk) | **Deferred** | Useful alternative for isolated code-agent workspaces. Do not add beside multi-agents in MVP; that creates two worker/workspace lifecycles. |
| Stateful workflow framework | [LangGraph](https://github.com/langchain-ai/langgraph) | **Deferred** | Durable execution and human-in-loop workflows, but Studious already has a task graph and execution mandate. Add only for a proven gap. |
| Agent management UI | [Paperclip](https://github.com/paperclipai/paperclip) | **Deferred** | Useful business/agent management dashboard; not a replacement for file ownership, isolated worktrees or deterministic verification. |
| Agent desktop | [AutoSwarm](https://github.com/HKUDS/AutoSwarm) | **Deferred** | Shared-context desktop for heterogeneous agents; not the source of truth for repository ownership or patch integration. |
| Broad meta-harness | [Ruflo](https://github.com/ruvnet/ruflo) | **Not selected** | Overlaps the selected worker and coordination layers. Adopt only if a paired benchmark demonstrates a capability the smaller stack lacks. |
| Git-backed progress notes | [SitRep](https://github.com/viitorohit/sitrep) | **Optional** | Lightweight project status and handoff. Overlaps existing Studious docs and multi-agents run receipts. Borrow patterns, do not introduce a second status database. |

## Selected Frankenstein assembly

1. **Seekr FP8 + ROCm vLLM (AITER kernel layer)** is the primary AMD serving path, pin commit `391877c0f3`; locally UNQUALIFIED until reproduced. Radiance IQ4R-V4+DFlash2 and SGLang are sequential challengers; llama.cpp/ROCmFPX is the fallback + correctness reference. Keep an OpenAI-compatible endpoint behind a small engine adapter.
2. **multi-agents** runs code workers in isolated worktrees and returns candidate patches plus run records.
3. **AgentSync** supplies live team presence, task/file-scope claims and MCP messages. Its overlap warnings are advisory, so Git and CI remain authoritative.
4. **Studious Pancake existing repo intelligence** supplies snapshots, symbols/imports, SCC groups, context packs, history, coverage and exact source references.
5. **Tree-sitter** extends the existing parser for languages not covered by the current Python AST extractor.
6. A thin **Inference Factory facade** joins those capabilities. It must not create a second graph database, trading runtime or Git merge authority.

## Review commits and observed licences

The commit hashes below are the latest commit-search results observed on 2026-11-29. They are review pins, not proof that the projects are mutually compatible. Implementation PRs must re-check the selected tag/commit, container digest, model revision and licence.

| Repository | Review commit | Licence observed |
|---|---|---|
| vLLM | 1687c2e0aa82f1aa384c2ca47212918486380906 | Apache-2.0 |
| SGLang | b39770b1a55fc4a6cb2730fe7012d432f250c71c | Apache-2.0 |
| AITER | b4d0133c8c53414fe8db336dbd00922113eaf94a | MIT |
| ATOM | c543d1bdf8a67f7f635d40703858cff53501f92f | MIT |
| MoRI | 2a2296c5a37cad8266f40b0b66cdb89153babfbc | MIT |
| Tree-sitter | c5dcc34221b206b3028d072eacff5fd149c3d81d | MIT |
| Graphiti | 343a7bb1fa950946a3c43ebbdf5bffeb00ff843e | Apache-2.0 |
| multi-agents | 2d6440d3cd0225e18e26dfa72aa4a5e7f00c401c | MIT; Alpha status in package metadata |
| AgentSync | ea40b7513556d1248d092d5ef31b472346c3ede4 | MIT |

## Explicit hold list

- **FalkorDB:** its README advertises SSPLv1 or AGPLv3. Do not adopt until the precise licence path and distribution/use implications are reviewed. It is not needed for MVP because Studious already has a code-intelligence owner.
- **Agrama-v2:** repository README describes an agent-memory substrate, but the root LICENSE path was not found in this review. Licence and benchmark claims remain unresolved. Hold.
- **KGFlow, repo2kg, ctxgraph, Cortex, PigeonGraph, Code Spider, rubi, Skeletree, repopedia, SolOnto, Knowdit, EvoPoC, Nodes, Agent Parley and similarly named concepts in the supplied notes:** no unique, compatible and sufficiently verified upstream was established for every name. Treat as design patterns until the exact URL, code, licence, current commit and acceptance evidence are confirmed.
- **Third-party flashloan/arbitrage bots:** do not transplant their execution or capital logic. Studious Pancake remains canonical for strategies, lenders, quotes, simulation, evidence and capability gates. External DeFi projects may be research references only.

## Integration rule

Prefer, in order: consume a stable API/CLI/MCP surface; install a pinned package; write a narrow adapter; fork only for a necessary and reviewable fix. Avoid wholesale source copying. Every imported brick gets an owner, version/licence record, health check, benchmark and rollback path.
