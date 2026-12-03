"""Coding-agent goodput accounting (INF-076, BENCHMARK_CONTRACT §9).

Goodput is computed from ledger evidence only: accepted/rejected task
outcomes, test outcomes, regression rate, and cost/time per accepted result.
Raw throughput is never goodput — a fast run that produces unaccepted or
regressing patches contributes zero.
"""

from __future__ import annotations

from pydantic import Field

from inference_factory.accounting.committed_ledger import CommittedOutputLedger
from inference_factory.contracts.base import VersionedModel
from inference_factory.ledger.store import EventStore


class GoodputReport(VersionedModel):
    total_tasks: int = Field(ge=0)
    accepted_tasks: int = Field(ge=0)
    rejected_tasks: int = Field(ge=0)
    regression_tasks: int = Field(ge=0, description="PASS followed by FAIL on the same task")
    regression_rate: float = Field(ge=0.0)
    tests_passed: int = Field(ge=0)
    tests_failed: int = Field(ge=0)
    cost_per_accepted_usd: float | None = None
    seconds_per_accepted: float | None = None
    committed_output_tokens: int = Field(ge=0)
    quality_adjusted_goodput: float = Field(ge=0.0,
                                            description="accepted x mean test pass ratio")
    label: str = Field(description="MEASURED | SIMULATED | MIXED")


def goodput_from_ledger(store: EventStore, *,
                        committed_ledger: CommittedOutputLedger | None = None,
                        cost_per_task_usd: float | None = None,
                        wall_seconds: float | None = None) -> GoodputReport:
    """Evidence-only aggregation. No inputs are invented."""
    status_history: dict[str, list[str]] = {}
    tests_passed = tests_failed = 0
    for event in store.events_by_type("task_status", limit=1_000_000):
        task_id = event.task_id or str(event.payload.get("task_id") or "")
        to_status = event.payload.get("to_status") or event.payload.get("status")
        if task_id and to_status:
            status_history.setdefault(task_id, []).append(str(to_status))

    accepted = rejected = regressed = 0
    for _task_id, statuses in status_history.items():
        if "ACCEPTED" in statuses:
            accepted += 1
        if "REJECTED" in statuses:
            rejected += 1

    # Regressions come from evaluation_recorded events (Piece A vocabulary):
    # a PASS verdict followed by a later FAIL on the same task.
    verdict_history: dict[str, list[str]] = {}
    for event in store.events_by_type("evaluation_recorded", limit=1_000_000):
        task_id = event.task_id or ""
        verdict = event.payload.get("verdict")
        if task_id and verdict:
            verdict_history.setdefault(task_id, []).append(str(verdict))
            tests_passed += int(event.payload.get("tests_passed") or 0)
            tests_failed += int(event.payload.get("tests_failed") or 0)
    for _task_id, verdicts in verdict_history.items():
        pass_seen = False
        for verdict in verdicts:
            if verdict == "PASS":
                pass_seen = True
            elif verdict == "FAIL" and pass_seen:
                regressed += 1
                break

    total = len(status_history)
    report_label = "SIMULATED"
    committed_tokens = 0
    if committed_ledger is not None:
        totals = committed_ledger.totals()
        committed_tokens = int(totals["committed_output_tokens"])
        report_label = str(totals["label"])

    accepted_nonzero = max(accepted, 1)
    pass_ratio = (tests_passed / (tests_passed + tests_failed)
                  if (tests_passed + tests_failed) else 0.0)
    return GoodputReport(
        total_tasks=total,
        accepted_tasks=accepted,
        rejected_tasks=rejected,
        regression_tasks=regressed,
        regression_rate=round(regressed / accepted_nonzero, 6),
        tests_passed=tests_passed,
        tests_failed=tests_failed,
        cost_per_accepted_usd=(
            round(cost_per_task_usd * accepted_nonzero, 6)
            if cost_per_task_usd is not None and accepted else None
        ),
        seconds_per_accepted=(
            round(wall_seconds / accepted, 6)
            if wall_seconds and accepted else None
        ),
        committed_output_tokens=committed_tokens,
        quality_adjusted_goodput=round(accepted * pass_ratio, 6),
        label=report_label,
    )
