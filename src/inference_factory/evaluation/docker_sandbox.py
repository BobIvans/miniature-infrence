"""Independent Docker sandbox evaluator for candidate coding patches.

The evaluator rebuilds a clean candidate from an exact base SHA, applies one
content-addressed patch, verifies changed paths against the task scope, and
runs a strict allowlisted test command inside a pinned local container image.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Callable

from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.contracts.task import Task
from inference_factory.evaluation.base import EvaluatorError
from inference_factory.ledger.store import EventStore

_SHA_RE = re.compile(r"^[0-9a-f]{40}$")
_IMAGE_RE = re.compile(r"^.+@sha256:([0-9a-f]{64})$")
_SAFE_TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
_PYTEST_OPTIONS = frozenset({"-q", "-x", "-ra", "--disable-warnings", "--tb=short"})


@dataclass(frozen=True)
class DockerSandboxConfig:
    image_ref: str
    docker_host: str = "unix:///var/run/docker.sock"
    timeout_seconds: int = 300
    memory_mb: int = 2048
    cpus: float = 2.0
    pids_limit: int = 128
    max_patch_bytes: int = 5_000_000
    max_log_bytes: int = 1_000_000

    @property
    def image_digest(self) -> str:
        match = _IMAGE_RE.fullmatch(self.image_ref)
        if match is None:
            raise ValueError("image_ref must be pinned as name@sha256:<64 hex>")
        return "sha256:" + match.group(1)

    def validate(self) -> None:
        _ = self.image_digest
        if self.docker_host not in {
            "unix:///var/run/docker.sock",
            "npipe:////./pipe/docker_engine",
        }:
            raise ValueError("docker_host must be an explicitly allowed local socket")
        if not 1 <= self.timeout_seconds <= 1800:
            raise ValueError("timeout_seconds must be between 1 and 1800")
        if not 256 <= self.memory_mb <= 8192:
            raise ValueError("memory_mb must be between 256 and 8192")
        if not 0.5 <= self.cpus <= 8:
            raise ValueError("cpus must be between 0.5 and 8")
        if not 32 <= self.pids_limit <= 512:
            raise ValueError("pids_limit must be between 32 and 512")
        if not 1 <= self.max_patch_bytes <= 5_000_000:
            raise ValueError("max_patch_bytes must be between 1 and 5000000")
        if not 1024 <= self.max_log_bytes <= 1_000_000:
            raise ValueError("max_log_bytes must be between 1024 and 1000000")


DockerRunner = Callable[..., subprocess.CompletedProcess[str]]


class DockerSandboxEvaluator:
    """Independent, bounded evaluator; no Docker socket enters the container.

    The host talks to a local Docker socket only. The test container gets a
    read-only candidate checkout, no network, no extra capabilities, a
    non-root UID, bounded CPU/RAM/PIDs and a small writable tmpfs. No host
    secrets or environment variables are forwarded.
    """

    evaluator_id = "docker-sandbox-evaluator"
    saturated = False

    def __init__(
        self,
        *,
        repo_root: str | Path,
        work_root: str | Path,
        store: EventStore,
        config: DockerSandboxConfig,
        evaluator_id: str = "docker-sandbox-evaluator",
        docker_runner: DockerRunner | None = None,
    ) -> None:
        config.validate()
        if not evaluator_id.strip():
            raise ValueError("evaluator_id must not be empty")
        raw_repo_root = Path(repo_root).expanduser()
        if raw_repo_root.is_symlink():
            raise ValueError("repo_root must not be a symlink")
        self.repo_root = raw_repo_root.resolve(strict=True)
        if not self.repo_root.is_dir():
            raise ValueError("repo_root must be a directory")
        raw_work_root = Path(work_root).expanduser()
        if raw_work_root.is_symlink():
            raise ValueError("work_root must not be a symlink")
        self.work_root = raw_work_root.resolve()
        self.work_root.mkdir(parents=True, exist_ok=True)
        if not self.work_root.is_dir():
            raise ValueError("work_root must be a regular directory")
        if (
            self.work_root.is_relative_to(self.repo_root)
            or self.repo_root.is_relative_to(self.work_root)
        ):
            raise ValueError("work_root must be separate from the source checkout")
        self.disabled_hooks_root = self.work_root / ".git-hooks-disabled"
        if self.disabled_hooks_root.is_symlink():
            raise ValueError("disabled hooks path must not be a symlink")
        self.disabled_hooks_root.mkdir(exist_ok=True)
        self.store = store
        self.config = config
        self.evaluator_id = evaluator_id
        self.docker_runner = docker_runner

    def evaluate(
        self,
        *,
        task_id: str,
        attempt_id: str,
        candidate_commit: str,
        artifact_ids: list[str],
        acceptance_command: str,
    ) -> EvaluationReceipt:
        if not _SAFE_TASK_ID.fullmatch(task_id):
            raise EvaluatorError("task_id is not a safe identifier")
        if not _SHA_RE.fullmatch(candidate_commit):
            raise EvaluatorError("candidate base must be a full lowercase Git SHA")

        task = self._load_task(task_id)
        if task.base_commit != candidate_commit:
            raise EvaluatorError("task base SHA differs from evaluator base SHA")

        patch_id, patch_bytes, patch_sha = self._load_patch(
            task_id=task_id,
            base_sha=candidate_commit,
            artifact_ids=artifact_ids,
        )
        command_kind, command_args = self._parse_acceptance_command(
            acceptance_command
        )

        started = time.monotonic()
        temp_dir = Path(
            tempfile.mkdtemp(prefix="krypton-eval-", dir=self.work_root)
        ).resolve()
        try:
            candidate_root = temp_dir / "candidate"
            candidate_root.mkdir()
            self._prepare_candidate(
                candidate_root,
                base_sha=candidate_commit,
                patch_bytes=patch_bytes,
                owned_paths=task.owned_paths,
                command_kind=command_kind,
                command_args=command_args,
            )
            candidate_sha = self._commit_candidate(candidate_root, attempt_id)
            output, exit_code, policy_status = self._run_container(
                candidate_root=candidate_root,
                command_kind=command_kind,
                command_args=command_args,
                temp_dir=temp_dir,
            )
            elapsed = max(time.monotonic() - started, 0.001)
            output = _truncate_utf8(output, self.config.max_log_bytes)
            return self._build_receipt(
                task_id=task_id,
                attempt_id=attempt_id,
                base_sha=candidate_commit,
                candidate_sha=candidate_sha,
                patch_id=patch_id,
                patch_sha=patch_sha,
                output=output,
                exit_code=exit_code,
                policy_status=policy_status,
                elapsed=elapsed,
                command=acceptance_command,
                command_kind=command_kind,
            )
        finally:
            _safe_remove_tree(temp_dir, self.work_root)

    def _load_task(self, task_id: str) -> Task:
        events = [
            event for event in self.store.events_for_task(task_id)
            if event.type == "task_registered"
        ]
        if not events:
            raise EvaluatorError(f"task {task_id} has no registration event")
        payload = events[-1].payload.get("task")
        if not isinstance(payload, dict):
            raise EvaluatorError("task registration payload is malformed")
        try:
            return Task.model_validate(payload)
        except Exception as exc:
            raise EvaluatorError("task registration payload failed validation") from exc

    def _load_patch(
        self,
        *,
        task_id: str,
        base_sha: str,
        artifact_ids: list[str],
    ) -> tuple[str, bytes, str]:
        patches: list[tuple[str, bytes, dict[str, Any]]] = []
        for artifact_id in artifact_ids:
            try:
                content, meta = self.store.get_artifact(artifact_id)
            except Exception as exc:
                raise EvaluatorError("candidate artifact is missing") from exc
            if meta.get("task_id") == task_id and meta.get("kind") == "patch":
                patches.append((artifact_id, content, meta))
        # Older worker receipts store artifact kind in the artifact row, not
        # necessarily metadata. Query the authoritative EventStore row too.
        if not patches:
            for artifact_id in artifact_ids:
                row = self.store._conn.execute(
                    "SELECT kind, meta FROM artifacts WHERE artifact_id=?",
                    (artifact_id,),
                ).fetchone()
                if row is None or row["kind"] != "patch":
                    continue
                meta = json.loads(row["meta"])
                content, _ = self.store.get_artifact(artifact_id)
                if meta.get("task_id") == task_id:
                    patches.append((artifact_id, content, meta))
        if len(patches) != 1:
            raise EvaluatorError("exactly one task patch artifact is required")

        artifact_id, content, meta = patches[0]
        if len(content) > self.config.max_patch_bytes:
            raise EvaluatorError("candidate patch exceeds the configured byte limit")
        actual_sha = hashlib.sha256(content).hexdigest()
        declared_sha = meta.get("sha256") or actual_sha
        if declared_sha != actual_sha:
            raise EvaluatorError("candidate patch content hash mismatch")
        if meta.get("repo_sha") != base_sha:
            raise EvaluatorError("patch artifact base SHA differs from the task base")
        return artifact_id, content, actual_sha

    @staticmethod
    def _parse_acceptance_command(command: str) -> tuple[str, tuple[str, ...]]:
        if not isinstance(command, str) or not command.strip():
            raise EvaluatorError("acceptance_command must not be empty")
        if any(char in command for char in (";", "|", "&", ">", "<", "$", "`")):
            raise EvaluatorError(
                "acceptance_command contains a forbidden shell operator"
            )
        try:
            tokens = shlex.split(command, posix=True)
        except ValueError as exc:
            raise EvaluatorError("acceptance_command is malformed") from exc

        if tokens[:3] in (["python", "-m", "pytest"], ["python3", "-m", "pytest"]):
            tokens = tokens[3:]
            kind = "pytest"
        elif tokens and tokens[0] == "pytest":
            tokens = tokens[1:]
            kind = "pytest"
        elif tokens[:3] in (
            ["python", "-m", "compileall"],
            ["python3", "-m", "compileall"],
        ):
            args = tokens[3:]
            if args not in (["-q", "src", "tests"], ["src", "tests"]):
                raise EvaluatorError("compileall command is outside the allowlist")
            return "compileall", ("-q", "src", "tests")
        else:
            raise EvaluatorError("acceptance_command is outside the test allowlist")

        options: list[str] = []
        targets: list[str] = []
        for token in tokens:
            if token in _PYTEST_OPTIONS:
                options.append(token)
            elif token.startswith("--maxfail="):
                value = token.partition("=")[2]
                if not value.isdigit() or not 1 <= int(value) <= 10:
                    raise EvaluatorError("--maxfail must be between 1 and 10")
                options.append(token)
            elif token.startswith("-"):
                raise EvaluatorError(f"pytest option is not allowlisted: {token}")
            else:
                path = PurePosixPath(token)
                if (
                    path.is_absolute()
                    or any(part in {"", ".", ".."} for part in path.parts)
                    or path.parts[0] != "tests"
                ):
                    raise EvaluatorError("pytest targets must stay under tests/")
                targets.append(path.as_posix())

        if not targets:
            targets = ["tests"]
        return "pytest", tuple(options + targets)

    def _git(
        self,
        candidate_root: Path,
        *args: str,
        input_bytes: bytes | None = None,
        timeout: int = 60,
    ) -> str:
        command = [
            "git",
            "-c", f"core.hooksPath={self.disabled_hooks_root}",
            "-C", str(candidate_root),
            *args,
        ]
        environment = {
            "PATH": os.environ.get("PATH", ""),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_AUTHOR_NAME": "Krypton Sandbox Evaluator",
            "GIT_AUTHOR_EMAIL": "krypton-evaluator@localhost",
            "GIT_COMMITTER_NAME": "Krypton Sandbox Evaluator",
            "GIT_COMMITTER_EMAIL": "krypton-evaluator@localhost",
        }
        try:
            completed = subprocess.run(
                command,
                input=input_bytes,
                capture_output=True,
                timeout=timeout,
                check=False,
                env=environment,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            raise EvaluatorError(
                f"git evaluation preparation failed: {type(exc).__name__}"
            ) from exc
        stdout = completed.stdout.decode("utf-8", "replace")
        stderr = completed.stderr.decode("utf-8", "replace")
        if completed.returncode != 0:
            raise EvaluatorError(
                "git evaluation preparation failed: "
                + _truncate_utf8(stderr or stdout, 4000)
            )
        return stdout.strip()

    def _prepare_candidate(
        self,
        candidate_root: Path,
        *,
        base_sha: str,
        patch_bytes: bytes,
        owned_paths: tuple[str, ...],
        command_kind: str,
        command_args: tuple[str, ...],
    ) -> None:
        source_root = self.repo_root
        if source_root.is_symlink():
            raise EvaluatorError("source repository root must not be a symlink")
        self._git(candidate_root, "init", "--quiet")
        self._git(
            candidate_root,
            "fetch",
            "--no-tags",
            "--no-recurse-submodules",
            "--",
            str(source_root),
            base_sha,
        )
        self._git(candidate_root, "checkout", "--quiet", "--detach", "FETCH_HEAD")
        actual_base = self._git(candidate_root, "rev-parse", "HEAD")
        if actual_base != base_sha:
            raise EvaluatorError(
                "candidate checkout differs from the exact task base SHA"
            )
        self._validate_acceptance_targets(
            candidate_root,
            command_kind=command_kind,
            command_args=command_args,
        )

        self._git(candidate_root, "apply", "--check", "-", input_bytes=patch_bytes)
        self._git(candidate_root, "apply", "--", "-", input_bytes=patch_bytes)
        changed = self._git(
            candidate_root,
            "diff",
            "--name-only",
            "--no-renames",
            "HEAD",
            "--",
        ).splitlines()
        if not changed:
            raise EvaluatorError("candidate patch has no changed paths")
        untracked = self._git(
            candidate_root,
            "ls-files",
            "--others",
            "--exclude-standard",
            "-z",
        )
        changed = sorted(set(changed) | {item for item in untracked.split(chr(0)) if item})
        if not changed:
            raise EvaluatorError("candidate patch has no changed paths")
        scopes = tuple(_safe_repo_path(path) for path in owned_paths)
        canonical_changed = [_safe_repo_path(path) for path in changed]
        protected = [
            path for path in canonical_changed if _is_evaluator_protected(path)
        ]
        if protected:
            raise EvaluatorError(
                "candidate patch modifies evaluator-protected paths: "
                + ", ".join(protected[:20])
            )
        out_of_scope = [
            path for path in canonical_changed
            if not any(_in_scope(path, scope) for scope in scopes)
        ]
        if out_of_scope:
            raise EvaluatorError(
                "candidate patch exceeds task owned_paths: "
                + ", ".join(out_of_scope[:20])
            )
        for path in canonical_changed:
            current = candidate_root
            for part in PurePosixPath(path).parts:
                current = current / part
                if current.is_symlink():
                    raise EvaluatorError(
                        f"candidate patch created or traverses a symlink: {path}"
                    )
            if current.exists() and not current.resolve().is_relative_to(candidate_root):
                raise EvaluatorError(f"candidate patch escapes the checkout: {path}")

    @staticmethod
    def _validate_acceptance_targets(
        candidate_root: Path,
        *,
        command_kind: str,
        command_args: tuple[str, ...],
    ) -> None:
        if command_kind == "compileall":
            targets = ("src", "tests")
        else:
            targets = tuple(item for item in command_args if not item.startswith("-"))
        if not targets:
            raise EvaluatorError("acceptance command has no immutable test target")
        for target in targets:
            path = PurePosixPath(target)
            if path.is_absolute() or any(
                part in {"", ".", ".."} for part in path.parts
            ):
                raise EvaluatorError("acceptance target is not a canonical relative path")
            if path.parts[0] != "tests" and command_kind == "pytest":
                raise EvaluatorError("pytest targets must remain under tests/")
            current = candidate_root
            for part in path.parts:
                current = current / part
                if current.is_symlink():
                    raise EvaluatorError("acceptance target traverses a symlink")
            if not current.exists():
                raise EvaluatorError(
                    f"acceptance target is not present at the immutable base SHA: {target}"
                )
            if not current.resolve().is_relative_to(candidate_root):
                raise EvaluatorError("acceptance target escapes the candidate checkout")

    def _commit_candidate(self, candidate_root: Path, attempt_id: str) -> str:
        if not _SAFE_TASK_ID.fullmatch(attempt_id):
            raise EvaluatorError("attempt_id is not a safe identifier")
        self._git(candidate_root, "add", "--all")
        self._git(
            candidate_root,
            "commit",
            "--quiet",
            "--no-gpg-sign",
            "-m",
            f"Sandbox evaluation candidate {attempt_id}",
        )
        candidate_sha = self._git(candidate_root, "rev-parse", "HEAD")
        if not _SHA_RE.fullmatch(candidate_sha):
            raise EvaluatorError("candidate commit SHA is malformed")
        return candidate_sha

    def _docker_env(self, home: Path) -> dict[str, str]:
        docker_config = home / ".docker"
        docker_config.mkdir(parents=True, exist_ok=True)
        env = {
            "PATH": os.environ.get("PATH", ""),
            "HOME": str(home),
            "DOCKER_CONFIG": str(docker_config),
        }
        for key in ("SYSTEMROOT", "WINDIR", "PATHEXT"):
            if key in os.environ:
                env[key] = os.environ[key]
        return env

    def _docker(
        self,
        args: list[str],
        *,
        timeout: int,
        env: dict[str, str],
    ) -> subprocess.CompletedProcess[str]:
        if self.docker_runner is not None:
            try:
                completed = self.docker_runner(
                    args,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    check=False,
                    shell=False,
                    env=env,
                )
            except subprocess.TimeoutExpired as exc:
                raise TimeoutError("Docker sandbox command timed out") from exc
            except OSError as exc:
                raise EvaluatorError(
                    f"local Docker engine is unavailable: {type(exc).__name__}"
                ) from exc
            return subprocess.CompletedProcess(
                args,
                completed.returncode,
                stdout=_truncate_utf8(
                    (completed.stdout or "") + (completed.stderr or ""),
                    self.config.max_log_bytes,
                ),
                stderr="",
            )

        try:
            process = subprocess.Popen(
                args,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                shell=False,
                env=env,
            )
        except OSError as exc:
            raise EvaluatorError(
                f"local Docker engine is unavailable: {type(exc).__name__}"
            ) from exc

        captured = bytearray()

        def drain_output() -> None:
            assert process.stdout is not None
            while True:
                chunk = process.stdout.read(65536)
                if not chunk:
                    break
                remaining = self.config.max_log_bytes - len(captured)
                if remaining > 0:
                    captured.extend(chunk[:remaining])

        reader = threading.Thread(target=drain_output, daemon=True)
        reader.start()
        try:
            return_code = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            process.kill()
            process.wait()
            reader.join(timeout=5)
            raise TimeoutError("Docker sandbox command timed out") from exc
        reader.join(timeout=5)
        output = bytes(captured).decode("utf-8", "replace")
        return subprocess.CompletedProcess(
            args,
            return_code,
            stdout=output,
            stderr="",
        )

    def _run_container(
        self,
        *,
        candidate_root: Path,
        command_kind: str,
        command_args: tuple[str, ...],
        temp_dir: Path,
    ) -> tuple[str, int | None, str]:
        env = self._docker_env(temp_dir)
        inspect = [
            "docker", "--host", self.config.docker_host,
            "image", "inspect",
            "--format", "{{json .RepoDigests}}",
            self.config.image_ref,
        ]
        inspected = self._docker(inspect, timeout=30, env=env)
        if inspected.returncode != 0:
            return (
                inspected.stderr or "pinned evaluator image is not present locally",
                None,
                "INCONCLUSIVE",
            )
        try:
            repo_digests = json.loads(inspected.stdout)
        except json.JSONDecodeError:
            return "Docker image inspection returned invalid JSON", None, "INCONCLUSIVE"
        if not isinstance(repo_digests, list) or self.config.image_ref not in repo_digests:
            return (
                "local Docker image does not attest the configured exact digest",
                None,
                "INCONCLUSIVE",
            )

        cidfile = temp_dir / "container.cid"
        mount_source = str(candidate_root.resolve())
        if "," in mount_source:
            return (
                "candidate path contains a Docker mount delimiter",
                None,
                "INCONCLUSIVE",
            )

        command = [
            "docker", "--host", self.config.docker_host,
            "run",
            "--rm",
            "--pull=never",
            "--cidfile", str(cidfile),
            "--stop-timeout", "1",
            "--network=none",
            "--read-only",
            "--cap-drop=ALL",
            "--security-opt=no-new-privileges:true",
            "--pids-limit", str(self.config.pids_limit),
            "--memory", f"{self.config.memory_mb}m",
            "--cpus", str(self.config.cpus),
            "--user", "65532:65532",
            "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=256m",
            "--env", "HOME=/tmp",
            "--env", "TMPDIR=/tmp",
            "--env", "PYTHONDONTWRITEBYTECODE=1",
            "--env", "PYTHONNOUSERSITE=1",
            "--mount", f"type=bind,source={mount_source},target=/workspace,readonly",
            "--workdir", "/workspace",
            "--entrypoint", "python",
            self.config.image_ref,
            *(
                [
                    "-I",
                    "-c",
                    "import sys, pytest; sys.path.insert(0, '/workspace'); "
                    "raise SystemExit(pytest.main(['-p', 'no:cacheprovider', *sys.argv[1:]]))",
                    *command_args,
                ]
                if command_kind == "pytest"
                else [
                    "-I",
                    "-c",
                    "import compileall; ok = compileall.compile_dir('src', quiet=1) "
                    "and compileall.compile_dir('tests', quiet=1); "
                    "raise SystemExit(0 if ok else 1)",
                ]
            ),
        ]
        started = time.monotonic()
        try:
            completed = self._docker(
                command,
                timeout=self.config.timeout_seconds,
                env=env,
            )
        except TimeoutError:
            self._cleanup_container(cidfile, env)
            return "sandbox evaluation timed out", None, "INCONCLUSIVE"
        output = (completed.stdout or "") + (completed.stderr or "")
        elapsed = max(time.monotonic() - started, 0.001)
        if elapsed > self.config.timeout_seconds + 1:
            return (
                "sandbox evaluation exceeded its wall-clock bound",
                completed.returncode,
                "INCONCLUSIVE",
            )
        if completed.returncode == 0:
            if command_kind == "compileall":
                return output, completed.returncode, "PASS"
            if re.search(r"\b\d+ passed\b", output):
                return output, completed.returncode, "PASS"
            return output + "\nNo passing pytest summary was emitted.", completed.returncode, "INCONCLUSIVE"
        return output, completed.returncode, "FAIL"

    def _cleanup_container(self, cidfile: Path, env: dict[str, str]) -> None:
        try:
            container_id = cidfile.read_text(encoding="ascii").strip()
        except OSError:
            return
        if not re.fullmatch(r"[0-9a-f]{12,64}", container_id):
            return
        try:
            self._docker(
                [
                    "docker", "--host", self.config.docker_host,
                    "rm", "-f", container_id,
                ],
                timeout=15,
                env=env,
            )
        except (EvaluatorError, TimeoutError):
            return

    def _build_receipt(
        self,
        *,
        task_id: str,
        attempt_id: str,
        base_sha: str,
        candidate_sha: str,
        patch_id: str,
        patch_sha: str,
        output: str,
        exit_code: int | None,
        policy_status: str,
        elapsed: float,
        command: str,
        command_kind: str,
    ) -> EvaluationReceipt:
        encoded = output.encode("utf-8", "replace")
        output_sha = hashlib.sha256(encoded).hexdigest()
        log_id = self.store.store_artifact(
            content=encoded,
            kind="sandbox_evaluation_log",
            meta={
                "task_id": task_id,
                "attempt_id": attempt_id,
                "base_commit": base_sha,
                "candidate_commit": candidate_sha,
                "evaluator_id": self.evaluator_id,
                "log_sha256": output_sha,
            },
        )
        passed_match = re.search(r"\b(\d+) passed\b", output)
        failed_match = re.search(r"\b(\d+) failed\b", output)
        passed = (
            int(passed_match.group(1))
            if passed_match
            else (1 if policy_status == "PASS" and command_kind == "compileall" else 0)
        )
        failed = (
            int(failed_match.group(1))
            if failed_match
            else (1 if policy_status == "FAIL" else 0)
        )
        verdict = policy_status if policy_status in {"PASS", "FAIL"} else "INCONCLUSIVE"
        receipt = EvaluationReceipt(
            receipt_id=f"sandbox-{attempt_id}",
            task_id=task_id,
            attempt_id=attempt_id,
            candidate_commit=candidate_sha,
            evaluator_id=self.evaluator_id,
            verdict=verdict,
            acceptance_command=command,
            tests_passed=passed,
            tests_failed=failed,
            evidence_artifact_ids=(patch_id, log_id),
            notes=(
                f"docker sandbox {verdict}; image={self.config.image_ref}; "
                f"exit_code={exit_code}; log_sha256={output_sha}"
            ),
            created_at_unix=self.store._now(),
            base_commit=base_sha,
            candidate_patch_sha256=patch_sha,
            evaluator_image_digest=self.config.image_digest,
            exit_code=exit_code,
            duration_seconds=round(elapsed, 6),
            log_sha256=output_sha,
        )
        self.store.store_artifact(
            content=receipt.model_dump_json().encode("utf-8"),
            kind="evaluation_receipt",
            meta={
                "task_id": task_id,
                "attempt_id": attempt_id,
                "evaluator_id": self.evaluator_id,
                "verdict": verdict,
            },
        )
        return receipt


def _safe_repo_path(value: str) -> str:
    if (
        not isinstance(value, str)
        or not value
        or "\\" in value
        or "\x00" in value
        or ":" in value
    ):
        raise EvaluatorError("task contains a non-canonical owned path")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise EvaluatorError("task contains an unsafe owned path")
    return value.rstrip("/")


def _is_evaluator_protected(path: str) -> bool:
    parts = PurePosixPath(path).parts
    protected_names = {
        "conftest.py",
        "pytest.ini",
        "pyproject.toml",
        "tox.ini",
        "setup.cfg",
        "sitecustomize.py",
        "usercustomize.py",
    }
    return (
        path == "tests"
        or path.startswith("tests/")
        or any(part in protected_names for part in parts)
    )


def _in_scope(path: str, scope: str) -> bool:
    return path == scope or path.startswith(scope.rstrip("/") + "/")


def _truncate_utf8(value: str, max_bytes: int) -> str:
    encoded = value.encode("utf-8", "replace")
    if len(encoded) <= max_bytes:
        return value
    return encoded[:max_bytes].decode("utf-8", "ignore") + "\n[TRUNCATED]"


def _safe_remove_tree(path: Path, parent: Path) -> None:
    resolved = path.resolve()
    root = parent.resolve()
    if resolved == root or not resolved.is_relative_to(root):
        raise EvaluatorError("refusing to remove a path outside evaluator work_root")
    if resolved.is_symlink():
        raise EvaluatorError("refusing to remove a symlinked evaluation worktree")
    shutil.rmtree(resolved, ignore_errors=False)
