# Causal Tracing and Replay

Status: observability and evidence contract. Traces are not the authority ledger.

## 1. Separate three data products

1. **Task/decision ledger:** durable source of truth for goals, tasks, ChangeIntent, approvals, budgets, evaluator verdicts and integration.
2. **Causal traces:** operational view of parent/child work across coordinators, workers, models, retrieval, tools, reviews and integration.
3. **Immutable artifacts:** exact patches, tool outputs, test logs, benchmark results, reports and replay fixtures addressed by content hash.

Do not rely on traces as the only audit record; traces may be sampled, expired or unavailable. Do not put large source files or raw prompts into the event ledger; store protected artifacts and reference them.

## 2. Correlation identifiers

Propagate stable identifiers across service boundaries:

| Attribute | Purpose |
|---|---|
| run_id | Entire goal/run execution |
| goal_id | Parent objective |
| task_id / parent_task_id | Task graph and causal parent |
| agent_id / worker_id | Agent and runtime identity |
| intent_id / intent_version | Mutation authority |
| model_id / model_revision | Exact inference backend and model |
| prompt_digest / config_digest | Content/version reference without exposing raw prompt |
| tool_call_id / tool_name | Tool invocation |
| retrieval_ids / source_hashes | Provenance of retrieved context |
| repo_base_sha / repo_head_sha | Candidate code state |
| artifact_hashes | Patch, logs and evaluator artifacts |
| budget_id / usage_receipt_id | Resource consumption |
| evaluator_id / evaluator_version | Independent acceptance result |

Use parent span IDs for coordinator-to-worker delegation. Preserve causal edges even when work is asynchronous or resumes after a process restart.

## 3. Span/event taxonomy

Use OpenTelemetry as the transport and trace backend interface. Define versioned factory events for:
- goal proposal, validation, acceptance and cancellation;
- task decomposition, plan review and scheduler admission;
- ChangeIntent admission, denial, amendment and lease renewal;
- repository retrieval and context-pack assembly;
- model inference and generation;
- tool execution and external retrieval;
- worker delegation, wait, timeout, cancellation and recovery;
- test, adversarial review and independent evaluation;
- integration, merge, rollback and quarantine;
- skill/harness proposal, promotion and rejection;
- policy denial, approval, budget stop and global halt.

The OpenTelemetry GenAI semantic conventions for agent/framework spans are useful for consistent vocabulary. The referenced agent conventions are marked Development in the source checked for this design. Pin the exact semantic-convention version and maintain our own versioned event schema until upstream conventions are stable enough for the required fields.

## 4. Privacy and data minimization

Do not export raw prompts, completions, repository contents, wallet details, credentials or full tool payloads by default. Record digests, sizes, safe metadata and content-addressed artifact references. Protected raw artifacts require access controls, retention limits and secret scanning.

A prompt digest proves identity of a stored prompt, not that the prompt was safe or true. Retrieval provenance must identify the exact source version and byte range. Tool output should be preserved as an artifact when replay or audit requires it, with secrets removed or encrypted.

## 5. Replay levels

Label replay precisely:

| Replay mode | What it reproduces | Guarantee |
|---|---|---|
| Decision replay | Scheduler, admission and policy decisions from captured inputs and rule versions | Deterministic when the same inputs and policy versions are supplied |
| Tool/environment replay | Recorded tool results, clocks, random inputs, repository state and network fixtures | Reproduces captured environmental outcomes |
| Recorded-model-response replay | Previously recorded model responses are fed back into the workflow | Deterministic from the recorded response fixture |
| Model re-execution | The same prompt is sent to a model again | Not assumed deterministic; model serving, sampling, kernels or provider behavior may differ |

For a useful coding-task replay, pin repository SHA, container image, dependency lock, model/runtime metadata, tool outputs, clocks/randomness where controllable, prompt/config digests and exact tests. Never call a rerun an exact replay if the model response or external environment was regenerated.

## 6. Fault injection

Replay and test failure handling for:
- worker/container crash;
- coordinator restart;
- duplicate or delayed event;
- expired lease and stale fencing token;
- missing artifact or hash mismatch;
- model endpoint timeout or malformed response;
- tool timeout, partial output or provider outage;
- evaluator failure;
- integration conflict and rollback;
- context compaction with missing references;
- budget exhaustion and external halt.

The expected outcome is explicit recovery, quarantine, replan or rejection. Silent success is a test failure.

## 7. Operational metrics

Track queue delay, time-to-first-token, inter-token latency, model service time, tool wait, test time, reviewer time, integration time, retry count, cache hit/miss, token usage, GPU/HBM pressure and cost. Connect those metrics to accepted task outcomes rather than reporting agent activity as useful work.

For every benchmark receipt, include trace and artifact references so an evaluator can reconstruct why a task was counted as accepted.