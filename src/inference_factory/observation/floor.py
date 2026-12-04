"""Read-only agent-floor and previous-iteration context projections.

This module deliberately owns no database, queue, lease, or execution state.
It projects records supplied by Miniature's canonical EventStore. A session is
not reported as live merely because it was planned or dispatched: a fresh
worker heartbeat and host-process observation are both required.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from typing import Any


_TERMINAL_EVENTS = {
    "agent.session.finished": "COMPLETED",
    "agent.session.failed": "FAILED",
    "agent.session.stopped": "STOPPED",
}
_START_EVENTS = {"agent.session.started", "worker_started"}
_HEARTBEAT_EVENTS = {"agent.heartbeat", "worker_heartbeat"}
_PROCESS_EVENTS = {"agent.process.observed", "worker_process_observed"}
_ACTIVITY_EVENTS = {"agent.activity"}
_TOOL_STARTED_EVENTS = {"agent.tool.started"}
_TOOL_FINISHED_EVENTS = {"agent.tool.finished"}
_CHECKPOINT_EVENTS = {"agent.checkpoint.saved", "checkpoint_saved"}
_ARTIFACT_EVENTS = {"agent.artifact.saved", "artifact_saved"}
_DISPATCH_EVENTS = {"swarm_task_dispatched"}
_LEASE_EVENTS = {"task_leased"}
_TASK_STATUS_EVENTS = {"task_status"}
_SUBMIT_EVENTS = {"attempt_submitted"}

_CONTEXT_OMISSIONS = (
    "Source and artifact bytes are not embedded; resolve their references through "
    "the authorized source/artifact API.",
    "Private model reasoning and full prompt transcripts are intentionally excluded.",
)


def _value(record: Any, name: str, default: Any = None) -> Any:
    if isinstance(record, Mapping):
        return record.get(name, default)
    return getattr(record, name, default)


def _payload(record: Any) -> dict[str, Any]:
    value = _value(record, "payload", {})
    return dict(value) if isinstance(value, Mapping) else {}


def _as_text(value: Any, default: str = "") -> str:
    return value if isinstance(value, str) and value.strip() else default


def _as_int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _string_list(value: Any) -> list[str]:
    if not isinstance(value, (list, tuple, set)):
        return []
    result: list[str] = []
    for item in value:
        if isinstance(item, str) and item.strip() and item not in result:
            result.append(item)
        elif isinstance(item, Mapping):
            candidate = item.get("source_id") or item.get("artifact_id") or item.get("id")
            if isinstance(candidate, str) and candidate.strip() and candidate not in result:
                result.append(candidate)
    return result


@dataclass(frozen=True)
class AgentCard:
    """One observed worker session; values are evidence labels, not guesses."""

    session_id: str
    mission_id: str | None
    run_id: str | None
    task_id: str
    agent_id: str
    worker_id: str
    state: str
    phase: str
    current_activity: str | None
    current_tool: str | None
    repo_sha: str | None
    base_sha: str | None
    worktree: str | None
    owned_paths: tuple[str, ...]
    started_at_unix: int | None
    last_event_at_unix: int
    last_heartbeat_at_unix: int | None
    heartbeat_age_seconds: int | None
    heartbeat_fresh: bool
    host_process_observed: bool
    host_process_status: str
    host_process_observed_at_unix: int | None
    host_process_age_seconds: int | None
    host_process_fresh: bool
    live_confirmed: bool
    evidence_status: tuple[str, ...]
    artifact_ids: tuple[str, ...]
    event_count: int
    latest_event_id: int

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class FloorSnapshot:
    """A bounded point-in-time view derived from canonical event records."""

    generated_at_unix: int
    cursor_after: int
    agents: tuple[AgentCard, ...]
    counts: dict[str, int]

    def as_dict(self) -> dict[str, Any]:
        return {
            "generated_at_unix": self.generated_at_unix,
            "cursor_after": self.cursor_after,
            "agents": [agent.as_dict() for agent in self.agents],
            "counts": dict(self.counts),
        }


def build_floor_snapshot(
    events: Sequence[Any],
    *,
    now_unix: int,
    stale_after_seconds: int = 45,
    mission_id: str | None = None,
) -> FloorSnapshot:
    """Project event rows into agent cards without creating or mutating state.

    Input events may be EventStore dataclasses or mapping-shaped event records.
    New worker instrumentation should use the agent.* event names above.
    The existing swarm_task_dispatched, task_leased, attempt_submitted and
    evaluation_recorded events are accepted as legacy evidence, but they
    cannot prove that a process is alive.
    """
    if stale_after_seconds < 1:
        raise ValueError("stale_after_seconds must be >= 1")

    ordered = sorted(events, key=lambda item: _as_int(_value(item, "id"), 0))
    run_by_task_worker: dict[tuple[str, str], str] = {}
    sessions: dict[str, dict[str, Any]] = {}
    cursor_after = 0

    for event in ordered:
        event_id = _as_int(_value(event, "id"), 0)
        cursor_after = max(cursor_after, event_id)
        event_type = _as_text(_value(event, "type") or _value(event, "event_type"))
        payload = _payload(event)
        task_id = _as_text(_value(event, "task_id") or payload.get("task_id"))
        worker_id = _as_text(payload.get("worker_id") or _value(event, "actor"))

        if event_type in _DISPATCH_EVENTS and task_id and worker_id:
            dispatched_run = _as_text(payload.get("run_id"))
            if dispatched_run:
                run_by_task_worker[(task_id, worker_id)] = dispatched_run

        recognized = (
            event_type in _START_EVENTS
            or event_type in _HEARTBEAT_EVENTS
            or event_type in _PROCESS_EVENTS
            or event_type in _ACTIVITY_EVENTS
            or event_type in _TOOL_STARTED_EVENTS
            or event_type in _TOOL_FINISHED_EVENTS
            or event_type in _TERMINAL_EVENTS
            or event_type in _DISPATCH_EVENTS
            or event_type in _LEASE_EVENTS
            or event_type in _TASK_STATUS_EVENTS
            or event_type in _SUBMIT_EVENTS
            or event_type in _CHECKPOINT_EVENTS
            or event_type in _ARTIFACT_EVENTS
        )
        if not recognized or not task_id or not worker_id:
            continue

        event_mission = _as_text(
            _value(event, "goal_id") or payload.get("mission_id") or payload.get("goal_id")
        ) or None
        if mission_id is not None and event_mission != mission_id:
            continue

        run_id = _as_text(
            payload.get("run_id") or run_by_task_worker.get((task_id, worker_id))
        ) or None
        fencing_generation = _as_text(
            payload.get("fencing_token") or payload.get("lease_generation")
        ) or "unknown"
        explicit_session = _as_text(payload.get("session_id"))
        session_id = explicit_session or (
            f"{run_id}::{task_id}::{worker_id}"
            if run_id
            else f"unbound::{task_id}::{worker_id}::{fencing_generation}"
        )

        occurred_at = _as_int(
            _value(event, "ts_unix") or payload.get("occurred_at_unix"),
            now_unix,
        )
        current = sessions.get(session_id)
        if current is None:
            current = {
                "session_id": session_id,
                "mission_id": event_mission,
                "run_id": run_id,
                "task_id": task_id,
                "agent_id": _as_text(payload.get("agent_id"), worker_id),
                "worker_id": worker_id,
                "state_hint": "DISPATCHED",
                "phase": "QUEUED",
                "current_activity": None,
                "current_tool": None,
                "repo_sha": _as_text(_value(event, "repo_sha")) or None,
                "base_sha": _as_text(payload.get("base_sha") or payload.get("repo_sha")) or None,
                "worktree": _as_text(payload.get("worktree") or payload.get("worktree_path")) or None,
                "owned_paths": _string_list(payload.get("owned_paths")),
                "started_at_unix": None,
                "last_event_at_unix": occurred_at,
                "last_heartbeat_at_unix": None,
                "host_process_observed": False,
                "host_process_status": "UNKNOWN",
                "host_process_observed_at_unix": None,
                "evidence": set(),
                "artifact_ids": [],
                "event_count": 0,
                "latest_event_id": event_id,
            }
            sessions[session_id] = current

        current["event_count"] += 1
        current["last_event_at_unix"] = max(current["last_event_at_unix"], occurred_at)
        current["latest_event_id"] = max(current["latest_event_id"], event_id)
        current["run_id"] = current["run_id"] or run_id
        current["mission_id"] = current["mission_id"] or event_mission
        current["repo_sha"] = current["repo_sha"] or _as_text(_value(event, "repo_sha")) or None
        current["base_sha"] = current["base_sha"] or _as_text(
            payload.get("base_sha") or payload.get("repo_sha")
        ) or None
        current["worktree"] = current["worktree"] or _as_text(
            payload.get("worktree") or payload.get("worktree_path")
        ) or None
        if payload.get("owned_paths"):
            current["owned_paths"] = _string_list(payload.get("owned_paths"))

        if event_type in _DISPATCH_EVENTS:
            current["state_hint"] = "DISPATCHED"
            current["phase"] = "DISPATCHED"
            current["evidence"].add("DISPATCH_RECEIPT")
        elif event_type in _LEASE_EVENTS:
            current["state_hint"] = "CLAIMED"
            current["phase"] = "LEASED"
            current["evidence"].add("LEASE_RECEIPT")
        elif event_type in _TASK_STATUS_EVENTS and payload.get("to_status") == "RUNNING":
            current["state_hint"] = "STARTED_UNCONFIRMED"
            current["phase"] = "RUNNING_WITHOUT_HEARTBEAT"
            current["started_at_unix"] = current["started_at_unix"] or occurred_at
            current["evidence"].add("TASK_STATUS_RUNNING")
        elif event_type in _START_EVENTS:
            current["state_hint"] = "STARTED_UNCONFIRMED"
            current["phase"] = _as_text(payload.get("phase"), "STARTED")
            current["started_at_unix"] = current["started_at_unix"] or occurred_at
            current["evidence"].add("WORKER_START_EVENT")
        elif event_type in _HEARTBEAT_EVENTS:
            current["last_heartbeat_at_unix"] = occurred_at
            current["state_hint"] = "RUNNING"
            current["phase"] = _as_text(payload.get("phase"), current["phase"])
            current["evidence"].add("HEARTBEAT_RECEIVED")
        elif event_type in _PROCESS_EVENTS:
            # Missing/unknown process state is distinct from a confirmed exit.
            running = payload.get("running")
            current["host_process_observed"] = running is True
            current["host_process_status"] = (
                "RUNNING" if running is True
                else "EXITED" if running is False
                else "UNKNOWN"
            )
            current["host_process_observed_at_unix"] = occurred_at
            if running is True:
                current["evidence"].add("HOST_PROCESS_OBSERVED")
            elif running is False:
                current["evidence"].add("HOST_PROCESS_EXITED")
            else:
                current["evidence"].add("HOST_PROCESS_UNKNOWN")
        elif event_type in _ACTIVITY_EVENTS:
            current["current_activity"] = _as_text(payload.get("activity")) or None
            current["phase"] = _as_text(payload.get("phase"), current["phase"])
            current["evidence"].add("WORKER_ACTIVITY_EVENT")
        elif event_type in _TOOL_STARTED_EVENTS:
            current["current_tool"] = _as_text(payload.get("tool_name") or payload.get("tool")) or None
            current["current_activity"] = (
                f"tool:{current['current_tool']}" if current["current_tool"] else "tool started"
            )
            current["phase"] = "TOOL_EXECUTION"
            current["evidence"].add("TOOL_EVENT")
        elif event_type in _TOOL_FINISHED_EVENTS:
            current["current_tool"] = None
            current["current_activity"] = _as_text(payload.get("result_label"), "tool finished")
            current["evidence"].add("TOOL_EVENT")
        elif event_type in _CHECKPOINT_EVENTS:
            current["phase"] = _as_text(payload.get("phase"), "CHECKPOINTED")
            current["evidence"].add("CHECKPOINT_RECEIPT")
        elif event_type in _ARTIFACT_EVENTS:
            current["artifact_ids"].extend(_string_list(
                [payload.get("artifact_id")] if payload.get("artifact_id") else payload.get("artifact_ids")
            ))
            current["evidence"].add("ARTIFACT_RECEIPT")
        elif event_type in _SUBMIT_EVENTS:
            current["state_hint"] = "SUBMITTED"
            current["phase"] = "AWAITING_EVALUATION"
            current["artifact_ids"].extend(_string_list(payload.get("artifact_ids")))
            current["evidence"].add("PATCH_SUBMISSION")
        elif event_type in _TERMINAL_EVENTS:
            current["state_hint"] = _TERMINAL_EVENTS[event_type]
            current["phase"] = current["state_hint"]

    cards: list[AgentCard] = []
    for item in sessions.values():
        heartbeat_at = item["last_heartbeat_at_unix"]
        heartbeat_age = max(0, now_unix - heartbeat_at) if heartbeat_at is not None else None
        heartbeat_fresh = heartbeat_age is not None and heartbeat_age <= stale_after_seconds
        process_at = item["host_process_observed_at_unix"]
        process_age = max(0, now_unix - process_at) if process_at is not None else None
        process_fresh = process_age is not None and process_age <= stale_after_seconds
        last_activity_at = heartbeat_at or item["started_at_unix"] or item["last_event_at_unix"]
        activity_age = max(0, now_unix - last_activity_at)
        state = item["state_hint"]
        if state not in {"COMPLETED", "FAILED", "STOPPED", "SUBMITTED"}:
            if heartbeat_at is not None:
                state = "RUNNING" if heartbeat_fresh else "STALE"
            elif item["started_at_unix"] is not None:
                state = "STARTED_UNCONFIRMED" if activity_age <= stale_after_seconds else "STALE"
            elif state == "CLAIMED" and activity_age > stale_after_seconds:
                state = "STALE"
        if item["host_process_status"] == "EXITED" and state not in {"COMPLETED", "FAILED", "STOPPED", "SUBMITTED"}:
            state = "PROCESS_EXITED"
        live_confirmed = (
            state not in {"COMPLETED", "FAILED", "STOPPED", "SUBMITTED", "PROCESS_EXITED"}
            and heartbeat_fresh
            and item["host_process_status"] == "RUNNING"
            and item["host_process_observed"]
            and process_fresh
        )
        evidence = set(item["evidence"])
        if heartbeat_fresh:
            evidence.add("HEARTBEAT_FRESH")
        if process_fresh:
            evidence.add("HOST_PROCESS_OBSERVATION_FRESH")
        elif process_at is not None:
            evidence.add("HOST_PROCESS_OBSERVATION_STALE")
        if live_confirmed:
            evidence.add("LIVE_PROCESS_CONFIRMED")
        cards.append(
            AgentCard(
                session_id=item["session_id"],
                mission_id=item["mission_id"],
                run_id=item["run_id"],
                task_id=item["task_id"],
                agent_id=item["agent_id"],
                worker_id=item["worker_id"],
                state=state,
                phase=item["phase"],
                current_activity=item["current_activity"],
                current_tool=item["current_tool"],
                repo_sha=item["repo_sha"],
                base_sha=item["base_sha"],
                worktree=item["worktree"],
                owned_paths=tuple(item["owned_paths"]),
                started_at_unix=item["started_at_unix"],
                last_event_at_unix=item["last_event_at_unix"],
                last_heartbeat_at_unix=heartbeat_at,
                heartbeat_age_seconds=heartbeat_age,
                heartbeat_fresh=heartbeat_fresh,
                host_process_observed=item["host_process_observed"],
                host_process_status=item["host_process_status"],
                host_process_observed_at_unix=process_at,
                host_process_age_seconds=process_age,
                host_process_fresh=process_fresh,
                live_confirmed=live_confirmed,
                evidence_status=tuple(sorted(evidence)),
                artifact_ids=tuple(dict.fromkeys(item["artifact_ids"])),
                event_count=item["event_count"],
                latest_event_id=item["latest_event_id"],
            )
        )

    cards.sort(
        key=lambda card: (
            card.live_confirmed,
            card.last_event_at_unix,
            card.task_id,
        ),
        reverse=True,
    )
    states = [card.state for card in cards]
    counts = {
        "sessions_total": len(cards),
        "live_confirmed": sum(card.live_confirmed for card in cards),
        "heartbeat_fresh_unconfirmed_process": sum(
            card.heartbeat_fresh and not card.live_confirmed for card in cards
        ),
        "host_process_running": sum(card.host_process_status == "RUNNING" for card in cards),
        "host_process_exited": sum(card.host_process_status == "EXITED" for card in cards),
        "host_process_unknown": sum(card.host_process_status == "UNKNOWN" for card in cards),
        "host_process_observation_stale": sum(
            card.host_process_status == "RUNNING" and not card.host_process_fresh for card in cards
        ),
        "stale": states.count("STALE"),
        "claimed_or_dispatched": sum(state in {"CLAIMED", "DISPATCHED"} for state in states),
        "started_unconfirmed": states.count("STARTED_UNCONFIRMED"),
        "submitted": states.count("SUBMITTED"),
        "completed": states.count("COMPLETED"),
        "failed": states.count("FAILED"),
        "stopped": states.count("STOPPED"),
    }
    return FloorSnapshot(
        generated_at_unix=now_unix,
        cursor_after=cursor_after,
        agents=tuple(cards),
        counts=counts,
    )


def compile_iteration_handoff(
    events: Sequence[Any],
    *,
    task_id: str,
    max_prior_runs: int = 3,
    max_source_ids: int = 100,
    max_artifact_ids: int = 100,
    max_decision_ids: int = 50,
    max_blocker_codes: int = 50,
    max_evidence_events: int = 200,
) -> dict[str, Any]:
    """Compile a compact, provenance-preserving reference pack for a new attempt.

    The return value is designed to be persisted as an
    iteration_handoff_compiled event in the canonical ledger. It contains
    identifiers and bounded evidence metadata, not copied source archives,
    full prompts, or hidden reasoning.
    """
    if not task_id.strip():
        raise ValueError("task_id is required")
    limits = {
        "max_prior_runs": max_prior_runs,
        "max_source_ids": max_source_ids,
        "max_artifact_ids": max_artifact_ids,
        "max_decision_ids": max_decision_ids,
        "max_blocker_codes": max_blocker_codes,
        "max_evidence_events": max_evidence_events,
    }
    if any(limit < 1 for limit in limits.values()):
        raise ValueError("all handoff limits must be >= 1")

    task_events = [
        event for event in events
        if _as_text(_value(event, "task_id") or _payload(event).get("task_id")) == task_id
    ]
    task_events.sort(key=lambda item: _as_int(_value(item, "id"), 0))

    source_ids: list[str] = []
    artifact_ids: list[str] = []
    decision_ids: list[str] = []
    blocker_codes: list[str] = []
    run_ids: list[str] = []
    evidence_event_ids: list[int] = []
    latest_checkpoint_artifact_id: str | None = None
    task_contract: dict[str, Any] = {}

    for event in task_events:
        event_id = _as_int(_value(event, "id"), 0)
        payload = _payload(event)
        event_type = _as_text(_value(event, "type"))
        if event_id:
            evidence_event_ids.append(event_id)

        for key in ("source_ids", "context_source_ids", "source_refs"):
            for source_id in _string_list(payload.get(key)):
                if source_id not in source_ids:
                    source_ids.append(source_id)

        for key in ("artifact_ids", "artifact_refs"):
            for artifact_id in _string_list(payload.get(key)):
                if artifact_id not in artifact_ids:
                    artifact_ids.append(artifact_id)

        single_artifact = _as_text(payload.get("artifact_id"))
        if single_artifact and single_artifact not in artifact_ids:
            artifact_ids.append(single_artifact)

        run_id = _as_text(payload.get("run_id"))
        if run_id and run_id not in run_ids:
            run_ids.append(run_id)

        decision_id = _as_text(payload.get("decision_id"))
        if decision_id and decision_id not in decision_ids:
            decision_ids.append(decision_id)

        if event_type in {"decision.recorded", "decision_recorded"}:
            if decision_id and decision_id not in decision_ids:
                decision_ids.append(decision_id)

        checkpoint_id = _as_text(payload.get("checkpoint_artifact_id"))
        if event_type in _CHECKPOINT_EVENTS and checkpoint_id:
            latest_checkpoint_artifact_id = checkpoint_id
            if checkpoint_id not in artifact_ids:
                artifact_ids.append(checkpoint_id)

        if event_type == "task_registered":
            candidate = payload.get("task")
            if isinstance(candidate, Mapping):
                task_contract = {
                    key: candidate[key]
                    for key in (
                        "task_id", "title", "base_commit", "owned_paths", "depends_on",
                        "acceptance_command", "acceptance_criteria", "function_ids"
                    )
                    if key in candidate
                }

        reason = _as_text(payload.get("blocker_code") or payload.get("reason_code"))
        if reason and reason not in blocker_codes:
            blocker_codes.append(reason)
        if event_type == "evaluation_recorded":
            verdict = _as_text(payload.get("verdict")).upper()
            if verdict and verdict not in {"PASS", "ACCEPTED"}:
                failure_code = _as_text(payload.get("failure_code") or payload.get("reason"))
                if failure_code and failure_code not in blocker_codes:
                    blocker_codes.append(failure_code)

    bounded = {
        "prior_run_ids": run_ids[-max_prior_runs:],
        "source_ids": source_ids[-max_source_ids:],
        "artifact_ids": artifact_ids[-max_artifact_ids:],
        "decision_ids": decision_ids[-max_decision_ids:],
        "blocker_codes": blocker_codes[-max_blocker_codes:],
        "evidence_event_ids": evidence_event_ids[-max_evidence_events:],
    }
    totals = {
        "prior_run_ids": len(run_ids),
        "source_ids": len(source_ids),
        "artifact_ids": len(artifact_ids),
        "decision_ids": len(decision_ids),
        "blocker_codes": len(blocker_codes),
        "evidence_event_ids": len(evidence_event_ids),
    }
    handoff = {
        "schema_version": "iteration-handoff.v1",
        "task_id": task_id,
        "status": "AVAILABLE" if task_events else "NO_PRIOR_CONTEXT",
        **bounded,
        "latest_checkpoint_artifact_id": latest_checkpoint_artifact_id,
        "task_contract": task_contract,
        "coverage": {
            "totals": totals,
            "included": {key: len(value) for key, value in bounded.items()},
            "truncated": any(len(bounded[key]) < total for key, total in totals.items()),
        },
        "omissions": list(_CONTEXT_OMISSIONS),
    }
    canonical = json.dumps(handoff, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    handoff["context_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return handoff
