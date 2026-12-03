"""Loop architecture audit (ADDENDUM V2 §5) for the standard fixed checkpoint.

Audits an INJECTABLE checkpoint config (inline dict or local JSON path — never
fetched from HF) against the documented standard loop profile: 24 physical
layers, 12-layer middle core repeated 3x, 48 total layer visits, prelude ->
pass1 -> pass2 -> pass3 -> coda order, inter-pass message bank, per-pass KV
and convolution state, no cross-session state contamination.

Checkpoint-dependent sections report UNAVAILABLE offline; runtime-dependent
parity hooks report UNVERIFIED until the owner supplies the pinned Seekr
runtime source (engine build 391877c0f3). The hard guard
``evaluate_optimization_proposal`` rejects any loop-pass reduction or
pass-cache sharing proposal for the standard fixed checkpoint unless it names
a separately identified variable-loop checkpoint plus an independent
qualification record.

CLI: ``python -m inference_factory.inference.loop_audit <config.json>``
prints the report JSON and exits 2 on any FAILED structural check.
"""

from inference_factory.inference.loop_audit.audit import (
    PINNED_DSPARK_NUM_SPECULATIVE_TOKENS,
    PINNED_ENGINE_COMMIT,
    STANDARD_CODA_LAYERS,
    STANDARD_CORE_END,
    STANDARD_CORE_LAYERS,
    STANDARD_CORE_START,
    STANDARD_LOOP_PASSES,
    STANDARD_PASS_ORDER,
    STANDARD_PHYSICAL_LAYERS,
    STANDARD_PRELUDE_LAYERS,
    STANDARD_TOTAL_LAYER_VISITS,
    CONFIG_SOURCE_NONE,
    GuardDecision,
    LoopArchitectureAudit,
    LoopAuditConfigError,
    evaluate_optimization_proposal,
    expected_layer_visit_ids,
    load_loop_config,
)
from inference_factory.inference.loop_audit.report import (
    CHECK_STATUSES,
    DISCLAIMER_LABEL,
    REPORT_SCHEMA_VERSION,
    SECTIONS,
    Check,
    CheckStatus,
    LoopAuditReport,
)

__all__ = [
    "CONFIG_SOURCE_NONE",
    "CHECK_STATUSES",
    "Check",
    "CheckStatus",
    "DISCLAIMER_LABEL",
    "GuardDecision",
    "LoopArchitectureAudit",
    "LoopAuditConfigError",
    "LoopAuditReport",
    "PINNED_DSPARK_NUM_SPECULATIVE_TOKENS",
    "PINNED_ENGINE_COMMIT",
    "REPORT_SCHEMA_VERSION",
    "SECTIONS",
    "STANDARD_CODA_LAYERS",
    "STANDARD_CORE_END",
    "STANDARD_CORE_LAYERS",
    "STANDARD_CORE_START",
    "STANDARD_LOOP_PASSES",
    "STANDARD_PASS_ORDER",
    "STANDARD_PHYSICAL_LAYERS",
    "STANDARD_PRELUDE_LAYERS",
    "STANDARD_TOTAL_LAYER_VISITS",
    "evaluate_optimization_proposal",
    "expected_layer_visit_ids",
    "load_loop_config",
]
