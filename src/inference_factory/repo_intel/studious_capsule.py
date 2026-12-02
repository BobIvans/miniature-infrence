"""Verify and render a Studious RepoIntel context capsule.

This is a consumer adapter only. The canonical graph and snapshot stay in
BobIvans/studious-pancake; this module never builds a graph or accesses GitHub.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

CAPSULE_SCHEMA = "studious.universal-data-plane.v1.context-pack"
_SHA_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
_ALLOWED_RESOLUTIONS = frozenset({"FULL", "SKELETON", "REFERENCE"})


class CapsuleError(ValueError):
    """The supplied RepoIntel capsule is not safe to consume."""


@dataclass(frozen=True)
class ContextFile:
    path: str
    content: str
    resolution: str
    source_blob_sha256: str
    source_bytes: int
    token_estimate: int | None


@dataclass(frozen=True)
class VerifiedContextCapsule:
    repo_sha: str
    pack_sha256: str
    task: str
    task_type: str
    status: str
    graph_generation: str
    budget_tokens: int
    files: tuple[ContextFile, ...]

    @property
    def content_bytes(self) -> int:
        return sum(len(item.content.encode("utf-8")) for item in self.files)

    def render(self, *, max_bytes: int = 256_000) -> str:
        """Create a deterministic, provenance-labelled prompt section."""
        chunks = [
            "[VERIFIED STUDIOUS REPO CONTEXT]",
            f"repo_sha: {self.repo_sha}",
            f"capsule_sha256: {self.pack_sha256}",
            f"graph_generation: {self.graph_generation}",
            f"task_type: {self.task_type}",
            f"retrieval_status: {self.status}",
        ]
        for item in self.files:
            chunks.extend(
                [
                    "",
                    f"--- FILE {item.path} ---",
                    f"resolution: {item.resolution}",
                    f"source_blob_sha256: {item.source_blob_sha256}",
                    f"source_bytes: {item.source_bytes}",
                    item.content,
                ]
            )
        rendered = "\n".join(chunks)
        if len(rendered.encode("utf-8")) > max_bytes:
            raise CapsuleError(
                f"rendered context exceeds byte budget {max_bytes}"
            )
        return rendered


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise CapsuleError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


def _safe_repo_path(value: Any) -> str:
    if not isinstance(value, str) or not value:
        raise CapsuleError("capsule contains an empty or non-string path")
    if "\\" in value or "\x00" in value:
        raise CapsuleError(f"non-canonical repository path: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise CapsuleError(f"unsafe repository path: {value!r}")
    return value


def load_capsule(
    path: str | Path,
    *,
    expected_repo_sha: str,
    max_file_bytes: int = 2_000_000,
    max_content_bytes: int = 256_000,
) -> VerifiedContextCapsule:
    """Load, checksum and validate a capsule for one exact repository SHA."""
    if not _SHA_RE.fullmatch(expected_repo_sha):
        raise CapsuleError("expected_repo_sha must be a full 40- or 64-digit Git SHA")

    source = Path(path).expanduser()
    if source.is_symlink() or not source.is_file():
        raise CapsuleError("capsule must be a regular, non-symlink file")
    size = source.stat().st_size
    if size < 2 or size > max_file_bytes:
        raise CapsuleError(
            f"capsule file size {size} is outside 2..{max_file_bytes} bytes"
        )

    try:
        raw = source.read_text(encoding="utf-8")
        payload = json.loads(raw, object_pairs_hook=_unique_object)
    except CapsuleError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise CapsuleError(f"cannot read capsule JSON: {exc}") from exc

    if not isinstance(payload, dict):
        raise CapsuleError("capsule root must be a JSON object")
    supplied_hash = payload.get("pack_sha256")
    if not isinstance(supplied_hash, str) or not _HEX64_RE.fullmatch(supplied_hash):
        raise CapsuleError("capsule pack_sha256 is missing or malformed")

    unsigned = dict(payload)
    unsigned.pop("pack_sha256", None)
    canonical = json.dumps(unsigned, sort_keys=True, indent=1).encode("utf-8")
    actual_hash = hashlib.sha256(canonical).hexdigest()
    if not hmac.compare_digest(supplied_hash, actual_hash):
        raise CapsuleError("capsule pack_sha256 verification failed")

    if payload.get("schema") != CAPSULE_SCHEMA:
        raise CapsuleError(f"unsupported capsule schema: {payload.get('schema')!r}")
    envelope = payload.get("envelope")
    contents = payload.get("contents")
    if not isinstance(envelope, dict) or not isinstance(contents, dict):
        raise CapsuleError("capsule must contain object envelope and contents")

    repo_sha = envelope.get("repo_sha")
    if repo_sha != expected_repo_sha:
        raise CapsuleError(
            f"repository SHA mismatch: expected {expected_repo_sha}, got {repo_sha!r}"
        )
    freshness = envelope.get("freshness")
    if not isinstance(freshness, dict) or freshness.get("status") != "FRESH":
        raise CapsuleError("capsule graph freshness is not FRESH")
    status = envelope.get("status")
    if status not in {"FRESH", "BUDGET_LIMITED"}:
        raise CapsuleError(f"capsule retrieval status is not usable: {status!r}")

    included = envelope.get("included_refs")
    if not isinstance(included, list):
        raise CapsuleError("capsule included_refs must be an array")

    by_path: dict[str, dict[str, Any]] = {}
    for item in included:
        if not isinstance(item, dict):
            raise CapsuleError("included_refs entries must be objects")
        rel_path = _safe_repo_path(item.get("path"))
        if rel_path in by_path:
            raise CapsuleError(f"duplicate included path: {rel_path}")
        blob_hash = item.get("blob_sha256")
        if not isinstance(blob_hash, str) or not _HEX64_RE.fullmatch(blob_hash):
            raise CapsuleError(f"invalid source blob hash for {rel_path}")
        resolution = item.get("resolution")
        if resolution not in _ALLOWED_RESOLUTIONS:
            raise CapsuleError(f"unsupported resolution for {rel_path}: {resolution!r}")
        source_bytes = item.get("bytes")
        if not isinstance(source_bytes, int) or source_bytes < 0:
            raise CapsuleError(f"invalid source byte count for {rel_path}")
        by_path[rel_path] = item

    if set(contents) != set(by_path):
        raise CapsuleError("contents paths do not exactly match included_refs")
    if not by_path:
        raise CapsuleError("capsule contains no retrievable source files")

    files: list[ContextFile] = []
    total = 0
    for rel_path in sorted(by_path):
        content = contents[rel_path]
        if not isinstance(content, str):
            raise CapsuleError(f"content for {rel_path} is not text")
        encoded = content.encode("utf-8")
        total += len(encoded)
        if total > max_content_bytes:
            raise CapsuleError(
                f"capsule content exceeds byte budget {max_content_bytes}"
            )
        meta = by_path[rel_path]
        if meta["resolution"] == "FULL":
            digest = hashlib.sha256(encoded).hexdigest()
            if not hmac.compare_digest(digest, meta["blob_sha256"]):
                raise CapsuleError(f"full source hash mismatch for {rel_path}")
            if len(encoded) != meta["bytes"]:
                raise CapsuleError(f"full source byte count mismatch for {rel_path}")
        estimate = meta.get("token_estimate")
        if estimate is not None and (
            not isinstance(estimate, int) or estimate < 0
        ):
            raise CapsuleError(f"invalid token estimate for {rel_path}")
        files.append(
            ContextFile(
                path=rel_path,
                content=content,
                resolution=meta["resolution"],
                source_blob_sha256=meta["blob_sha256"],
                source_bytes=meta["bytes"],
                token_estimate=estimate,
            )
        )

    budget_tokens = envelope.get("budget_tokens")
    if not isinstance(budget_tokens, int) or budget_tokens < 1:
        raise CapsuleError("invalid context budget")
    return VerifiedContextCapsule(
        repo_sha=repo_sha,
        pack_sha256=supplied_hash,
        task=str(envelope.get("task", "")),
        task_type=str(envelope.get("task_type", "unknown")),
        status=status,
        graph_generation=str(envelope.get("graph_generation", "unknown")),
        budget_tokens=budget_tokens,
        files=tuple(files),
    )
