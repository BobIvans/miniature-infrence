"""Canonical inference admission authority for the single-GPU service.

This is the INF-087 scheduler. It is deliberately DISTINCT from
``control_plane.scheduler.AgentScheduler`` (agent task lifecycle): no shared
state, no shared limits, no shared telemetry, and a separate event vocabulary
(actor ``inference-admission``). It owns one logical queue per serving process
— one MI300X service, no model pools, no replicas, no second router.

Admission weighs measured and estimated load signals — uncached prefill size,
estimated KV pressure, active decode streams, queue age, observed latency —
never the agent population: thousands of logical waiting sessions are not
active decode streams (INF-062 acceptance).

Fairness: effective priority grows with queue age after a grace period, so a
delayed request is eventually admitted — queues may be delayed, never starved
(INF-087 acceptance 2/5). Backpressure is expressed as QUEUED (never a silent
drop); the only rejection is the explicit fail-closed queue bound.
"""

from __future__ import annotations

import itertools
import time
from collections import deque
from typing import Callable

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.inference.admission.affinity import SessionAffinityTable
from inference_factory.inference.admission.circuit_breaker import (
    BreakerObservation,
    PrefillCircuitBreaker,
)
from inference_factory.inference.backends.types import UsageReport
from inference_factory.inference.kv.accounting import KvPressureReport
from inference_factory.ledger.store import EventStore

INF_TASK_CLASSES = ("LIGHT_ITER", "STANDARD", "HEAVY_CTX")
INF_ADMISSION_OUTCOMES = ("ADMITTED", "QUEUED", "REJECTED_POLICY", "CANCELLED")

ACTOR = "inference-admission"
EVENT_DECISION = "inference_admission_decision"
EVENT_RELEASE = "inference_admission_release"
EVENT_BREAKER = "inference_prefill_breaker"


class ClassBins(VersionedModel):
    """Initial context-class bins — measurement-driven final thresholds later
    (INF-087 acceptance 1: 8K–32K and 128K+ are initial buckets only)."""

    light_max: int = Field(default=8_000, ge=1)
    standard_max: int = Field(default=32_000, ge=1)
    heavy_extreme: int = Field(default=128_000, ge=1)

    @model_validator(mode="after")
    def _ordered(self) -> "ClassBins":
        if not (self.light_max < self.standard_max < self.heavy_extreme):
            raise ValueError("class bins must be strictly increasing")
        return self


def classify_context(context_length: int, bins: ClassBins | None = None) -> str:
    """LIGHT_ITER (1K–8K), STANDARD (8K–32K), HEAVY_CTX (32K–128K and 128K+)."""
    b = bins or ClassBins()
    if context_length <= b.light_max:
        return "LIGHT_ITER"
    if context_length <= b.standard_max:
        return "STANDARD"
    return "HEAVY_CTX"


def is_extreme_context(context_length: int, bins: ClassBins | None = None) -> bool:
    """True beyond the heavy bin (>128K: the '128K+' bucket)."""
    b = bins or ClassBins()
    return context_length > b.heavy_extreme


class InferenceRequest(VersionedModel):
    """One logical model request with its full admission metadata."""

    request_id: str = Field(min_length=1)
    session_id: str = Field(min_length=1)
    task_id: str | None = None
    context_length: int = Field(ge=0)
    estimated_uncached_prefill_tokens: int = Field(default=0, ge=0)
    prefix_cache_identity: str | None = None
    max_output_tokens: int = Field(default=512, ge=1)
    priority: int = Field(default=5, ge=0, le=9, description="9 = most urgent")
    deadline_unix: int | None = None
    profile_id: str = Field(min_length=1)
    task_class: str = "STANDARD"
    worker_role: str = ""
    created_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _check_class(self) -> "InferenceRequest":
        if self.task_class not in INF_TASK_CLASSES:
            raise ValueError(f"unknown task_class {self.task_class!r}; known: {INF_TASK_CLASSES}")
        return self


class AdmissionConfig(VersionedModel):
    """Limits for ONE shared GPU admission authority (bounded logical queues)."""

    max_active_streams: int = Field(default=8, ge=1)
    max_active_heavy_ctx: int = Field(default=2, ge=1)
    protected_decode_streams: int = Field(default=1, ge=0)
    max_output_token_budget: int = Field(default=65_536, ge=1)
    max_queue_depth: int = Field(default=1_000, ge=1)
    aging_grace_seconds: float = Field(default=60.0, ge=0)
    aging_boost_per_minute: float = Field(default=0.5, gt=0)


class AdmissionDecision(VersionedModel):
    decision_id: str
    request_id: str
    session_id: str
    task_class: str
    outcome: str
    reason_codes: tuple[str, ...] = ()
    queue_position: int | None = None
    effective_priority: float | None = None
    kv_source: str = "unavailable"
    ts_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _check_outcome(self) -> "AdmissionDecision":
        if self.outcome not in INF_ADMISSION_OUTCOMES:
            raise ValueError(f"unknown outcome {self.outcome!r}")
        return self


class StreamRecord(VersionedModel):
    """An admitted, currently-active decode stream."""

    request_id: str
    session_id: str
    task_class: str
    profile_id: str
    prefix_cache_identity: str | None = None
    max_output_tokens: int = Field(ge=1)
    admitted_at_unix: int = Field(ge=0)
    completed_at_unix: int | None = None
    observed_tpot_ms: float | None = None


class InferenceAdmissionScheduler:
    """Single-writer admission authority. Every decision is ledger-recorded."""

    def __init__(
        self,
        store: EventStore,
        *,
        config: AdmissionConfig | None = None,
        bins: ClassBins | None = None,
        breaker: PrefillCircuitBreaker | None = None,
        affinity: SessionAffinityTable | None = None,
        kv_pressure: Callable[[InferenceRequest], KvPressureReport | None] | None = None,
        now: Callable[[], int] | None = None,
        repo_sha: str = "unknown",
    ) -> None:
        self._store = store
        self._config = config or AdmissionConfig()
        self._bins = bins or ClassBins()
        self._affinity = affinity or SessionAffinityTable()
        self._kv_pressure = kv_pressure
        self._now = now or (lambda: int(time.time()))
        self._repo_sha = repo_sha
        self._decision_counter = itertools.count(1)
        self._arrival_counter = itertools.count(1)
        self._active: dict[str, StreamRecord] = {}
        self._waiting: dict[str, tuple[InferenceRequest, int, int]] = {}
        self._cancelled: set[str] = set()
        self._observed_tpot: deque[float] = deque(maxlen=32)
        self._baseline_tpot_ms: float | None = None
        self._last_observed_tpot: float | None = None

        def _breaker_record(entry: dict) -> None:
            self._store.append(
                type=EVENT_BREAKER,
                actor=ACTOR,
                payload={
                    "breaker": entry.get("label"),
                    "event": entry["event"],
                    "reason": entry.get("reason"),
                    "ts_unix": entry.get("ts_unix"),
                },
                repo_sha=self._repo_sha,
                ts_unix=int(entry.get("ts_unix") or self._now()),
            )

        self.breaker = breaker or PrefillCircuitBreaker(recorder=_breaker_record)

    # --------------------------------------------------------------- admission
    def admit(self, request: InferenceRequest) -> AdmissionDecision:
        now = int(self._now())
        if request.request_id in self._active or request.request_id in self._waiting:
            raise ValueError(f"duplicate request {request.request_id!r}")
        if request.request_id in self._cancelled:
            return self._decision(request, "CANCELLED", ("cancelled_before_admission",), now)

        kv_report = self._kv_pressure(request) if self._kv_pressure else None
        kv_source = kv_report.source if kv_report else "unavailable"

        reasons: list[str] = []
        prior = self._affinity.lookup(request.session_id)
        if prior is not None and request.prefix_cache_identity is not None:
            if prior.prefix_identity == request.prefix_cache_identity:
                reasons.append("session_affinity_reuse")

        heavy = request.task_class == "HEAVY_CTX"

        # 1. Fail-closed queue bound: never accept unbounded backlog.
        if len(self._waiting) >= self._config.max_queue_depth:
            return self._decision(request, "REJECTED_POLICY", ("queue_full",), now,
                                  kv_source=kv_source)

        # 2. Prefill circuit breaker gates heavy prefill only. HALF_OPEN lets
        #    a single probe admission through; further heavies keep queueing.
        if heavy and self.breaker.state == "HALF_OPEN":
            if not self.breaker.allow_probe(now):
                return self._queue(request, now, kv_source, ("prefill_breaker_probe_pending",))
        elif heavy and self.breaker.blocking(now):
            return self._queue(
                request, now, kv_source,
                ("prefill_breaker_open", self.breaker.trip_reason or "open"),
            )

        # 3. Capacity gates (measured load signals, not agent count).
        active_n = len(self._active)
        if active_n >= self._config.max_active_streams:
            return self._queue(request, now, kv_source, ("active_stream_cap",))

        active_heavy = sum(1 for s in self._active.values() if s.task_class == "HEAVY_CTX")
        if heavy and active_heavy >= self._config.max_active_heavy_ctx:
            return self._queue(request, now, kv_source, ("heavy_ctx_cap",))

        free_slots = self._config.max_active_streams - active_n
        if heavy and free_slots - 1 < self._config.protected_decode_streams:
            return self._queue(request, now, kv_source, ("protected_decode_reserved",))

        # 4. Concurrent output-token budget backpressure.
        committed_budget = sum(s.max_output_tokens for s in self._active.values())
        if committed_budget + request.max_output_tokens > self._config.max_output_token_budget:
            return self._queue(request, now, kv_source, ("output_budget_backpressure",))

        # 5. KV pressure gate (estimated or runtime; the report decides).
        if kv_report is not None and kv_report.available and kv_report.ratio is not None:
            if kv_report.ratio >= 1.0:
                return self._queue(request, now, kv_source, ("kv_pressure",))

        self._activate(request, now)
        return self._decision(request, "ADMITTED", tuple(reasons), now, kv_source=kv_source)

    # ------------------------------------------------------------------- queue
    def _queue(self, request: InferenceRequest, now: int, kv_source: str,
               reasons: tuple[str, ...]) -> AdmissionDecision:
        if request.request_id not in self._waiting:
            self._waiting[request.request_id] = (
                request, next(self._arrival_counter), now,
            )
        position = self._queue_position(request, now)
        return self._decision(request, "QUEUED", reasons, now, kv_source=kv_source,
                              queue_position=position)

    def _queue_position(self, request: InferenceRequest, now: int) -> int:
        for pos, (req, _eff) in enumerate(self._ranked_waiting(now), start=1):
            if req.request_id == request.request_id:
                return pos
        return len(self._waiting)

    def _effective_priority(self, request: InferenceRequest, now: int) -> float:
        """Aging is driven by QUEUE WAIT (enqueue time), not request creation:
        a request that never waited gains no boost."""
        entry = self._waiting.get(request.request_id)
        wait = max(0.0, now - entry[2] - self._config.aging_grace_seconds) if entry else 0.0
        boost = self._config.aging_boost_per_minute * (wait / 60.0)
        return request.priority + boost

    def _ranked_waiting(self, now: int) -> list[tuple[InferenceRequest, float]]:
        ranked = [
            (req, self._effective_priority(req, now))
            for (req, _seq, _enq) in self._waiting.values()
        ]
        enq = {rid: enq for rid, (_r, _s, enq) in self._waiting.items()}
        ranked.sort(key=lambda pair: (-pair[1], enq[pair[0].request_id], pair[0].request_id))
        return ranked

    def drain(self) -> list[AdmissionDecision]:
        """Promote waiting requests into free capacity. Aging guarantees
        progress: the queue may delay, never starve."""
        now = int(self._now())
        promoted: list[AdmissionDecision] = []
        for request, _eff in self._ranked_waiting(now):
            if request.request_id not in self._waiting:
                continue  # already promoted in this pass
            # admit() forbids queue membership, so dequeue first; a QUEUED
            # outcome re-enqueues via _queue with ranking preserved by age.
            self._waiting.pop(request.request_id, None)
            decision = self.admit(request)
            promoted.append(decision)
            if decision.outcome == "QUEUED":
                break  # still saturated: aging keeps the order stable
        return promoted

    # --------------------------------------------------------------- lifecycle
    def cancel(self, request_id: str, *, reason: str = "operator") -> AdmissionDecision | None:
        """Cancel a waiting or active request; frees capacity either way."""
        now = int(self._now())
        self._cancelled.add(request_id)
        record = self._active.pop(request_id, None)
        waiting = self._waiting.pop(request_id, None)
        if record is not None:
            request = InferenceRequest(
                request_id=record.request_id,
                session_id=record.session_id,
                context_length=0,
                profile_id=record.profile_id,
                task_class=record.task_class,
                max_output_tokens=record.max_output_tokens,
                created_at_unix=record.admitted_at_unix,
            )
        elif waiting is not None:
            request = waiting[0]
        else:
            return None
        return self._decision(request, "CANCELLED", (f"cancelled:{reason}",), now)

    def complete(
        self,
        request_id: str,
        *,
        usage: UsageReport | None = None,
        wall_seconds: float | None = None,
        tpot_ms: float | None = None,
    ) -> StreamRecord | None:
        """Release a stream, record observed latency, feed the breaker, drain."""
        now = int(self._now())
        record = self._active.pop(request_id, None)
        if record is None:
            return None
        record = record.model_copy(
            update={"completed_at_unix": now, "observed_tpot_ms": tpot_ms}
        )
        if tpot_ms is not None:
            self._observed_tpot.append(float(tpot_ms))
            self._last_observed_tpot = float(tpot_ms)

        # Probe outcome reporting (hysteresis loop closure): a heavy stream
        # finishing while HALF_OPEN reports measured healthiness.
        if (
            self.breaker.state == "HALF_OPEN"
            and record.task_class == "HEAVY_CTX"
            and tpot_ms is not None
        ):
            baseline = self._baseline_tpot_ms
            healthy = True
            if baseline is not None and baseline > 0:
                ratio = float(tpot_ms) / baseline
                healthy = ratio < self.breaker.thresholds.tpot_degradation_ratio
            self.breaker.report_probe(now, healthy=healthy)

        self._store.append(
            type=EVENT_RELEASE, actor=ACTOR,
            payload={
                "request_id": request_id,
                "session_id": record.session_id,
                "task_class": record.task_class,
                "wall_seconds": wall_seconds,
                "observed_tpot_ms": tpot_ms,
                "usage_measured": bool(usage and usage.measured),
                "input_tokens": usage.input_tokens if usage else None,
                "output_tokens": usage.output_tokens if usage else None,
                "cached_input_tokens": usage.cached_input_tokens if usage else None,
            },
            repo_sha=self._repo_sha,
            ts_unix=now,
        )
        self._feed_breaker(now)
        self.drain()
        return record

    def set_tpot_baseline(self, tpot_ms: float) -> None:
        """Declare the measured healthy baseline for TPOT-degradation trips."""
        self._baseline_tpot_ms = float(tpot_ms)

    # -------------------------------------------------------------- telemetry
    def active_streams(self) -> tuple[StreamRecord, ...]:
        """Currently admitted, active decode streams (public read accessor)."""
        return tuple(self._active.values())

    def telemetry(self) -> dict:
        """Distinct inference telemetry (never mixed with agent-task state)."""
        now = int(self._now())
        active_by_class = {c: 0 for c in INF_TASK_CLASSES}
        for s in self._active.values():
            active_by_class[s.task_class] += 1
        waiting_by_class = {c: 0 for c in INF_TASK_CLASSES}
        for (req, _seq, _enq) in self._waiting.values():
            waiting_by_class[req.task_class] += 1
        oldest_wait = None
        if self._waiting:
            oldest = min(enq for (_req, _s, enq) in self._waiting.values())
            oldest_wait = max(0.0, now - oldest)
        return {
            "active_streams": len(self._active),
            "active_by_class": active_by_class,
            "waiting_sessions": len(self._waiting),
            "waiting_by_class": waiting_by_class,
            "oldest_wait_seconds": oldest_wait,
            "observed_avg_tpot_ms": (
                sum(self._observed_tpot) / len(self._observed_tpot)
                if self._observed_tpot else None
            ),
            "breaker_state": self.breaker.state,
            "protected_decode_streams": self._config.protected_decode_streams,
            "max_active_streams": self._config.max_active_streams,
        }

    # ---------------------------------------------------------------- internal
    def _activate(self, request: InferenceRequest, now: int) -> None:
        record = StreamRecord(
            request_id=request.request_id,
            session_id=request.session_id,
            task_class=request.task_class,
            profile_id=request.profile_id,
            prefix_cache_identity=request.prefix_cache_identity,
            max_output_tokens=request.max_output_tokens,
            admitted_at_unix=now,
        )
        self._active[request.request_id] = record
        if request.prefix_cache_identity:
            self._affinity.bind(
                request.session_id, request.prefix_cache_identity,
                request.profile_id, now=now,
            )

    def _decision(self, request: InferenceRequest, outcome: str, reasons: tuple[str, ...],
                  now: int, *, kv_source: str = "unavailable",
                  queue_position: int | None = None) -> AdmissionDecision:
        decision = AdmissionDecision(
            decision_id=f"inadm-{next(self._decision_counter):06d}",
            request_id=request.request_id,
            session_id=request.session_id,
            task_class=request.task_class,
            outcome=outcome,
            reason_codes=reasons,
            effective_priority=self._effective_priority(request, now),
            kv_source=kv_source,
            ts_unix=now,
            queue_position=queue_position,
        )
        self._store.append(
            type=EVENT_DECISION, actor=ACTOR,
            payload={
                "decision_id": decision.decision_id,
                "request_id": request.request_id,
                "session_id": request.session_id,
                "task_class": request.task_class,
                "outcome": outcome,
                "reason_codes": list(reasons),
                "queue_position": decision.queue_position,
                "active_streams": len(self._active),
            },
            repo_sha=self._repo_sha,
            ts_unix=now,
        )
        return decision

    def _feed_breaker(self, now: int) -> None:
        """Derive breaker observations from measured signals only (latest
        observed TPOT — recent behavior is what saturation looks like)."""
        oldest_wait = None
        if self._waiting:
            oldest = min(enq for (_req, _s, enq) in self._waiting.values())
            oldest_wait = max(0.0, now - oldest)
        observed = getattr(self, "_last_observed_tpot", None)
        self.breaker.observe(
            BreakerObservation(
                ts_unix=now,
                tpot_ms_observed=observed,
                tpot_ms_baseline=self._baseline_tpot_ms,
                oldest_queue_age_seconds=oldest_wait,
                kv_pressure_ratio=None,
                committed_goodput_ratio=None,
            )
        )
