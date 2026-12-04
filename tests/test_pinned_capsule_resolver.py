"""Tests for operator-pinned local Studious capsule resolution."""
from __future__ import annotations

import pytest

from inference_factory.repo_intel.pinned_capsule_resolver import (
    CapsulePin,
    PinnedStudiousCapsuleResolver,
)
from inference_factory.repo_intel.studious_capsule import CapsuleError
from tests.test_studious_capsule import REPO_SHA, _write_capsule


class TaskRef:
    def __init__(self, task_id: str):
        self.task_id = task_id


def _capsule(root, tmp_path):
    source, payload = _write_capsule(tmp_path)
    root.mkdir()
    target = root / "task-one.json"
    source.replace(target)
    return target, payload


def test_resolver_returns_only_exact_operator_pinned_capsule(tmp_path):
    root = tmp_path / "capsules"
    path, payload = _capsule(root, tmp_path)
    resolver = PinnedStudiousCapsuleResolver(
        capsule_root=root,
        pins={
            "task-one": CapsulePin(
                relative_path="task-one.json",
                repo_sha=REPO_SHA,
                pack_sha256=payload["pack_sha256"],
            )
        },
    )

    resolved_path, resolved_sha = resolver(TaskRef("task-one"))

    assert resolved_path == path
    assert resolved_sha == REPO_SHA


def test_resolver_refuses_unpinned_task_and_wrong_pack_digest(tmp_path):
    root = tmp_path / "capsules"
    _, payload = _capsule(root, tmp_path)
    resolver = PinnedStudiousCapsuleResolver(
        capsule_root=root,
        pins={
            "task-one": CapsulePin(
                relative_path="task-one.json",
                repo_sha=REPO_SHA,
                pack_sha256="0" * 64,
            )
        },
    )

    with pytest.raises(CapsuleError, match="no operator capsule pin"):
        resolver(TaskRef("task-two"))
    with pytest.raises(CapsuleError, match="operator pin"):
        resolver(TaskRef("task-one"))


@pytest.mark.parametrize(
    "relative_path",
    ["../secret.json", "/tmp/capsule.json", "sub\\..\\secret.json", ""],
)
def test_capsule_pin_rejects_noncanonical_paths(relative_path):
    with pytest.raises(CapsuleError, match="canonical relative path"):
        CapsulePin(
            relative_path=relative_path,
            repo_sha=REPO_SHA,
            pack_sha256="a" * 64,
        ).validate()


def test_resolver_refuses_symlinked_capsule_file(tmp_path):
    root = tmp_path / "capsules"
    real_path, payload = _capsule(root, tmp_path)
    link = root / "linked.json"
    link.symlink_to(real_path)

    resolver = PinnedStudiousCapsuleResolver(
        capsule_root=root,
        pins={
            "task-one": CapsulePin(
                relative_path="linked.json",
                repo_sha=REPO_SHA,
                pack_sha256=payload["pack_sha256"],
            )
        },
    )
    with pytest.raises(CapsuleError, match="symlinks"):
        resolver(TaskRef("task-one"))


def test_resolver_refuses_wrong_external_repository_sha(tmp_path):
    root = tmp_path / "capsules"
    _, payload = _capsule(root, tmp_path)
    resolver = PinnedStudiousCapsuleResolver(
        capsule_root=root,
        pins={
            "task-one": CapsulePin(
                relative_path="task-one.json",
                repo_sha="b" * 40,
                pack_sha256=payload["pack_sha256"],
            )
        },
    )
    with pytest.raises(CapsuleError, match="repository SHA mismatch"):
        resolver(TaskRef("task-one"))


def test_resolver_rejects_duplicate_file_pins(tmp_path):
    root = tmp_path / "capsules"
    _capsule(root, tmp_path)
    pin = CapsulePin(
        relative_path="task-one.json",
        repo_sha=REPO_SHA,
        pack_sha256="a" * 64,
    )
    with pytest.raises(CapsuleError, match="multiple tasks"):
        PinnedStudiousCapsuleResolver(
            capsule_root=root,
            pins={"task-one": pin, "task-two": pin},
        )
