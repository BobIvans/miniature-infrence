"""Mock independent evaluator with saturation + verdict injection.

Acceptance is based on evidence references, never on worker assertions: the
mock checks that artifacts exist and (optionally) hashes them into the receipt.
"""

from __future__ import annotations

import itertools

from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.ledger.store import EventStore, LedgerError

_COUNTER = itertools.count(1)


class MockEvaluator:
    def __init__(
        self,
        evaluator_id: str,
        store: EventStore,
        *,
        force_verdict: str | None = None,
        saturated: bool = False,
    ) -> None:
        self.evaluator_id = evaluator_id
        self.store = store
        self.force_verdict = force_verdict
        self.saturated = saturated

    def evaluate(
        self,
        *,
        task_id: str,
        attempt_id: str,
        candidate_commit: str,
        artifact_ids: list[str],
        acceptance_command: str,
    ) -> EvaluationReceipt:
        if self.saturated:
            verdict = self.force_verdict or "INCONCLUSIVE"
            passed = failed = 0
        else:
            # Evidence check: every referenced artifact must exist (fail closed).
            missing = []
            for aid in artifact_ids:
                try:
                    self.store.get_artifact(aid)
                except LedgerError:
                    missing.append(aid)
            verdict = self.force_verdict or ("PASS" if not missing else "FAIL")
            passed = 1 if verdict == "PASS" else 0
            failed = len(missing)
        receipt = EvaluationReceipt(
            receipt_id=f"eval-{next(_COUNTER):06d}",
            task_id=task_id,
            attempt_id=attempt_id,
            candidate_commit=candidate_commit,
            evaluator_id=self.evaluator_id,
            verdict=verdict,
            acceptance_command=acceptance_command,
            tests_passed=passed,
            tests_failed=failed,
            evidence_artifact_ids=tuple(artifact_ids),
            notes="mock evaluator (SIMULATED)" if not self.saturated else "evaluator saturated",
            created_at_unix=self.store._now(),
        )
        self.store.store_artifact(
            content=receipt.model_dump_json().encode("utf-8"),
            kind="evaluation_receipt",
            meta={"task_id": task_id, "attempt_id": attempt_id, "verdict": verdict},
        )
        return receipt
