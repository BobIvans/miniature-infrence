"""Committed-output credit ledger (TASK_001 §1, BENCHMARK_CONTRACT §2/§7).

Committed-output credit exists ONLY after both gates pass:
1. the generation-integrity gate — the attempt's final watchdog verdict is OK;
2. the evaluation gate — an independent EvaluationReceipt with verdict PASS.

Rejected drafts, cancelled attempts, invalidated (tripped) attempts and
duplicate retries NEVER increase committed metrics. Credit is idempotent per
attempt (ledger idempotency keys) — retrying a credit never double-counts.
Every credit record carries the MEASURED/SIMULATED label and the exact
source, so offline receipts are never mistaken for MI300X evidence.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.accounting.counters import CounterSet
from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.ledger.store import EventStore

EVENT_CREDIT = "committed_output_credit"


class CreditRecord(VersionedModel):
    attempt_id: str = Field(min_length=1)
    task_id: str = Field(min_length=1)
    request_id: str = Field(min_length=1)
    profile_id: str = Field(min_length=1)
    committed_output_tokens: int = Field(ge=0)
    code_output_tokens: int | None = None
    reasoning_output_tokens: int | None = None
    wall_seconds: float = Field(gt=0)
    label: str = Field(description="MEASURED | SIMULATED")
    measured: bool = False
    event_id: int = Field(ge=1)

    @model_validator(mode="after")
    def _check_label(self) -> "CreditRecord":
        if self.label not in ("MEASURED", "SIMULATED"):
            raise ValueError(f"label must be MEASURED or SIMULATED, got {self.label!r}")
        return self


class CommittedOutputLedger:
    def __init__(self, store: EventStore, *, repo_sha: str = "unknown") -> None:
        self._store = store
        self._repo_sha = repo_sha

    def credit_attempt(
        self,
        *,
        attempt_id: str,
        task_id: str,
        request_id: str,
        profile_id: str,
        counters: CounterSet,
        integrity_verdict: str,
        evaluation_receipt: EvaluationReceipt | None,
        wall_seconds: float,
        ts_unix: int,
    ) -> CreditRecord | None:
        """Grant committed-output credit, or return None with no event.

        Gates (all must hold):
        - counters.output_tokens is available (never synthesized);
        - integrity_verdict == "OK";
        - evaluation_receipt.verdict == "PASS" (independent evaluator).
        """
        if counters.output_tokens is None:
            return None  # UNAVAILABLE usage is never credited
        if integrity_verdict != "OK":
            return None
        if evaluation_receipt is None or evaluation_receipt.verdict != "PASS":
            return None

        committed = counters.committed_output()
        record = CreditRecord(
            attempt_id=attempt_id,
            task_id=task_id,
            request_id=request_id,
            profile_id=profile_id,
            committed_output_tokens=committed or 0,
            code_output_tokens=counters.code_output_tokens,
            reasoning_output_tokens=counters.reasoning_output_tokens,
            wall_seconds=wall_seconds,
            label="MEASURED" if counters.measured else "SIMULATED",
            measured=counters.measured,
            event_id=1,
        )
        event_id, created = self._store.append(
            type=EVENT_CREDIT,
            actor="accounting",
            payload=record.model_dump(mode="json"),
            task_id=task_id,
            idempotency_key=f"credit:{attempt_id}",
            repo_sha=self._repo_sha,
            ts_unix=ts_unix,
            strict=False,
        )
        if not created:
            return None  # duplicate credit for the same attempt: never double-count
        return record.model_copy(update={"event_id": event_id})

    # ------------------------------------------------------------------- read
    def totals(self) -> dict:
        """Aggregate committed metrics from credit events only."""
        committed = code = reasoning = 0
        measured = simulated = 0
        for event in self._store.events_by_type(EVENT_CREDIT, limit=1_000_000):
            payload = event.payload
            committed += int(payload.get("committed_output_tokens") or 0)
            if payload.get("code_output_tokens") is not None:
                code += int(payload["code_output_tokens"])
            if payload.get("reasoning_output_tokens") is not None:
                reasoning += int(payload["reasoning_output_tokens"])
            if payload.get("measured"):
                measured += 1
            else:
                simulated += 1
        return {
            "committed_output_tokens": committed,
            "code_output_tokens": code or None,
            "reasoning_output_tokens": reasoning or None,
            "credited_attempts": measured + simulated,
            "measured_attempts": measured,
            "simulated_attempts": simulated,
            "label": "MEASURED" if measured and not simulated
            else ("SIMULATED" if simulated and not measured else "MIXED"),
        }

    def has_credit(self, attempt_id: str) -> bool:
        for event in self._store.events_by_type(EVENT_CREDIT, limit=1_000_000):
            if event.payload.get("attempt_id") == attempt_id:
                return True
        return False
