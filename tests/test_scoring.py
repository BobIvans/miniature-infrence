"""Scoring + stop-condition tests (objective evidence only)."""

from __future__ import annotations

import pytest

from inference_factory.workers.scoring import (
    IterationEvidence,
    evaluate_stop,
    repeated_identical_patch,
    score_iteration_delta,
)


def evidence(**overrides):
    fields = dict(
        patch_hash="h1",
        files_changed=2,
        diff_changed_bytes=800,
        tests_passed=5,
        tests_failed=0,
        static_issues=0,
        acceptance_criteria_met=3,
        acceptance_criteria_total=3,
        evaluator_verdict="PASS",
    )
    fields.update(overrides)
    return IterationEvidence(**fields)


def test_no_self_assessment_field_exists():
    assert "self_assessment" not in IterationEvidence.model_fields
    assert "confidence" not in IterationEvidence.model_fields
    assert "claimed_progress" not in IterationEvidence.model_fields


def test_score_is_deterministic_and_bounded():
    s1 = score_iteration_delta(evidence())
    s2 = score_iteration_delta(evidence())
    assert s1.score == s2.score
    assert 0.0 <= s1.score <= 1.0


def test_better_evidence_scores_higher():
    good = score_iteration_delta(evidence())
    bad = score_iteration_delta(evidence(tests_passed=1, tests_failed=9,
                                         acceptance_criteria_met=0,
                                         evaluator_verdict="FAIL",
                                         static_issues=12))
    assert good.score > bad.score


def test_delta_computed_against_previous():
    first = score_iteration_delta(evidence(patch_hash="h1"))
    second = score_iteration_delta(evidence(patch_hash="h2", tests_passed=3,
                                            tests_failed=2), previous=first)
    assert second.delta is not None and second.delta < 0


def test_repeated_identical_patch_detection():
    history = ("h1", "h2", "h3")
    assert repeated_identical_patch(history, "h1") is True
    assert repeated_identical_patch(history, "h4") is False
    assert repeated_identical_patch((), "h1") is False


def test_stop_on_accepted_tests():
    stop, reason = evaluate_stop(evidence=evidence(tests_failed=0,
                                                   evaluator_verdict="PASS"),
                                 last_score=None, history_hashes=("h1",),
                                 stagnation_deltas=())
    assert stop is True and reason == "accepted_tests"


def test_stop_not_triggered_when_tests_fail():
    stop, reason = evaluate_stop(evidence=evidence(tests_failed=3,
                                                   evaluator_verdict="FAIL"),
                                 last_score=None, history_hashes=("h1",),
                                 stagnation_deltas=())
    assert stop is False and reason is None


def test_stop_on_budget_exhaustion():
    stop, reason = evaluate_stop(evidence=evidence(tests_failed=1,
                                                   evaluator_verdict="FAIL"),
                                 last_score=None, history_hashes=("h1",),
                                 budget_exhausted=True, stagnation_deltas=())
    assert stop is True and reason == "budget_exhausted"


def test_stop_on_cancellation():
    stop, reason = evaluate_stop(evidence=evidence(tests_failed=1,
                                                   evaluator_verdict="FAIL"),
                                 last_score=None, history_hashes=("h1",),
                                 cancelled=True, stagnation_deltas=())
    assert stop is True and reason == "cancelled"


def test_stop_on_repeated_identical_patch():
    ev = evidence(tests_failed=1, evaluator_verdict="FAIL")
    stop, reason = evaluate_stop(evidence=ev, last_score=None,
                                 history_hashes=("h1", "h2", "h1"),
                                 stagnation_deltas=())
    assert stop is True and reason == "repeated_identical_patch"


def test_stop_on_measured_stagnation():
    ev = evidence(patch_hash="h4", tests_failed=1, evaluator_verdict="FAIL")
    stop, reason = evaluate_stop(evidence=ev, last_score=None,
                                 history_hashes=("h1", "h2", "h3"),
                                 stagnation_deltas=(0.0001, 0.0))
    assert stop is True and reason == "stagnation"
    # Real progress does not stagnate.
    stop2, reason2 = evaluate_stop(evidence=ev, last_score=None,
                                   history_hashes=("h1", "h2"),
                                   stagnation_deltas=(0.05, 0.08))
    assert stop2 is False and reason2 is None


def test_invalid_evidence_fails_closed():
    with pytest.raises(ValueError):
        IterationEvidence(patch_hash="h", acceptance_criteria_met=2)
