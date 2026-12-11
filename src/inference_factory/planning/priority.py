"""Build a lazy, explainable next-action queue from a task dependency graph.

Ranking is a deterministic projection, not permission to dispatch. The
canonical Mission API must still validate TaskSpec, budget, grants and leases.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

_PRIORITY_WEIGHT = {"P0": 1000, "P1": 800, "P2": 600, "P3": 400, "P4": 200}
_RISK_PENALTY = {"LOW": 0, "MODERATE": 5, "HIGH": 15, "CRITICAL": 25}
_DONE = {"DONE", "COMPLETED", "ACCEPTED", "IMPLEMENTED_VERIFIED"}
_TERMINAL = _DONE | {"CANCELLED", "SUPERSEDED", "REJECTED"}


def _bounded_number(value: Any, low: float, high: float, default: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return min(high, max(low, number))


def rank_next_actions(
    tasks: Sequence[Mapping[str, Any]],
    *,
    completed_task_ids: Sequence[str] = (),
    blocked_task_ids: Sequence[str] = (),
    limit: int | None = None,
) -> list[dict[str, Any]]:
    """Rank tasks with dependency/readiness reasons; never dispatch or spawn agents.

    Optional task fields: priority_band (P0-P4), urgency and impact (0-5),
    acceptance_confidence (0-1), estimated_hours, risk_tier and dependencies.
    Missing estimates are neutral and explicitly reported, never invented.
    """
    if limit is not None and limit < 0:
        raise ValueError("limit must be >= 0")

    task_by_id: dict[str, Mapping[str, Any]] = {}
    for task in tasks:
        task_id = task.get("task_id") or task.get("id")
        if not isinstance(task_id, str) or not task_id.strip():
            raise ValueError("every task requires task_id or id")
        if task_id in task_by_id:
            raise ValueError(f"duplicate task ID: {task_id}")
        task_by_id[task_id] = task

    completed = set(completed_task_ids)
    explicitly_blocked = set(blocked_task_ids)
    downstream_count = {task_id: 0 for task_id in task_by_id}
    for task in task_by_id.values():
        dependencies = task.get("dependencies", [])
        if not isinstance(dependencies, (list, tuple)):
            raise ValueError("task dependencies must be a list")
        for dependency in dependencies:
            if dependency in downstream_count:
                downstream_count[dependency] += 1

    ranked: list[dict[str, Any]] = []
    for task_id, task in task_by_id.items():
        state = str(task.get("status", "READY")).upper()
        if state in _TERMINAL:
            continue

        dependencies = list(task.get("dependencies", []))
        missing_dependencies = [dep for dep in dependencies if dep not in completed]
        unknown_dependencies = [
            dep for dep in dependencies if dep not in task_by_id and dep not in completed
        ]
        reason_codes: list[str] = []
        if task_id in explicitly_blocked or state in {
            "BLOCKED", "PAUSED", "WAITING_PERMISSION", "WAITING_BUDGET"
        }:
            readiness = "BLOCKED"
            reason_codes.append("EXPLICITLY_BLOCKED_OR_PAUSED")
        elif unknown_dependencies:
            readiness = "BLOCKED"
            reason_codes.append("UNKNOWN_DEPENDENCY_REFERENCE")
        elif missing_dependencies:
            readiness = "BLOCKED"
            reason_codes.append("DEPENDENCIES_NOT_COMPLETE")
        else:
            readiness = "READY_FOR_ADMISSION"
            reason_codes.append("DEPENDENCIES_SATISFIED")

        band = str(task.get("priority_band", task.get("priority", "P3"))).upper()
        base = _PRIORITY_WEIGHT.get(band, 200)
        urgency = _bounded_number(task.get("urgency"), 0, 5, 0)
        impact = _bounded_number(task.get("impact"), 0, 5, 0)
        confidence = _bounded_number(task.get("acceptance_confidence"), 0, 1, 0.5)
        estimate_value = task.get("estimated_hours")
        estimate_known = estimate_value is not None
        estimate = _bounded_number(estimate_value, 0, 1000, 0) if estimate_known else 0
        risk = str(task.get("risk_tier", "MODERATE")).upper()
        risk_penalty = _RISK_PENALTY.get(risk, 15)
        unblock = downstream_count[task_id]
        effort_penalty = min(estimate, 40) * 2 if estimate_known else 0
        confidence_bonus = round(confidence * 20)
        urgency_bonus = round(urgency * 20)
        impact_bonus = round(impact * 15)
        unblock_bonus = min(unblock, 10) * 12
        score = (
            base + urgency_bonus + impact_bonus + confidence_bonus + unblock_bonus
            - effort_penalty - risk_penalty
        )

        if unblock:
            reason_codes.append("UNBLOCKS_DOWNSTREAM_TASKS")
        if not estimate_known:
            reason_codes.append("EFFORT_ESTIMATE_UNKNOWN")
        if risk in {"HIGH", "CRITICAL"}:
            reason_codes.append("REVIEW_BEFORE_ADMISSION")
        if readiness != "READY_FOR_ADMISSION":
            reason_codes.append("NOT_DISPATCHABLE")

        ranked.append({
            "task_id": task_id,
            "title": str(task.get("title", task_id)),
            "readiness": readiness,
            "priority_band": band if band in _PRIORITY_WEIGHT else "P3",
            "score": score,
            "score_breakdown": {
                "priority_base": base,
                "urgency_bonus": urgency_bonus,
                "impact_bonus": impact_bonus,
                "confidence_bonus": confidence_bonus,
                "downstream_unblock_bonus": unblock_bonus,
                "effort_penalty": effort_penalty,
                "risk_penalty": risk_penalty,
            },
            "direct_downstream_count": unblock,
            "missing_dependencies": missing_dependencies,
            "unknown_dependencies": unknown_dependencies,
            "reason_codes": reason_codes,
            "dispatch_authorized": False,
        })

    ranked.sort(key=lambda item: (
        item["readiness"] == "READY_FOR_ADMISSION",
        item["score"],
        item["direct_downstream_count"],
        item["task_id"],
    ), reverse=True)
    return ranked if limit is None else ranked[:limit]
