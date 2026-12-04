"""Tests for read-only agent-floor and iteration-handoff projections."""

from __future__ import annotations

import unittest

from inference_factory.observation import (
    build_floor_snapshot,
    compile_iteration_handoff,
)


def event(event_id, event_type, *, ts=100, actor="worker-a", task="task-1",
          goal="mission-1", payload=None, repo_sha="a" * 40):
    return {
        "id": event_id,
        "ts_unix": ts,
        "actor": actor,
        "type": event_type,
        "goal_id": goal,
        "task_id": task,
        "repo_sha": repo_sha,
        "payload": payload or {},
    }


class AgentFloorTests(unittest.TestCase):
    def test_dispatch_and_lease_are_not_reported_as_running(self):
        rows = [
            event(1, "swarm_task_dispatched", payload={
                "run_id": "run-1", "worker_id": "worker-a", "owned_paths": ["src/a.py"]
            }),
            event(2, "task_leased", payload={
                "worker_id": "worker-a", "fencing_token": 1
            }),
        ]
        snapshot = build_floor_snapshot(rows, now_unix=101)
        self.assertEqual(len(snapshot.agents), 1)
        card = snapshot.agents[0]
        self.assertEqual(card.state, "CLAIMED")
        self.assertFalse(card.live_confirmed)
        self.assertEqual(card.run_id, "run-1")
        self.assertEqual(card.owned_paths, ("src/a.py",))


    def test_existing_scheduler_running_transition_is_unconfirmed(self):
        rows = [
            event(1, "swarm_task_dispatched", actor="coordinator", payload={
                "run_id": "run-legacy", "worker_id": "worker-a", "owned_paths": ["src/a.py"]
            }),
            event(2, "task_leased", actor="worker-a", payload={
                "worker_id": "worker-a", "fencing_token": 1
            }),
            event(3, "task_status", actor="worker-a", payload={
                "from_status": "LEASED", "to_status": "RUNNING", "reason": "worker_started"
            }),
        ]
        card = build_floor_snapshot(rows, now_unix=104).agents[0]
        self.assertEqual(card.run_id, "run-legacy")
        self.assertEqual(card.state, "STARTED_UNCONFIRMED")
        self.assertFalse(card.live_confirmed)
        self.assertIn("TASK_STATUS_RUNNING", card.evidence_status)

    def test_live_requires_fresh_heartbeat_and_host_process_evidence(self):
        rows = [
            event(1, "agent.session.started", payload={
                "session_id": "session-1", "run_id": "run-1", "worker_id": "worker-a"
            }),
            event(2, "agent.heartbeat", ts=120, payload={
                "session_id": "session-1", "worker_id": "worker-a", "phase": "IMPLEMENT"
            }),
        ]
        without_host = build_floor_snapshot(rows, now_unix=121)
        self.assertEqual(without_host.agents[0].state, "RUNNING")
        self.assertFalse(without_host.agents[0].live_confirmed)

        rows.append(event(3, "agent.process.observed", ts=120, payload={
            "session_id": "session-1", "worker_id": "worker-a", "running": True
        }))
        with_host = build_floor_snapshot(rows, now_unix=121)
        self.assertTrue(with_host.agents[0].live_confirmed)
        self.assertEqual(with_host.counts["live_confirmed"], 1)

    def test_old_heartbeat_is_stale(self):
        rows = [
            event(1, "agent.session.started", ts=100, payload={
                "session_id": "session-1", "worker_id": "worker-a"
            }),
            event(2, "agent.heartbeat", ts=100, payload={
                "session_id": "session-1", "worker_id": "worker-a"
            }),
        ]
        card = build_floor_snapshot(rows, now_unix=200, stale_after_seconds=30).agents[0]
        self.assertEqual(card.state, "STALE")
        self.assertFalse(card.live_confirmed)

    def test_terminal_state_is_not_overwritten_by_later_stale_age(self):
        rows = [
            event(1, "agent.session.started", ts=100, payload={
                "session_id": "session-1", "worker_id": "worker-a"
            }),
            event(2, "agent.heartbeat", ts=104, payload={
                "session_id": "session-1", "worker_id": "worker-a"
            }),
            event(3, "agent.process.observed", ts=104, payload={
                "session_id": "session-1", "worker_id": "worker-a", "running": True
            }),
            event(4, "agent.session.finished", ts=105, payload={
                "session_id": "session-1", "worker_id": "worker-a"
            }),
        ]
        card = build_floor_snapshot(rows, now_unix=1000).agents[0]
        self.assertEqual(card.state, "COMPLETED")
        self.assertFalse(card.live_confirmed)

    def test_sessions_are_separate_for_distinct_workers(self):
        rows = [
            event(1, "agent.session.started", actor="worker-a", payload={
                "session_id": "session-a", "worker_id": "worker-a"
            }),
            event(2, "agent.session.started", actor="worker-b", payload={
                "session_id": "session-b", "worker_id": "worker-b"
            }),
        ]
        snapshot = build_floor_snapshot(rows, now_unix=101)
        self.assertEqual({card.worker_id for card in snapshot.agents}, {"worker-a", "worker-b"})
        self.assertEqual(snapshot.counts["sessions_total"], 2)


class IterationHandoffTests(unittest.TestCase):
    def test_compiles_prior_context_as_references_not_prompt_text(self):
        rows = [
            event(1, "task_registered", payload={
                "task": {
                    "task_id": "task-1",
                    "title": "Fix lookup",
                    "base_commit": "a" * 40,
                    "owned_paths": ["src/lookup.py"],
                    "acceptance_command": "pytest -q",
                }
            }),
            event(2, "swarm_task_started", payload={
                "run_id": "run-1", "source_ids": ["MSG-1", "DOC-2"]
            }),
            event(3, "agent.checkpoint.saved", payload={
                "run_id": "run-1", "checkpoint_artifact_id": "ART-CP-1"
            }),
            event(4, "attempt_submitted", payload={
                "run_id": "run-1", "artifact_ids": ["ART-PATCH-1"]
            }),
            event(5, "evaluation_recorded", payload={
                "run_id": "run-1", "verdict": "REJECTED",
                "reason_code": "missing_regression_test",
                "decision_id": "DEC-1",
            }),
        ]
        handoff = compile_iteration_handoff(rows, task_id="task-1")
        self.assertEqual(handoff["status"], "AVAILABLE")
        self.assertEqual(handoff["prior_run_ids"], ["run-1"])
        self.assertEqual(handoff["source_ids"], ["MSG-1", "DOC-2"])
        self.assertIn("ART-CP-1", handoff["artifact_ids"])
        self.assertIn("ART-PATCH-1", handoff["artifact_ids"])
        self.assertEqual(handoff["latest_checkpoint_artifact_id"], "ART-CP-1")
        self.assertEqual(handoff["decision_ids"], ["DEC-1"])
        self.assertIn("missing_regression_test", handoff["blocker_codes"])
        self.assertNotIn("prompt", handoff)
        self.assertEqual(len(handoff["context_sha256"]), 64)

    def test_missing_history_is_explicit_not_silently_empty_success(self):
        handoff = compile_iteration_handoff([], task_id="new-task")
        self.assertEqual(handoff["status"], "NO_PRIOR_CONTEXT")
        self.assertEqual(handoff["source_ids"], [])
        self.assertTrue(handoff["omissions"])


if __name__ == "__main__":
    unittest.main()
