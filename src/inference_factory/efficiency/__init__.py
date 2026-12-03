"""Intelligence-efficiency functions (ADDENDUM V2 §7).

Seven components, each deterministic and metric-instrumented, each evaluated
against a matched baseline via ``compare_metrics``:

- StablePrefixCompiler        (stable_prefix.py)
- ProgressiveToolDiscovery    (tool_discovery.py)
- DeterministicWorkOffload    (deterministic_offload.py)
- EvidencePreservingCompactor (evidence_compactor.py)
- MarginalValueAgentScheduler (marginal_scheduler.py)
- IterationConvergenceScorer  (convergence.py)
- AdaptiveContextBudgeter     (context_budgeter.py)

The eighth §7 component, FunctionReuseRegistry, lives in
``inference_factory.functions.registry`` — one canonical registry, not two.
"""

from inference_factory.efficiency.context_budgeter import (
    AdaptiveContextBudgeter,
    AllocationResult,
    BudgetAllocation,
    BudgetTask,
)
from inference_factory.efficiency.convergence import (
    VERDICT_CONTINUE,
    VERDICT_DUPLICATE,
    VERDICT_LOW_VALUE,
    VERDICT_STAGNATION,
    BranchState,
    ConvergenceVerdict,
    IterationConvergenceScorer,
)
from inference_factory.efficiency.deterministic_offload import (
    DeterministicTool,
    DeterministicWorkOffload,
    OffloadDecision,
    WORK_KINDS,
)
from inference_factory.efficiency.evidence_compactor import (
    BlockLike,
    CompactionResult,
    EvidencePreservingCompactor,
)
from inference_factory.efficiency.marginal_scheduler import (
    MarginalValueAgentScheduler,
    SpawnDecision,
    SpawnRequest,
)
from inference_factory.efficiency.stable_prefix import (
    StablePrefixCompiler,
    StablePrefixRecord,
)
from inference_factory.efficiency.tool_discovery import (
    ProgressiveToolDiscovery,
    ToolSchema,
)


def compare_metrics(
    candidate: dict[str, float],
    baseline: dict[str, float],
) -> dict[str, float]:
    """Deltas (candidate - baseline) over the shared metric keys only."""
    return {
        key: round(candidate[key] - baseline[key], 6)
        for key in sorted(set(candidate) & set(baseline))
    }


__all__ = [
    "WORK_KINDS", "VERDICT_CONTINUE", "VERDICT_DUPLICATE", "VERDICT_LOW_VALUE",
    "VERDICT_STAGNATION", "AdaptiveContextBudgeter", "AllocationResult",
    "BlockLike", "BranchState", "BudgetAllocation", "BudgetTask",
    "CompactionResult", "ConvergenceVerdict", "DeterministicTool",
    "DeterministicWorkOffload", "EvidencePreservingCompactor",
    "IterationConvergenceScorer", "MarginalValueAgentScheduler",
    "OffloadDecision", "ProgressiveToolDiscovery", "SpawnDecision",
    "SpawnRequest", "StablePrefixCompiler", "StablePrefixRecord", "ToolSchema",
    "compare_metrics",
]
