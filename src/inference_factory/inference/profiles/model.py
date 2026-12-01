"""Versioned engine/profile manifests with qualification-status gates.

Statuses (owner master task): IMPLEMENTED, MOCK_TESTED, EXPERIMENTAL,
UNQUALIFIED, SUPPORTED, BLOCKED, NO-GO. Two separate axes:
- local_status: what this codebase can do today (mock/dry-run only)
- hardware_status: what has been proven on real hardware (UNQUALIFIED until a
  measured single-MI300X evidence receipt exists — and this coding task can
  never produce one, so SUPPORTED is unreachable here by construction).
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, model_validator

QUALIFICATION_STATUSES = (
    "IMPLEMENTED",
    "MOCK_TESTED",
    "EXPERIMENTAL",
    "UNQUALIFIED",
    "SUPPORTED",
    "BLOCKED",
    "NO-GO",
)

VERIFIED = "verified"
UNVERIFIED = "unverified"


class Fact(BaseModel):
    """A recipe fact with explicit provenance."""

    model_config = ConfigDict(extra="forbid")

    value: object
    source: str
    verified: bool = False


class EnginePin(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kind: str = Field(description="vllm | sglang | radiance | llamacpp")
    repo_url: str | None = None
    commit: str | None = None
    container_digest: str | None = None
    commit_verified: bool = False


class SpeculativeConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    algorithm: str
    draft_tokens: int | None = None
    cli_form: str = Field(description="Exact CLI form: vllm-json | sglang-flag | none")
    config_json: dict | None = None
    verified: bool = False


class ProfileManifest(BaseModel):
    """Versioned, immutable profile: the exact future command lives here."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    profile_id: str
    version: int = Field(default=1, ge=1)
    title: str
    model_id: str
    model_revision: str | None = None
    model_revision_verified: bool = False
    weight_fingerprint: str | None = None
    tokenizer_fingerprint: str | None = None
    quantization: str
    engine: EnginePin
    target_hardware: str = Field(description="e.g. one physical MI300X / gfx942")
    tensor_parallelism: int = Field(default=1, ge=1)
    rocm_requirements: tuple[str, ...] = ()
    aiter: Fact | None = None
    dspark: SpeculativeConfig | None = None
    prefix_cache: Fact | None = None
    batching: dict[str, int] = Field(default_factory=dict)
    context_limits: dict[str, int] = Field(default_factory=dict)
    compilation: dict[str, str] = Field(default_factory=dict)
    environment: dict[str, str] = Field(default_factory=dict)
    server_args: tuple[tuple[str, str], ...] = Field(default_factory=())
    compatibility_notes: tuple[str, ...] = ()
    local_status: str
    hardware_status: str = "UNQUALIFIED"
    lane: str = Field(description="primary | challenger | fallback")
    benchmark_reference: str = ""

    @model_validator(mode="after")
    def _check_statuses(self) -> "ProfileManifest":
        for field_name in ("local_status", "hardware_status"):
            value = getattr(self, field_name)
            if value not in QUALIFICATION_STATUSES:
                raise ValueError(f"unknown {field_name}: {value!r}")
        if self.hardware_status == "SUPPORTED":
            raise ValueError(
                "a profile cannot be hardware-SUPPORTED without a measured single-MI300X "
                "evidence receipt; this repository's coding task cannot produce one"
            )
        return self

    def canonical_json(self) -> str:
        """Deterministic serialization for config identity hashing."""
        import json

        return json.dumps(self.model_dump(mode="json"), sort_keys=True, indent=2)
