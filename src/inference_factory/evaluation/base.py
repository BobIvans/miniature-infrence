"""Independent evaluator protocol.

The evaluator owns its test set and scorecard; it must not implement the
optimization it evaluates, and worker success claims are never acceptance
(AGENTS.md, Task 001).
"""

from __future__ import annotations

from typing import Protocol

from inference_factory.contracts.evaluation import EvaluationReceipt


class EvaluatorError(Exception):
    pass


class Evaluator(Protocol):
    evaluator_id: str
    saturated: bool

    def evaluate(
        self,
        *,
        task_id: str,
        attempt_id: str,
        candidate_commit: str,
        artifact_ids: list[str],
        acceptance_command: str,
    ) -> EvaluationReceipt: ...
