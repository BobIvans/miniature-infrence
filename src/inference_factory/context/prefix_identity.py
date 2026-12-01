"""Prefix/cache identity: the hash-bound key for prompt-cache reuse.

Identity is derived ONLY from explicit version inputs — model/runtime profile,
stable prompt version, tool schema version, repo SHA and content hashes — via
a canonical serialization and SHA-256. Two requests share a cacheable prefix
only when identities match exactly AND the backend reports cached-token hit
evidence. Prompt similarity is never evidence (Task 002 §5: cached tokens
lower work but are never assumed).
"""

from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel


class PrefixIdentityRecord(VersionedModel):
    identity: str = Field(description="'pfx-' + sha256[:32] over the canonical components")
    profile_id: str = Field(min_length=1)
    prompt_version: str = Field(min_length=1)
    tool_schema_version: str = Field(min_length=1)
    repo_sha: str = Field(min_length=7)
    content_hashes: tuple[str, ...] = ()
    computed_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _identity_matches_components(self) -> "PrefixIdentityRecord":
        expected = compute_prefix_identity(
            profile_id=self.profile_id,
            prompt_version=self.prompt_version,
            tool_schema_version=self.tool_schema_version,
            repo_sha=self.repo_sha,
            content_hashes=self.content_hashes,
        )
        if expected != self.identity:
            raise ValueError("identity does not match its components (hash-bound)")
        return self


def compute_prefix_identity(
    *,
    profile_id: str,
    prompt_version: str,
    tool_schema_version: str,
    repo_sha: str,
    content_hashes: tuple[str, ...] = (),
) -> str:
    """Deterministic identity over canonical (sorted) components.

    Same inputs → same identity, always; any component change → new identity.
    """
    payload = {
        "profile_id": profile_id,
        "prompt_version": prompt_version,
        "tool_schema_version": tool_schema_version,
        "repo_sha": repo_sha,
        "content_hashes": sorted(content_hashes),
    }
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "pfx-" + hashlib.sha256(blob).hexdigest()[:32]


def build_identity_record(
    *,
    profile_id: str,
    prompt_version: str,
    tool_schema_version: str,
    repo_sha: str,
    content_hashes: tuple[str, ...] = (),
    now: int,
) -> PrefixIdentityRecord:
    identity = compute_prefix_identity(
        profile_id=profile_id,
        prompt_version=prompt_version,
        tool_schema_version=tool_schema_version,
        repo_sha=repo_sha,
        content_hashes=content_hashes,
    )
    return PrefixIdentityRecord(
        identity=identity,
        profile_id=profile_id,
        prompt_version=prompt_version,
        tool_schema_version=tool_schema_version,
        repo_sha=repo_sha,
        content_hashes=tuple(sorted(content_hashes)),
        computed_at_unix=now,
    )


def reuse_allowed(
    *,
    identity_a: str,
    identity_b: str,
    cached_token_evidence: int | None,
) -> bool:
    """Cache reuse requires exact identity match AND backend hit evidence.

    ``cached_token_evidence`` is the backend-reported cached-token count for
    the request (UsageReport.cached_input_tokens). None or 0 → no reuse claim.
    Similar prompts never count.
    """
    if identity_a != identity_b:
        return False
    return cached_token_evidence is not None and cached_token_evidence > 0
