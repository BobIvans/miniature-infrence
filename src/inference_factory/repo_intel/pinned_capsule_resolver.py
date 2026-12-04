"""Operator-pinned local resolver for verified Studious RepoIntel capsules.

The resolver never searches GitHub, builds a graph, refreshes RepoIntel or
chooses a capsule by filename heuristic. A task ID must have an explicit pin
with an exact external repository SHA and capsule pack digest.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Mapping

from inference_factory.contracts.task import Task
from inference_factory.repo_intel.studious_capsule import (
    CapsuleError,
    VerifiedContextCapsule,
    load_capsule,
)

_SHA_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
_TASK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


@dataclass(frozen=True)
class CapsulePin:
    """Trusted operator pin for one task's external RepoIntel context."""

    relative_path: str
    repo_sha: str
    pack_sha256: str

    def validate(self) -> None:
        if not _SHA_RE.fullmatch(self.repo_sha):
            raise CapsuleError("capsule pin repo_sha must be a full Git SHA")
        if not _HEX64_RE.fullmatch(self.pack_sha256):
            raise CapsuleError("capsule pin pack_sha256 must be a full SHA-256")
        path = PurePosixPath(self.relative_path)
        if (
            not self.relative_path
            or path.is_absolute()
            or "\\" in self.relative_path
            or "\x00" in self.relative_path
            or any(part in {"", ".", ".."} for part in path.parts)
        ):
            raise CapsuleError("capsule pin path must be a canonical relative path")


class PinnedStudiousCapsuleResolver:
    """Resolve only a previously pinned, local, exact-SHA capsule."""

    def __init__(
        self,
        *,
        capsule_root: str | Path,
        pins: Mapping[str, CapsulePin],
        max_file_bytes: int = 2_000_000,
        max_content_bytes: int = 256_000,
    ) -> None:
        raw_root = Path(capsule_root).expanduser()
        if raw_root.is_symlink():
            raise CapsuleError("capsule_root must not be a symlink")
        self.capsule_root = raw_root.resolve(strict=True)
        if not self.capsule_root.is_dir():
            raise CapsuleError("capsule_root must be a directory")
        if not 2 <= max_file_bytes <= 2_000_000:
            raise ValueError("max_file_bytes must be between 2 and 2000000")
        if not 1 <= max_content_bytes <= 256_000:
            raise ValueError("max_content_bytes must be between 1 and 256000")

        normalized: dict[str, CapsulePin] = {}
        paths: set[str] = set()
        for task_id, pin in pins.items():
            if not isinstance(task_id, str) or not _TASK_ID_RE.fullmatch(task_id):
                raise CapsuleError("capsule pin contains an unsafe task_id")
            if not isinstance(pin, CapsulePin):
                raise CapsuleError(f"capsule pin for {task_id} has an invalid type")
            pin.validate()
            if pin.relative_path in paths:
                raise CapsuleError("one capsule file cannot be pinned to multiple tasks")
            paths.add(pin.relative_path)
            normalized[task_id] = pin

        self.pins = normalized
        self.max_file_bytes = max_file_bytes
        self.max_content_bytes = max_content_bytes

    def __call__(self, task: Task) -> tuple[Path, str]:
        task_id = task.task_id
        pin = self.pins.get(task_id)
        if pin is None:
            raise CapsuleError(f"no operator capsule pin exists for task {task_id}")

        path = self._resolve_regular_file(pin.relative_path)
        capsule: VerifiedContextCapsule = load_capsule(
            path,
            expected_repo_sha=pin.repo_sha,
            max_file_bytes=self.max_file_bytes,
            max_content_bytes=self.max_content_bytes,
        )
        if capsule.pack_sha256 != pin.pack_sha256:
            raise CapsuleError("capsule pack digest differs from the operator pin")
        return path, capsule.repo_sha

    def _resolve_regular_file(self, relative_path: str) -> Path:
        parts = PurePosixPath(relative_path).parts
        candidate = self.capsule_root
        for part in parts:
            candidate = candidate / part
            if candidate.is_symlink():
                raise CapsuleError("capsule path must not traverse symlinks")

        try:
            resolved = candidate.resolve(strict=True)
        except OSError as exc:
            raise CapsuleError("pinned capsule file is unavailable") from exc
        if not resolved.is_relative_to(self.capsule_root):
            raise CapsuleError("pinned capsule path escapes capsule_root")
        if not resolved.is_file():
            raise CapsuleError("pinned capsule must be a regular file")
        return resolved
