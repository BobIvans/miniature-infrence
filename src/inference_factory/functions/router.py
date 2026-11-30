"""FunctionCapabilityRouter: problem → capability → reuse/adapt/build → DAG (V2 §3).

For each new goal the router (1) identifies the problem class and required
capabilities, (2) searches the canonical function inventory and owner map,
(3) retrieves exact source/tests via the RepoIntel context-pack provider,
(4) proposes REUSE → ADAPT → BUILD candidates, (5) checks callers, ownership,
runtime bindings and evidence, (6) emits a deterministic dependency DAG that
MUST pass fail-closed ``validate_plan``, (7) assigns independent tasks, and
(8) gates promotion behind independent evaluation. Nothing here is exposed as
an unrestricted tool: side-effectful functions pass through the
``FunctionAccessGate`` (typed, capability-limited) or are denied.
"""

from __future__ import annotations

import hashlib
import json
import re

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task
from inference_factory.contracts.validation import ValidationError, validate_plan
from inference_factory.functions.cards import ACTIONS, FunctionCard, FunctionCardIndex
from inference_factory.functions.registry import FunctionReuseEntry, FunctionReuseRegistry
from inference_factory.repo_intel.provider import (
    RepoIntelRequest,
    RepoIntelResponse,
    RepoIntelligenceProvider,
)

# Problem class → required capabilities (roles). Unknown classes fail closed.
PROBLEM_CLASS_CAPABILITIES: dict[str, tuple[str, ...]] = {
    "code_change": ("implementation", "test", "review"),
    "analysis": ("explorer",),
    "investigation": ("explorer", "reviewer"),
    "test_generation": ("test",),
    "review": ("reviewer",),
    "integration": ("integration_authority",),
}


def _canonical_json(payload: dict) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"))


class RoutingRequest(VersionedModel):
    request_id: str = Field(min_length=1)
    goal_id: str = Field(min_length=1)
    repo_sha: str = Field(min_length=7)
    problem_class: str
    task_class: str = Field(min_length=1)
    description: str = Field(min_length=1)
    required_capabilities: tuple[str, ...] = ()
    acceptance_command: str = Field(min_length=1)
    budget_bytes: int = Field(default=16_000, ge=256)
    created_at_unix: int = Field(ge=0)


class RouteOption(VersionedModel):
    action: str
    symbol_id: str | None = None
    card_id: str | None = None
    rationale: str = Field(min_length=1)
    requires_typed_adapter: bool = False
    risks: tuple[str, ...] = ()

    @model_validator(mode="after")
    def _known_action(self) -> "RouteOption":
        if self.action not in ACTIONS:
            raise ValueError(f"unknown action {self.action!r}; known: {ACTIONS}")
        return self


class RoutePlan(VersionedModel):
    plan_id: str = Field(description="'route-' + sha256[:32] over canonical plan content")
    request_id: str
    goal_id: str
    problem_class: str
    required_capabilities: tuple[str, ...]
    options: tuple[RouteOption, ...]
    tasks: tuple[Task, ...] = ()
    dag_validated: bool = False
    provider_statuses: tuple[str, ...] = ()
    evaluation_gate: str = Field(
        default="independent_evaluation_required_before_promotion",
    )
    notes: str = ""

    @model_validator(mode="after")
    def _hash_bound(self) -> "RoutePlan":
        if self.plan_id != compute_plan_id(
            request_id=self.request_id,
            goal_id=self.goal_id,
            problem_class=self.problem_class,
            required_capabilities=self.required_capabilities,
            options=self.options,
            tasks=self.tasks,
            dag_validated=self.dag_validated,
        ):
            raise ValueError("plan_id does not match plan content (hash-bound)")
        return self


def compute_plan_id(
    *, request_id: str, goal_id: str, problem_class: str,
    required_capabilities: tuple[str, ...], options: tuple[RouteOption, ...],
    tasks: tuple[Task, ...], dag_validated: bool,
) -> str:
    payload = {
        "request_id": request_id,
        "goal_id": goal_id,
        "problem_class": problem_class,
        "required_capabilities": required_capabilities,
        "options": [o.model_dump(mode="json") for o in options],
        "tasks": [t.model_dump(mode="json") for t in tasks],
        "dag_validated": dag_validated,
    }
    return "route-" + hashlib.sha256(
        _canonical_json(payload).encode("utf-8")
    ).hexdigest()[:32]


class AccessDecision(VersionedModel):
    symbol_id: str
    operation: str
    allowed: bool
    reason: str = Field(min_length=1)


class FunctionAccessGate:
    """Typed, capability-limited exposure of side-effectful functions.

    Fail closed: an operation is allowed only when the card DECLARES the
    effect and an explicit grant covers it. UNKNOWN side effects are never
    allowed without an explicit typed grant, and self-grants are rejected.
    """

    def __init__(self, grants: dict[str, tuple[str, ...]] | None = None) -> None:
        self._grants: dict[str, tuple[str, ...]] = dict(grants or {})

    def grant(self, symbol_id: str, operations: tuple[str, ...], *, granted_by: str) -> None:
        if granted_by == symbol_id:
            raise ValueError("a function cannot grant its own capabilities")
        merged = tuple(sorted(set(self._grants.get(symbol_id, ()) ) | set(operations)))
        self._grants[symbol_id] = merged

    def check(self, card: FunctionCard, operation: str) -> AccessDecision:
        if operation not in card.side_effects:
            return AccessDecision(
                symbol_id=card.symbol_id, operation=operation, allowed=False,
                reason="card does not declare this side effect; treat as unknown",
            )
        if operation == "unknown":
            return AccessDecision(
                symbol_id=card.symbol_id, operation=operation, allowed=False,
                reason="UNKNOWN side effects are never exposed without explicit typed analysis",
            )
        if operation not in self._grants.get(card.symbol_id, ()):
            return AccessDecision(
                symbol_id=card.symbol_id, operation=operation, allowed=False,
                reason="no capability grant for this operation; use a typed adapter",
            )
        return AccessDecision(
            symbol_id=card.symbol_id, operation=operation, allowed=True,
            reason="declared side effect covered by explicit grant",
        )


class FunctionCapabilityRouter:
    def __init__(
        self,
        index: FunctionCardIndex,
        *,
        registry: FunctionReuseRegistry | None = None,
        provider: RepoIntelligenceProvider | None = None,
    ) -> None:
        self._index = index
        self._registry = registry
        self._provider = provider

    # ------------------------------------------------------------------ public
    def route(
        self,
        request: RoutingRequest,
        goal: GoalContract,
        *,
        now: int,
    ) -> RoutePlan:
        if request.repo_sha != goal.base_commit:
            raise ValueError(
                f"request repo_sha {request.repo_sha} != goal base_commit {goal.base_commit}"
            )
        capabilities = self.resolve_capabilities(request)
        options, reuse_entries = self._candidates(request, capabilities)
        tasks = self._tasks_for(request, goal, options)
        provider_statuses = self._provider_probe(request, options)
        # Fail closed: an invalid DAG means no plan is emitted at all.
        if tasks:
            from inference_factory.contracts.task import TaskGraph

            validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=tuple(tasks)), goal)
        notes = (
            f"{len(reuse_entries)} verified reuse candidates; "
            "promotion of any ADAPT/BUILD outcome requires independent evaluation"
        )
        return RoutePlan(
            plan_id=compute_plan_id(
                request_id=request.request_id,
                goal_id=goal.goal_id,
                problem_class=request.problem_class,
                required_capabilities=capabilities,
                options=tuple(options),
                tasks=tuple(tasks),
                dag_validated=True,
            ),
            request_id=request.request_id,
            goal_id=goal.goal_id,
            problem_class=request.problem_class,
            required_capabilities=capabilities,
            options=tuple(options),
            tasks=tuple(tasks),
            dag_validated=True,
            provider_statuses=provider_statuses,
            notes=notes,
        )

    def resolve_capabilities(self, request: RoutingRequest) -> tuple[str, ...]:
        if request.required_capabilities:
            for cap in request.required_capabilities:
                if cap not in {c for caps in PROBLEM_CLASS_CAPABILITIES.values() for c in caps}:
                    raise ValueError(f"unknown capability {cap!r}")
            return tuple(sorted(set(request.required_capabilities)))
        caps = PROBLEM_CLASS_CAPABILITIES.get(request.problem_class)
        if caps is None:
            known = ", ".join(sorted(PROBLEM_CLASS_CAPABILITIES))
            raise ValueError(f"unknown problem class {request.problem_class!r}; known: {known}")
        return caps

    # ----------------------------------------------------------------- private
    def _candidates(
        self, request: RoutingRequest, capabilities: tuple[str, ...],
    ) -> tuple[list[RouteOption], list[FunctionReuseEntry]]:
        by_symbol = self._index.by_symbol_id()
        options: list[RouteOption] = []
        reuse_entries: list[FunctionReuseEntry] = []

        if self._registry is not None:
            for entry in self._registry.query(request.task_class, repo_sha=request.repo_sha):
                card = by_symbol.get(entry.symbol_id)
                if card is None:
                    continue  # registry entry predates this SHA; never fabricate
                reuse_entries.append(entry)
                options.append(RouteOption(
                    action="REUSE",
                    symbol_id=card.symbol_id,
                    card_id=card.card_id,
                    rationale=(
                        f"independently verified for task class {request.task_class!r} "
                        f"(receipt {entry.receipt_id})"
                    ),
                    requires_typed_adapter=card.side_effects != ("read_only",),
                ))

        if not reuse_entries:
            scored = self._search(request.description, list(by_symbol.values()))
            for card, score in scored:
                if card.evidence_status in ("unvalidated", "static_only", "test_backed"):
                    risks: list[str] = []
                    if card.owner == "unassigned":
                        risks.append("unowned_symbol")
                    if card.dynamic_dispatch_unknown:
                        risks.append("dynamic_dispatch_unresolved")
                    if card.binding_status == "UNKNOWN":
                        risks.append("binding_unknown")
                    if card.side_effects == ("unknown",) or card.side_effects != ("read_only",):
                        risks.append("requires_typed_adapter_for_effects")
                    options.append(RouteOption(
                        action="ADAPT",
                        symbol_id=card.symbol_id,
                        card_id=card.card_id,
                        rationale=(
                            f"static candidate (score {score}); evidence "
                            f"{card.evidence_status!r} — adaptation requires independent evaluation"
                        ),
                        requires_typed_adapter=card.side_effects != ("read_only",),
                        risks=tuple(risks),
                    ))
        if not options:
            options.append(RouteOption(
                action="BUILD",
                rationale=(
                    "no verified reuse candidate and no static candidate matched; "
                    "build a new function and register it for independent evaluation"
                ),
            ))
        # REUSE first, deterministic order overall.
        order = {action: i for i, action in enumerate(ACTIONS)}
        options.sort(key=lambda o: (order[o.action], o.symbol_id or "", o.rationale))
        return options, reuse_entries

    def _search(
        self, description: str, cards: list[FunctionCard],
    ) -> list[tuple[FunctionCard, int]]:
        def _tokens(text: str) -> set[str]:
            raw = {t for t in re.split(r"[^a-z0-9_]+", text.lower()) if len(t) > 2}
            # Expand underscore-joined identifiers so "persist state" matches
            # "persist_state".
            expanded: set[str] = set()
            for token in raw:
                expanded.add(token)
                expanded.update(part for part in token.split("_") if len(part) > 2)
            return expanded

        tokens = _tokens(description)
        scored: list[tuple[FunctionCard, int]] = []
        for card in cards:
            name_tokens = _tokens(card.qualified_name)
            doc_tokens = _tokens(card.docstring) if card.docstring else set()
            score = 3 * len(tokens & name_tokens) + len(tokens & doc_tokens)
            if score > 0:
                scored.append((card, score))
        scored.sort(key=lambda item: (-item[1], item[0].symbol_id))
        return scored

    def _tasks_for(
        self, request: RoutingRequest, goal: GoalContract, options: list[RouteOption],
    ) -> list[Task]:
        tasks: list[Task] = []
        build_index = 0
        # One ADAPT task per owned path: overlapping same-owner scopes would
        # fail closed in validate_dag, and one owner serializing duplicate
        # tasks is waste.
        adapt_by_path: dict[str, Task] = {}
        for option in options:
            if option.action == "REUSE":
                continue  # verified reuse needs no new task
            if option.action == "ADAPT" and option.symbol_id:
                card = self._index.by_symbol_id().get(option.symbol_id)
                if card is None:
                    continue
                if card.path in adapt_by_path:
                    continue
                owned = (card.path,)
                title = f"adapt {card.path} for {request.task_class}"
                slug = card.path
                task = Task(
                    task_id=f"{request.request_id}:adapt:{slug}",
                    goal_id=goal.goal_id,
                    title=title,
                    owner=goal.accountable_owner,
                    base_commit=request.repo_sha,
                    owned_paths=owned,
                    budget=BudgetEnvelope(),  # inherits the goal envelope
                    acceptance_command=request.acceptance_command,
                    status="PROPOSED",
                    created_at_unix=request.created_at_unix,
                )
                adapt_by_path[card.path] = task
                tasks.append(task)
            else:
                build_index += 1
                tasks.append(Task(
                    task_id=f"{request.request_id}:build:{build_index:02d}",
                    goal_id=goal.goal_id,
                    title=f"build capability for {request.task_class}",
                    owner=goal.accountable_owner,
                    base_commit=request.repo_sha,
                    owned_paths=(f"src/proposed/build_{build_index:02d}.py",),
                    budget=BudgetEnvelope(),
                    acceptance_command=request.acceptance_command,
                    status="PROPOSED",
                    created_at_unix=request.created_at_unix,
                ))
        return tasks

    def _provider_probe(
        self, request: RoutingRequest, options: list[RouteOption],
    ) -> tuple[str, ...]:
        """Retrieve exact source/tests via RepoIntel for the candidate paths."""
        if self._provider is None or not options:
            return ()
        paths = tuple(sorted({
            self._index.by_symbol_id()[o.symbol_id].path
            for o in options if o.symbol_id and o.symbol_id in self._index.by_symbol_id()
        }))
        if not paths:
            return ()
        response = self._provider.query(RepoIntelRequest(
            request_id=f"{request.request_id}:route-symbols",
            repo_sha=request.repo_sha,
            task_id=request.request_id,
            goal_id=request.goal_id,
            mode="symbols",
            paths=paths,
            budget_bytes=request.budget_bytes,
            created_at_unix=request.created_at_unix,
        ))
        assert isinstance(response, RepoIntelResponse)
        return (response.status,)
