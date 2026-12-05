import unittest

from inference_factory.resources import plan_ram_reservation


class RamAllocatorTests(unittest.TestCase):
    def setUp(self):
        self.nodes = [
            {
                "node_id": "node-a", "state": "ONLINE", "heartbeat_at_unix": 995,
                "ram_total_bytes": 16_000, "ram_free_bytes": 12_000,
                "ram_system_reserve_bytes": 2_000, "allowed_workload_classes": ["GENERAL"],
            },
            {
                "node_id": "node-b", "state": "ONLINE", "heartbeat_at_unix": 995,
                "ram_total_bytes": 12_000, "ram_free_bytes": 8_000,
                "ram_system_reserve_bytes": 1_000, "allowed_workload_classes": ["GENERAL"],
            },
        ]

    def test_best_fit_selects_one_node_and_returns_reservation_plan(self):
        result = plan_ram_reservation(
            self.nodes, [], request_id="REQ-1", required_bytes=6_000,
            preferred_bytes=7_000, now_unix=1_000,
        )
        self.assertEqual(result["status"], "PLANNED")
        self.assertEqual(result["node_id"], "node-b")
        self.assertEqual(result["resource_kind"], "HOST_RAM")
        self.assertFalse(result["cross_node_pooling_used"])

    def test_capacity_is_never_combined_across_two_nodes(self):
        result = plan_ram_reservation(
            self.nodes, [], request_id="REQ-2", required_bytes=15_000, now_unix=1_000,
        )
        self.assertEqual(result["status"], "BLOCKED_CAPACITY")
        self.assertFalse(result["cross_node_pooling_used"])

    def test_active_reservations_reduce_node_local_capacity(self):
        reservations = [{
            "request_id": "OTHER", "node_id": "node-a", "ram_bytes": 8_000,
            "state": "ACTIVE", "expires_at_unix": 2_000,
        }]
        result = plan_ram_reservation(
            self.nodes, reservations, request_id="REQ-3",
            required_bytes=5_000, now_unix=1_000,
        )
        self.assertEqual(result["node_id"], "node-a")
        self.assertEqual(result["ram_bytes"], 5_000)

    def test_stale_node_is_not_selected(self):
        nodes = [{**self.nodes[0], "heartbeat_at_unix": 100}]
        result = plan_ram_reservation(
            nodes, [], request_id="REQ-4", required_bytes=1_000, now_unix=1_000,
        )
        self.assertEqual(result["status"], "BLOCKED_CAPACITY")
        self.assertEqual(result["rejected_nodes"][0]["reason"], "STALE_NODE_HEARTBEAT")

    def test_active_reservation_replay_is_idempotent(self):
        prior = {
            "request_id": "REQ-5", "reservation_id": "RAM-123", "node_id": "node-a",
            "ram_bytes": 4_000, "required_bytes": 4_000, "preferred_bytes": 4_000,
            "workload_class": "GENERAL", "state": "ACTIVE", "expires_at_unix": 2_000,
        }
        result = plan_ram_reservation(
            self.nodes, [prior], request_id="REQ-5",
            required_bytes=4_000, now_unix=1_000,
        )
        self.assertEqual(result["status"], "ALREADY_RESERVED")
        self.assertEqual(result["reservation_id"], "RAM-123")
        self.assertTrue(result["idempotent_replay"])

    def test_idempotency_key_cannot_change_ram_request(self):
        prior = {
            "request_id": "REQ-6", "reservation_id": "RAM-123", "node_id": "node-a",
            "ram_bytes": 4_000, "required_bytes": 4_000, "preferred_bytes": 4_000,
            "workload_class": "GENERAL", "state": "ACTIVE", "expires_at_unix": 2_000,
        }
        with self.assertRaises(ValueError):
            plan_ram_reservation(
                self.nodes, [prior], request_id="REQ-6",
                required_bytes=5_000, now_unix=1_000,
            )

    def test_repeated_request_id_cannot_have_ambiguous_reservations(self):
        duplicate = [
            {"request_id": "REQ-7", "reservation_id": "R-1"},
            {"request_id": "REQ-7", "reservation_id": "R-2"},
        ]
        with self.assertRaises(ValueError):
            plan_ram_reservation(
                self.nodes, duplicate, request_id="REQ-7",
                required_bytes=1_000, now_unix=1_000,
            )


if __name__ == "__main__":
    unittest.main()
