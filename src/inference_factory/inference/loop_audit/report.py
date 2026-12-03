"""Loop audit report model (ADDENDUM V2 §5).

Every audit finding is a named Check carrying one of four statuses:
- VERIFIED   — the check ran and the observed structural fact matches the
               expected standard fixed-checkpoint profile.
- FAILED     — the check ran and the observed fact contradicts the profile.
- UNAVAILABLE — the check cannot run offline (missing config section, missing
               runtime evidence). Nothing is invented to fill the gap.
- UNVERIFIED — the check has a structural hook and some input was supplied,
               but the evidence is not the pinned Seekr runtime source, so the
               fact stays unverified.

The report as a whole carries a fixed disclaimer label: these are structural
mock-level checks, never production-checkpoint correctness evidence.
"""

from __future__ import annotations

import json
from typing import Literal

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel

CHECK_STATUSES = ("VERIFIED", "FAILED", "UNAVAILABLE", "UNVERIFIED")
CheckStatus = Literal["VERIFIED", "FAILED", "UNAVAILABLE", "UNVERIFIED"]

SECTIONS = ("structural", "parity", "cache_accounting")

DISCLAIMER_LABEL = (
    "Structural mock-level checks against the factory-canonical loop-config "
    "schema; NOT production-checkpoint correctness evidence. Adapted upstream "
    "test concepts (decode_matches_prefill, shared_cache, "
    "serving_options_validation, routed_experts, piecewise_graphs_match_eager) "
    "are structural hooks only. Pinned Seekr build 391877c0f3 remains "
    "UNVERIFIED until the owner supplies the runtime source."
)

REPORT_SCHEMA_VERSION = "loop-audit-report-v1"


class Check(VersionedModel):
    """One audit check: expectation vs observation with evidence."""

    check_id: str
    section: str
    status: str
    expected: str
    observed: str
    evidence: dict = Field(default_factory=dict)
    note: str = ""

    @model_validator(mode="after")
    def _guards(self) -> "Check":
        if self.section not in SECTIONS:
            raise ValueError(f"unknown check section: {self.section!r}")
        if self.status not in CHECK_STATUSES:
            raise ValueError(f"unknown check status: {self.status!r}")
        return self


class LoopAuditReport(VersionedModel):
    """Full report for one loop-architecture audit run."""

    config_source: str
    model_type: str | None = None
    checks: tuple[Check, ...]
    label: str = DISCLAIMER_LABEL
    generated_at_unix: int | None = None

    def by_id(self) -> dict[str, Check]:
        return {check.check_id: check for check in self.checks}

    def section_checks(self, section: str) -> tuple[Check, ...]:
        if section not in SECTIONS:
            raise ValueError(f"unknown report section: {section!r}")
        return tuple(check for check in self.checks if check.section == section)

    def failed_ids(self, section: str | None = None) -> tuple[str, ...]:
        checks = self.section_checks(section) if section else self.checks
        return tuple(check.check_id for check in checks if check.status == "FAILED")

    @property
    def all_structural_verified(self) -> bool:
        structural = self.section_checks("structural")
        return bool(structural) and all(c.status == "VERIFIED" for c in structural)

    def status_counts(self) -> dict[str, int]:
        counts = {status: 0 for status in CHECK_STATUSES}
        for check in self.checks:
            counts[check.status] += 1
        return counts

    def to_json(self) -> str:
        """Deterministic serialization (sort_keys) for receipts and CLI output."""
        return json.dumps(self.model_dump(mode="json"), sort_keys=True, indent=2)
