import unittest

from inference_factory.intent_reconciliation import reconcile_request_delivery


class DeliveryGuardTests(unittest.TestCase):
    def test_missing_save_receipt_stays_action_required_even_if_assistant_said_done(self):
        result = reconcile_request_delivery(
            [{"request_id": "REQ-1", "requested_action": "SAVE_TO_REPO", "assistant_claim": "DONE"}],
            [],
        )[0]
        self.assertEqual(result["status"], "ACTION_REQUIRED")
        self.assertTrue(result["assistant_claim_conflict"])
        self.assertIn("commit_sha", result["missing_evidence"])

    def test_complete_looking_receipt_is_not_trusted_by_its_own_fields(self):
        request = [{"request_id": "REQ-2", "requested_action": "CREATE_TASK", "assistant_claim": "DONE"}]
        receipt = [{
            "request_id": "REQ-2", "receipt_id": "R-2", "task_id": "W2-12",
            "repository": "owner/repo", "commit_sha": "a" * 40,
            "manifest_path": "docs/manifest.json",
        }]
        result = reconcile_request_delivery(request, [receipt])[0]
        self.assertEqual(result["status"], "UNVERIFIED_DELIVERY")
        self.assertEqual(result["reason_codes"], ["RECEIPT_NOT_VERIFIED_BY_TRUSTED_ADAPTER"])
        self.assertFalse(result["assistant_completion_claim_verified"])

    def test_task_is_verified_only_with_authenticated_receipt_and_fields(self):
        request = [{"request_id": "REQ-2", "requested_action": "CREATE_TASK", "assistant_claim": "DONE"}]
        partial = [{"request_id": "REQ-2", "receipt_id": "R-1", "task_id": "W2-12", "status": "DONE"}]
        self.assertEqual(reconcile_request_delivery(
            request, partial, verified_receipt_ids=["R-1"]
        )[0]["status"], "UNVERIFIED_DELIVERY")
        full = [{
            "request_id": "REQ-2", "receipt_id": "R-2", "task_id": "W2-12",
            "repository": "owner/repo", "commit_sha": "a" * 40,
            "manifest_path": "docs/manifest.json",
        }]
        result = reconcile_request_delivery(
            request, full, verified_receipt_ids=["R-2"]
        )[0]
        self.assertEqual(result["status"], "DELIVERED_VERIFIED")
        self.assertTrue(result["assistant_completion_claim_verified"])

    def test_implementation_requires_independent_test_and_evaluation_receipts(self):
        request = [{"request_id": "REQ-3", "requested_action": "IMPLEMENT"}]
        receipt = [{
            "request_id": "REQ-3", "receipt_id": "R-3",
            "repository": "owner/repo", "commit_sha": "b" * 40,
            "path": "src/x.py", "test_receipt_id": "TEST-1",
        }]
        result = reconcile_request_delivery(request, receipt, verified_receipt_ids=["R-3"])[0]
        self.assertEqual(result["status"], "UNVERIFIED_DELIVERY")
        self.assertEqual(result["missing_evidence"], ["evaluation_receipt_id"])

    def test_explicit_blocker_is_not_misreported_as_completion(self):
        result = reconcile_request_delivery(
            [{"request_id": "REQ-4", "requested_action": "SAVE"}],
            [{"request_id": "REQ-4", "receipt_id": "R-4", "status": "BLOCKED",
              "blocker_reason": "No authorised destination"}],
        )[0]
        self.assertEqual(result["status"], "BLOCKED")
        self.assertFalse(result["assistant_completion_claim_verified"])

    def test_duplicate_request_ids_are_rejected(self):
        with self.assertRaises(ValueError):
            reconcile_request_delivery(
                [{"request_id": "REQ", "requested_action": "SAVE"},
                 {"request_id": "REQ", "requested_action": "SAVE"}], []
            )


if __name__ == "__main__":
    unittest.main()
