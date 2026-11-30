"""DeterministicWorkOffload: mechanical work goes to deterministic tools (V2 §4/§7).

Rule: never spawn a new agent when an existing deterministic function, test,
parser or script can solve the problem. This module is the routing decision
point — it does not execute the tools. Unknown work kinds fail closed; an
uncovered kind returns NEEDS_AGENT with the reason, which the caller must
treat as permission to spawn, not a suggestion.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel

WORK_KINDS = (
    "ast_analysis",
    "text_search",
    "lint",
    "test_run",
    "diff",
    "schema_validation",
    "format_check",
)


class DeterministicTool(VersionedModel):
    tool_id: str = Field(min_length=1)
    work_kind: str
    command_hint: str = Field(min_length=1, description="the deterministic command/binding")
    deterministic: bool = Field(default=True)

    @model_validator(mode="after")
    def _check(self) -> "DeterministicTool":
        if self.work_kind not in WORK_KINDS:
            raise ValueError(f"unknown work_kind {self.work_kind!r}; known: {WORK_KINDS}")
        if not self.deterministic:
            raise ValueError("only deterministic tools may be registered here")
        return self


class OffloadDecision(VersionedModel):
    use_tool: bool
    tool_id: str | None = None
    reason: str = Field(min_length=1)


class DeterministicWorkOffload:
    def __init__(self, tools: tuple[DeterministicTool, ...]) -> None:
        ids = [t.tool_id for t in tools]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate tool_id in offload registry")
        self._tools = tuple(sorted(tools, key=lambda t: t.tool_id))
        self._offloads = 0
        self._needs_agent = 0

    def route(self, work_kind: str) -> OffloadDecision:
        if work_kind not in WORK_KINDS:
            raise ValueError(f"unknown work_kind {work_kind!r}; known: {WORK_KINDS}")
        tool = next((t for t in self._tools if t.work_kind == work_kind), None)
        if tool is None:
            self._needs_agent += 1
            return OffloadDecision(
                use_tool=False,
                reason=f"no deterministic tool covers {work_kind!r}; spawning an agent "
                       "is permitted for this kind",
            )
        self._offloads += 1
        return OffloadDecision(
            use_tool=True,
            tool_id=tool.tool_id,
            reason=f"mechanical {work_kind} work offloaded to deterministic tool {tool.tool_id}",
        )

    def metrics(self) -> dict[str, float]:
        return {
            "offloads": self._offloads,
            "needs_agent": self._needs_agent,
            "agent_spawns_avoided": self._offloads,
        }
