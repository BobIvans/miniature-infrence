"""Quarantine + bounded retry tests (INF-090 acceptance 3-5)."""

from __future__ import annotations

import pytest

from inference_factory.contracts.integrity import GenerationIntegrityEvent
from inference_factory.integrity.quarantine import ProfileQuarantine
from inference_factory.integrity.retry import BoundedRetryPolicy
from inference_factory.inference.profiles import get_profile
from inference_factory.ledger.store import EventStore

NOW = 1_700_000_000


def event(request_id="rq-1", profile_id="seekr_fp8_rocm_v1", verdict="CONFIRMED"):
    return GenerationIntegrityEvent(
        event_id=f"gie-{request_id}",
        request_id=request_id,
        attempt_id=f"att-{request_id}",
        session_id=f"sess-{request_id}",
        profile_id=profile_id,
        channel="content",
        task_class="STANDARD",
        verdict=verdict,
        signal="ngram_repeat",
        evidence="count=12",
        window_hash="wh-1",
        detected_at_unix=NOW,
    )


@pytest.fixture()
def store(tmp_path, fixed_now):
    s = EventStore(tmp_path / "q.sqlite3", now=fixed_now)
    yield s
    s.close()


def test_quarantine_scoped_to_exact_failing_profile(store):
    q = ProfileQuarantine(store, repo_sha="abc1234abcd")
    q.quarantine_profile("seekr_fp8_rocm_v1", reason="confirmed degeneration",
                         ts_unix=NOW, request_id="rq-1",
                         evidence_events=(event(),))
    assert q.is_quarantined("seekr_fp8_rocm_v1") is True
    # Other profiles are untouched — quarantine is profile-scoped only.
    assert q.is_quarantined("llamacpp_rocmfpx_v1") is False
    assert q.is_globally_quarantined("seekr_fp8_rocm_v1") is False


def test_global_quarantine_requires_cross_request_evidence(store):
    q = ProfileQuarantine(store, repo_sha="abc1234abcd", global_after=3)
    q.record_integrity_event(event("rq-1"), ts_unix=NOW)
    q.record_integrity_event(event("rq-2"), ts_unix=NOW)
    assert q.confirmed_request_count("seekr_fp8_rocm_v1") == 2
    assert q.maybe_global("seekr_fp8_rocm_v1", ts_unix=NOW,
                          confirmed_request_ids=("rq-1", "rq-2")) is None
    q.record_integrity_event(event("rq-3"), ts_unix=NOW)
    record = q.maybe_global("seekr_fp8_rocm_v1", ts_unix=NOW,
                            confirmed_request_ids=("rq-1", "rq-2", "rq-3"))
    assert record is not None
    assert q.is_globally_quarantined("seekr_fp8_rocm_v1") is True


def test_retry_via_qualified_safe_profile_only_when_portable(store):
    policy = BoundedRetryPolicy(store, repo_sha="abc1234abcd", max_retries=1)
    safe_profiles = BoundedRetryPolicy.default_qualified_safe_profiles(
        get_profile, ("seekr_fp8_rocm_v1", "llamacpp_rocmfpx_v1"))
    # seekr tripped; llamacpp is mock-tested and not hardware-blocked.
    assert "llamacpp_rocmfpx_v1" in safe_profiles

    decision = policy.on_confirmed(
        event(), ts_unix=NOW, retries_so_far=0, state_portable=True,
        qualified_safe_profiles=safe_profiles,
    )
    assert decision.cancelled is True
    assert decision.discard_partial_output is True
    assert decision.retry_allowed is True
    assert decision.retry_profile_id == "llamacpp_rocmfpx_v1"
    assert decision.fail_closed is False


def test_retry_fails_closed_when_state_not_portable(store):
    policy = BoundedRetryPolicy(store, repo_sha="abc1234abcd")
    decision = policy.on_confirmed(
        event(), ts_unix=NOW, retries_so_far=0, state_portable=False,
        qualified_safe_profiles=("llamacpp_rocmfpx_v1",),
    )
    assert decision.retry_allowed is False
    assert decision.fail_closed is True
    assert "state_not_portable" in decision.reason_codes


def test_retry_fails_closed_without_qualified_safe_profile(store):
    policy = BoundedRetryPolicy(store, repo_sha="abc1234abcd")
    decision = policy.on_confirmed(
        event(), ts_unix=NOW, retries_so_far=0, state_portable=True,
        qualified_safe_profiles=("seekr_fp8_rocm_v1",),  # only the tripped one
    )
    assert decision.retry_allowed is False
    assert decision.fail_closed is True
    assert "no_qualified_safe_profile" in decision.reason_codes


def test_retry_budget_is_bounded(store):
    policy = BoundedRetryPolicy(store, repo_sha="abc1234abcd", max_retries=1)
    first = policy.on_confirmed(event("rq-1"), ts_unix=NOW, retries_so_far=0,
                                state_portable=True,
                                qualified_safe_profiles=("llamacpp_rocmfpx_v1",))
    assert first.retry_allowed is True
    second = policy.on_confirmed(event("rq-2"), ts_unix=NOW + 1, retries_so_far=1,
                                 state_portable=True,
                                 qualified_safe_profiles=("llamacpp_rocmfpx_v1",))
    assert second.retry_allowed is False
    assert second.fail_closed is True
    assert "retry_budget_exhausted" in second.reason_codes


def test_invalidation_is_recorded_and_output_never_concatenated(store):
    policy = BoundedRetryPolicy(store, repo_sha="abc1234abcd")
    policy.on_confirmed(event("rq-9"), ts_unix=NOW, retries_so_far=0,
                        state_portable=False)
    cancelled = store.events_by_type("generation_cancelled")
    invalidated = store.events_by_type("attempt_invalidated")
    assert cancelled and cancelled[-1].payload["discard_partial"] is True
    assert invalidated and invalidated[-1].payload["committed"] is False
