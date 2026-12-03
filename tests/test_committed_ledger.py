"""Committed-output ledger + goodput tests: gates, idempotency, no double-count."""

from __future__ import annotations

import pytest

from inference_factory.accounting.committed_ledger import CommittedOutputLedger
from inference_factory.accounting.counters import CounterSet, unavailable
from inference_factory.accounting.goodput import goodput_from_ledger
from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.ledger.store import EventStore

NOW = 1_700_000_000


def counters(**kw):
    fields = dict(request_id="rq-1", input_tokens=1_000, output_tokens=500,
                  measured=False, source="mock")
    fields.update(kw)
    return CounterSet(**fields)


def receipt(verdict="PASS", evaluator="evaluator-1"):
    return EvaluationReceipt(
        receipt_id="rec-1", task_id="task-1", attempt_id="att-1",
        candidate_commit="abc1234abcd", evaluator_id=evaluator, verdict=verdict,
        acceptance_command="pytest -q", tests_passed=4, tests_failed=0,
        created_at_unix=NOW,
    )


@pytest.fixture()
def ledger(tmp_path, fixed_now):
    store = EventStore(tmp_path / "ledger.sqlite3", now=fixed_now)
    yield CommittedOutputLedger(store, repo_sha="abc1234abcd"), store
    store.close()


def test_credit_requires_all_gates(ledger):
    led, _store = ledger
    # No evaluation receipt.
    assert led.credit_attempt(attempt_id="att-1", task_id="task-1",
                              request_id="rq-1", profile_id="seekr_fp8_rocm_v1",
                              counters=counters(), integrity_verdict="OK",
                              evaluation_receipt=None, wall_seconds=1.0,
                              ts_unix=NOW) is None
    # Failing evaluation.
    assert led.credit_attempt(attempt_id="att-2", task_id="task-1",
                              request_id="rq-2", profile_id="seekr_fp8_rocm_v1",
                              counters=counters(), integrity_verdict="OK",
                              evaluation_receipt=receipt(verdict="FAIL"),
                              wall_seconds=1.0, ts_unix=NOW) is None
    # Tripped integrity.
    assert led.credit_attempt(attempt_id="att-3", task_id="task-1",
                              request_id="rq-3", profile_id="seekr_fp8_rocm_v1",
                              counters=counters(), integrity_verdict="CONFIRMED",
                              evaluation_receipt=receipt(), wall_seconds=1.0,
                              ts_unix=NOW) is None
    # Unavailable usage.
    assert led.credit_attempt(attempt_id="att-4", task_id="task-1",
                              request_id="rq-4", profile_id="seekr_fp8_rocm_v1",
                              counters=unavailable("rq-4"), integrity_verdict="OK",
                              evaluation_receipt=receipt(), wall_seconds=1.0,
                              ts_unix=NOW) is None
    assert led.totals()["committed_output_tokens"] == 0


def test_credit_granted_with_ok_and_pass(ledger):
    led, _store = ledger
    record = led.credit_attempt(attempt_id="att-1", task_id="task-1",
                                request_id="rq-1", profile_id="seekr_fp8_rocm_v1",
                                counters=counters(), integrity_verdict="OK",
                                evaluation_receipt=receipt(), wall_seconds=2.0,
                                ts_unix=NOW)
    assert record is not None
    assert record.committed_output_tokens == 500
    assert record.label == "SIMULATED"  # mock source (measured=False) => SIMULATED
    totals = led.totals()
    assert totals["committed_output_tokens"] == 500
    assert totals["credited_attempts"] == 1
    assert totals["simulated_attempts"] == 1


def test_credit_label_follows_measured_flag(ledger):
    led, _store = ledger
    record = led.credit_attempt(attempt_id="att-9", task_id="task-1",
                                request_id="rq-9", profile_id="seekr_fp8_rocm_v1",
                                counters=counters(measured=True, source="vllm-openai"),
                                integrity_verdict="OK",
                                evaluation_receipt=receipt(), wall_seconds=2.0,
                                ts_unix=NOW)
    assert record is not None and record.label == "MEASURED"


def test_duplicate_credit_never_double_counts(ledger):
    led, _store = ledger
    first = led.credit_attempt(attempt_id="att-1", task_id="task-1",
                               request_id="rq-1", profile_id="seekr_fp8_rocm_v1",
                               counters=counters(), integrity_verdict="OK",
                               evaluation_receipt=receipt(), wall_seconds=2.0,
                               ts_unix=NOW)
    second = led.credit_attempt(attempt_id="att-1", task_id="task-1",
                                request_id="rq-1", profile_id="seekr_fp8_rocm_v1",
                                counters=counters(), integrity_verdict="OK",
                                evaluation_receipt=receipt(), wall_seconds=2.0,
                                ts_unix=NOW + 1)
    assert first is not None and second is None  # duplicate refused
    assert led.totals()["committed_output_tokens"] == 500
    assert led.has_credit("att-1") is True
    assert led.has_credit("att-ghost") is False


def test_goodput_from_ledger(tmp_path, fixed_now):
    store = EventStore(tmp_path / "g.sqlite3", now=fixed_now)
    store.append(type="task_status", actor="sched", payload={"to_status": "ACCEPTED"},
                 task_id="t1", ts_unix=NOW)
    store.append(type="task_status", actor="sched", payload={"to_status": "REJECTED"},
                 task_id="t2", ts_unix=NOW)
    store.append(type="task_status", actor="sched", payload={"to_status": "ACCEPTED"},
                 task_id="t3", ts_unix=NOW)
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "a1", "verdict": "PASS", "tests_passed": 5,
                          "tests_failed": 0}, task_id="t1", ts_unix=NOW)
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "a2", "verdict": "FAIL", "tests_passed": 0,
                          "tests_failed": 3}, task_id="t2", ts_unix=NOW)
    # Regression: PASS then FAIL on the same task.
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "a3", "verdict": "PASS", "tests_passed": 5,
                          "tests_failed": 0}, task_id="t3", ts_unix=NOW)
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "a4", "verdict": "FAIL", "tests_passed": 0,
                          "tests_failed": 2}, task_id="t3", ts_unix=NOW)
    report = goodput_from_ledger(store, cost_per_task_usd=0.05, wall_seconds=120.0)
    assert report.total_tasks == 3
    assert report.accepted_tasks == 2
    assert report.rejected_tasks == 1
    assert report.regression_tasks == 1
    assert report.regression_rate == pytest.approx(0.5)
    # quality weight = global test pass ratio: 10 passed / 15 total
    assert report.quality_adjusted_goodput == pytest.approx(2 * (10 / 15))
    assert report.cost_per_accepted_usd == pytest.approx(0.1)
    assert report.seconds_per_accepted == pytest.approx(60.0)
    assert report.label == "SIMULATED"
    store.close()
