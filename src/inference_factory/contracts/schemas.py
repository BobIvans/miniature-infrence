"""JSON Schema export for wire compatibility.

The ChangeIntent protocol document reserves exact machine-readable JSON Schema
for "the runtime implementation PR" — this module is that deliverable.
"""

from __future__ import annotations

import json
from pathlib import Path

from inference_factory.contracts.change_intent import ChangeIntent
from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.integrity import GenerationIntegrityEvent
from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import Task
from inference_factory.contracts.worker import WorkerCapability
from inference_factory.compute.contracts import (
    ComputeNode,
    NodeIdentity,
    NodeCapabilities,
    ResourceSnapshot,
    RuntimeProfile,
    ComputeLease,
    HealthReceipt,
    RunReceipt,
    CostReceipt,
    RevocationReceipt,
)

EXPORTED_SCHEMAS: dict[str, type] = {
    "ChangeIntent": ChangeIntent,
    "Task": Task,
    "GoalContract": GoalContract,
    "Lease": Lease,
    "WorkerCapability": WorkerCapability,
    "EvaluationReceipt": EvaluationReceipt,
    "GenerationIntegrityEvent": GenerationIntegrityEvent,
    "ComputeNode": ComputeNode,
    "NodeIdentity": NodeIdentity,
    "NodeCapabilities": NodeCapabilities,
    "ResourceSnapshot": ResourceSnapshot,
    "RuntimeProfile": RuntimeProfile,
    "ComputeLease": ComputeLease,
    "HealthReceipt": HealthReceipt,
    "RunReceipt": RunReceipt,
    "CostReceipt": CostReceipt,
    "RevocationReceipt": RevocationReceipt,
}

SCHEMA_DIRNAME = "schemas"


def export_schemas(target_dir: str | Path) -> list[Path]:
    """Write every contract's JSON Schema as `<name>.schema.json` (stable)."""
    out_dir = Path(target_dir) / SCHEMA_DIRNAME
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, model in EXPORTED_SCHEMAS.items():
        schema = model.model_json_schema()
        path = out_dir / f"{name}.schema.json"
        path.write_text(json.dumps(schema, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        written.append(path)
    return written
