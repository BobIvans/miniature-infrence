"""Bounded retry policy after a CONFIRMED integrity trip (INF-090 acceptance 3-5).

Rules (fail closed by construction):
- a CONFIRMED trip cancels the generation and marks the attempt invalid and
  UNCOMMITTED; its partial output is discarded (never concatenated);
- tool execution / repository side effects stay blocked for the invalidated
  attempt;
- a retry is permitted only through a PREVIOUSLY QUALIFIED safe profile for
  the exact model/precision AND only when session state is portable;
- retry count is bounded (default 1); otherwise the policy FAILS CLOSED.
"""

from __future__ import annotations

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.integrity import GenerationIntegrityEvent
from inference_factory.ledger.store import EventStore

EVENT_ATTEMPT_INVALIDATED = "attempt_invalidated"
EVENT_GENERATION_CANCELLED = "generation_cancelled"
EVENT_RETRY_DECISION = "integrity_retry_decision"


class RetryDecision(VersionedModel):
    attempt_id: str
    tripped_profile_id: str
    discard_partial_output: bool = True
    cancelled: bool = False
    retry_allowed: bool = False
    retry_profile_id: str | None = None
    fail_closed: bool = False
    reason_codes: tuple[str, ...] = ()


class BoundedRetryPolicy:
    def __init__(self, store: EventStore, *, repo_sha: str = "unknown",
                 max_retries: int = 1) -> None:
        if max_retries < 0:
            raise ValueError("max_retries must be >= 0")
        self._store = store
        self._repo_sha = repo_sha
        self._max_retries = max_retries

    def on_confirmed(
        self,
        event: GenerationIntegrityEvent,
        *,
        ts_unix: int,
        retries_so_far: int = 0,
        state_portable: bool = False,
        qualified_safe_profiles: tuple[str, ...] = (),
    ) -> RetryDecision:
        """Handle a CONFIRMED trip. Everything is recorded; nothing guessed."""
        decision = RetryDecision(attempt_id=event.attempt_id,
                                 tripped_profile_id=event.profile_id)

        # 1. Cancel generation + invalidate the attempt (uncommitted).
        decision = decision.model_copy(update={"cancelled": True})
        self._store.append(
            type=EVENT_GENERATION_CANCELLED, actor="integrity-watchdog",
            payload={"request_id": event.request_id, "attempt_id": event.attempt_id,
                     "profile_id": event.profile_id, "signal": event.signal,
                     "window_hash": event.window_hash, "discard_partial": True},
            repo_sha=self._repo_sha, ts_unix=ts_unix,
        )
        self._store.append(
            type=EVENT_ATTEMPT_INVALIDATED, actor="integrity-watchdog",
            payload={"attempt_id": event.attempt_id, "request_id": event.request_id,
                     "profile_id": event.profile_id, "committed": False,
                     "evidence_event_id": event.event_id},
            repo_sha=self._repo_sha, ts_unix=ts_unix,
        )

        # 2. Bounded retry via a previously qualified safe profile only.
        if retries_so_far >= self._max_retries:
            return self._record(decision, ts_unix, "retry_budget_exhausted",
                                fail_closed=True)
        if not state_portable:
            return self._record(decision, ts_unix, "state_not_portable",
                                fail_closed=True)
        safe = [p for p in qualified_safe_profiles if p != event.profile_id]
        if not safe:
            return self._record(decision, ts_unix, "no_qualified_safe_profile",
                                fail_closed=True)
        decision = decision.model_copy(
            update={"retry_allowed": True, "retry_profile_id": safe[0]}
        )
        return self._record(decision, ts_unix, "retry_via_qualified_safe_profile")

    # ---------------------------------------------------------------- internal
    def _record(self, decision: RetryDecision, ts_unix: int, reason: str, *,
                fail_closed: bool = False) -> RetryDecision:
        codes = decision.reason_codes + (reason,)
        decision = decision.model_copy(
            update={"reason_codes": codes,
                    "fail_closed": fail_closed or decision.fail_closed}
        )
        self._store.append(
            type=EVENT_RETRY_DECISION, actor="integrity-watchdog",
            payload=decision.model_dump(mode="json"),
            repo_sha=self._repo_sha, ts_unix=ts_unix,
        )
        return decision

    @property
    def max_retries(self) -> int:
        return self._max_retries

    @staticmethod
    def default_qualified_safe_profiles(profile_lookup, candidates: tuple[str, ...]) -> tuple[str, ...]:
        """Helper: previously qualified = profile exists, is locally
        mock-tested/implemented, and is not hardware BLOCKED/NO-GO."""
        safe: list[str] = []
        for profile_id in candidates:
            try:
                profile = profile_lookup(profile_id)
            except Exception:
                continue
            if profile is None:
                continue
            if profile.local_status in ("MOCK_TESTED", "IMPLEMENTED") and \
                    profile.hardware_status not in ("BLOCKED", "NO-GO"):
                safe.append(profile_id)
        return tuple(safe)
