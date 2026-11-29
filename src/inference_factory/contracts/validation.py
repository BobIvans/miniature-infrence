"""Deterministic, fail-closed validators for plans, DAGs and budgets.

LLM planning may *propose* tasks; validation here is pure code. Invalid DAGs,
unknown owners, missing acceptance commands, budget violations or ambiguous
ownership fail closed.
"""

from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import TERMINAL_TASK_STATES, Task, TaskGraph

PROTECTED_PATH_DEFAULTS = (
    "docs/adr/",
    "src/inference_factory/ledger/",
    "src/inference_factory/control_plane/halt.py",
    "src/inference_factory/control_plane/integration.py",
    "src/inference_factory/evaluation/",
    "WORK_PACKAGE_BACKLOG.json",
)


class ValidationError(Exception):
    """Raised with a list of concrete reasons; never a vague failure."""

    def __init__(self, reasons: list[str]) -> None:
        self.reasons = reasons
        super().__init__("; ".join(reasons))


def paths_overlap(a: str, b: str) -> bool:
    """True when path a and path b are equal or one is a directory-prefix of the other."""
    na, nb = a.rstrip("/"), b.rstrip("/")
    return na == nb or na.startswith(nb + "/") or nb.startswith(na + "/")


def _shared_prefix_paths(a: tuple[str, ...], b: tuple[str, ...]) -> list[str]:
    out: list[str] = []
    for pa in a:
        for pb in b:
            if paths_overlap(pa, pb):
                out.append(pa)
                break
    return out


def validate_goal(goal: GoalContract) -> list[str]:
    reasons: list[str] = []
    if not goal.goal_id:
        reasons.append("goal_id empty")
    if not goal.acceptance_criteria:
        reasons.append("goal has no acceptance criteria")
    if goal.budget.max_tokens and goal.budget.reserved_tokens > goal.budget.max_tokens:
        reasons.append("reserved_tokens exceed max_tokens")
    return reasons


def validate_task_budgets(tasks: list[Task], goal: GoalContract) -> list[str]:
    reasons: list[str] = []
    by_id = {t.task_id: t for t in tasks}
    for task in tasks:
        if task.goal_id != goal.goal_id:
            reasons.append(f"{task.task_id}: foreign goal_id {task.goal_id}")
        parent = by_id.get(task.parent_task_id) if task.parent_task_id else None
        if task.parent_task_id and parent is None:
            reasons.append(f"{task.task_id}: unknown parent {task.parent_task_id}")
        if parent is not None and not parent.budget.covers(task.budget):
            reasons.append(
                f"{task.task_id}: budget exceeds parent {parent.task_id}"
                " (children cannot exceed parents)"
            )
        if not goal.budget.covers(task.budget):
            reasons.append(f"{task.task_id}: budget exceeds goal envelope")
        if task.status not in TERMINAL_TASK_STATES and not task.acceptance_command:
            reasons.append(f"{task.task_id}: missing acceptance_command")
        if not task.owner:
            reasons.append(f"{task.task_id}: missing owner")
        for path in task.owned_paths:
            for protected in tuple(goal.protected_paths) or PROTECTED_PATH_DEFAULTS:
                if paths_overlap(path, protected):
                    reasons.append(
                        f"{task.task_id}: owned path {path!r} collides with protected"
                        f" path {protected!r}"
                    )
    return reasons


def validate_dag(graph: TaskGraph) -> list[str]:
    """Acyclicity + dependency reference checks + duplicate ownership."""
    reasons: list[str] = []
    ids = [t.task_id for t in graph.tasks]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        reasons.append(f"duplicate task ids: {sorted(dupes)}")
    by_id = {t.task_id: t for t in graph.tasks}

    # Cycle detection (iterative-friendly recursive DFS with white/grey/black).
    WHITE, GREY, BLACK = 0, 1, 2
    color = {tid: WHITE for tid in by_id}

    def visit(tid: str, stack: list[str]) -> None:
        color[tid] = GREY
        stack.append(tid)
        for dep in by_id[tid].depends_on:
            if dep not in by_id:
                reasons.append(f"{tid}: depends on unknown task {dep}")
                continue
            if color[dep] == GREY:
                cycle = stack[stack.index(dep):] + [dep]
                reasons.append("dependency cycle: " + " -> ".join(cycle))
            elif color[dep] == WHITE:
                visit(dep, stack)
        stack.pop()
        color[tid] = BLACK

    for tid in by_id:
        if color[tid] == WHITE:
            visit(tid, stack=[])

    # Overlapping canonical ownership across non-terminal tasks is reported;
    # the scheduler serializes or the plan must hand off explicitly.
    active = [t for t in graph.tasks if t.status not in TERMINAL_TASK_STATES]
    for i, a in enumerate(active):
        for b in active[i + 1:]:
            if a.task_id == b.task_id:
                continue
            shared = _shared_prefix_paths(a.owned_paths, b.owned_paths)
            if shared and a.owner == b.owner:
                reasons.append(
                    f"{a.task_id}/{b.task_id}: same owner holds overlapping canonical"
                    f" paths {shared}"
                )
    return reasons


def validate_plan(graph: TaskGraph, goal: GoalContract) -> None:
    """Full deterministic plan validation. Raises ValidationError (fail closed)."""
    reasons = []
    reasons += validate_goal(goal)
    reasons += validate_dag(graph)
    reasons += validate_task_budgets(list(graph.tasks), goal)
    if reasons:
        raise ValidationError(reasons)
