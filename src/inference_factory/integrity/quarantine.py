"""Profile-scoped quarantine for integrity trips (INF-090 acceptance 4).

Quarantine applies ONLY to the exact failing model/runtime/backend/KV tuple
(profile_id). A GLOBAL quarantine happens only on cross-request evidence
(distinct CONFIRMED requests >= threshold) or explicit operator policy —
never from a single trip. Requalification is out of scope here: it requires
hardware evidence and is an INF-083/INF-086 decision.
"""

from __future__ import annotations

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.integrity import GenerationIntegrityEvent
from inference_factory.ledger.store import EventStore

EVENT_PROFILE_QUARANTINED = "profile_quarantined"
EVENT_GLOBAL_QUARANTINED = "global_profile_quarantined"

DEFAULT_GLOBAL_AFTER = 3


class QuarantineRecord(VersionedModel):
    profile_id: str
    reason: str
    request_id: str | None = None
    evidence_event_ids: tuple[str, ...] = ()
    scope: str = Field(default="profile", description="profile | global")
    operator: bool = False
    ts_unix: int = Field(ge=0)


class ProfileQuarantine:
    def __init__(self, store: EventStore, *, repo_sha: str = "unknown",
                 global_after: int = DEFAULT_GLOBAL_AFTER) -> None:
        self._store = store
        self._repo_sha = repo_sha
        self._global_after = global_after

    # ------------------------------------------------------------------ write
    def quarantine_profile(
        self,
        profile_id: str,
        *,
        reason: str,
        ts_unix: int,
        request_id: str | None = None,
        evidence_events: tuple[GenerationIntegrityEvent, ...] = (),
        operator: bool = False,
        scope: str = "profile",
    ) -> QuarantineRecord:
        """Quarantine the EXACT failing profile tuple (scope="profile"), or
        escalate with operator policy / cross-request evidence (scope="global")."""
        record = QuarantineRecord(
            profile_id=profile_id,
            reason=reason,
            request_id=request_id,
            evidence_event_ids=tuple(e.event_id for e in evidence_events),
            scope=scope,
            operator=operator,
            ts_unix=ts_unix,
        )
        event_type = (EVENT_GLOBAL_QUARANTINED if scope == "global"
                      else EVENT_PROFILE_QUARANTINED)
        self._store.append(
            type=event_type,
            actor="operator" if operator else "integrity-watchdog",
            payload=record.model_dump(mode="json"),
            repo_sha=self._repo_sha,
            ts_unix=ts_unix,
        )
        return record

    def maybe_global(
        self, profile_id: str, *, ts_unix: int, confirmed_request_ids: tuple[str, ...],
    ) -> QuarantineRecord | None:
        """Escalate to global ONLY on cross-request evidence (distinct
        CONFIRMED requests). Returns None when the threshold is not met."""
        distinct = len(set(confirmed_request_ids))
        if distinct < self._global_after:
            return None
        return self.quarantine_profile(
            profile_id,
            reason=f"cross-request evidence: {distinct} distinct confirmed requests",
            ts_unix=ts_unix,
            evidence_events=(),
            scope="global",
        )

    # ------------------------------------------------------------------- read
    def is_quarantined(self, profile_id: str) -> bool:
        for event_type in (EVENT_PROFILE_QUARANTINED, EVENT_GLOBAL_QUARANTINED):
            for event in self._store.events_by_type(event_type, limit=10_000):
                if event.payload.get("profile_id") == profile_id:
                    return True
        return False

    def is_globally_quarantined(self, profile_id: str) -> bool:
        for event in self._store.events_by_type(EVENT_GLOBAL_QUARANTINED, limit=10_000):
            if event.payload.get("profile_id") == profile_id:
                return True
        return False

    def confirmed_request_count(self, profile_id: str) -> int:
        """Distinct requests with CONFIRMED integrity events for this profile."""
        request_ids: set[str] = set()
        for event in self._store.events_by_type("integrity_event", limit=10_000):
            payload = event.payload
            if payload.get("profile_id") == profile_id and payload.get("verdict") == "CONFIRMED":
                request_ids.add(str(payload.get("request_id")))
        return len(request_ids)

    def record_integrity_event(self, event: GenerationIntegrityEvent, *, ts_unix: int) -> int:
        event_id, _created = self._store.append(
            type="integrity_event",
            actor="integrity-watchdog",
            payload=event.model_dump(mode="json"),
            repo_sha=self._repo_sha,
            ts_unix=ts_unix,
        )
        return event_id
