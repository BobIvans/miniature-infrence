"""Bounded agent task packets (V2 §4) and the example workstream presets.

A packet is the complete, self-contained work order one worker receives:
goal/parent linkage, required capabilities and function references, the exact
source SHA, function-card/context-pack artifact references, owned surface with
its ChangeIntent, dependencies and blocked conditions, acceptance tests with
an INDEPENDENT evaluator, budgets (tokens, context, wall time, tools),
cancellation + lease/fencing identity, and the artifacts/evidence receipts the
worker owes. Independent workers may operate in isolated worktrees only when
their canonical file/interface ownership does not conflict — the main
coordinator owns shared interfaces and integration.
"""

from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.functions.cards import FunctionCardIndex
from inference_factory.functions.router import RoutePlan

# Example independent workstreams (V2 §4). Each preset names the default
# required capabilities; packets may refine but never exceed them.
WORKSTREAMS: dict[str, dict[str, str]] = {
    "A": {"name": "model_runtime_architecture_compatibility_audit",
          "task_class": "runtime_audit"},
    "B": {"name": "kv_cache_accounting_context_memory_profiling",
          "task_class": "memory_accounting"},
    "C": {"name": "kernel_dspark_optimization_analysis",
          "task_class": "kernel_analysis"},
    "D": {"name": "scheduler_batching_context_lanes_prefill_protection",
          "task_class": "scheduling_analysis"},
    "E": {"name": "quality_watchdog_model_parity_code_correctness_tests",
          "task_class": "quality_watchdog"},
    "F": {"name": "benchmark_harness_experiment_reproducibility",
          "task_class": "benchmarking"},
    "G": {"name": "repo_intel_function_index_context_compression",
          "task_class": "context_compaction"},
    "H": {"name": "integration_independent_evaluation",
          "task_class": "integration_evaluation"},
}


def _canonical_json(payload: dict) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"))


class PacketBudget(VersionedModel):
    """Input/output token, context, wall-time and tool budgets for one packet."""

    envelope: BudgetEnvelope = Field(
        description="token/tool/time caps; children can never exceed parents",
    )
    context_budget_bytes: int = Field(default=16_000, ge=256)
    wall_clock_seconds: int = Field(default=1_800, ge=1)


class PacketEvidence(VersionedModel):
    """Artifacts and evidence receipts the worker owes (ledger references only)."""

    required_artifacts: tuple[str, ...] = Field(min_length=1)
    context_pack_ids: tuple[str, ...] = ()
    function_card_index_id: str | None = None
    evidence_receipt_types: tuple[str, ...] = (
        "attempt_submitted",
        "evaluation_recorded",
    )


class AgentTaskPacket(VersionedModel):
    """Everything one worker needs — and nothing it must not have."""

    packet_id: str = Field(description="'pkt-' + sha256[:32] over canonical packet content")
    task_id: str = Field(min_length=1)
    goal_id: str = Field(min_length=1)
    parent_task_id: str | None = None
    worker_id: str = Field(min_length=1)
    workstream: str = Field(description="one of the WORKSTREAMS keys (A–H)")
    source_sha: str = Field(min_length=7, description="exact repository SHA for all work")
    required_capabilities: tuple[str, ...] = Field(min_length=1)
    function_refs: tuple[str, ...] = Field(
        default=(), description="symbol_id[:card_id] references into the card index",
    )
    owned_paths: tuple[str, ...] = ()
    owned_symbols: tuple[str, ...] = ()
    change_intent_id: str | None = Field(
        default=None,
        description="admitted ChangeIntent covering this packet's owned surface",
    )
    depends_on: tuple[str, ...] = ()
    blocked_conditions: tuple[str, ...] = ()
    acceptance_command: str = Field(min_length=1)
    independent_evaluator_id: str = Field(min_length=1)
    budget: PacketBudget
    evidence: PacketEvidence
    lease_fencing_token: int = Field(ge=0, description="monotonic fencing token at claim")
    cancellation_token: str = Field(min_length=1)
    notes: str = ""

    @model_validator(mode="after")
    def _check(self) -> "AgentTaskPacket":
        if self.workstream not in WORKSTREAMS:
            raise ValueError(f"unknown workstream {self.workstream!r}; known: {sorted(WORKSTREAMS)}")
        if self.independent_evaluator_id == self.worker_id:
            raise ValueError("independent evaluator must differ from the assigned worker")
        if self.packet_id != self.compute_packet_id():
            raise ValueError("packet_id does not match packet content (hash-bound)")
        return self

    def compute_packet_id(self) -> str:
        payload = self.model_dump(mode="json")
        payload.pop("packet_id")
        return "pkt-" + hashlib.sha256(
            _canonical_json(payload).encode("utf-8")
        ).hexdigest()[:32]


def packet_from_plan(
    *,
    plan: RoutePlan,
    index: FunctionCardIndex,
    task_id: str,
    worker_id: str,
    evaluator_id: str,
    workstream: str,
    change_intent_id: str | None = None,
    context_pack_ids: tuple[str, ...] = (),
    depends_on: tuple[str, ...] = (),
    blocked_conditions: tuple[str, ...] = (),
    lease_fencing_token: int = 0,
    context_budget_bytes: int = 16_000,
    wall_clock_seconds: int = 1_800,
    required_artifacts: tuple[str, ...] = ("candidate_patch",),
) -> AgentTaskPacket:
    """Build one packet from a validated route-plan task + card index."""
    task = next((t for t in plan.tasks if t.task_id == task_id), None)
    if task is None:
        raise ValueError(f"task {task_id} is not part of plan {plan.plan_id}")
    if not plan.dag_validated:
        raise ValueError("refusing to build packets from an unvalidated plan")
    symbol_ids = tuple(sorted({
        o.symbol_id for o in plan.options
        if o.symbol_id and o.symbol_id in index.by_symbol_id()
    }))
    fields = dict(
        task_id=task.task_id,
        goal_id=plan.goal_id,
        parent_task_id=task.parent_task_id,
        worker_id=worker_id,
        workstream=workstream,
        source_sha=task.base_commit,
        required_capabilities=plan.required_capabilities or ("implementation",),
        function_refs=tuple(f"{sid}:{index.by_symbol_id()[sid].card_id}" for sid in symbol_ids),
        owned_paths=task.owned_paths,
        owned_symbols=task.owned_symbols,
        change_intent_id=change_intent_id,
        depends_on=depends_on or task.depends_on,
        blocked_conditions=blocked_conditions,
        acceptance_command=task.acceptance_command,
        independent_evaluator_id=evaluator_id,
        budget=PacketBudget(
            envelope=task.budget,
            context_budget_bytes=context_budget_bytes,
            wall_clock_seconds=wall_clock_seconds,
        ),
        evidence=PacketEvidence(
            required_artifacts=required_artifacts,
            context_pack_ids=context_pack_ids,
            function_card_index_id=index.index_id,
        ),
        lease_fencing_token=lease_fencing_token,
        cancellation_token=f"cancel-{plan.goal_id}:{task.task_id}",
    )
    return AgentTaskPacket(packet_id=_packet_id_for(fields), **fields)


def _packet_id_for(fields: dict) -> str:
    """Derive packet_id from a JSON-mode dump (validator runs on construction)."""
    provisional = AgentTaskPacket.model_construct(packet_id="", **fields)
    payload = provisional.model_dump(mode="json")
    payload.pop("packet_id")
    return "pkt-" + hashlib.sha256(
        _canonical_json(payload).encode("utf-8")
    ).hexdigest()[:32]
