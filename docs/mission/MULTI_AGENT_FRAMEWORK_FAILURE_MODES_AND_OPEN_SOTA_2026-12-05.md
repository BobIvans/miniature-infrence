# Multi-Agent Framework Failure Modes and Open SOTA Benchmark

**Mission:** CC-MASTER-2026-12-04  
**Added:** 2026-12-05  
**Status:** Research and benchmark contract. The failure modes below are hypotheses to test, not universal defects or measured results for every framework/version.

## 1. Research question

Miniature should not become another agent framework. It should be a production workbench and control plane that can select, combine or replace agent harnesses while keeping task identity, permissions, durable state, budgets, source lineage, evaluation and integration deterministic.

The comparison set includes:
- CrewAI Crews and Flows;
- LangGraph;
- AutoGen and the current Microsoft Agent Framework migration path;
- Hugging Face smolagents and related agent tooling;
- OpenAI Agents SDK and compatible ACP/MCP/A2A runtimes;
- Miniature-native graph, worker and evaluator contracts.

Pin versions and review upstream documentation before each benchmark. AutoGen must not be described as abandoned merely from an old issue: Microsoft publishes a migration guide to the Agent Framework, while the actual feature parity and distributed-runtime gaps must be checked against the exact release.

## 2. Failure-mode hypotheses to test

### Orchestration and execution
- hidden or implicit control flow makes ownership and decision provenance hard to reconstruct;
- central manager/group-chat bottlenecks limit throughput and create correlated failure;
- retry loops and recursive delegation can create unbounded token, tool and wall-time cost;
- process crashes or host restarts lose in-memory task state without durable checkpointing;
- tool calls are not always idempotent, so retries can repeat external effects;
- long-horizon tasks drift from their original Aim as context grows or summaries lose constraints;
- parallel workers may race on shared files, schemas, external APIs or task ownership;
- framework cancellation may stop orchestration but leave child processes or external operations alive;
- plausible but incorrect tool output can be treated as success without independent verification.

### Memory and state
- checkpointer/schema upgrades may make historical checkpoints incompatible;
- raw prompts, tool transcripts and documents can cause memory bloat;
- summary compression can erase negative evidence, constraints or old-vs-new distinctions;
- memory retrieval may surface semantically similar but wrong-version or wrong-tenant material;
- shared memory may create race conditions, poisoned knowledge or catastrophic forgetting;
- agents may not know which information another agent has already received.

### Cost and scale
- role/backstory/system-prompt overhead can exceed useful task content;
- multi-agent debate and parallel tool calling can multiply token and API cost;
- worker fan-out can outpace model/provider rate limits and resource admission;
- frameworks may not expose hard per-task token, time, tool-call, CPU/RAM/GPU or spend budgets;
- queue saturation, checkpoint traffic and observability overhead can erase theoretical parallelism;
- benchmark success may not translate into cost per accepted production task.

### Observability and evaluation
- traces may not join exact task, attempt, model, tool schema, source revision, patch and evaluator result;
- the system may show a final task status without identifying the causal failing agent/tool/action;
- multi-agent success metrics may ignore the independent correctness of sub-results;
- evaluator agreement may be mistaken for ground truth;
- agent-generated reviews can be correlated, collusive, verbose or biased;
- failure attribution accuracy and false-positive rates may vary strongly by task class.

### Security and reliability
- prompt injection crosses agent/tool/document boundaries;
- tools receive broader credentials or filesystem/network scope than the task requires;
- unsafe code interpreters, plugin loaders or dependency resolution create sandbox and supply-chain risk;
- stale leases, replayed webhooks or approvals can authorize duplicate or outdated actions;
- agents may modify their own guardrails, budgets or evaluation criteria;
- production workflows lack formal guarantees for high-impact actions;
- model/provider differences create inconsistent tool use, structured outputs and safety decisions.

### Interoperability and portability
- state, tracing, tool schemas and checkpoints are tied to one vendor;
- MCP, A2A, ACP and UI protocols solve different boundaries and must not be treated as interchangeable;
- tool integrations, auth, retries and data normalization are frequent sources of breakage;
- migration across models/providers may change semantics even when the prompt is unchanged.

## 3. Open research questions

1. How should multi-agent systems be evaluated beyond single-task completion?
2. When is a multi-agent swarm better than one strong agent plus deterministic tools?
3. How do teams coordinate distributed knowledge without repeatedly re-sending the same context?
4. How can long-running agent teams maintain objective and state across days, restarts and model changes?
5. Can cost-per-accepted-result be predicted before dispatch?
6. How do errors compound with task horizon, fan-out and dependency depth?
7. How do we calibrate independent evaluator confidence and measure false positives/negatives?
8. What is the smallest reliable human-approval surface at high concurrency?
9. How can self-improvement be safe, reversible, reproducible and resistant to benchmark overfitting?
10. What minimum event model supports explainable causal debugging across mixed model providers and harnesses?
11. Which workflow properties can be formally checked, and which require empirical adversarial testing?
12. How can heterogeneous workers move context and artifacts efficiently without central bottlenecks?

## 4. Benchmark design

Use the same pinned synthetic and licensed task corpus for each candidate:
- short and long coding tasks;
- multi-file refactors with dependency conflicts;
- PR security and regression review;
- restart/recovery and schema migration;
- rate limiting, provider outage and duplicate delivery;
- cross-agent context handoff and distributed facts;
- adversarial prompt injection and tool authorization;
- long-horizon task with evolving requirements;
- multi-provider tool interoperability;
- resource/network placement and data locality.

Run both single-agent and multi-agent baselines. Pin model, harness, prompt, toolchain, context, environment, task difficulty, budget and test data. Repeat noisy workloads and maintain a held-out set.

Measure:
- accepted task rate and independent evaluator pass rate;
- defect escape, false positive and false negative rates;
- objective/requirement coverage and source provenance correctness;
- rework, retries, duplicate actions and recovery;
- latency P50/P95/P99 and throughput;
- input/output/cached tokens, context bytes and token overhead;
- CPU/RAM/GPU/HBM, storage, network and queue pressure;
- cost per accepted task and total lifecycle cost;
- successful STOP, cancellation and restart recovery;
- security attack success and legitimate-task false blocking;
- operator effort and time-to-diagnosis.

Do not publish universal claims such as “framework X uses 2–3× more tokens” without a reproducible matched benchmark. Treat published comparison claims as hypotheses to replicate.

## 5. Architecture principle

Miniature retains the canonical Mission DAG, EventStore, source graph/Library, leases/fencing, permissions, resource admission, model router, ReviewAssignment/Context Relay, evaluator and single integration writer. Frameworks are replaceable worker/harness adapters. A candidate framework can own a local graph/run state inside its boundary, but Miniature remains authoritative for task lifecycle and external side effects.

## 6. Required artifacts and adoption gate

- dated framework/version/license/security matrix;
- source-pinned upstream feature/maintenance map;
- matched single-vs-multi-agent benchmark;
- failure injection and long-horizon receipts;
- token/cost/latency/accepted-goodput report;
- durable restart/schema migration tests;
- security/permission and process STOP tests;
- independent adopt/adapter/fork/build decision receipt.

No framework is adopted because of popularity or demo UX alone. If a candidate cannot expose sufficient event identity, cancellation, checkpoint/recovery or scoped tool authority, keep it isolated or reject it.

## 7. First-party references for ongoing review

- CrewAI docs: https://docs.crewai.com/
- LangGraph persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- LangGraph interrupts: https://docs.langchain.com/oss/python/langgraph/interrupts
- Microsoft Agent Framework migration from AutoGen: https://learn.microsoft.com/agent-framework/migration-guide/from-autogen/
- Hugging Face smolagents: https://huggingface.co/docs/smolagents/
- MCP: https://modelcontextprotocol.io/
- A2A: https://a2a-protocol.org/
- ACP: https://agentcommunicationprotocol.dev/
- OpenTelemetry: https://opentelemetry.io/docs/
- AgentDojo: https://github.com/ethz-spylab/agentdojo

The research agent must fetch the current versioned docs and source at execution time, record retrieval date and SHA/commit, and re-evaluate changed claims before recommendation.
