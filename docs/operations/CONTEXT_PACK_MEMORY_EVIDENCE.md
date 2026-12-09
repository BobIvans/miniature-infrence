# Context Pack — Memory Evidence Integration

**Status:** Implemented in branch; pending tests and review.  
**Authority:** Existing `ContextPackBuilder`, `MemoryArchive`, `EventStore` and accounting contracts.  
**Retrieval:** Deterministic lexical search; no LLM call or new token ledger.

## Purpose

Add source-linked memory evidence to an existing task's ContextPack only when the caller explicitly requests it. This gives a coding/research worker the relevant prior decision or source passage without forwarding a full chat history.

## API

```python
from inference_factory.context.context_pack_builder import ContextPackBuilder, PackRequest
from inference_factory.memory.archive import MemoryArchive
from inference_factory.ledger.store import EventStore

store = EventStore("data/miniature.sqlite3")
memory = MemoryArchive(store)

builder = ContextPackBuilder(
    provider=repo_intel_provider,
    memory_archive=memory,
)

request = PackRequest(
    request_id="req-001",
    task_id="task-001",
    repo_sha="abc1234abcd",
    owned_paths=("src/inference_factory/context/context_pack_builder.py",),
    include_memory=True,
    memory_query="previous decisions on context capsules and backend usage",
    memory_project_id="miniature",
    memory_source_kinds=("chat_export", "telegram_export", "note"),
    memory_limit=5,
    budget_bytes=16_000,
)

pack = builder.build(request, now=1_700_000_000)
```

When `include_memory=False` (the default), memory is not queried or added. A memory query without explicit opt-in is rejected. If memory is requested but no archive is configured, the pack records that the source is unavailable rather than fabricating data.

## Retrieval behaviour

- Search uses the existing bounded lexical MemoryArchive index.
- Project and source-kind filters apply before context assembly.
- Each hit is verified against the complete immutable artifact using its SHA-256.
- Relevant paragraphs are selected by deterministic lexical overlap rather than taking the beginning of a long conversation.
- Each excerpt has a 1,200 UTF-8 byte limit. The enclosing ContextPack applies its own global byte budget and can drop lower-relevance blocks.
- Every block records source ID, artifact ID, URI, source kind/title, language/tags, content hash and retrieval mode.
- Block provenance records the current repo SHA, exact source hash, lexical index version, local-memory status, unknown freshness and normalized relevance.
- A tampered/missing artifact fails context assembly closed; it is not silently replaced by the indexed excerpt.

## Token accounting and optimization target

This adds **no accounting subsystem and no estimated token counter**.

Existing backend usage fields remain canonical, including:
- `cached_input_tokens`
- `uncached_prefill_tokens`
- `output_tokens`
- `accepted_draft_tokens`
- `rejected_draft_tokens`

Existing `accounting.counters.from_usage(UsageReport)` remains the exact source for usage values. If the backend does not report a field, it remains unavailable; characters or bytes must not be converted into invented tokens.

Context byte budgets constrain serialization size, not actual provider token count. Stable-prefix reuse claims still require exact prefix identity and backend-reported cache-hit evidence. The optimization target remains **cost per successfully completed and independently verified task**, not minimum prompt size.

## Explicit non-features

- No automatic memory inclusion into every worker prompt.
- No whole-archive dumps.
- No semantic embedding search, LLM summarization, query expansion or model-generated memory.
- No cross-provider quota sharing or API calls.
- No new accounting table, token ledger, usage estimate or competing task state.
- No change to accepted-task accounting or evaluator gates.
