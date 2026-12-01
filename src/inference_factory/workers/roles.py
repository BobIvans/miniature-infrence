"""Role/capability registry with evidence-backed selection (TASK_001 §5).

Roles map to conservative WorkerCapability templates: planners and repo
explorers cannot mutate files, reviewers are read-only critics, test workers
may run tests but not mutate the owned surface, implementation workers may
mutate only what their ChangeIntent admits, and the integration authority is a
single designated worker. Selection ranks candidates by MEASURED reliability
from the evidence ledger — never vibes; unknown or insufficient evidence
sorts deterministically last.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.worker import WorkerCapability
from inference_factory.ledger.store import EventStore

ROLES = (
    "planner",
    "explorer",
    "implementation",
    "reviewer",
    "test",
    "integration_authority",
)


class RoleSpec(VersionedModel):
    role: str
    description: str
    can_mutate_files: bool = False
    can_run_tests: bool = False
    can_access_inference: bool = False
    max_parallel_tasks: int = Field(default=1, ge=1)
    singleton: bool = False  # integration authority: exactly one

    @model_validator(mode="after")
    def _known_role(self) -> "RoleSpec":
        if self.role not in ROLES:
            raise ValueError(f"unknown role {self.role!r}; known: {ROLES}")
        return self


ROLE_SPECS: dict[str, RoleSpec] = {
    role: spec
    for role, spec in {
        "planner": RoleSpec(role="planner", description="decomposes goals into plans"),
        "explorer": RoleSpec(role="explorer", description="read-only repo exploration"),
        "implementation": RoleSpec(role="implementation",
                                   description="implements owned surface",
                                   can_mutate_files=True, can_access_inference=True),
        "reviewer": RoleSpec(role="reviewer", description="read-only critic"),
        "test": RoleSpec(role="test", description="runs tests", can_run_tests=True),
        "integration_authority": RoleSpec(role="integration_authority",
                                          description="single-writer integration gate",
                                          can_mutate_files=True, singleton=True),
    }.items()
}


def capability_for(worker_id: str, role: str, *, supported_task_classes: tuple[str, ...] = ()) -> WorkerCapability:
    spec = ROLE_SPECS[role]
    return WorkerCapability(
        worker_id=worker_id,
        roles=(role,),
        can_mutate_files=spec.can_mutate_files,
        can_run_tests=spec.can_run_tests,
        can_access_inference=spec.can_access_inference,
        max_parallel_tasks=spec.max_parallel_tasks,
        supported_task_classes=supported_task_classes,
    )


class WorkerReliability(VersionedModel):
    """Measured outcome counts for one worker (evidence, not opinion)."""

    worker_id: str
    attempts: int = Field(default=0, ge=0)
    passed: int = Field(default=0, ge=0)
    failed: int = Field(default=0, ge=0)
    inconclusive: int = Field(default=0, ge=0)

    @property
    def score(self) -> float | None:
        """Pass rate; None when evidence is insufficient (MIN_EVIDENCE)."""
        if self.attempts < MIN_EVIDENCE:
            return None
        decided = self.passed + self.failed
        if decided == 0:
            return None
        return self.passed / decided


MIN_EVIDENCE = 3


def reliability_from_ledger(store: EventStore) -> dict[str, WorkerReliability]:
    """Derive per-worker reliability from ledger evidence only.

    Joins ``attempt_submitted`` (worker_id) with ``evaluation_recorded``
    (verdict) on attempt_id. Worker self-claims never enter this.
    """
    attempts_by_id: dict[str, str] = {}  # attempt_id -> worker_id
    for event in store.events_by_type("attempt_submitted", limit=10_000):
        attempt_id = event.payload.get("attempt_id")
        worker_id = event.payload.get("worker_id")
        if attempt_id and worker_id:
            attempts_by_id[str(attempt_id)] = str(worker_id)

    stats: dict[str, dict[str, int]] = {}
    for event in store.events_by_type("evaluation_recorded", limit=10_000):
        attempt_id = event.payload.get("attempt_id")
        worker_id = attempts_by_id.get(str(attempt_id)) if attempt_id else None
        if worker_id is None:
            continue
        bucket = stats.setdefault(worker_id, {"attempts": 0, "passed": 0,
                                              "failed": 0, "inconclusive": 0})
        bucket["attempts"] += 1
        verdict = event.payload.get("verdict")
        if verdict == "PASS":
            bucket["passed"] += 1
        elif verdict == "FAIL":
            bucket["failed"] += 1
        else:
            bucket["inconclusive"] += 1

    return {
        worker_id: WorkerReliability(worker_id=worker_id, **counts)
        for worker_id, counts in sorted(stats.items())
    }


class RoleRegistry:
    """Role specs + evidence-backed worker selection."""

    def spec(self, role: str) -> RoleSpec:
        if role not in ROLE_SPECS:
            raise ValueError(f"unknown role {role!r}; known: {ROLES}")
        return ROLE_SPECS[role]

    def capability(self, worker_id: str, role: str, **kwargs) -> WorkerCapability:
        return capability_for(worker_id, role, **kwargs)

    def select(
        self,
        role: str,
        candidates: dict[str, WorkerCapability],
        *,
        reliability: dict[str, WorkerReliability] | None = None,
        count: int = 1,
    ) -> list[str]:
        """Rank capable candidates by measured reliability, then worker id.

        Capability mismatch disqualifies; insufficient evidence sorts after
        evidence-backed candidates (deterministic by worker_id).
        """
        self.spec(role)  # fail closed on unknown role
        reliability = reliability or {}
        eligible: list[tuple[int, float, str]] = []
        for worker_id, capability in sorted(candidates.items()):
            if role not in capability.roles:
                continue
            stats = reliability.get(worker_id)
            score = stats.score if stats is not None else None
            # evidence-backed first (score desc), unknown evidence last.
            key = (0 if score is not None else 1, -(score if score is not None else 0.0),
                   worker_id)
            eligible.append((key[0], key[1], worker_id))
        eligible.sort()
        return [worker_id for _rank, _neg, worker_id in eligible[:count]]
