"""Loop architecture audit for the standard fixed checkpoint (ADDENDUM V2 §5).

The audit inspects an INJECTABLE checkpoint config (an inline dict or a local
JSON path). It NEVER fetches a config from Hugging Face or any network
endpoint: with no config supplied every checkpoint-dependent section reports
UNAVAILABLE, and with an unpinned runtime source the runtime-dependent parity
hooks report UNVERIFIED — never VERIFIED.

Standard fixed-checkpoint structural facts audited here (documented in
docs/roadmap/INKLING_2_MINI_MI300X_EXECUTION_PLAN.md and
docs/roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md):
24 physical layers, the middle 12-layer core repeated 3x = 48 total layer
visits, prelude -> pass1 -> pass2 -> pass3 -> coda execution order, an
inter-pass message bank, per-pass KV and convolution state, and no
cross-session state contamination.

HARD GUARD: any optimization proposal that reduces loop passes or shares pass
caches for the standard fixed checkpoint is REJECTED unless the proposal names
a separately identified variable-loop checkpoint AND an independent
qualification record.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.inference.kv.accounting import KvProfileParams, kv_bytes_per_token
from inference_factory.inference.loop_audit.report import Check, LoopAuditReport
from inference_factory.inference.profiles.registry import get_profile

# --- standard fixed-checkpoint profile (documented repo facts) --------------
STANDARD_PHYSICAL_LAYERS = 24
STANDARD_CORE_START = 6
STANDARD_CORE_END = 18  # exclusive: physical layers 6..17 form the middle core
STANDARD_CORE_LAYERS = 12
STANDARD_LOOP_PASSES = 3
STANDARD_PRELUDE_LAYERS = 6   # physical layers 0..5
STANDARD_CODA_LAYERS = 6      # physical layers 18..23
STANDARD_TOTAL_LAYER_VISITS = 48
STANDARD_PASS_ORDER = ("prelude", "pass_1", "pass_2", "pass_3", "coda")
STANDARD_NUM_EXPERTS = 128    # documented routed-expert facts (roadmap prose)
STANDARD_EXPERTS_PER_TOPK = 8

# Pinned DSpark draft depth comes from the profile registry, not a literal.
_SEEKR = get_profile("seekr_fp8_rocm_v1")
PINNED_DSPARK_NUM_SPECULATIVE_TOKENS = int(_SEEKR.dspark.config_json["num_speculative_tokens"])  # type: ignore[index]
PINNED_ENGINE_COMMIT = str(_SEEKR.engine.commit)

CONFIG_SOURCE_NONE = "none"

_UPSTREAM_CONCEPT_LABEL = (
    "adapted upstream test concept (structural mock-level hook, not "
    "production-checkpoint correctness evidence)"
)


class LoopAuditConfigError(ValueError):
    """Raised when an injectable config source cannot be loaded/parsed."""


def expected_layer_visit_ids() -> list[int]:
    """The standard pass->layer visit sequence.

    prelude visits layers 0..5 once, each of the three passes visits the
    12-layer core 6..17, coda visits layers 18..23 once: 48 visits total.
    """
    core = list(range(STANDARD_CORE_START, STANDARD_CORE_END))
    return (
        list(range(STANDARD_PRELUDE_LAYERS))
        + core * STANDARD_LOOP_PASSES
        + list(range(STANDARD_CORE_END, STANDARD_PHYSICAL_LAYERS))
    )


class GuardDecision(VersionedModel):
    """Verdict of the loop-preservation hard guard on one proposal."""

    allowed: bool
    reasons: tuple[str, ...] = ()
    required_evidence: tuple[str, ...] = ()
    proposal_keys: tuple[str, ...] = ()


_PASS_REDUCTION_KEYS = (
    "num_loop_passes",
    "target_num_loop_passes",
    "loop_passes",
    "num_layer_visits",
    "target_num_layer_visits",
    "layer_visits",
)
_PASS_CACHE_SHARE_KEYS = (
    "share_pass_caches",
    "pass_cache_sharing",
    "shared_pass_kv",
    "cross_pass_kv_sharing",
)


def evaluate_optimization_proposal(proposal: dict) -> GuardDecision:
    """HARD GUARD (V2 §5): pass reduction / pass-cache sharing fail closed.

    A proposal that reduces loop passes (or total layer visits) or shares pass
    caches/KV across passes for the standard fixed checkpoint is REJECTED
    unless it names a separately identified variable-loop checkpoint AND an
    independent qualification record for that checkpoint.
    """
    keys = tuple(sorted(str(k) for k in proposal))
    reasons: list[str] = []
    guarded = False

    if proposal.get("reduces_loop_passes") is True:
        guarded = True
        reasons.append(
            "proposal declares loop-pass reduction for the standard fixed checkpoint"
        )
    for key in _PASS_REDUCTION_KEYS:
        value = proposal.get(key)
        if isinstance(value, int) and not isinstance(value, bool) and (
            key.endswith("passes") and value < STANDARD_LOOP_PASSES
            or key.endswith("visits") and value < STANDARD_TOTAL_LAYER_VISITS
        ):
            guarded = True
            reasons.append(
                f"proposal reduces the loop ({key}={value}; standard is "
                f"{STANDARD_LOOP_PASSES} passes / {STANDARD_TOTAL_LAYER_VISITS} layer visits)"
            )
    for key in _PASS_CACHE_SHARE_KEYS:
        if bool(proposal.get(key)):
            guarded = True
            reasons.append(
                "proposal shares pass caches/KV across passes for the standard "
                "fixed checkpoint"
            )

    if not guarded:
        return GuardDecision(allowed=True, reasons=(), proposal_keys=keys)

    var_checkpoint = proposal.get("variable_loop_checkpoint")
    qual_record = proposal.get("qualification_record")
    if (
        isinstance(var_checkpoint, str) and var_checkpoint.strip()
        and isinstance(qual_record, str) and qual_record.strip()
    ):
        reasons.append(
            "allowed ONLY because the proposal names a separately identified "
            "variable-loop checkpoint and an independent qualification record"
        )
        return GuardDecision(
            allowed=True,
            reasons=tuple(reasons),
            proposal_keys=keys,
        )
    reasons.append(
        "REJECTED: the standard fixed checkpoint keeps 3 passes and per-pass "
        "caches; a guarded change requires a named variable-loop checkpoint and "
        "an independent quality qualification record"
    )
    return GuardDecision(
        allowed=False,
        reasons=tuple(reasons),
        required_evidence=("variable_loop_checkpoint", "qualification_record"),
        proposal_keys=keys,
    )


def load_loop_config(source: str | Path | dict) -> tuple[dict, str]:
    """Load an injectable config (inline dict or local JSON path).

    No network access exists on this path by construction: a dict is used
    as-is, a string/Path is read from the local filesystem only.
    """
    if isinstance(source, dict):
        return source, "inline-dict"
    path = Path(source)
    if not path.is_file():
        raise LoopAuditConfigError(f"config file not found: {path}")
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LoopAuditConfigError(f"config is not valid JSON: {path}: {exc}") from exc
    if not isinstance(loaded, dict):
        raise LoopAuditConfigError(f"config must be a JSON object: {path}")
    return loaded, str(path)


class LoopArchitectureAudit:
    """Structural audit of a looped-model checkpoint config (V2 §5)."""

    def run(
        self,
        config: str | Path | dict | None = None,
        *,
        runtime_source: str | None = None,
        config_source: str | None = None,
        now: Callable[[], int] | None = None,
    ) -> LoopAuditReport:
        """Run the audit against an injectable config.

        ``runtime_source`` is an optional local reference to model/runtime
        source. It can only ever raise a checkpoint-dependent check to
        UNVERIFIED — the pinned Seekr build (391877c0f3) stays UNVERIFIED
        until the owner supplies the pinned runtime source.
        """
        if config is None:
            loaded: dict | None = None
            source_label = config_source or CONFIG_SOURCE_NONE
        else:
            loaded, source_label = load_loop_config(config)
            if config_source:
                source_label = config_source
        model_type = (loaded or {}).get("model_type")
        checks = (
            self._structural_checks(loaded)
            + self._parity_checks(loaded, runtime_source)
            + self._cache_accounting_checks(loaded, runtime_source)
        )
        return LoopAuditReport(
            config_source=source_label,
            model_type=model_type if isinstance(model_type, str) else None,
            checks=checks,
            generated_at_unix=now() if now else None,
        )

    # ------------------------------------------------------------ helpers
    @staticmethod
    def _check(
        check_id: str,
        section: str,
        status: str,
        expected: str,
        observed: str,
        *,
        evidence: dict | None = None,
        note: str = "",
    ) -> Check:
        return Check(
            check_id=check_id,
            section=section,
            status=status,
            expected=expected,
            observed=observed,
            evidence=evidence or {},
            note=note,
        )

    # ---------------------------------------------------------- structural
    def _structural_checks(self, cfg: dict | None) -> tuple[Check, ...]:
        section = "structural"
        if cfg is None:
            return (
                self._check(
                    "structural.absent_config",
                    section,
                    "UNAVAILABLE",
                    "an injectable checkpoint config (dict or local JSON path)",
                    "no config supplied; the audit never fetches one from HF or "
                    "any network endpoint",
                    note="all checkpoint-dependent sections report UNAVAILABLE offline",
                ),
            )

        checks: list[Check] = []
        model_type = cfg.get("model_type")
        architectures = cfg.get("architectures")
        if model_type is None and architectures is None:
            checks.append(self._check(
                "structural.model_type", section, "UNAVAILABLE",
                "non-empty model_type and architectures",
                "neither model_type nor architectures present in config",
            ))
        elif not (isinstance(model_type, str) and model_type.strip()) or not (
            isinstance(architectures, (list, tuple)) and len(architectures) > 0
            and all(isinstance(a, str) and a.strip() for a in architectures)
        ):
            checks.append(self._check(
                "structural.model_type", section, "FAILED",
                "non-empty model_type and architectures",
                f"model_type={model_type!r} architectures={architectures!r}",
            ))
        else:
            checks.append(self._check(
                "structural.model_type", section, "VERIFIED",
                "non-empty model_type and architectures",
                f"model_type={model_type!r} architectures={tuple(architectures)!r}",
                evidence={"observed_model_type": model_type,
                          "observed_architectures": tuple(architectures)},
            ))

        loop_cfg = cfg.get("loop_config")
        if not isinstance(loop_cfg, dict):
            checks.append(self._check(
                "structural.loop_config_present", section,
                "UNAVAILABLE" if loop_cfg is None else "FAILED",
                "a loop_config object declaring the looped architecture",
                f"loop_config={loop_cfg!r}",
            ))
            return tuple(checks)

        checks.append(self._check(
            "structural.loop_config_present", section, "VERIFIED",
            "a loop_config object declaring the looped architecture",
            "loop_config present",
            evidence={"loop_config_keys": tuple(sorted(loop_cfg.keys()))},
        ))

        def loop_int(key: str) -> int | None:
            value = loop_cfg.get(key)
            return value if isinstance(value, int) and not isinstance(value, bool) else None

        num_hidden_layers = cfg.get("num_hidden_layers")
        if not isinstance(num_hidden_layers, int) or isinstance(num_hidden_layers, bool):
            checks.append(self._check(
                "structural.num_hidden_layers", section, "UNAVAILABLE",
                f"{STANDARD_PHYSICAL_LAYERS} physical layers",
                f"num_hidden_layers={num_hidden_layers!r} (absent or non-integer)",
            ))
        else:
            checks.append(self._check(
                "structural.num_hidden_layers", section,
                "VERIFIED" if num_hidden_layers == STANDARD_PHYSICAL_LAYERS else "FAILED",
                f"{STANDARD_PHYSICAL_LAYERS} physical layers",
                f"num_hidden_layers={num_hidden_layers}",
                evidence={"observed": num_hidden_layers,
                          "expected": STANDARD_PHYSICAL_LAYERS},
            ))

        core_start, core_end = loop_int("core_start"), loop_int("core_end")
        if core_start is None or core_end is None:
            checks.append(self._check(
                "structural.core_span", section, "UNAVAILABLE",
                f"core_end - core_start == {STANDARD_CORE_LAYERS} "
                f"(core layers {STANDARD_CORE_START}..{STANDARD_CORE_END - 1})",
                f"core_start={core_start!r} core_end={core_end!r}",
            ))
        else:
            span_ok = (
                core_end - core_start == STANDARD_CORE_LAYERS
                and 0 <= core_start < core_end
                and (not isinstance(num_hidden_layers, int) or core_end <= num_hidden_layers)
            )
            checks.append(self._check(
                "structural.core_span", section,
                "VERIFIED" if span_ok else "FAILED",
                f"core_end - core_start == {STANDARD_CORE_LAYERS} "
                f"(core layers {STANDARD_CORE_START}..{STANDARD_CORE_END - 1})",
                f"core_start={core_start} core_end={core_end} "
                f"(span={core_end - core_start})",
                evidence={"observed_span": core_end - core_start,
                          "expected_span": STANDARD_CORE_LAYERS},
            ))

        passes = loop_int("num_loop_passes")
        checks.append(self._check(
            "structural.num_loop_passes", section,
            "UNAVAILABLE" if passes is None
            else ("VERIFIED" if passes == STANDARD_LOOP_PASSES else "FAILED"),
            f"{STANDARD_LOOP_PASSES} loop passes (middle core repeated 3x)",
            f"num_loop_passes={passes!r}",
            evidence={"observed": passes, "expected": STANDARD_LOOP_PASSES},
        ))

        visits = loop_int("num_layer_visits")
        checks.append(self._check(
            "structural.num_layer_visits", section,
            "UNAVAILABLE" if visits is None
            else ("VERIFIED" if visits == STANDARD_TOTAL_LAYER_VISITS else "FAILED"),
            f"{STANDARD_TOTAL_LAYER_VISITS} total layer visits per token",
            f"num_layer_visits={visits!r}",
            evidence={"observed": visits, "expected": STANDARD_TOTAL_LAYER_VISITS},
        ))

        visit_ids = loop_cfg.get("layer_visit_ids")
        if not isinstance(visit_ids, list) or not all(
            isinstance(v, int) and not isinstance(v, bool) for v in visit_ids
        ):
            checks.append(self._check(
                "structural.pass_layer_mapping", section,
                "UNAVAILABLE" if visit_ids is None else "FAILED",
                f"layer_visit_ids equals the standard 48-visit sequence "
                f"(prelude 0..5, core 6..17 x{STANDARD_LOOP_PASSES}, coda 18..23)",
                f"layer_visit_ids={visit_ids!r} (absent or non-integer entries)",
            ))
        else:
            expected = expected_layer_visit_ids()
            mismatches = [
                {"index": i, "expected": exp, "observed": obs}
                for i, (exp, obs) in enumerate(zip(expected, visit_ids))
                if exp != obs
            ][:5]
            if len(visit_ids) != len(expected) or mismatches:
                checks.append(self._check(
                    "structural.pass_layer_mapping", section, "FAILED",
                    f"layer_visit_ids equals the standard {len(expected)}-visit "
                    "sequence (prelude 0..5, core 6..17 x3, coda 18..23)",
                    f"len(layer_visit_ids)={len(visit_ids)} with "
                    f"{len(mismatches)}+ value mismatches",
                    evidence={
                        "expected_visits": len(expected),
                        "observed_visits": len(visit_ids),
                        "first_mismatches": mismatches,
                    },
                ))
            else:
                checks.append(self._check(
                    "structural.pass_layer_mapping", section, "VERIFIED",
                    f"layer_visit_ids equals the standard {len(expected)}-visit "
                    "sequence (prelude 0..5, core 6..17 x3, coda 18..23)",
                    "layer_visit_ids matches the standard pass->layer mapping",
                    evidence={
                        "expected_visits": len(expected),
                        "observed_visits": len(visit_ids),
                    },
                ))

        order = loop_cfg.get("pass_execution_order")
        if order is None:
            checks.append(self._check(
                "structural.pass_order", section, "UNAVAILABLE",
                "prelude -> pass_1 -> pass_2 -> pass_3 -> coda",
                "pass_execution_order absent",
            ))
        else:
            observed_order = tuple(order) if isinstance(order, (list, tuple)) else None
            checks.append(self._check(
                "structural.pass_order", section,
                "VERIFIED" if observed_order == STANDARD_PASS_ORDER else "FAILED",
                "prelude -> pass_1 -> pass_2 -> pass_3 -> coda",
                f"pass_execution_order={order!r}",
                evidence={"observed": list(observed_order or []),
                          "expected": list(STANDARD_PASS_ORDER)},
            ))

        per_kv = loop_cfg.get("per_pass_kv_state")
        per_conv = loop_cfg.get("per_pass_conv_state")
        if per_kv is None and per_conv is None:
            checks.append(self._check(
                "structural.per_pass_state_isolation", section, "UNAVAILABLE",
                "each pass keeps its own KV and convolution state",
                "per_pass_kv_state and per_pass_conv_state absent",
            ))
        else:
            isolated = per_kv is True and per_conv is True
            checks.append(self._check(
                "structural.per_pass_state_isolation", section,
                "VERIFIED" if isolated else "FAILED",
                "each pass keeps its own KV and convolution state",
                f"per_pass_kv_state={per_kv!r} per_pass_conv_state={per_conv!r}",
                evidence={"per_pass_kv_state": per_kv, "per_pass_conv_state": per_conv},
            ))

        message_bank = loop_cfg.get("inter_pass_message_bank")
        checks.append(self._check(
            "structural.inter_pass_message_bank", section,
            "UNAVAILABLE" if message_bank is None
            else ("VERIFIED" if message_bank is True else "FAILED"),
            "an inter-pass message bank hands attention/residual state "
            "between passes",
            f"inter_pass_message_bank={message_bank!r}",
        ))

        cross_session = loop_cfg.get("cross_session_state_shared")
        checks.append(self._check(
            "structural.no_cross_session_state", section,
            "FAILED" if cross_session else "VERIFIED",
            "no cross-session state contamination (state is request/session "
            "scoped and never shared across sessions)",
            f"cross_session_state_shared={cross_session!r} "
            "(absent/false means no shared session state is declared)",
            evidence={"cross_session_state_shared": cross_session},
        ))
        return tuple(checks)

    # -------------------------------------------------------------- parity
    def _runtime_hook(
        self,
        check_id: str,
        expected: str,
        concept: str,
        runtime_source: str | None,
    ) -> Check:
        if runtime_source is None:
            return self._check(
                check_id, "parity", "UNAVAILABLE", expected,
                "no runtime/model source supplied; checkpoint-dependent check "
                "is UNAVAILABLE offline (the audit never fetches runtime "
                "source from the network)",
                evidence={"concept": concept, "concept_basis": _UPSTREAM_CONCEPT_LABEL},
            )
        return self._check(
            check_id, "parity", "UNVERIFIED", expected,
            f"runtime source supplied ({runtime_source}) but the pinned Seekr "
            f"build {PINNED_ENGINE_COMMIT} stays UNVERIFIED until the owner "
            "supplies the pinned runtime source; structural hook only",
            evidence={"concept": concept, "concept_basis": _UPSTREAM_CONCEPT_LABEL},
            note="never VERIFIED from an unpinned runtime source",
        )

    def _parity_checks(self, cfg: dict | None, runtime_source: str | None) -> tuple[Check, ...]:
        section = "parity"
        if cfg is None:
            return (
                self._runtime_hook(
                    "parity.decode_matches_prefill_greedy_equivalence",
                    "greedy equivalence between prefill and incremental decode "
                    f"across all {STANDARD_TOTAL_LAYER_VISITS} layer visits",
                    "decode_matches_prefill (GREEDY-EQUIVALENCE hook)",
                    None,
                ),
                self._runtime_hook(
                    "parity.piecewise_graphs_match_eager",
                    "piecewise/compiled graphs match eager execution across the "
                    f"{STANDARD_LOOP_PASSES} passes",
                    "piecewise_graphs_match_eager",
                    None,
                ),
                self._runtime_hook(
                    "parity.concurrent_request_safety",
                    "per-pass state isolation keeps concurrent requests "
                    "isolated (no cross-request/cross-session contamination)",
                    "shared_cache (negative: per-pass isolation required)",
                    None,
                ),
                self._check(
                    "parity.routed_experts", section, "UNAVAILABLE",
                    f"routed-expert config matches documented facts "
                    f"({STANDARD_NUM_EXPERTS} experts, top-{STANDARD_EXPERTS_PER_TOPK})",
                    "no config supplied",
                ),
                self._check(
                    "parity.serving_options", section, "UNAVAILABLE",
                    "serving options valid (positive integer max_model_len, "
                    "max_num_seqs)",
                    "no config supplied",
                ),
            )

        moe = cfg.get("moe_config")
        if not isinstance(moe, dict):
            moe_check = self._check(
                "parity.routed_experts", section, "UNAVAILABLE",
                f"routed-expert config matches documented facts "
                f"({STANDARD_NUM_EXPERTS} experts, top-{STANDARD_EXPERTS_PER_TOPK})",
                "moe_config absent from the supplied config",
                note="documented facts come from roadmap prose and stay "
                     "UNVERIFIED against the pinned checkpoint config",
            )
        else:
            num_experts = moe.get("num_experts")
            top_k = moe.get("moe_top_k", moe.get("num_experts_per_tok", moe.get("top_k")))
            matches = (
                num_experts == STANDARD_NUM_EXPERTS and top_k == STANDARD_EXPERTS_PER_TOPK
            )
            moe_check = self._check(
                "parity.routed_experts", section,
                "VERIFIED" if matches else "FAILED",
                f"routed-expert config matches documented facts "
                f"({STANDARD_NUM_EXPERTS} experts, top-{STANDARD_EXPERTS_PER_TOPK})",
                f"num_experts={num_experts!r} top_k={top_k!r}",
                evidence={"num_experts": num_experts, "top_k": top_k,
                          "expected": {"num_experts": STANDARD_NUM_EXPERTS,
                                       "top_k": STANDARD_EXPERTS_PER_TOPK}},
                note="VERIFIED means the config matches the DOCUMENTED profile; "
                     "cross-pass routing consistency itself needs runtime "
                     "evidence and stays UNVERIFIED",
            )

        serving = cfg.get("serving_options")
        if not isinstance(serving, dict):
            serving_check = self._check(
                "parity.serving_options", section, "UNAVAILABLE",
                "serving options valid (positive integer max_model_len, "
                "max_num_seqs)",
                "serving_options absent from the supplied config",
            )
        else:
            invalid = {
                key: value
                for key, value in serving.items()
                if not (isinstance(value, int) and not isinstance(value, bool) and value > 0)
            }
            serving_check = self._check(
                "parity.serving_options", section,
                "FAILED" if invalid else "VERIFIED",
                "serving options valid (positive integer max_model_len, "
                "max_num_seqs)",
                f"serving_options={serving!r}"
                + (f" with invalid entries {invalid!r}" if invalid else ""),
                evidence={"invalid_entries": invalid,
                          "observed": dict(serving)},
            )

        return (
            self._runtime_hook(
                "parity.decode_matches_prefill_greedy_equivalence",
                "greedy equivalence between prefill and incremental decode "
                f"across all {STANDARD_TOTAL_LAYER_VISITS} layer visits",
                "decode_matches_prefill (GREEDY-EQUIVALENCE hook)",
                runtime_source,
            ),
            self._runtime_hook(
                "parity.piecewise_graphs_match_eager",
                "piecewise/compiled graphs match eager execution across the "
                f"{STANDARD_LOOP_PASSES} passes",
                "piecewise_graphs_match_eager",
                runtime_source,
            ),
            self._runtime_hook(
                "parity.concurrent_request_safety",
                "per-pass state isolation keeps concurrent requests isolated "
                "(no cross-request/cross-session contamination)",
                "shared_cache (negative: per-pass isolation required)",
                runtime_source,
            ),
            moe_check,
            serving_check,
        )

    # ----------------------------------------------------- cache accounting
    def _cache_accounting_checks(
        self, cfg: dict | None, runtime_source: str | None
    ) -> tuple[Check, ...]:
        section = "cache_accounting"
        if cfg is None:
            return (
                self._check(
                    "cache.per_pass_kv_allocation", section, "UNAVAILABLE",
                    "deterministic KV arithmetic baseline with the per-pass "
                    "loop/cache multiplier left UNAVAILABLE offline",
                    "no config supplied",
                ),
                self._check(
                    "cache.cache_block_specs", section, "UNAVAILABLE",
                    "cache block specs declared in the checkpoint config",
                    "no config supplied",
                ),
                self._check(
                    "cache.reported_capacity", section, "UNAVAILABLE",
                    "a positive reported capacity consistent with the declared "
                    "block spec",
                    "no config supplied",
                ),
                self._check(
                    "cache.dspark_draft_config", section, "UNAVAILABLE",
                    f"DSpark draft config matching the pinned "
                    f"{PINNED_DSPARK_NUM_SPECULATIVE_TOKENS}-token block",
                    "no config supplied",
                ),
                self._runtime_hook(
                    "cache.restart_memory_accounting",
                    "memory accounting + restart behavior of the pinned runtime "
                    "(per-pass allocations survive/restart deterministically)",
                    "restart/memory accounting",
                    None,
                ),
            )

        # KV arithmetic baseline: ONE visit of every physical layer. The
        # per-pass loop/cache indexing multiplier is deliberately NOT derived
        # from the pass count (TASK_002: the 3-pass loop does not by itself
        # justify assuming KV allocation is exactly 3x) — it stays UNAVAILABLE
        # offline until the pinned runtime's loop/cache indexing is inspected.
        layers = cfg.get("num_hidden_layers")
        kv_heads = cfg.get("kv_heads")
        head_dim = cfg.get("head_dim")
        dtype_bytes = cfg.get("dtype_bytes", 2)
        kv_ready = all(
            isinstance(v, int) and not isinstance(v, bool)
            for v in (layers, kv_heads, head_dim, dtype_bytes)
        )
        if kv_ready:
            try:
                params = KvProfileParams(
                    layers=int(layers), kv_heads=int(kv_heads),
                    head_dim=int(head_dim), dtype_bytes=int(dtype_bytes),
                )
            except Exception as exc:  # pydantic validation → FAILED, not invented
                kv_check = self._check(
                    "cache.per_pass_kv_allocation", section, "FAILED",
                    "valid KV parameters for deterministic arithmetic",
                    f"KV parameters rejected by validation: {exc}",
                )
            else:
                baseline = kv_bytes_per_token(params)
                kv_check = self._check(
                    "cache.per_pass_kv_allocation", section, "VERIFIED",
                    "deterministic KV arithmetic baseline with the per-pass "
                    "loop/cache multiplier left UNAVAILABLE offline",
                    f"single-visit baseline {baseline} bytes/token for all "
                    f"{layers} physical layers once",
                    evidence={
                        "kv_bytes_per_token_single_visit": baseline,
                        "params": params.model_dump(mode="json"),
                    },
                    note="arithmetic estimate only; the per-pass multiplier is "
                         "UNAVAILABLE offline — the 3-pass loop does not by "
                         "itself justify assuming KV allocation is exactly 3x "
                         "(TASK_002 §5 caution)",
                )
        else:
            kv_check = self._check(
                "cache.per_pass_kv_allocation", section, "UNAVAILABLE",
                "deterministic KV arithmetic baseline with the per-pass "
                "loop/cache multiplier left UNAVAILABLE offline",
                f"num_hidden_layers={layers!r} kv_heads={kv_heads!r} "
                f"head_dim={head_dim!r} dtype_bytes={dtype_bytes!r} "
                "(one or more absent/non-integer)",
            )

        block_spec = cfg.get("cache_block_spec")
        if not isinstance(block_spec, dict):
            block_check = self._check(
                "cache.cache_block_specs", section, "UNAVAILABLE",
                "cache block specs declared in the checkpoint config",
                "cache_block_spec absent from the supplied config",
            )
            capacity_check = self._check(
                "cache.reported_capacity", section, "UNAVAILABLE",
                "a positive reported capacity consistent with the declared "
                "block spec",
                "cache_block_spec absent from the supplied config",
            )
        else:
            block_size = block_spec.get("block_size")
            num_blocks = block_spec.get("num_blocks")
            blocks_valid = all(
                isinstance(v, int) and not isinstance(v, bool) and v > 0
                for v in (block_size, num_blocks)
            )
            block_check = self._check(
                "cache.cache_block_specs", section,
                "VERIFIED" if blocks_valid else "FAILED",
                "cache block specs declared with positive integer block_size "
                "and num_blocks",
                f"block_size={block_size!r} num_blocks={num_blocks!r}",
                evidence={"block_size": block_size, "num_blocks": num_blocks},
            )
            capacity = block_spec.get("reported_capacity_bytes")
            if capacity is None:
                capacity_check = self._check(
                    "cache.reported_capacity", section, "UNAVAILABLE",
                    "a positive reported capacity consistent with the declared "
                    "block spec",
                    "reported_capacity_bytes absent from cache_block_spec",
                )
            elif not (isinstance(capacity, int) and not isinstance(capacity, bool)):
                capacity_check = self._check(
                    "cache.reported_capacity", section, "FAILED",
                    "a positive reported capacity consistent with the declared "
                    "block spec",
                    f"reported_capacity_bytes={capacity!r} (non-integer)",
                )
            elif capacity <= 0:
                capacity_check = self._check(
                    "cache.reported_capacity", section, "FAILED",
                    "a positive reported capacity consistent with the declared "
                    "block spec",
                    f"reported_capacity_bytes={capacity} (non-positive)",
                )
            else:
                capacity_check = self._check(
                    "cache.reported_capacity", section, "VERIFIED",
                    "a positive reported capacity consistent with the declared "
                    "block spec",
                    f"reported_capacity_bytes={capacity}",
                    evidence={"reported_capacity_bytes": capacity},
                    note="declared value recorded as-is; consistency with real "
                         "device memory needs runtime evidence and stays "
                         "UNVERIFIED offline",
                )

        dspark = cfg.get("dspark")
        if not isinstance(dspark, dict):
            dspark_check = self._check(
                "cache.dspark_draft_config", section, "UNAVAILABLE",
                f"DSpark draft config matching the pinned "
                f"{PINNED_DSPARK_NUM_SPECULATIVE_TOKENS}-token block",
                "dspark config absent from the supplied config",
            )
        else:
            method = dspark.get("method")
            tokens = dspark.get("num_speculative_tokens")
            matches = (
                method == _SEEKR.dspark.algorithm
                and tokens == PINNED_DSPARK_NUM_SPECULATIVE_TOKENS
            )
            dspark_check = self._check(
                "cache.dspark_draft_config", section,
                "VERIFIED" if matches else "FAILED",
                f"DSpark draft config matching the pinned "
                f"{PINNED_DSPARK_NUM_SPECULATIVE_TOKENS}-token block "
                f"({_SEEKR.dspark.algorithm})",
                f"method={method!r} num_speculative_tokens={tokens!r}",
                evidence={"method": method, "num_speculative_tokens": tokens,
                          "pinned_num_speculative_tokens":
                              PINNED_DSPARK_NUM_SPECULATIVE_TOKENS},
            )

        return (
            kv_check,
            block_check,
            capacity_check,
            dspark_check,
            self._runtime_hook(
                "cache.restart_memory_accounting",
                "memory accounting + restart behavior of the pinned runtime "
                "(per-pass allocations survive/restart deterministically)",
                "restart/memory accounting",
                runtime_source,
            ),
        )
