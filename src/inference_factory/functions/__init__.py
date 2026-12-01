"""Function-aware intelligence fabric: cards, catalog, registry, router (V2 §1–3).

Consumer-side layer over the canonical Studious Pancake repository
intelligence. No second repository graph, no task-index database; the
canonical subsystem remains the only graph authority.
"""

from inference_factory.functions.builder import BuilderResult, CardBuilder
from inference_factory.functions.cards import (
    ANALYSIS_BASES,
    ACTIONS,
    BINDING_STATUSES,
    CHANGE_SCOPES,
    COMPOSITION_STATUSES,
    EVIDENCE_STATUSES,
    SIDE_EFFECTS,
    CoverageGap,
    FunctionCard,
    FunctionCardIndex,
    compute_card_id,
    compute_index_id,
    symbol_id_for,
)
from inference_factory.functions.catalog import (
    build_catalog,
    classify,
    coverage_summary,
    load_catalog,
    save_catalog,
)
from inference_factory.functions.registry import (
    FunctionReuseEntry,
    FunctionReuseRegistry,
)
from inference_factory.functions.task_packet import (
    WORKSTREAMS,
    AgentTaskPacket,
    PacketBudget,
    PacketEvidence,
    packet_from_plan,
)
from inference_factory.functions.router import (
    AccessDecision,
    FunctionAccessGate,
    FunctionCapabilityRouter,
    PROBLEM_CLASS_CAPABILITIES,
    RouteOption,
    RoutePlan,
    RoutingRequest,
)

__all__ = [
    "ANALYSIS_BASES", "ACTIONS", "BINDING_STATUSES", "CHANGE_SCOPES",
    "COMPOSITION_STATUSES", "EVIDENCE_STATUSES", "SIDE_EFFECTS",
    "WORKSTREAMS", "AccessDecision", "AgentTaskPacket", "BuilderResult",
    "CardBuilder", "CoverageGap", "FunctionAccessGate",
    "FunctionCapabilityRouter", "FunctionCard", "FunctionCardIndex",
    "FunctionReuseEntry", "FunctionReuseRegistry", "PacketBudget",
    "PacketEvidence", "PROBLEM_CLASS_CAPABILITIES", "RouteOption", "RoutePlan",
    "RoutingRequest", "build_catalog", "classify", "compute_card_id",
    "compute_index_id", "coverage_summary", "load_catalog", "packet_from_plan",
    "save_catalog", "symbol_id_for",
]
