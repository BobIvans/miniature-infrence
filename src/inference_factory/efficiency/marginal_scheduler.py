"""MarginalValueAgentScheduler: spawn agents only for measured value (V2 §7).

An additional agent is admitted only when MEASURED expected accepted-work
value justifies its cost — accept rates come from evaluation evidence (the
ledger's ``evaluation_recorded`` events), never from agent self-assessment.
With no evidence, the decision fails closed: DENY. Queue pressure caps guard
against unbounded fan-out.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel


class SpawnRequest(VersionedModel):
    request_id: str = Field(min_length=1)
    task_class: str = Field(min_length=1)
    expected_accepted_value: float = Field(ge=0.0, description="expected value of accepted work")
    spawn_cost: float = Field(gt=0.0, description="marginal cost of one more agent")
    queue_pressure: float = Field(ge=0.0, le=1.0)
    # MEASURED accept rate for this task class (evaluation evidence); None = unknown.
    measured_accept_rate: float | None = Field(default=None, ge=0.0, le=1.0)

    @model_validator(mode="after")
    def _check(self) -> "SpawnRequest":
        if self.measured_accept_rate is None:
            return self
        return self


class SpawnDecision(VersionedModel):
    request_id: str
    approved: bool
    value_cost_ratio: float
    reason: str = Field(min_length=1)


class MarginalValueAgentScheduler:
    def __init__(
        self,
        *,
        value_margin: float = 1.0,
        max_queue_pressure: float = 0.8,
        min_accept_rate: float = 0.1,
    ) -> None:
        if value_margin <= 0:
            raise ValueError("value_margin must be > 0")
        self._margin = value_margin
        self._max_pressure = max_queue_pressure
        self._min_accept_rate = min_accept_rate
        self._approved = 0
        self._denied = 0
        self._ratios: list[float] = []

    def decide(self, request: SpawnRequest) -> SpawnDecision:
        ratio = request.expected_accepted_value / request.spawn_cost
        self._ratios.append(ratio)
        if request.measured_accept_rate is None:
            self._denied += 1
            return SpawnDecision(
                request_id=request.request_id, approved=False, value_cost_ratio=ratio,
                reason="no measured accept-rate evidence for this task class; fail closed",
            )
        if request.measured_accept_rate < self._min_accept_rate:
            self._denied += 1
            return SpawnDecision(
                request_id=request.request_id, approved=False, value_cost_ratio=ratio,
                reason=f"measured accept rate {request.measured_accept_rate:.2f} below "
                       f"minimum {self._min_accept_rate:.2f}",
            )
        if ratio < self._margin:
            self._denied += 1
            return SpawnDecision(
                request_id=request.request_id, approved=False, value_cost_ratio=ratio,
                reason=f"expected value / cost {ratio:.2f} below margin {self._margin:.2f}",
            )
        if request.queue_pressure > self._max_pressure:
            self._denied += 1
            return SpawnDecision(
                request_id=request.request_id, approved=False, value_cost_ratio=ratio,
                reason=f"queue pressure {request.queue_pressure:.2f} above cap "
                       f"{self._max_pressure:.2f}",
            )
        self._approved += 1
        return SpawnDecision(
            request_id=request.request_id, approved=True, value_cost_ratio=ratio,
            reason="measured value justifies marginal cost within pressure cap",
        )

    def metrics(self) -> dict[str, float]:
        return {
            "approved": self._approved,
            "denied": self._denied,
            "mean_value_cost_ratio": (
                sum(self._ratios) / len(self._ratios) if self._ratios else 0.0
            ),
        }
