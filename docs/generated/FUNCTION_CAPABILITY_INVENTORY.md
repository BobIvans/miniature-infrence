# Function Capability Inventory — ADDENDUM V2 deliverables §9.1, §9.2, §9.10

**Label: SIMULATED inventory — static analysis only, never runtime/MI300X evidence.**

| Field | Value |
|---|---|
| Repository SHA (pinned) | `5f0eea82ffe36c6e2ab0b8db37fdb217fb4c690c` |
| Catalog identity | `fnidx-bb95e910be7192f28973c9b294e1c83b` |
| Analysis basis | `local_ast_fallback` (canonical Studious Pancake parser package not importable in this environment) |
| Function cards | 963 |
| Coverage gaps | 0 |
| Dynamic dispatch unresolved (UNKNOWN) | 14 |

This artifact is a **derived navigation layer** over the canonical Studious
Pancake repository intelligence — it is NOT a second repository graph. Import
closures, snapshots and SCC grouping remain the canonical subsystem's
authority; this catalog adds per-function capability metadata (signatures,
static call sites, reverse-call references with confidence, side-effect
markers, related tests, ownership, evidence status).

## Coverage summary (deliverable §9.2)

- Python: fully carded at the pinned SHA (963 symbols; the builder is
  stdlib-AST based and deterministic — same SHA + inputs → identical `index_id`).
- **Non-Python languages: NOT covered.** The parser stays Python-only until the
  canonical parser abstraction is extended (V2 §2). This repository currently
  contains no C++/HIP/Triton sources, so there are no gap entries today; when
  the pinned Seekr ROCm runtime sources are consumed, every non-Python path
  MUST appear as an explicit `UNSUPPORTED_LANGUAGE` coverage gap — never a
  silent omission, and no complete-inventory claims while any language or
  source path remains unparsed.
- No callers or runtime bindings are invented: unresolved dynamic dispatch is
  recorded `dynamic_dispatch_unknown` and downstream routing treats those
  symbols as BUILD/adapter-required.

## Classification (deliverable §9.10)

Evidence semantics: `reusable` requires **runtime-verified** evidence
(independent evaluation) — static analysis alone never qualifies REUSE;
`needs_adaptation` marks existing symbols usable only after adaptation +
independent validation; `must_implement` marks symbols whose unresolved
dynamics and missing related tests make reuse unsafe.

| Bucket | Count |
|---|---|
| reusable | 0 |
| needs_adaptation | 963 |
| unbound | 0 |
| must_implement | 9 |

### Reusable (evidence: runtime_verified)

*(none — no symbol has runtime-verified evidence yet; promotion happens via FunctionReuseRegistry with an independent PASS receipt)*

### Needs adaptation (evidence: static/unvalidated)

| `CommittedOutputLedger` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CommittedOutputLedger.__init__` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CommittedOutputLedger.credit_attempt` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CommittedOutputLedger.has_credit` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CommittedOutputLedger.totals` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CreditRecord` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CreditRecord._check_label` | `src/inference_factory/accounting/committed_ledger.py` | unassigned | unvalidated |
| `CounterSet` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `CounterSet._guards` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `CounterSet.as_labelled` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `CounterSet.committed_output` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `cache_read_tps` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `committed_hourly_output` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `from_usage` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| `merge_totals` | `src/inference_factory/accounting/counters.py` | unassigned | unvalidated |
| *(+948 more — see JSON artifact)* | | | |

### Unbound (no runtime composition surface)

*(none — every carded symbol currently participates via module_api)*

### Must implement (unresolved dynamics, no related tests)

| `BudgetEnvelope.covers` | `src/inference_factory/contracts/budget.py` | unassigned | unvalidated |
| `CardBuilder._card_for` | `src/inference_factory/functions/builder.py` | unassigned | unvalidated |
| `CardBuilder._symbols_of` | `src/inference_factory/functions/builder.py` | unassigned | unvalidated |
| `InferenceAdmissionScheduler._feed_breaker` | `src/inference_factory/inference/admission/scheduler.py` | unassigned | unvalidated |
| `ProfileManifest._check_statuses` | `src/inference_factory/inference/profiles/model.py` | unassigned | unvalidated |
| `StudiousPancakeProvider._map_entries` | `src/inference_factory/repo_intel/studious_pancake.py` | unassigned | unvalidated |
| `StudiousPancakeProvider._query_external` | `src/inference_factory/repo_intel/studious_pancake.py` | unassigned | unvalidated |
| `test_from_usage_maps_exact_values` | `tests/test_counters.py` | unassigned | unvalidated |
| `test_missing_usage_is_unavailable_never_estimated` | `tests/test_counters.py` | unassigned | unvalidated |

## Related artifacts and owners

- JSON artifact (authoritative, hash-bound): `docs/generated/FUNCTION_CAPABILITY_INVENTORY.json`
- Router/registry consumers: `src/inference_factory/functions/router.py` (REUSE→ADAPT→BUILD),
  `src/inference_factory/functions/registry.py` (promotion gate),
  `src/inference_factory/functions/builder.py` (card generation).
- PR #719 (BobIvans/studious-pancake) introduces the navigation-layer
  FUNCTION_PROBLEM_TOOL_INDEX; its cross-reference lives in
  `docs/integrations/FUNCTION_PROBLEM_TOOL_INDEX_CROSSREF.md` (Piece V2-2).

## Regeneration / rollback

```bash
infctl functions build --repo-sha <exact-sha> --out docs/generated/FUNCTION_CAPABILITY_INVENTORY.json
```

Repeat runs at the same SHA are byte-identical. Rollback: `git revert` of the
inventory commit; no schema migrations involved.
