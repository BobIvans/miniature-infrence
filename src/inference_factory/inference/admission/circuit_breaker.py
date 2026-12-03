"""Prefill-saturation circuit breaker with hysteresis (INF-087 deliverable 4).

The breaker pauses NEW heavy-prefill admissions when measured signals indicate
decode saturation (TPOT degradation, queue-age growth, KV pressure or a drop
in committed goodput). It resumes only after sustained measured recovery.
Every trip, recovery attempt and resume is recorded through the injected
recorder (the scheduler writes these to the evidence ledger).

Anti-oscillation rules:
- resume requires the offending signals to stay healthy for a full
  ``recovery_window_seconds``;
- after a resume, a single tripping observation is not enough — the condition
  must persist across two consecutive observations during the resume cooldown.

The breaker never starves: while OPEN only heavy prefill is paused; lighter
classes keep flowing, and OPEN auto-progresses to HALF_OPEN once the minimum
open time and a healthy recovery window have both elapsed.
"""

from __future__ import annotations

from collections import deque
from typing import Callable

from pydantic import Field

from inference_factory.contracts.base import VersionedModel

BREAKER_STATES = ("CLOSED", "OPEN", "HALF_OPEN")

TRIP_SIGNALS = (
    "tpot_degradation",
    "queue_age_growth",
    "kv_pressure",
    "goodput_drop",
)


class BreakerThresholds(VersionedModel):
    """Asymmetric trip/recover thresholds. Initial values; measurement-driven later."""

    tpot_degradation_ratio: float = Field(default=2.0, gt=1.0)
    queue_age_seconds: float = Field(default=120.0, gt=0)
    kv_pressure_ratio: float = Field(default=0.95, gt=0, le=1.0)
    goodput_drop_ratio: float = Field(default=0.5, gt=0, le=1.0)
    min_open_seconds: float = Field(default=30.0, ge=0)
    recovery_window_seconds: float = Field(default=60.0, gt=0)
    resume_cooldown_seconds: float = Field(default=60.0, ge=0)


class BreakerObservation(VersionedModel):
    """One measured observation. Absent measurements are None (UNAVAILABLE)."""

    ts_unix: int = Field(ge=0)
    tpot_ms_observed: float | None = None
    tpot_ms_baseline: float | None = None
    oldest_queue_age_seconds: float | None = None
    kv_pressure_ratio: float | None = None
    committed_goodput_ratio: float | None = None


class PrefillCircuitBreaker:
    """Hysteresis breaker for heavy-prefill admissions."""

    def __init__(
        self,
        thresholds: BreakerThresholds | None = None,
        *,
        recorder: Callable[[dict], None] | None = None,
        label: str = "heavy-prefill",
    ) -> None:
        self.thresholds = thresholds or BreakerThresholds()
        self.label = label
        self._recorder = recorder
        self._state = "CLOSED"
        self._opened_at: float | None = None
        self._half_open_at: float | None = None
        self._resumed_at: float | None = None
        self._trip_reason: str | None = None
        self._healthy_since: float | None = None
        self._probe_allowed = False
        self._history: list[dict] = []

    # ------------------------------------------------------------------ state
    @property
    def state(self) -> str:
        return self._state

    @property
    def trip_reason(self) -> str | None:
        return self._trip_reason

    @property
    def history(self) -> tuple[dict, ...]:
        return tuple(self._history)

    def blocking(self, ts_unix: float) -> bool:
        """True while new heavy prefill must be paused (OPEN state)."""
        return self._state == "OPEN"

    def allow_probe(self, ts_unix: float) -> bool:
        """HALF_OPEN permits a single probe admission."""
        if self._state == "HALF_OPEN" and not self._probe_allowed:
            self._probe_allowed = True
            self._record(ts_unix, "probe_allowed", {"reason": "half_open_probe"})
            return True
        return False

    # ------------------------------------------------------------- observation
    def observe(self, obs: BreakerObservation) -> str | None:
        """Feed one measured observation. Returns the trip signal if tripped."""
        ts = float(obs.ts_unix)
        signals = self._tripping_signals(obs)

        if self._state == "CLOSED":
            if signals and self._trip_permitted(ts, signals):
                self._trip(ts, signals[0])
                return self._trip_reason
            return None

        if self._state == "OPEN":
            if signals:
                self._healthy_since = None
                return None  # still saturated: stay OPEN, extend nothing
            if self._healthy_since is None:
                self._healthy_since = ts
            recovered_for = ts - self._healthy_since
            opened_at = self._opened_at
            opened_for = ts - opened_at if opened_at is not None else 0.0
            if (
                opened_for >= self.thresholds.min_open_seconds
                and recovered_for >= self.thresholds.recovery_window_seconds
            ):
                self._state = "HALF_OPEN"
                self._half_open_at = ts
                self._probe_allowed = False
                self._record(ts, "half_open", {"reason": "sustained_recovery"})
            return None

        # HALF_OPEN: an unhealthy probe observation re-opens immediately.
        if signals:
            self._trip(ts, signals[0])
            return self._trip_reason
        return None

    def report_probe(self, ts_unix: float, *, healthy: bool) -> str | None:
        """Report the outcome of the HALF_OPEN probe admission."""
        if self._state != "HALF_OPEN":
            return None
        if healthy:
            self._state = "CLOSED"
            self._resumed_at = float(ts_unix)
            self._trip_reason = None
            self._healthy_since = None
            self._record(float(ts_unix), "resumed", {"reason": "probe_healthy"})
            return None
        self._trip(float(ts_unix), "probe_unhealthy")
        return self._trip_reason

    # ---------------------------------------------------------------- internal
    def _tripping_signals(self, obs: BreakerObservation) -> list[str]:
        th = self.thresholds
        hits: list[str] = []
        if (
            obs.tpot_ms_observed is not None
            and obs.tpot_ms_baseline is not None
            and obs.tpot_ms_baseline > 0
            and obs.tpot_ms_observed / obs.tpot_ms_baseline >= th.tpot_degradation_ratio
        ):
            hits.append("tpot_degradation")
        if (
            obs.oldest_queue_age_seconds is not None
            and obs.oldest_queue_age_seconds >= th.queue_age_seconds
        ):
            hits.append("queue_age_growth")
        if (
            obs.kv_pressure_ratio is not None
            and obs.kv_pressure_ratio >= th.kv_pressure_ratio
        ):
            hits.append("kv_pressure")
        if (
            obs.committed_goodput_ratio is not None
            and obs.committed_goodput_ratio <= th.goodput_drop_ratio
        ):
            hits.append("goodput_drop")
        return hits

    def _trip_permitted(self, ts: float, signals: list[str]) -> bool:
        """Anti-oscillation: right after a resume a single observation may not
        re-trip the breaker; the condition must persist across two consecutive
        observations during the resume cooldown."""
        if self._resumed_at is None:
            return True
        within_cooldown = ts - self._resumed_at <= self.thresholds.resume_cooldown_seconds
        if not within_cooldown:
            return True
        # Require the same signal seen on the previous observation too.
        last = next((h for h in reversed(self._history) if h["event"] == "observe"), None)
        if last is None or last.get("signals") != signals:
            self._record(ts, "observe", {"signals": signals, "suppressed": True})
            return False
        return True

    def _trip(self, ts: float, reason: str) -> None:
        self._state = "OPEN"
        self._opened_at = ts
        self._trip_reason = reason
        self._healthy_since = None
        self._probe_allowed = False
        self._half_open_at = None
        self._record(ts, "tripped", {"reason": reason, "label": self.label})

    def _record(self, ts: float, event: str, payload: dict) -> None:
        entry = {"ts_unix": ts, "event": event, "label": self.label, **payload}
        self._history.append(entry)
        if self._recorder is not None:
            self._recorder(entry)
