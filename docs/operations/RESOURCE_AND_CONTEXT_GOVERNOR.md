# Resource and Context Governor

Status: design contract for a bounded, single- or multi-GPU coding-agent factory.

## 1. Budget hierarchy

Every run receives a root budget. Child work cannot exceed it.

~~~text
ROOT GOAL BUDGET
  |-- EPIC RESERVATION
  |     |-- TASK RESERVATION
  |     |     |-- AGENT ALLOCATION
  |     |     |     |-- MODEL CALL LIMIT
  |     |     |     |-- TOOL / SANDBOX LIMIT
  |     |     |     |-- GPU / WALL-TIME LIMIT
  |     |     |-- EVALUATION RESERVE
  |     |     |-- INTEGRATION RESERVE
  |     |     |-- RECOVERY RESERVE
~~~

Track separate units:
- input tokens;
- cached/reused input tokens;
- generated output tokens;
- reasoning tokens where exposed;
- committed code-output tokens;
- model inference time and GPU time;
- task queue/wait time and tool/runtime time;
- external API, cloud and storage spend;
- number and type of tool calls;
- accepted tasks, patches and regressions.

Provider pricing is versioned configuration. If an endpoint does not expose a reliable usage/cost value, record it as unknown or unpriced rather than zero.

## 2. Admission and allocation

The governor reserves capacity for independent evaluation, protected integration and recovery before allocating the implementation pool. It checks budget and capacity before dispatch and before each paid or high-cost operation.

A budget contract includes:
- root and parent IDs;
- maximum and reserved amounts by resource;
- current committed and reserved usage;
- priority and deadline;
- permitted model/runtime/tool classes;
- reallocation policy;
- stop threshold and expiry.

Reallocation may move unused reservations from idle or lower-priority tasks to blocked high-priority work, provided the donor retains its protected minimum and the root total is unchanged. Every transfer is an append-only event.

Do not let an agent unlock more budget solely by saying that its confidence is low or its result is nearly complete. Use measured task progress, evaluator findings, priority policy and marginal accepted-task yield. If the marginal gain cannot be estimated, preserve the reserve rather than allowing unlimited spend.

## 3. Admission control for one GPU

Distinguish:
- session concurrency: all admitted tasks, including workers waiting on tools;
- active decode concurrency: streams currently generating;
- queued decode concurrency: sessions waiting for model compute;
- tool/test concurrency: CPU, filesystem, network or build activity;
- memory concurrency: active contexts competing for KV capacity.

The inference gateway should expose queue depth, per-role priority, context class, estimated decode demand and cache identity to the scheduler. Admission must be based on measured engine capacity and KV memory, not a guessed number of agents.

Use priority classes such as interactive control, implementation, review and batch extraction. Reserve decode and context capacity for critical coordinator/evaluator tasks so implementation workers cannot starve the verification path. Apply fair scheduling within a class and bounded wait to avoid indefinite starvation.

A higher worker count may increase task coverage but can reduce per-agent decode rate, cause KV eviction, increase context duplication and overwhelm integration. Compare worker counts using accepted output per dollar and per hour.

## 4. Context classes and retrieval

Do not send every worker a full repository dump or grant every task the model's maximum context window.

Retrieve in this order:
1. task and goal contract;
2. current ChangeIntent and protected constraints;
3. exact source ranges and relevant graph neighbors;
4. dependency/test impact and recent relevant deltas;
5. only then broader documentation or repository context.

Assign context classes based on task evidence, for example small bounded extraction, normal implementation, large architecture analysis or long-context research. A task must justify a larger class through measured correctness improvement.

Prefer content-addressed references to large files, logs, traces and patches. Workers retrieve only exact ranges they need. The same canonical source should not be repeatedly copied into multiple agent prompts when a stable artifact ID can be passed.

## 5. Compaction without policy loss

Compaction is allowed for conversational working memory, not for authority or policy.

Keep outside the compactable context:
- system safety policy and tool permissions;
- current goal/task state and budget;
- ChangeIntent version, base SHA and admitted scope;
- outstanding approvals and action restrictions;
- evaluator/test ownership and hidden-test boundaries;
- unresolved critical facts and rollback conditions.

A compacted summary contains source/artifact references, hashes, task status, decisions, dependencies, open questions and expiry. It must not silently upgrade an agent assertion into a verified fact or drop a restriction because the restriction has not yet been exercised.

At every tool/action boundary, the adapter re-checks protected policy from the authoritative store. If retrieval fails or a required constraint cannot be reconstructed, downgrade to read-only or block the action. The model's summary is never the authority.

## 6. Context-drift signals

Monitor for:
- repeated re-reading or repeated tool calls with no new evidence;
- growing contradiction between task intent and current plan;
- unacknowledged failing tests or blockers;
- scope expansion without an intent amendment;
- repeated context compaction with missing references;
- rising cost and latency without measurable progress;
- a stated blocker followed by an incompatible action.

These signals trigger a checkpoint, context refresh, reviewer intervention or task replan. They do not replace hard capability checks or deterministic policy enforcement.

## 7. Budget stop and recovery

When a hard limit is reached:
1. stop creating new tasks and child coordinators;
2. stop new paid inference/tool calls for the affected budget scope;
3. allow only bounded cleanup and evidence persistence;
4. record partial state, branch/worktree and immutable artifact IDs;
5. release or quarantine leases safely;
6. report whether the task can resume, needs replan or is rejected.

Do not silently reset a budget on retry. A retry receives a new reservation linked to the prior attempt and its failure evidence.

## 8. Resource-efficiency scorecard

The minimum dashboard shows:
- output TPS, code-output TPS, cached-input TPS and prefill TPS separately;
- input/output tokens and cost by task, worker, role and model;
- active/admitted sessions, queue depth and decode duty cycle;
- GPU utilization, HBM/KV use, host memory and transfer traffic;
- token and GPU seconds per accepted task/patch;
- first-pass acceptance, rework, retry and rejection;
- quality-qualified work/hour and cost per accepted result.

A claimed aggregate token pool, such as a 300M-token allowance, is a planning input. It is not one context window, guaranteed output volume, a concurrency guarantee or proof that using every token improves results.