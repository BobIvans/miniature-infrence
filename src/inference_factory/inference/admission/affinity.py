"""Session→cache affinity across tool turns (INF-087 deliverable 2).

A logical agent session spans many model requests; preserving its prefix-cache
identity across tool turns avoids avoidable prefill work. Movement of a session
to a different cache identity is allowed only with a safe KV/state handoff OR
an explicitly declared measured cache-miss cost — never silently (INF-087
acceptance 4). This module records affinity and gates movement; it is not a
router and creates no second scheduler.
"""

from __future__ import annotations

from pydantic import Field

from inference_factory.contracts.base import VersionedModel


class AffinityRecord(VersionedModel):
    session_id: str = Field(min_length=1)
    prefix_identity: str = Field(min_length=1)
    profile_id: str = Field(min_length=1)
    bound_at_unix: int = Field(ge=0)
    last_used_unix: int = Field(ge=0)
    turns: int = Field(default=1, ge=1)


class CacheMovementPlan(VersionedModel):
    session_id: str
    from_identity: str | None
    to_identity: str
    reuse: bool
    requires_handoff: bool
    declared_miss_tokens: int | None = None


class SessionAffinityTable:
    """In-memory affinity state for one serving process (single GPU service)."""

    def __init__(self) -> None:
        self._by_session: dict[str, AffinityRecord] = {}

    def bind(
        self, session_id: str, prefix_identity: str, profile_id: str, *, now: int
    ) -> AffinityRecord:
        prior = self._by_session.get(session_id)
        if prior is not None and prior.prefix_identity == prefix_identity:
            record = AffinityRecord(
                session_id=session_id,
                prefix_identity=prefix_identity,
                profile_id=profile_id,
                bound_at_unix=prior.bound_at_unix,
                last_used_unix=now,
                turns=prior.turns + 1,
            )
        else:
            record = AffinityRecord(
                session_id=session_id,
                prefix_identity=prefix_identity,
                profile_id=profile_id,
                bound_at_unix=now,
                last_used_unix=now,
            )
        self._by_session[session_id] = record
        return record

    def lookup(self, session_id: str) -> AffinityRecord | None:
        return self._by_session.get(session_id)

    def forget(self, session_id: str) -> None:
        self._by_session.pop(session_id, None)

    def plan_movement(
        self,
        session_id: str,
        to_identity: str,
        *,
        handoff_ok: bool = False,
        declared_miss_tokens: int | None = None,
    ) -> CacheMovementPlan:
        """Plan moving a session to another cache identity — fail closed.

        INF-087 acceptance 4: movement requires a safe KV/state handoff OR a
        declared (measured) cache-miss cost. Without either, this raises
        instead of guessing.
        """
        prior = self._by_session.get(session_id)
        from_identity = prior.prefix_identity if prior else None
        if from_identity == to_identity:
            return CacheMovementPlan(
                session_id=session_id,
                from_identity=from_identity,
                to_identity=to_identity,
                reuse=True,
                requires_handoff=False,
            )
        if from_identity is None:
            # Fresh session: nothing to hand off, no movement cost to declare.
            return CacheMovementPlan(
                session_id=session_id,
                from_identity=None,
                to_identity=to_identity,
                reuse=False,
                requires_handoff=False,
            )
        if not handoff_ok and declared_miss_tokens is None:
            raise ValueError(
                f"session {session_id!r} movement to {to_identity!r} requires an explicit "
                "safe KV/state handoff or a declared cache-miss cost (INF-087)"
            )
        return CacheMovementPlan(
            session_id=session_id,
            from_identity=from_identity,
            to_identity=to_identity,
            reuse=False,
            requires_handoff=handoff_ok and declared_miss_tokens is None,
            declared_miss_tokens=declared_miss_tokens,
        )
