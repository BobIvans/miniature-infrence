"""Versioned function cards: the agent-usable capability catalog schema (V2 §2).

A FunctionCard is metadata ABOUT one repository symbol — it is not a second
repository graph. Cards are derived from the canonical Studious Pancake
parser interface when that package is importable (``analysis_basis``
``canonical_studious``) and from a labeled stdlib-AST fallback otherwise
(``local_ast_fallback``). Static analysis never invents callers or runtime
bindings: unresolved dynamic dispatch, reflection and dependency injection
are recorded explicitly as UNKNOWN.
"""

from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel

# Static binding confidence for the symbol's own definition.
BINDING_STATUSES = ("RESOLVED_STATIC", "PARTIAL", "UNKNOWN")

# How the function participates in runtime composition. Static analysis can
# only prove module-level composition; "unknown" is the honest default.
COMPOSITION_STATUSES = (
    "unbound",
    "module_api",
    "cli_exposed",
    "mcp_tool",
    "typed_adapter",
    "unknown",
)

EVIDENCE_STATUSES = ("unvalidated", "static_only", "test_backed", "runtime_verified")

# Side-effect markers DETECTED by static analysis. Absence of a marker is not
# proof of purity — undetected functions stay "unknown" and require a typed
# capability-limited adapter before exposure.
SIDE_EFFECTS = ("read_only", "write_repo", "write_fs", "network", "subprocess", "gpu", "unknown")

CHANGE_SCOPES = ("function_local", "module_local", "cross_module_api", "protected")

ANALYSIS_BASES = ("canonical_studious", "local_ast_fallback")

# Reuse priority used by the router (V2 §3): REUSE → ADAPT → BUILD.
ACTIONS = ("REUSE", "ADAPT", "BUILD")


def _canonical_json(payload: dict) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"))


def symbol_id_for(repo_sha: str, path: str, qualified_name: str) -> str:
    """Deterministic qualified symbol ID bound to the exact repo SHA."""
    blob = _canonical_json({"repo_sha": repo_sha, "path": path, "qualified_name": qualified_name})
    return "fn-" + hashlib.sha256(blob.encode("utf-8")).hexdigest()[:32]


def compute_card_id(card_payload: dict) -> str:
    """card_id over the canonical card content (card_id itself excluded)."""
    return "card-" + hashlib.sha256(
        _canonical_json(card_payload).encode("utf-8")
    ).hexdigest()[:32]


def compute_index_id(
    *, repo_sha: str, index_version: str, analysis_basis: str,
    cards: tuple["FunctionCard", ...], gaps: tuple["CoverageGap", ...],
) -> str:
    payload = {
        "repo_sha": repo_sha,
        "index_version": index_version,
        "analysis_basis": analysis_basis,
        "cards": [c._card_payload() for c in cards],
        "gaps": [g.model_dump(mode="json") for g in gaps],
    }
    return "fnidx-" + hashlib.sha256(
        _canonical_json(payload).encode("utf-8")
    ).hexdigest()[:32]


class ParameterSpec(VersionedModel):
    name: str = Field(min_length=1)
    annotation: str | None = None
    default: str | None = None
    kind: str = Field(default="positional", description="positional | keyword | var_positional | var_keyword")

    @model_validator(mode="after")
    def _known_kind(self) -> "ParameterSpec":
        kinds = ("positional", "keyword", "var_positional", "var_keyword")
        if self.kind not in kinds:
            raise ValueError(f"unknown parameter kind {self.kind!r}; known: {kinds}")
        return self


class CallSite(VersionedModel):
    """A statically identifiable call appearing inside this symbol's body."""

    callee: str = Field(min_length=1)
    callee_resolved: bool = False
    confidence: float = Field(ge=0.0, le=1.0)


class ReverseCallRef(VersionedModel):
    """A caller found by static analysis only; never fabricated."""

    caller_path: str = Field(min_length=1)
    caller_name: str = Field(min_length=1)
    caller_symbol_id: str | None = None
    confidence: float = Field(ge=0.0, le=1.0)
    basis: str = Field(default="static_call_site")


class RelatedArtifact(VersionedModel):
    path: str = Field(min_length=1)
    kind: str = Field(description="test | fixture | contract")
    relation_basis: str = Field(min_length=1)

    @model_validator(mode="after")
    def _known_kind(self) -> "RelatedArtifact":
        if self.kind not in ("test", "fixture", "contract"):
            raise ValueError(f"unknown related kind {self.kind!r}")
        return self


class FunctionCard(VersionedModel):
    """One capability record for one repository symbol at one exact SHA."""

    card_id: str = Field(description="'card-' + sha256[:32] over canonical card content")
    symbol_id: str
    repo_sha: str = Field(min_length=7)
    source_hash: str = Field(min_length=8, description="sha256 of the owning source file")
    path: str = Field(min_length=1)
    qualified_name: str = Field(min_length=1)
    kind: str = Field(description="function | async_function | class")
    signature: str = Field(min_length=1)
    byte_start: int = Field(ge=0)
    byte_end: int = Field(ge=0)
    parameters: tuple[ParameterSpec, ...] = ()
    return_annotation: str | None = None
    docstring: str | None = None
    decorators: tuple[str, ...] = ()
    direct_imports: tuple[str, ...] = ()
    call_sites: tuple[CallSite, ...] = ()
    reverse_calls: tuple[ReverseCallRef, ...] = ()
    dynamic_dispatch_unknown: bool = Field(
        default=False,
        description="True when dynamic dispatch/reflection/DI could not be resolved statically",
    )
    related: tuple[RelatedArtifact, ...] = ()
    owner: str = Field(default="unassigned", description="canonical owner; 'unassigned' until claimed")
    change_scope: str = Field(default="module_local")
    surface: str = Field(default="module_api", description="module_api | cli | mcp_tool | none")
    binding_status: str
    composition_status: str = "unknown"
    preconditions: tuple[str, ...] = ()
    postconditions: tuple[str, ...] = ()
    invariants: tuple[str, ...] = ()
    failure_behavior: str = ""
    side_effects: tuple[str, ...] = ("unknown",)
    resource_profile: dict[str, str] = Field(default_factory=dict)
    evidence_status: str
    last_validated_sha: str | None = None
    confidence: float = Field(ge=0.0, le=1.0)
    analysis_basis: str
    notes: str = ""

    @model_validator(mode="after")
    def _check(self) -> "FunctionCard":
        if self.byte_end < self.byte_start:
            raise ValueError("byte_end must be >= byte_start")
        if self.kind not in ("function", "async_function", "class"):
            raise ValueError(f"unknown kind {self.kind!r}")
        if self.binding_status not in BINDING_STATUSES:
            raise ValueError(f"unknown binding_status {self.binding_status!r}")
        if self.composition_status not in COMPOSITION_STATUSES:
            raise ValueError(f"unknown composition_status {self.composition_status!r}")
        if self.evidence_status not in EVIDENCE_STATUSES:
            raise ValueError(f"unknown evidence_status {self.evidence_status!r}")
        if self.analysis_basis not in ANALYSIS_BASES:
            raise ValueError(f"unknown analysis_basis {self.analysis_basis!r}")
        if self.change_scope not in CHANGE_SCOPES:
            raise ValueError(f"unknown change_scope {self.change_scope!r}")
        if self.surface not in ("module_api", "cli", "mcp_tool", "none"):
            raise ValueError(f"unknown surface {self.surface!r}")
        for effect in self.side_effects:
            if effect not in SIDE_EFFECTS:
                raise ValueError(f"unknown side effect {effect!r}; known: {SIDE_EFFECTS}")
        if self.symbol_id != symbol_id_for(self.repo_sha, self.path, self.qualified_name):
            raise ValueError("symbol_id does not bind repo_sha/path/qualified_name")
        if self.card_id != compute_card_id(self._card_payload()):
            raise ValueError("card_id does not match card content (hash-bound)")
        return self

    def _card_payload(self) -> dict:
        payload = self.model_dump(mode="json")
        payload.pop("card_id")
        return payload


class CoverageGap(VersionedModel):
    """An explicit gap: a source path this inventory could NOT analyze."""

    path: str = Field(min_length=1)
    reason: str = Field(description="UNSUPPORTED_LANGUAGE | PARSE_ERROR | UNSUPPORTED_ENCODING | OVERSIZED_FILE")
    language: str | None = None
    detail: str = ""

    @model_validator(mode="after")
    def _known_reason(self) -> "CoverageGap":
        reasons = ("UNSUPPORTED_LANGUAGE", "PARSE_ERROR", "UNSUPPORTED_ENCODING", "OVERSIZED_FILE")
        if self.reason not in reasons:
            raise ValueError(f"unknown gap reason {self.reason!r}; known: {reasons}")
        return self


class FunctionCardIndex(VersionedModel):
    """A generated capability inventory for one repository at one exact SHA.

    This is a derived catalog — navigation and routing metadata — never a
    second repository graph. Import/dependency closures remain the canonical
    Studious Pancake subsystem's authority.
    """

    index_id: str = Field(description="'fnidx-' + sha256[:32] over cards+gaps content")
    repo_sha: str = Field(min_length=7)
    index_version: str = Field(min_length=1)
    analysis_basis: str
    cards: tuple[FunctionCard, ...] = ()
    gaps: tuple[CoverageGap, ...] = ()
    created_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _check(self) -> "FunctionCardIndex":
        if not self.cards and not self.gaps:
            raise ValueError(
                "empty inventory: no cards and no coverage gaps — refusing to "
                "emit a catalog that saw nothing (fail closed)"
            )
        return self

    @model_validator(mode="after")
    def _hash_bound(self) -> "FunctionCardIndex":
        if self.analysis_basis not in ANALYSIS_BASES:
            raise ValueError(f"unknown analysis_basis {self.analysis_basis!r}")
        if self.index_id != compute_index_id(
            repo_sha=self.repo_sha,
            index_version=self.index_version,
            analysis_basis=self.analysis_basis,
            cards=self.cards,
            gaps=self.gaps,
        ):
            raise ValueError("index_id does not match index content (hash-bound)")
        return self

    def by_symbol_id(self) -> dict[str, FunctionCard]:
        return {c.symbol_id: c for c in self.cards}
