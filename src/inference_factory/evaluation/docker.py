"""Independent Docker-based evaluator for Hermes candidate patches.

Evaluation runs in a fresh local clone at the exact base SHA. The candidate is
applied by the evaluator, not by the coding worker. The acceptance command is
executed in a digest-pinned container with no network, no host credentials,
dropped capabilities and a read-only container root.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any, Callable

from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.ledger.store import EventStore


_SHA256_IMAGE = re.compile(r"^[A-Za-z0-9._/:+-]+@sha256:[a-f0-9]{64}$")


class DockerEvaluator:
    evaluator_id = "docker-independent-evaluator"
    saturated = False

    def __init__(
        self,
        *,
        store: EventStore,
        repository_roots: dict[str, str | Path],
        docker_executable: str = "docker",
        image: str | None,
        timeout_seconds: int = 900,
        memory_limit: str = "4g",
        cpu_limit: str = "2",
        runner: Callable[..., Any] = subprocess.run,
        now: Callable[[], int] | None = None,
    ) -> None:
        self.store = store
        self.repository_roots = {
            key: Path(value).resolve() for key, value in repository_roots.items()
        }
        self.docker_executable = docker_executable
        self.image = image
        self.timeout_seconds = timeout_seconds
        self.memory_limit = memory_limit
        self.cpu_limit = cpu_limit
        self._run = runner
        self._now = now or (lambda: int(time.time()))

    def evaluate(
        self,
        *,
        task_id: str,
        attempt_id: str,
        candidate_commit: str,
        artifact_ids: list[str],
        acceptance_command: str,
    ) -> EvaluationReceipt:
        notes = []
        verdict = "INCONCLUSIVE"
        passed = failed = 0
        evidence = []
        candidate_id = None
        patch = None
        meta = {}

        for artifact_id in artifact_ids:
            try:
                content, candidate_meta = self.store.get_artifact(artifact_id)
            except Exception:
                continue
            if candidate_meta.get("attempt_id") == attempt_id and candidate_meta.get("patch_sha256"):
                candidate_id = artifact_id
                patch = content
                meta = candidate_meta
                break

        if patch is None:
            notes.append("candidate patch artifact not found or lacks integrity metadata")
        elif not _SHA256_IMAGE.fullmatch(self.image or ""):
            notes.append("evaluator image is not pinned by immutable sha256 digest")
        elif not acceptance_command.strip():
            notes.append("task acceptance command is empty")
        elif meta.get("base_commit") != candidate_commit:
            notes.append("candidate base SHA does not match evaluator base")
        elif meta.get("patch_sha256") != hashlib.sha256(patch).hexdigest():
            notes.append("candidate patch SHA-256 mismatch")
        else:
            repo_id = str(meta.get("repository_id", ""))
            repo_root = self.repository_roots.get(repo_id)
            if repo_root is None:
                notes.append("candidate repository is not in evaluator allowlist")
            elif shutil.which(self.docker_executable) is None:
                notes.append("Docker CLI unavailable; no evaluator execution performed")
            else:
                notes.extend(self._evaluate_patch(
                    repo_root=repo_root,
                    base_sha=candidate_commit,
                    patch=patch,
                    allowed_paths=tuple(meta.get("allowed_paths") or ()),
                    expected_paths=tuple(meta.get("changed_paths") or ()),
                    acceptance_command=acceptance_command,
                ))
                if notes and notes[-1].startswith("ACCEPTANCE_PASS:"):
                    verdict = "PASS"
                    passed = 1
                    notes[-1] = "isolated Docker acceptance command exited 0"
                elif notes and notes[-1].startswith("ACCEPTANCE_FAIL:"):
                    verdict = "FAIL"
                    failed = 1
                    notes[-1] = "isolated Docker acceptance command exited non-zero"
                else:
                    verdict = "INCONCLUSIVE"

        if candidate_id:
            evidence.append(candidate_id)
        log_artifact = self.store.store_artifact(
            content="\n".join(notes).encode("utf-8"),
            kind="docker_evaluation_log",
            meta={"task_id": task_id, "attempt_id": attempt_id, "verdict": verdict},
            ts_unix=self._now(),
        )
        evidence.append(log_artifact)
        receipt = EvaluationReceipt(
            receipt_id=f"eval-{uuid.uuid4().hex}",
            task_id=task_id,
            attempt_id=attempt_id,
            candidate_commit=candidate_commit,
            evaluator_id=self.evaluator_id,
            verdict=verdict,
            acceptance_command=acceptance_command or "UNAVAILABLE",
            tests_passed=passed,
            tests_failed=failed,
            evidence_artifact_ids=tuple(evidence),
            notes="; ".join(notes) or "no evaluation result",
            created_at_unix=self._now(),
        )
        self.store.store_artifact(
            content=receipt.model_dump_json().encode("utf-8"),
            kind="evaluation_receipt",
            meta={
                "task_id": task_id,
                "attempt_id": attempt_id,
                "verdict": verdict,
                "evaluator_id": self.evaluator_id,
            },
            ts_unix=self._now(),
        )
        return receipt

    def _evaluate_patch(
        self,
        *,
        repo_root: Path,
        base_sha: str,
        patch: bytes,
        allowed_paths: tuple[str, ...],
        expected_paths: tuple[str, ...],
        acceptance_command: str,
    ) -> list[str]:
        notes: list[str] = []
        with tempfile.TemporaryDirectory(prefix="miniature-eval-") as temp:
            clone = Path(temp) / "workspace"
            clone_result = self._run(
                ["git", "clone", "--no-hardlinks", "--no-checkout", str(repo_root), str(clone)],
                capture_output=True, text=True, timeout=120, check=False,
            )
            if clone_result.returncode:
                return ["clone unavailable: " + (clone_result.stderr or "")[-800:]]
            checkout = self._run(
                ["git", "-C", str(clone), "checkout", "--detach", base_sha],
                capture_output=True, text=True, timeout=60, check=False,
            )
            if checkout.returncode:
                return ["base SHA unavailable in clean evaluator clone"]
            self._run(
                ["git", "-C", str(clone), "remote", "remove", "origin"],
                capture_output=True, text=True, timeout=15, check=False,
            )
            check = self._run(
                ["git", "-C", str(clone), "apply", "--check", "--binary", "-"],
                input=patch, capture_output=True, text=False, timeout=30, check=False,
            )
            if check.returncode:
                return ["candidate patch cannot be applied to the exact clean base"]
            applied = self._run(
                ["git", "-C", str(clone), "apply", "--binary", "-"],
                input=patch, capture_output=True, text=False, timeout=30, check=False,
            )
            if applied.returncode:
                return ["candidate patch application failed"]
            head = self._run(
                ["git", "-C", str(clone), "rev-parse", "HEAD"],
                capture_output=True, text=True, timeout=15, check=True,
            ).stdout.strip()
            if head != base_sha:
                return ["evaluator clone HEAD changed unexpectedly"]
            names = self._run(
                ["git", "-C", str(clone), "add", "-N", "--", "."],
                capture_output=True, text=True, timeout=30, check=False,
            )
            self._run(
                ["git", "-C", str(clone), "diff", "--name-only", "--"],
                capture_output=True, text=True, timeout=30, check=True,
            ).stdout.splitlines()
            changed = sorted(set(name.replace("\\", "/") for name in names))
            if not changed:
                return ["candidate patch contains no file changes"]
            if sorted(set(expected_paths)) != changed:
                return ["candidate patch changed-path manifest mismatch"]
            for path in changed:
                if not _safe_repo_path(path) or not _inside_scope(path, allowed_paths):
                    return [f"candidate patch path is outside approved scope: {path}"]

            image_check = self._run(
                [self.docker_executable, "image", "inspect", self.image or ""],
                capture_output=True, text=True, timeout=20, check=False,
            )
            if image_check.returncode:
                return ["pinned evaluator image is not present locally; pull is disabled"]
            command = [
                self.docker_executable, "run", "--rm",
                "--pull=never",
                "--network=none",
                "--read-only",
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges",
                "--pids-limit=256",
                "--memory", self.memory_limit,
                "--cpus", self.cpu_limit,
                "--tmpfs", "/tmp:rw,noexec,nosuid,size=256m",
                "-v", f"{clone.resolve()}:/workspace:rw",
                "-w", "/workspace",
                self.image or "",
                "sh", "-lc", acceptance_command,
            ]
            try:
                result = self._run(
                    command,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout_seconds,
                    check=False,
                    env=_minimal_evaluator_env(),
                )
            except subprocess.TimeoutExpired:
                return ["acceptance command timed out in isolated Docker evaluator"]
            log_text = (result.stdout or "")[-2000:] + "\n" + (result.stderr or "")[-2000:]
            if result.returncode == 0:
                return ["ACCEPTANCE_PASS: " + log_text]
            return ["ACCEPTANCE_FAIL: " + log_text]


def _minimal_evaluator_env() -> dict[str, str]:
    keys = ("PATH", "SYSTEMROOT", "WINDIR", "TEMP", "TMP", "LANG", "LC_ALL")
    import os
    return {key: os.environ[key] for key in keys if key in os.environ}


def _safe_repo_path(path: str) -> bool:
    parts = path.replace("\\", "/").split("/")
    if not path or path.startswith("/") or any(p in ("", ".", "..") for p in parts):
        return False
    if ".git" in parts:
        return False
    name = parts[-1].lower()
    return not (
        name in {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519", "credentials"}
        or name.endswith((".pem", ".key", ".p12", ".pfx"))
    )


def _inside_scope(path: str, scopes: tuple[str, ...]) -> bool:
    for scope in scopes:
        base = scope.replace("\\", "/").rstrip("/")
        if path == base or path.startswith(base + "/"):
            return True
    return False
