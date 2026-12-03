"""StablePrefixCompiler: deterministic shared prefixes with exact cache identities (V2 §7).

A compiled prefix is a cache-identity record over explicit version inputs —
model/runtime profile, prompt version, tool schema version, repo SHA, content
hashes — plus the SHA-256 of the exact prefix text. Same inputs always produce
the same record; any component change produces a new identity. Cache reuse is
governed by ``context.prefix_identity.reuse_allowed`` (identity match AND
backend hit evidence), never by prompt similarity.
"""

from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.context.prefix_identity import compute_prefix_identity


class StablePrefixRecord(VersionedModel):
    identity: str = Field(description="'pfx-' identity from context.prefix_identity")
    prefix_id: str = Field(description="'sp-' + sha256[:32] over canonical record content")
    profile_id: str = Field(min_length=1)
    prompt_version: str = Field(min_length=1)
    tool_schema_version: str = Field(min_length=1)
    repo_sha: str = Field(min_length=7)
    content_hashes: tuple[str, ...] = ()
    prefix_text_sha256: str = Field(min_length=8)

    @model_validator(mode="after")
    def _hash_bound(self) -> "StablePrefixRecord":
        expected_identity = compute_prefix_identity(
            profile_id=self.profile_id,
            prompt_version=self.prompt_version,
            tool_schema_version=self.tool_schema_version,
            repo_sha=self.repo_sha,
            content_hashes=self.content_hashes,
        )
        if self.identity != expected_identity:
            raise ValueError("identity does not match its components")
        if self.prefix_id != self.compute_prefix_id():
            raise ValueError("prefix_id does not match record content (hash-bound)")
        return self

    def compute_prefix_id(self) -> str:
        payload = self.model_dump(mode="json")
        payload.pop("prefix_id")
        blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return "sp-" + hashlib.sha256(blob).hexdigest()[:32]


class StablePrefixCompiler:
    """Compile and memoize stable prefix identities (deterministic)."""

    def __init__(self) -> None:
        self._by_identity: dict[str, StablePrefixRecord] = {}
        self._compiles = 0
        self._reuses = 0

    def compile(
        self,
        *,
        profile_id: str,
        prompt_version: str,
        tool_schema_version: str,
        repo_sha: str,
        prefix_text: str,
        content_hashes: tuple[str, ...] = (),
    ) -> StablePrefixRecord:
        self._compiles += 1
        fields = dict(
            identity=compute_prefix_identity(
                profile_id=profile_id,
                prompt_version=prompt_version,
                tool_schema_version=tool_schema_version,
                repo_sha=repo_sha,
                content_hashes=content_hashes,
            ),
            profile_id=profile_id,
            prompt_version=prompt_version,
            tool_schema_version=tool_schema_version,
            repo_sha=repo_sha,
            content_hashes=tuple(sorted(content_hashes)),
            prefix_text_sha256=hashlib.sha256(prefix_text.encode("utf-8")).hexdigest(),
        )
        record = StablePrefixRecord(prefix_id=_prefix_id_for(fields), **fields)
        if record.identity in self._by_identity:
            self._reuses += 1
        else:
            self._by_identity[record.identity] = record
        return record

    def get(self, identity: str) -> StablePrefixRecord | None:
        return self._by_identity.get(identity)

    def metrics(self) -> dict[str, float]:
        return {
            "prefixes_compiled": self._compiles,
            "distinct_identities": len(self._by_identity),
            "reuse_rate": (self._reuses / self._compiles) if self._compiles else 0.0,
        }


def _prefix_id_for(fields: dict) -> str:
    """Derive prefix_id from a JSON-mode dump (validator runs on construction)."""
    provisional = StablePrefixRecord.model_construct(prefix_id="", **fields)
    payload = provisional.model_dump(mode="json")
    payload.pop("prefix_id")
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "sp-" + hashlib.sha256(blob).hexdigest()[:32]
