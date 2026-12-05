import unittest

from inference_factory.intent_reconciliation.coverage import reconcile_intent_coverage

HASH = "a" * 64
SHA = "b" * 40
REPO = "owner/repo"


def intent(**overrides):
    row = {
        "intent_id": "I-1", "author_type": "USER", "source_id": "SRC-1",
        "message_id": "MSG-1", "source_locator": "chat/1/message/1",
        "source_sha256": HASH, "canonical_idea_id": "IDEA-1",
        "target_repository_revisions": [{"repository": REPO, "commit_sha": SHA}],
    }
    row.update(overrides)
    return row


def complete_source_scope(**overrides):
    row = {
        "source_id": "SRC-1", "coverage_status": "COMPLETE",
        "expected_records": 1, "imported_records": 1,
        "omissions": [], "errors": [],
    }
    row.update(overrides)
    return row


def complete_repo_scope(**overrides):
    row = {
        "scope_id": "REPO-SCOPE-1", "repository": REPO,
        "commit_sha": SHA, "indexed_commit_sha": SHA,
        "coverage_status": "COMPLETE", "index_generation": "IDX-1",
        "expected_files": 10, "indexed_files": 10,
        "expected_symbols": 40, "indexed_symbols": 40,
        "omissions": [], "errors": [],
    }
    row.update(overrides)
    return row


def valid_code(**overrides):
    row = {
        "intent_id": "I-1", "kind": "CODE", "verification_status": "VERIFIED",
        "verification_receipt_id": "VERIFY-1", "verifier_id": "independent-adapter",
        "repository": REPO, "commit_sha": SHA, "path": "src/x.py",
        "symbol": "pkg.fn", "test_receipt_id": "TEST-1", "evaluation_receipt_id": "EVAL-1",
    }
    row.update(overrides)
    return row


class IntentCoverageTests(unittest.TestCase):
    def test_exact_code_and_independent_receipts_are_verified(self):
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [complete_repo_scope()], [valid_code()]
        )[0]
        self.assertEqual(result["status"], "IMPLEMENTED_VERIFIED")
        self.assertFalse(result["dispatch_authorized"])
        self.assertIn("VERIFY-1", result["evidence_refs"])

    def test_code_without_independent_verification_is_partial(self):
        evidence = valid_code(verification_status="UNKNOWN", evaluation_receipt_id=None)
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [complete_repo_scope()], [evidence]
        )[0]
        self.assertEqual(result["status"], "PARTIAL")

    def test_incomplete_source_scope_never_becomes_not_found(self):
        scope = complete_source_scope(coverage_status="PARTIAL", imported_records=0)
        result = reconcile_intent_coverage([intent()], [scope], [complete_repo_scope()], [])[0]
        self.assertEqual(result["status"], "UNKNOWN_COVERAGE")

    def test_complete_source_scope_without_repo_index_never_becomes_not_found(self):
        result = reconcile_intent_coverage([intent()], [complete_source_scope()], [], [])[0]
        self.assertEqual(result["status"], "UNKNOWN_COVERAGE")
        self.assertIn("TARGET_REPOSITORY_INDEX_COVERAGE_INCOMPLETE", result["reason_codes"])

    def test_repo_indexed_at_an_old_commit_never_proves_absence(self):
        old = complete_repo_scope(indexed_commit_sha="c" * 40)
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [old], []
        )[0]
        self.assertEqual(result["status"], "UNKNOWN_COVERAGE")

    def test_repo_scan_with_omissions_never_proves_absence(self):
        incomplete = complete_repo_scope(omissions=["src/missing.py"])
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [incomplete], []
        )[0]
        self.assertEqual(result["status"], "UNKNOWN_COVERAGE")

    def test_complete_source_and_all_target_repositories_without_evidence_means_not_found(self):
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [complete_repo_scope()], []
        )[0]
        self.assertEqual(result["status"], "NOT_FOUND_IN_SCANNED_SCOPE")

    def test_documentation_is_not_code_implementation(self):
        evidence = [{"intent_id": "I-1", "kind": "DOC", "doc_ref": "docs/spec.md"}]
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [complete_repo_scope()], evidence
        )[0]
        self.assertEqual(result["status"], "DOC_ONLY")

    def test_assistant_proposal_does_not_become_user_requirement(self):
        row = intent(author_type="ASSISTANT_PROPOSAL")
        result = reconcile_intent_coverage([row], [], [], [])[0]
        self.assertEqual(result["status"], "NON_USER_AUTHORED")
        self.assertFalse(result["candidate_for_priority_queue"])

    def test_distinct_source_occurrences_are_not_deduplicated(self):
        rows = [
            intent(),
            intent(intent_id="I-2", message_id="MSG-2", source_locator="chat/1/message/2"),
        ]
        scope = complete_source_scope(expected_records=2, imported_records=2)
        result = reconcile_intent_coverage(rows, [scope], [complete_repo_scope()], [])
        self.assertEqual([item["intent_id"] for item in result], ["I-1", "I-2"])

    def test_runtime_claim_requires_runtime_receipt(self):
        row = intent(runtime_required=True)
        result = reconcile_intent_coverage(
            [row], [complete_source_scope()], [complete_repo_scope()], [valid_code()]
        )[0]
        self.assertEqual(result["status"], "PARTIAL")

    def test_invalid_commit_hash_cannot_be_verified(self):
        evidence = valid_code(commit_sha="not-a-sha")
        result = reconcile_intent_coverage(
            [intent()], [complete_source_scope()], [complete_repo_scope()], [evidence]
        )[0]
        self.assertEqual(result["status"], "PARTIAL")

    def test_duplicate_intent_ids_are_rejected(self):
        with self.assertRaises(ValueError):
            reconcile_intent_coverage(
                [intent(), intent()], [complete_source_scope()], [complete_repo_scope()], []
            )


if __name__ == "__main__":
    unittest.main()
