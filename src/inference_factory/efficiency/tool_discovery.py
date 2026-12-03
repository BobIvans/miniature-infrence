"""ProgressiveToolDiscovery: expose only task-relevant tool schemas (V2 §7).

A worker's context carries the smallest useful tool surface, not the whole
registry: each tool schema declares the task classes and flow stages it
applies to, and ``expose`` returns exactly the applicable set in deterministic
order. Exposure is a context-budget instrument — fewer irrelevant schemas
means fewer wasted input tokens and fewer wrong-tool calls.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.workers.parallel_flow import FLOW_STAGES


class ToolSchema(VersionedModel):
    tool_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    description: str = ""
    task_classes: tuple[str, ...] = Field(min_length=1)
    stages: tuple[str, ...] = Field(min_length=1)
    schema_text: str = Field(min_length=1, description="the exact JSON schema text exposed")

    @model_validator(mode="after")
    def _check(self) -> "ToolSchema":
        normalized = tuple(s.upper() for s in self.stages)
        unknown = [s for s in normalized if s not in FLOW_STAGES]
        if unknown:
            raise ValueError(f"unknown flow stages {unknown}; known: {FLOW_STAGES}")
        if self.stages != normalized:
            object.__setattr__(self, "stages", normalized)
        return self


class ProgressiveToolDiscovery:
    """Deterministic, stage-aware tool exposure over a fixed catalog."""

    def __init__(self, catalog: tuple[ToolSchema, ...]) -> None:
        ids = [t.tool_id for t in catalog]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate tool_id in catalog")
        self._catalog = tuple(sorted(catalog, key=lambda t: t.tool_id))
        self._calls = 0
        self._exposed_total = 0
        self._possible_total = 0

    def expose(self, task_class: str, stage: str) -> tuple[ToolSchema, ...]:
        """Only the schemas relevant to this task class AND stage."""
        stage_key = stage.upper()
        if stage_key not in FLOW_STAGES:
            raise ValueError(f"unknown stage {stage!r}; known: {FLOW_STAGES}")
        self._calls += 1
        applicable = tuple(
            t for t in self._catalog
            if task_class in t.task_classes and stage_key in t.stages
        )
        self._exposed_total += len(applicable)
        self._possible_total += len(self._catalog)
        return applicable

    def metrics(self) -> dict[str, float]:
        return {
            "expose_calls": self._calls,
            "schemas_exposed": self._exposed_total,
            "schemas_possible": self._possible_total,
            "exposure_reduction": (
                1.0 - (self._exposed_total / self._possible_total)
                if self._possible_total else 0.0
            ),
        }
