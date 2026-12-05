import unittest

from inference_factory.planning import rank_next_actions


class PriorityPlannerTests(unittest.TestCase):
    def test_ready_high_leverage_task_ranks_above_blocked_work(self):
        tasks = [
            {
                "id": "ROOT", "title": "Fix root", "priority_band": "P1",
                "urgency": 5, "impact": 5, "acceptance_confidence": 0.9,
                "estimated_hours": 2, "risk_tier": "MODERATE", "dependencies": [],
            },
            {"id": "CHILD", "priority_band": "P0", "dependencies": ["ROOT"]},
        ]
        ranked = rank_next_actions(tasks)
        self.assertEqual(ranked[0]["task_id"], "ROOT")
        self.assertEqual(ranked[0]["readiness"], "READY_FOR_ADMISSION")
        self.assertEqual(ranked[1]["readiness"], "BLOCKED")
        self.assertFalse(ranked[0]["dispatch_authorized"])

    def test_dependency_completion_unlocks_task(self):
        tasks = [{"id": "A", "dependencies": []}, {"id": "B", "dependencies": ["A"]}]
        result = {item["task_id"]: item for item in rank_next_actions(tasks, completed_task_ids=["A"])}
        self.assertEqual(result["B"]["readiness"], "READY_FOR_ADMISSION")

    def test_unknown_dependency_stays_blocked(self):
        result = rank_next_actions([{"id": "A", "dependencies": ["NOT-FOUND"]}])[0]
        self.assertEqual(result["readiness"], "BLOCKED")
        self.assertIn("UNKNOWN_DEPENDENCY_REFERENCE", result["reason_codes"])

    def test_terminal_tasks_are_not_returned(self):
        result = rank_next_actions([{"id": "DONE", "status": "COMPLETED"}, {"id": "READY"}])
        self.assertEqual([item["task_id"] for item in result], ["READY"])

    def test_duplicate_task_ids_rejected(self):
        with self.assertRaises(ValueError):
            rank_next_actions([{"id": "A"}, {"id": "A"}])


if __name__ == "__main__":
    unittest.main()
