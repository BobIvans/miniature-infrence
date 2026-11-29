"""GenerationIntegrityEvent contract (INF-090 / BENCHMARK_CONTRACT §15)."""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel

WATCHDOG_VERDICTS = ("OK", "SUSPECT", "CONFIRMED", "UNKNOWN")


class GenerationIntegrityEvent(VersionedModel):
    """Model/runtime-neutral integrity finding on a streaming generation.

    A CONFIRMED trip cancels the generation, marks the attempt uncommitted,
    prevents tool execution and repository side effects, and quarantines the
    exact model/runtime/backend/KV profile tuple.
    """

    event_id: str = Field(min_length=1)
    request_id: str = Field(min_length=1)
    attempt_id: str = Field(min_length=1)
    session_id: str = Field(min_length=1)
    profile_id: str = Field(min_length=1, description="Exact model/runtime/backend/KV tuple id")
    channel: str = Field(default="content", description="content | reasoning | tool_call")
    task_class: str = Field(default="STANDARD")
    verdict: str
    signal: str = Field(
        description="ngram_repeat | span_repeat | diversity_collapse | entropy_collapse | "
        "reasoning_loop | repeated_tool_cycle | malformed_tool_call | invalid_schema"
    )
    evidence: str = Field(default="", description="Bounded evidence excerpt / counters")
    window_hash: str = Field(default="", description="Hash of the inspected window")
    detected_at_unix: int = Field(ge=0)

    def model_post_init(self, __context) -> None:  # noqa: ANN001
        if self.verdict not in WATCHDOG_VERDICTS:
            raise ValueError(f"unknown watchdog verdict {self.verdict!r}")
