"""EvidencePreservingCompactor: compact context, keep the evidence exact (V2 §7).

Compaction must never destroy the facts a decision was made from: blocks that
carry exact source or decision evidence are retained even when they alone
exceed the budget. Only low-relevance narrative blocks are dropped, in a
deterministic order (relevance desc, then title). The result is hash-bound
over its retained content, so a compacted context can be re-verified later.
"""

from __future__ import annotations

import hashlib
import json
from typing import Sequence

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel

# Block types that carry exact source or decision evidence by construction
# (mirrors context.context_pack_builder.BLOCK_TYPES semantics).
EVIDENCE_BLOCK_TYPES = (
    "task_scope",
    "symbols",
    "dep_closure",
    "reverse_dep_closure",
    "related_tests",
    "tool_schemas",
)


class BlockLike(VersionedModel):
    """Structural view of a context block (duck-typed to ContextPackBlock)."""

    block_type: str
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)
    bytes: int = Field(ge=1)
    relevance: float = Field(default=0.5, ge=0.0, le=1.0)


class CompactionResult(VersionedModel):
    compaction_id: str = Field(description="'cmp-' + sha256[:32] over retained content")
    blocks: tuple[BlockLike, ...] = Field(min_length=1)
    budget_bytes: int = Field(ge=1)
    bytes_before: int = Field(ge=1)
    bytes_after: int = Field(ge=1)
    evidence_blocks_before: int = Field(ge=0)
    evidence_blocks_after: int = Field(ge=0)
    dropped: tuple[str, ...] = ()
    evidence_over_budget_retained: bool = False

    @model_validator(mode="after")
    def _check(self) -> "CompactionResult":
        if self.evidence_blocks_after != self.evidence_blocks_before:
            raise ValueError(
                "compaction dropped evidence blocks — this is forbidden by construction"
            )
        if self.bytes_after != sum(b.bytes for b in self.blocks):
            raise ValueError("bytes_after mismatch")
        if self.compaction_id != self.compute_compaction_id():
            raise ValueError("compaction_id does not match content (hash-bound)")
        return self

    def compute_compaction_id(self) -> str:
        payload = {
            "blocks": [b.model_dump(mode="json") for b in self.blocks],
            "budget_bytes": self.budget_bytes,
            "dropped": list(self.dropped),
        }
        blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return "cmp-" + hashlib.sha256(blob).hexdigest()[:32]


class EvidencePreservingCompactor:
    def __init__(
        self,
        evidence_block_types: tuple[str, ...] = EVIDENCE_BLOCK_TYPES,
    ) -> None:
        self._evidence = frozenset(evidence_block_types)

    def compact(self, blocks: Sequence[BlockLike], *, budget_bytes: int) -> CompactionResult:
        if budget_bytes < 1:
            raise ValueError("budget_bytes must be >= 1")
        evidence = [b for b in blocks if b.block_type in self._evidence]
        narrative = [b for b in blocks if b.block_type not in self._evidence]
        # Deterministic narrative order: relevance desc, then title, then content.
        narrative.sort(key=lambda b: (-b.relevance, b.title, b.content))
        evidence_bytes = sum(b.bytes for b in evidence)
        over_budget = evidence_bytes > budget_bytes

        retained = list(evidence)
        dropped: list[str] = []
        used = evidence_bytes
        for block in narrative:
            if used + block.bytes <= budget_bytes:
                retained.append(block)
                used += block.bytes
            else:
                dropped.append(block.title)
        retained.sort(key=lambda b: (b.block_type not in self._evidence, b.block_type, b.title))
        fields = dict(
            blocks=tuple(retained),
            budget_bytes=budget_bytes,
            bytes_before=sum(b.bytes for b in blocks),
            bytes_after=used,
            evidence_blocks_before=len(evidence),
            evidence_blocks_after=len(evidence),
            dropped=tuple(sorted(dropped)),
            evidence_over_budget_retained=over_budget,
        )
        return CompactionResult(
            compaction_id=_compaction_id_for(fields), **fields,
        )


def _compaction_id_for(fields: dict) -> str:
    """Derive compaction_id from a JSON-mode dump (validator runs on construction)."""
    provisional = CompactionResult.model_construct(compaction_id="", **fields)
    payload = {
        "blocks": [b.model_dump(mode="json") for b in provisional.blocks],
        "budget_bytes": provisional.budget_bytes,
        "dropped": list(provisional.dropped),
    }
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "cmp-" + hashlib.sha256(blob).hexdigest()[:32]
