"""Bounded parallel coding flow: PLAN→EXPLORE→DRAFT→REVIEW→TEST→REFINE→ACCEPT.

ParallelFlowManager orchestrates role-typed subtasks with:
- fan-out bounded by the parent budget governor (``can_spawn``/``child``) —
  no unbounded recursive spawning;
- every fan-out validated deterministically up front (``contracts.validation
  .validate_plan``) plus ChangeIntent admission per subtask (ownership:
  overlapping scopes are serialized or denied, never silently parallel);
- a REFINE loop bounded by ``max_iterations`` and scored by objective evidence
  (``workers.scoring``); all five stop conditions enforced;
- receipts that are SIMULATED unless a measured executor is attached.

This module orchestrates; it does not replace the agent-task scheduler, the
inference admission authority, or the integration authority.
"""

from __future__ import annotations

import itertools
from pathlib import Path
from typing import Callable

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.change_intent import IntentScope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.contracts.validation import ValidationError, validate_plan
from inference_factory.control_plane.governor import BudgetExceeded, BudgetGovernor
from inference_factory.control_plane.integration import IntentAdmission
from inference_factory.ledger.store import EventStore
from inference_factory.workers.roles import ROLES
from inference_factory.workers.scoring import (
    STOP_REASONS,
    IterationEvidence,
    IterationScore,
    evaluate_stop,
    score_iteration_delta,
)
from inference_factory.workers.worktree import (
    GATE_ADMISSION,
    TaskWorktree,
    TaskWorktreeManager,
    WorktreeError as FlowWorktreeError,
)

FLOW_STAGES = ("PLAN", "EXPLORE", "DRAFT", "REVIEW", "TEST", "REFINE", "ACCEPT")


class FlowError(Exception):
    pass


class SubtaskSpec(VersionedModel):
    subtask_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    role: str
    owned_paths: tuple[str, ...] = ()
    owned_symbols: tuple[str, ...] = ()
    depends_on: tuple[str, ...] = ()
    budget: BudgetEnvelope
    worker_id: str = Field(min_length=1, description="canonical owner for this subtask")

    @model_validator(mode="after")
    def _known_role(self) -> "SubtaskSpec":
        if self.role not in ROLES:
            raise ValueError(f"unknown role {self.role!r}; known: {ROLES}")
        return self


class FlowPlan(VersionedModel):
    plan_id: str = Field(min_length=1)
    goal_id: str = Field(min_length=1)
    parent_task_id: str | None = None
    repo_sha: str = Field(min_length=7)
    subtasks: tuple[SubtaskSpec, ...] = Field(min_length=1)


class ExecutorOutcome(VersionedModel):
    """What an injected stage executor produced (simulated or measured)."""

    ok: bool = True
    artifact_ids: tuple[str, ...] = ()
    staged_files: dict[str, str] = Field(default_factory=dict)
    evidence: IterationEvidence | None = None
    tokens_used: int = 0
    budget_exhausted: bool = False
    notes: str = ""


Executor = Callable[[str, SubtaskSpec, TaskWorktree, BudgetGovernor], ExecutorOutcome]


class FlowConfig(VersionedModel):
    max_iterations: int = Field(default=3, ge=1)
    max_depth: int = Field(default=1, ge=1)
    max_fanout: int = Field(default=2, ge=1)
    intent_ttl_seconds: int = Field(default=3_600, ge=1)


class SubtaskOutcome(VersionedModel):
    subtask_id: str
    status: str  # ACCEPTED | STOPPED | BLOCKED | DENIED
    admission_outcome: str
    stop_reason: str | None = None
    iterations: int = 0
    final_score: float | None = None
    serialized: bool = False


class FlowReceipt(VersionedModel):
    flow_id: str
    subtasks: tuple[SubtaskOutcome, ...]
    fanout_batches: tuple[int, ...] = ()
    simulated: bool = True
    note: str = "SIMULATED orchestration receipt — not MI300X evidence"

    @model_validator(mode="after")
    def _check(self) -> "FlowReceipt":
        if self.simulated is not True:
            raise ValueError(
                "flow receipts are orchestration records; measured claims need "
                "separate evidence artifacts, never a simulated=True=False flip"
            )
        _ = STOP_REASONS  # re-exported vocabulary reference
        return self


class ParallelFlowManager:
    def __init__(
        self,
        store: EventStore,
        governor: BudgetGovernor,
        admission: IntentAdmission,
        scratch_root: Path,
        *,
        config: FlowConfig | None = None,
        executor: Executor | None = None,
        now=None,
        repo_sha: str = "unknown",
    ) -> None:
        import time

        self._store = store
        self._governor = governor
        self._admission = admission
        self._config = config or FlowConfig()
        self._executor = executor
        self._now = now or (lambda: int(time.time()))
        self._repo_sha = repo_sha
        self._worktrees = TaskWorktreeManager(store, scratch_root, now=self._now,
                                              repo_sha=repo_sha)
        self._cancelled: set[str] = set()
        self._counter = itertools.count(1)
        self._execution_log: list[tuple[str, str]] = []  # (subtask_id, stage)

    # -------------------------------------------------------------- cancellation
    def cancel(self, subtask_id: str) -> None:
        self._cancelled.add(subtask_id)

    # -------------------------------------------------------------------- run
    def run(self, plan: FlowPlan, goal: GoalContract, *, depth: int = 0) -> FlowReceipt:
        if depth > self._config.max_depth:
            raise FlowError(f"flow depth {depth} exceeds configured max_depth")
        now = int(self._now())

        # PLAN: deterministic DAG/ownership/budget validation gates the flow.
        tasks = [
            Task(
                task_id=s.subtask_id,
                goal_id=plan.goal_id,
                parent_task_id=plan.parent_task_id,
                title=s.title,
                owner=s.worker_id,
                base_commit=plan.repo_sha,
                owned_paths=s.owned_paths,
                owned_symbols=s.owned_symbols,
                depends_on=s.depends_on,
                budget=s.budget,
                acceptance_command="pytest -q",
                created_at_unix=now,
            )
            for s in plan.subtasks
        ]
        validate_plan(TaskGraph(goal_id=plan.goal_id, tasks=tuple(tasks)), goal)

        if not self._governor.can_spawn(fanout=len(plan.subtasks), depth=depth + 1):
            raise FlowError(
                f"parent budget rejects fanout={len(plan.subtasks)} at depth {depth + 1}"
            )

        # ChangeIntent admission per subtask: overlapping scopes serialize.
        intents = {}
        outcomes: dict[str, str] = {}
        for s in plan.subtasks:
            intent = self._intent_for(plan, s, now)
            decision = self._admission.admit(intent, current_commit=plan.repo_sha,
                                             active_intents=list(intents.values()))
            intents[s.subtask_id] = intent
            outcomes[s.subtask_id] = decision.outcome

        parallel_ids = [s.subtask_id for s in plan.subtasks
                        if outcomes[s.subtask_id] == "ADMITTED_PARALLEL"]
        serial_ids = [s.subtask_id for s in plan.subtasks
                      if outcomes[s.subtask_id] == "ADMITTED_SERIAL"]
        blocked_ids = [s.subtask_id for s in plan.subtasks
                       if outcomes[s.subtask_id] in ("DENIED", "NEEDS_REPLAN")]

        receipt_outcomes: list[SubtaskOutcome] = []
        fanout_batches: list[int] = []

        # EXPLORE/REVIEW are read-only fan-out stages (bounded by config).
        fanout_batches.extend(self._read_only_stage("EXPLORE", plan, parallel_ids))
        fanout_batches.extend(self._read_only_stage("REVIEW", plan, parallel_ids))

        # DRAFT→TEST→REFINE→ACCEPT per subtask: parallel wave, then serialized.
        # Only implementation-role subtasks implement; read-only roles
        # (explorer/reviewer/test) never enter a mutation stage.
        implement_ids = [sid for sid in parallel_ids
                         if self._spec(plan, sid).role == "implementation"]
        readonly_ids = [sid for sid in parallel_ids
                        if self._spec(plan, sid).role != "implementation"]
        for subtask_id in implement_ids:
            spec = self._spec(plan, subtask_id)
            receipt_outcomes.append(
                self._implement(plan, spec, intents[subtask_id], depth, serialized=False)
            )
        for subtask_id in serial_ids:
            spec = self._spec(plan, subtask_id)
            outcome = self._implement(plan, spec, intents[subtask_id], depth,
                                      serialized=True)
            receipt_outcomes.append(outcome)
        for subtask_id in readonly_ids:
            receipt_outcomes.append(
                SubtaskOutcome(subtask_id=subtask_id, status="STOPPED",
                               admission_outcome="ADMITTED_PARALLEL",
                               stop_reason="read_only_role")
            )
        for subtask_id in blocked_ids:
            receipt_outcomes.append(
                SubtaskOutcome(subtask_id=subtask_id, status="DENIED",
                               admission_outcome=outcomes[subtask_id])
            )

        order = {s.subtask_id: i for i, s in enumerate(plan.subtasks)}
        receipt_outcomes.sort(key=lambda o: order[o.subtask_id])
        receipt = FlowReceipt(
            flow_id=f"flow-{next(self._counter):06d}",
            subtasks=tuple(receipt_outcomes),
            fanout_batches=tuple(fanout_batches),
        )
        self._store.append(
            type="flow_receipt",
            actor="parallel-flow",
            payload=receipt.model_dump(mode="json"),
            goal_id=plan.goal_id,
            repo_sha=self._repo_sha,
            ts_unix=int(self._now()),
        )
        return receipt

    # --------------------------------------------------------------- internals
    def _spec(self, plan: FlowPlan, subtask_id: str) -> SubtaskSpec:
        return next(s for s in plan.subtasks if s.subtask_id == subtask_id)

    def _intent_for(self, plan: FlowPlan, s: SubtaskSpec, now: int):
        from inference_factory.contracts.change_intent import ChangeIntent

        return ChangeIntent(
            intent_id=f"{plan.plan_id}:{s.subtask_id}",
            intent_version=1,
            goal_id=plan.goal_id,
            task_id=s.subtask_id,
            parent_task_id=plan.parent_task_id,
            worker_id=s.worker_id,
            accountable_owner=goal_owner_or(plan, s),
            base_commit=plan.repo_sha,
            scope=IntentScope(paths=s.owned_paths, symbols=s.owned_symbols),
            operations=("edit",),
            capabilities=(s.role,),
            acceptance_command="pytest -q",
            budget=s.budget,
            expires_at_unix=now + self._config.intent_ttl_seconds,
            policy_version="flow-v1",
        )

    def _read_only_stage(self, stage: str, plan: FlowPlan, subtask_ids: list[str]) -> list[int]:
        """Bounded fan-out batches over the given subtasks. Budget exhaustion
        in a read-only stage degrades to serial, it never crashes the flow."""
        batches: list[int] = []
        chunk = max(1, min(self._config.max_fanout, len(subtask_ids) or 1))
        for i in range(0, len(subtask_ids), chunk):
            batch = subtask_ids[i:i + chunk]
            if not self._governor.can_spawn(fanout=len(batch), depth=1):
                batch = batch[:1]  # degrade to serial under budget pressure
            batches.append(len(batch))
            for subtask_id in batch:
                self._execution_log.append((subtask_id, stage))
                try:
                    self._execute(stage, plan, self._spec(plan, subtask_id),
                                  BatchScopeGovernor(self._governor))
                except BudgetExceeded:
                    batches.append(1)  # degrade; the budget gate holds
                    return batches
        return batches

    def _execute(self, stage: str, plan: FlowPlan, spec: SubtaskSpec,
                 governor: BudgetGovernor) -> ExecutorOutcome:
        worktree = self._worktrees.get(spec.subtask_id)
        if worktree is None:
            intent = self._intent_for(plan, spec, int(self._now()))
            worktree = self._worktrees.create(intent)
        if self._executor is None:
            return _simulated_executor(stage, spec, worktree, governor)
        return self._executor(stage, spec, worktree, governor)

    def _implement(self, plan: FlowPlan, spec: SubtaskSpec, intent, depth: int,
                   *, serialized: bool) -> SubtaskOutcome:
        subtask_id = spec.subtask_id
        if subtask_id in self._cancelled:
            return SubtaskOutcome(subtask_id=subtask_id, status="STOPPED",
                                  admission_outcome="ADMITTED_PARALLEL",
                                  stop_reason="cancelled", iterations=0)
        worktree = self._worktrees.get(subtask_id)
        if worktree is None:
            worktree = self._worktrees.create(intent)
        # The ADMISSION gate is granted here: the IntentAdmission decision for
        # this intent is already recorded (ADMITTED_*). The INTEGRITY gate is
        # NOT rubber-stamped — it is granted only after the generation
        # integrity checks (Slice 5 watchdog) pass for the attempt.
        worktree.pass_gate(GATE_ADMISSION)

        child = self._governor.child(subtask_id, spec.budget)
        history_hashes: list[str] = []
        deltas: list[float] = []
        previous_score: IterationScore | None = None
        iterations = 0
        stop_reason: str | None = None

        for iteration in range(self._config.max_iterations):
            if subtask_id in self._cancelled:
                stop_reason = "cancelled"
                break
            iterations += 1
            stage = "DRAFT" if iteration == 0 else "REFINE"
            self._execution_log.append((subtask_id, stage))
            try:
                outcome = self._execute(stage, plan, spec, child)
            except BudgetExceeded:
                stop_reason = "budget_exhausted"
                break
            if outcome.budget_exhausted:
                stop_reason = "budget_exhausted"
                break

            if outcome.staged_files:
                for path, content in outcome.staged_files.items():
                    try:
                        worktree.write(spec.worker_id, path, content)
                    except Exception:
                        # Out-of-scope staged writes never enter the workspace.
                        pass
            try:
                candidate = worktree.stage_candidate(spec.worker_id)
                patch_hash = candidate.content_hash
            except FlowWorktreeError:
                # Nothing in-scope staged this iteration (e.g. all writes were
                # out of scope and rejected): score the attempted content only.
                import hashlib
                import json as _json

                blob = _json.dumps(sorted(outcome.staged_files.items()),
                                   sort_keys=True, separators=(",", ":"))
                patch_hash = "nostage-" + hashlib.sha256(blob.encode("utf-8")).hexdigest()[:24]
            evidence = outcome.evidence or _default_evidence(patch_hash)
            if evidence.patch_hash != patch_hash:
                evidence = evidence.model_copy(update={"patch_hash": patch_hash})
            score = score_iteration_delta(evidence, previous=previous_score)
            if score.delta is not None:
                deltas.append(score.delta)
            hashes = tuple(history_hashes + [evidence.patch_hash])
            should_stop, reason = evaluate_stop(
                evidence=evidence,
                last_score=score,
                history_hashes=hashes,
                cancelled=False,
                stagnation_deltas=tuple(deltas),
            )
            history_hashes.append(evidence.patch_hash)
            previous_score = score
            if should_stop:
                stop_reason = reason
                break
        else:
            stop_reason = "max_iterations"

        status = "ACCEPTED" if stop_reason == "accepted_tests" else "STOPPED"
        return SubtaskOutcome(
            subtask_id=subtask_id,
            status=status,
            admission_outcome="ADMITTED_SERIAL" if serialized else "ADMITTED_PARALLEL",
            stop_reason=stop_reason,
            iterations=iterations,
            final_score=previous_score.score if previous_score else None,
            serialized=serialized,
        )

    @property
    def execution_log(self) -> tuple[tuple[str, str], ...]:
        return tuple(self._execution_log)


class BatchScopeGovernor(BudgetGovernor):
    """View governor for read-only stages; charges propagate to the parent."""

    def __init__(self, parent: BudgetGovernor) -> None:
        super().__init__(parent.scope + ":ro", parent.budget, parent=parent)


def goal_owner_or(plan: FlowPlan, s: SubtaskSpec) -> str:
    return s.worker_id


def _default_evidence(patch_hash: str) -> IterationEvidence:
    return IterationEvidence(patch_hash=patch_hash, files_changed=1, diff_changed_bytes=120)


def _simulated_executor(stage: str, spec: SubtaskSpec, worktree: TaskWorktree,
                        governor: BudgetGovernor) -> ExecutorOutcome:
    """Deterministic no-op executor: small in-scope patch + passing evidence."""
    path = spec.owned_paths[0] if spec.owned_paths else "src/generated.py"
    staged = {path: f"# simulated {stage} output for {spec.subtask_id}\n"}
    governor.charge(tokens=120, tool_calls=1)
    evidence = IterationEvidence(
        patch_hash="pending",
        files_changed=1,
        diff_changed_bytes=120,
        tests_passed=2,
        tests_failed=0,
        static_issues=0,
        acceptance_criteria_met=1,
        acceptance_criteria_total=1,
        evaluator_verdict="PASS",
    )
    return ExecutorOutcome(ok=True, staged_files=staged, evidence=evidence,
                           tokens_used=120, notes="SIMULATED executor output")
