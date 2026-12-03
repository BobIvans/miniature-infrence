"""Loop architecture audit: structural facts, UNAVAILABLE/UNVERIFIED discipline, hard guard."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from inference_factory.inference.loop_audit import (
    LoopArchitectureAudit,
    LoopAuditConfigError,
    STANDARD_LOOP_PASSES,
    STANDARD_TOTAL_LAYER_VISITS,
    evaluate_optimization_proposal,
)

FIXTURES = Path(__file__).parent / "fixtures"
GOOD = FIXTURES / "tiny_looped_config.json"
BAD = FIXTURES / "tiny_looped_config_invalid.json"

AUDIT = LoopArchitectureAudit()
NOW = 1_700_000_000

EXPECTED_BAD_FAILED_IDS = (
    "structural.core_span",
    "structural.num_hidden_layers",
    "structural.num_loop_passes",
    "structural.num_layer_visits",
    "structural.pass_layer_mapping",
    "structural.pass_order",
    "structural.per_pass_state_isolation",
    "structural.inter_pass_message_bank",
    "structural.no_cross_session_state",
    "cache.reported_capacity",
    "cache.dspark_draft_config",
)

# 2 (K and V) x 24 layers x 8 kv_heads x 128 head_dim x 2 bytes
SINGLE_VISIT_BYTES_PER_TOKEN = 2 * 24 * 8 * 128 * 2


def all_structural(report_json: dict) -> bool:
    return all(
        check["status"] == "VERIFIED"
        for check in report_json["checks"]
        if check["section"] == "structural"
    )


def test_correct_fixture_all_structural_verified():
    report = AUDIT.run(GOOD)
    assert report.all_structural_verified  # 24 layers, 12-core x3, 48 visits, order, banks
    assert report.failed_ids() == ()
    by_id = report.by_id()
    # Documented config-level facts verify against the standard profile.
    assert by_id["parity.routed_experts"].status == "VERIFIED"
    assert by_id["parity.serving_options"].status == "VERIFIED"
    assert by_id["cache.dspark_draft_config"].status == "VERIFIED"
    assert by_id["cache.cache_block_specs"].status == "VERIFIED"
    assert by_id["cache.reported_capacity"].status == "VERIFIED"


def test_checkpoint_dependent_checks_stay_unavailable_offline():
    report = AUDIT.run(GOOD)
    by_id = report.by_id()
    # Runtime-source-dependent parity hooks are UNAVAILABLE without a source.
    for check_id in (
        "parity.decode_matches_prefill_greedy_equivalence",
        "parity.piecewise_graphs_match_eager",
        "parity.concurrent_request_safety",
        "cache.restart_memory_accounting",
    ):
        assert by_id[check_id].status == "UNAVAILABLE"
        assert "never fetches" in by_id[check_id].observed


def test_invalid_fixture_exercises_every_failed_path():
    report = AUDIT.run(BAD)
    assert set(report.failed_ids()) == set(EXPECTED_BAD_FAILED_IDS)
    assert not report.all_structural_verified


def test_no_config_everything_unavailable():
    report = AUDIT.run(None)
    assert report.config_source == "none"
    assert report.checks, "the absent-config report still lists its checks"
    assert all(check.status == "UNAVAILABLE" for check in report.checks)
    assert report.failed_ids() == ()  # UNAVAILABLE is not FAILED


def test_runtime_source_yields_unverified_never_verified():
    without = AUDIT.run(GOOD).by_id()
    with_source = AUDIT.run(GOOD, runtime_source="some/local/model_source.py").by_id()
    for check_id in (
        "parity.decode_matches_prefill_greedy_equivalence",
        "parity.piecewise_graphs_match_eager",
        "parity.concurrent_request_safety",
        "cache.restart_memory_accounting",
    ):
        assert without[check_id].status == "UNAVAILABLE"
        assert with_source[check_id].status == "UNVERIFIED"  # never VERIFIED
        assert "391877c0f3" in with_source[check_id].observed
    # Supplying a runtime source changes nothing else.
    for check_id, check in with_source.items():
        if check_id in (
            "parity.decode_matches_prefill_greedy_equivalence",
            "parity.piecewise_graphs_match_eager",
            "parity.concurrent_request_safety",
            "cache.restart_memory_accounting",
        ):
            continue
        assert check.status == without[check_id].status


def test_pass_layer_mapping_detects_single_wrong_visit():
    cfg = json.loads(GOOD.read_text(encoding="utf-8"))
    visits = cfg["loop_config"]["layer_visit_ids"]
    assert len(visits) == STANDARD_TOTAL_LAYER_VISITS
    visits[36] = 20  # pass_2 visits a prelude/coda layer instead of core layer 12
    report = AUDIT.run(cfg)
    mapping = report.by_id()["structural.pass_layer_mapping"]
    assert mapping.status == "FAILED"
    assert mapping.evidence["first_mismatches"][0]["index"] == 36
    assert mapping.evidence["first_mismatches"][0]["expected"] == 12


def test_cache_accounting_arithmetic_baseline():
    report = AUDIT.run(GOOD)
    kv = report.by_id()["cache.per_pass_kv_allocation"]
    assert kv.status == "VERIFIED"
    assert kv.evidence["kv_bytes_per_token_single_visit"] == SINGLE_VISIT_BYTES_PER_TOKEN
    # The per-pass multiplier is deliberately NOT assumed to be 3x (TASK_002 §5).
    assert "exactly 3x" in kv.note and "UNAVAILABLE offline" in kv.note


def test_dspark_pin_mismatch_fails():
    cfg = json.loads(GOOD.read_text(encoding="utf-8"))
    cfg["dspark"]["num_speculative_tokens"] = 5
    report = AUDIT.run(cfg)
    assert report.by_id()["cache.dspark_draft_config"].status == "FAILED"


def test_guard_rejects_pass_reduction_and_cache_sharing():
    for proposal in (
        {"num_loop_passes": STANDARD_LOOP_PASSES - 1},
        {"num_layer_visits": STANDARD_TOTAL_LAYER_VISITS - 4},
        {"reduces_loop_passes": True},
        {"share_pass_caches": True},
        {"shared_pass_kv": True, "cross_pass_kv_sharing": True},
    ):
        decision = evaluate_optimization_proposal(proposal)
        assert decision.allowed is False
        assert decision.reasons
        assert decision.required_evidence == ("variable_loop_checkpoint", "qualification_record")


def test_guard_allows_named_variable_checkpoint_with_qualification():
    decision = evaluate_optimization_proposal({
        "num_loop_passes": 2,
        "variable_loop_checkpoint": "ckpt-varloop-001",
        "qualification_record": "QUAL-REQ-042",
    })
    assert decision.allowed is True
    assert decision.required_evidence == ()
    assert any("variable-loop checkpoint" in reason for reason in decision.reasons)


def test_guard_allows_unrelated_optimizations():
    for proposal in (
        {"kernel_variant": "aiter_iter2"},
        {"dspark_enabled": True, "batch_size": 8},
        {"prefix_caching": True},
    ):
        decision = evaluate_optimization_proposal(proposal)
        assert decision.allowed is True
        assert decision.reasons == ()


def test_report_json_is_deterministic():
    first = AUDIT.run(GOOD, now=lambda: NOW)
    second = AUDIT.run(GOOD, now=lambda: NOW)
    assert first.to_json() == second.to_json()  # byte-identical
    assert json.loads(first.to_json())["generated_at_unix"] == NOW


def test_cli_exit_codes(capsys):
    from inference_factory.inference.loop_audit.__main__ import main

    assert main([str(GOOD)]) == 0
    good_out = json.loads(capsys.readouterr().out)
    assert good_out["config_source"].endswith("tiny_looped_config.json")
    assert good_out["label"].startswith("Structural mock-level checks")
    assert all_structural(good_out)

    assert main([str(BAD)]) == 2
    bad_out = json.loads(capsys.readouterr().out)
    assert sum(1 for check in bad_out["checks"] if check["status"] == "FAILED") == len(
        EXPECTED_BAD_FAILED_IDS
    )

    assert main([str(FIXTURES / "missing.json")]) == 1
    assert main([]) == 0  # no config: all-UNAVAILABLE report, nothing FAILED
    empty_out = json.loads(capsys.readouterr().out)
    assert all(check["status"] == "UNAVAILABLE" for check in empty_out["checks"])
    assert empty_out["config_source"] == "none"


def test_config_load_errors_are_fail_closed():
    with pytest.raises(LoopAuditConfigError, match="not found"):
        LoopArchitectureAudit().run(FIXTURES / "missing.json")
    bad_json = FIXTURES / "not_json.json"
    bad_json.write_text("{not json", encoding="utf-8")
    try:
        with pytest.raises(LoopAuditConfigError, match="not valid JSON"):
            LoopArchitectureAudit().run(bad_json)
    finally:
        bad_json.unlink()
