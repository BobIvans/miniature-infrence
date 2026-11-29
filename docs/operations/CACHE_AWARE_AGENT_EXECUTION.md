# Cache-Aware Agent Execution and Context Economics

Status: design contract for the inference gateway, task scheduler and worker harness.

## 1. Optimize end-to-end accepted-task cost

The shortest prompt is not necessarily the cheapest successful task. A context intervention may save prompt tokens but destroy prefix reuse, increase uncached prefill or make the agent issue more tool/model calls.

Measure total cost and quality at the task level. Keep four things distinct:
- logical context size;
- input tokens actually billed/processed, split into cached and uncached;
- GPU KV-cache residency, reuse, eviction and recomputation;
- total inference/tool turns and accepted-task result.

Provider prompt-cache accounting is not the same thing as vLLM KV-cache residency. Do not merge them into one metric.

## 2. Stable prefix, dynamic suffix

When exact-prefix caching is supported, structure requests as:

~~~text
STABLE PREFIX (versioned)
  immutable policy reference
  role contract
  stable tool/capability catalogue
  protocol/schema versions
  static repository operating rules

DYNAMIC SUFFIX (per session/turn)
  goal and task
  current ChangeIntent and budget receipt
  relevant graph/source context
  recent tool results and active execution tail
~~~

Keep the stable prefix byte-identical across calls whenever policy and tool schemas have not changed. Put task-specific material after it. Do not reorder or regenerate the large common prefix on every turn.

Policy remains authoritative outside the prompt. A stable prefix is a caching optimization, not a safety boundary.

## 3. Prefix-aware session scheduling

The scheduler should know session identity, replica affinity, prefix/cache identity, active KV residency, estimated next-token demand and priority. Prefer the replica that already holds the correct prefix if the benefit exceeds queue delay or transfer cost.

Do not force affinity when it causes starvation or overload. Keep fairness and reserved capacity for coordinator/evaluator traffic. Cache affinity must respect tenant and security boundaries; no cross-tenant reuse without explicit policy and isolation.

Candidate research pattern: CacheWise studies prefix-aware scheduling and reuse-aware KV eviction for long-lived coding-agent sessions. It is a research reference, not a pinned production dependency. Reproduce its concepts using our vLLM workload traces before implementing a custom cache policy.

## 4. Progressive tool discovery

A large tool catalogue can add substantial prompt overhead. Do not expose every detailed schema to every agent on every turn.

Use:
1. a compact, stable capability index with tool names, descriptions, scopes and schema hashes;
2. deterministic filtering by task role and permissions;
3. retrieval of the complete schema only for tools that the current task can use;
4. strict versioning and stable ordering for common tool schemas.

However, if the full catalogue is already an efficiently cached stable prefix, it may be cheaper than constantly changing a compressed catalogue. Compare total cached/uncached cost, not nominal schema tokens alone.

## 5. Asynchronous progressive compaction

Treat context compaction as background maintenance, not a blocking emergency prompt rewrite.

A candidate APEC-like workflow:
- identify completed trajectory segments while preserving the active tail;
- generate a fine-grained summary with exact artifact/source references;
- verify coverage, preservation and faithfulness;
- append a versioned summary segment to a stable compacted prefix;
- retain the authoritative goal, intent, budget, approvals and constraints outside compacted memory.

Do not compact while an unresolved decision, failure, active patch or required evidence is only present in the soon-to-be-discarded segment. If summary verification fails, retain original artifacts and do not promote the summary.

## 6. Cache- and compaction-aware evaluation

Compare at least:
- no compaction;
- synchronous whole-history compaction;
- asynchronous progressive compaction;
- prefix-affinity on/off;
- stable/full tool catalogue versus progressive tool discovery.

Use persistent repository-evolution tasks with repeated context growth. Record accepted-task quality, total cost, time, cached/uncached input, output, prefill, KV reuse/evictions, queue time, compaction delay and model/tool-call count.

The CompactionBench/APEC paper reports results on a large Copilot trace and an experimental mechanism. Its numerical gains do not automatically transfer to our model, serving engine or prompt-cache semantics.

## 7. Initial low-token operating rules

- Keep role/system/tool schemas versioned and stable.
- Pass immutable artifact references instead of large repeated transcripts.
- Retrieve exact code spans from the canonical repository graph.
- Avoid re-embedding or resummarizing identical source blobs.
- Use deterministic scripts for extraction, formatting, static checks and schema validation.
- Ask a model only for decisions that actually require reasoning.
- Reserve a small, explicit budget for context refresh and independent evaluation.
- Promote a compression policy only when it reduces cost per accepted task, not merely prompt length.

## 8. Required dashboard

Show input, cached input, uncached prefill, output, code-output, model-call count, tool-call count, KV reuse/eviction/recompute, context size, compaction events/stalls, active decode concurrency, session affinity, time-to-accepted-result and cost per accepted task.