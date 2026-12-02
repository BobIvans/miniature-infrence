"""Hermes execution CLI wired to the canonical Miniature control plane."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.contracts.validation import validate_plan
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.runtime import run_task
from inference_factory.control_plane.scheduler import AgentScheduler
from inference_factory.evaluation.docker import DockerEvaluator
from inference_factory.inference.admission.scheduler import InferenceAdmissionScheduler
from inference_factory.inference.backends.openai_compatible import OpenAICompatibleBackend
from inference_factory.inference.backends.types import (
    BackendCapabilities,
    RuntimeIdentity,
)
from inference_factory.ledger.store import EventStore
from inference_factory.workers.hermes import HermesWorker, HermesWorkerConfig

_IMAGE_RE = re.compile(r"^[A-Za-z0-9._/:+-]+@sha256:[a-f0-9]{64}$")


def _json_file(path: str) -> dict:
    value = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def add_hermes_commands(subparsers) -> None:
    group = subparsers.add_parser(
        "hermes",
        help="launch a Hermes coding worker through the Miniature control plane",
    )
    commands = group.add_subparsers(dest="hermes_command", required=True)

    doctor = commands.add_parser(
        "doctor",
        help="verify local Hermes, Docker, repo pins and configured inference endpoint",
    )
    doctor.add_argument("--config", required=True)
    doctor.set_defaults(fn=cmd_hermes_doctor)

    run = commands.add_parser(
        "run",
        help="run one bounded task with dual-repository RepoIntel and Hermes",
    )
    run.add_argument("--config", required=True)
    run.add_argument("--goal", required=True)
    run.add_argument("--task", required=True)
    run.add_argument("--db", default="state/hermes-agent.sqlite3")
    run.set_defaults(fn=cmd_hermes_run)


def _build_backend(config: HermesWorkerConfig) -> OpenAICompatibleBackend:
    capabilities = BackendCapabilities(
        backend_id="hermes-gateway-upstream",
        model_id=config.inference_model_id,
        quantization=config.inference_quantization,
        device_arch=config.inference_device_arch,
        streaming=True,
        cancellation=True,
        available_metrics=("prompt_tokens", "completion_tokens"),
    )
    return OpenAICompatibleBackend(
        base_url=config.inference_upstream_base_url,
        model_id=config.inference_model_id,
        capabilities=capabilities,
        identity=RuntimeIdentity(
            backend_id="hermes-gateway-upstream",
            engine="openai-compatible",
            gpu_identity=config.inference_device_arch,
            profile_id=config.inference_profile_id,
        ),
        api_key=config.inference_api_key,
    )


def cmd_hermes_doctor(args) -> int:
    config = HermesWorkerConfig.from_json(args.config)
    config.validate()
    checks = {
        "hermes_cli": shutil.which(config.hermes_executable) is not None,
        "docker_cli": shutil.which(config.docker_executable) is not None,
    }
    docker_version = None
    if checks["docker_cli"]:
        result = subprocess.run(
            [config.docker_executable, "info", "--format", "{{.ServerVersion}}"],
            capture_output=True, text=True, timeout=20, check=False,
        )
        checks["docker_daemon"] = result.returncode == 0
        docker_version = (result.stdout or "").strip() if result.returncode == 0 else None
    else:
        checks["docker_daemon"] = False
    for name, image in (
        ("terminal_image_cached", config.terminal_image),
        ("evaluator_image_cached", config.evaluator_image),
    ):
        if checks["docker_daemon"]:
            inspect = subprocess.run(
                [config.docker_executable, "image", "inspect", image or ""],
                capture_output=True, text=True, timeout=20, check=False,
            )
            checks[name] = inspect.returncode == 0
        else:
            checks[name] = False
    backend = _build_backend(config)
    try:
        health = backend.health()
        checks["inference_endpoint"] = health.ok
        detail = health.detail
    finally:
        backend.close()
    payload = {
        "status": "READY" if all(checks.values()) else "BLOCKED",
        "checks": checks,
        "docker_server_version": docker_version,
        "inference_detail": detail,
        "repo_pins": config.repo_refs,
        "terminal_image_pinned": bool(_IMAGE_RE.fullmatch(config.terminal_image or "")),
        "evaluator_image_pinned": bool(_IMAGE_RE.fullmatch(config.evaluator_image or "")),
        "paid_cloud_or_deployment_started": False,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0 if (
        all(checks.values())
        and payload["terminal_image_pinned"]
        and payload["evaluator_image_pinned"]
    ) else 2


def cmd_hermes_run(args) -> int:
    config = HermesWorkerConfig.from_json(args.config)
    config.validate()
    if not _IMAGE_RE.fullmatch(config.evaluator_image or ""):
        raise ValueError("config.evaluator_image must be pinned as image@sha256:<64 hex>")
    goal = GoalContract.model_validate(_json_file(args.goal))
    task = Task.model_validate(_json_file(args.task))
    if goal.base_commit != task.base_commit:
        raise ValueError("for a one-repository write task, GoalContract.base_commit must equal Task.base_commit")
    if task.repository_id not in ("studious-pancake", "miniature-infrence"):
        raise ValueError("task.repository_id must be one of the two canonical writable repositories")
    if task.repository_id not in config.repository_roots:
        raise ValueError("task.repository_id is not in the repository allowlist")
    missing_context = [
        repo_id for repo_id in task.context_repositories
        if repo_id not in config.repository_roots or repo_id not in config.repo_refs
    ]
    if missing_context:
        raise ValueError("unconfigured context repository aliases: " + ", ".join(missing_context))
    if config.repo_refs.get(task.repository_id) != task.base_commit:
        raise ValueError("task base_commit must equal the configured exact repository pin")
    if task.owner != "hermes-cli-worker":
        raise ValueError("task.owner must be 'hermes-cli-worker' for this worker adapter")
    if not (task.budget.max_tokens is not None
            or task.budget.max_output_tokens is not None
            or task.budget.max_input_tokens is not None):
        raise ValueError("finite token budget is required for Hermes coding tasks")
    graph = TaskGraph(goal_id=goal.goal_id, tasks=(task,))
    validate_plan(graph, goal)

    db_path = Path(args.db).resolve()
    store = EventStore(db_path)
    backend = _build_backend(config)
    try:
        if store.task_status(task.task_id) is not None:
            raise ValueError(f"task_id already exists in ledger: {task.task_id}")
        health = backend.health()
        if not health.ok:
            raise RuntimeError(f"inference endpoint is unhealthy: {health.detail}")

        scheduler = AgentScheduler(store, repo_sha=task.base_commit)
        inference_admission = InferenceAdmissionScheduler(
            store,
            repo_sha=task.base_commit,
        )
        scheduler.submit_plan(goal, graph)
        governor = BudgetGovernor(goal.goal_id, goal.budget)
        worker_budget = governor.child("hermes-cli-worker", task.budget)
        worker = HermesWorker(
            config=config,
            store=store,
            governor=worker_budget,
            backend=backend,
            admission=inference_admission,
        )
        evaluator = DockerEvaluator(
            store=store,
            repository_roots=config.repository_roots,
            docker_executable=config.docker_executable,
            image=config.evaluator_image,
            timeout_seconds=config.max_runtime_seconds,
        )
        halt = HaltSupervisor(store, repo_sha=task.base_commit)
        receipt = run_task(
            store=store,
            scheduler=scheduler,
            worker=worker,
            evaluator=evaluator,
            governor=governor,
            halt=halt,
            task_id=task.task_id,
            repo_sha=task.base_commit,
        )
        print(json.dumps({
            "receipt": receipt,
            "task_id": task.task_id,
            "repository_id": task.repository_id,
            "base_commit": task.base_commit,
            "repo_context_pins": config.repo_refs,
            "ledger": str(db_path),
            "hardware_identity": backend.runtime_identity().model_dump(mode="json"),
            "note": "The evaluator result is separate from the Hermes worker's success claim.",
        }, indent=2, sort_keys=True))
        return 0 if receipt.get("status") == "ACCEPTED" else 2
    finally:
        backend.close()
        store.close()
