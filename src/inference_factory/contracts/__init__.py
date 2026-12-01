"""Versioned typed contracts for the durable control plane.

Schema set follows Task 001 (docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md):
GoalContract, Task, ChangeIntent, WorkerCapability, BudgetEnvelope, Lease,
EvaluationReceipt — plus the GenerationIntegrityEvent contract (INF-090).
"""

from inference_factory.contracts.base import CONTRACTS_SCHEMA_VERSION, VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.change_intent import (
    ADMISSION_OUTCOMES,
    ChangeIntent,
    IntentScope,
)
from inference_factory.contracts.evaluation import VERDICTS, EvaluationReceipt
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.integrity import WATCHDOG_VERDICTS, GenerationIntegrityEvent
from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import (
    TERMINAL_TASK_STATES,
    TASK_STATES,
    Task,
    TaskGraph,
)
from inference_factory.contracts.worker import WorkerCapability

__all__ = [
    "ADMISSION_OUTCOMES",
    "CONTRACTS_SCHEMA_VERSION",
    "BudgetEnvelope",
    "ChangeIntent",
    "EvaluationReceipt",
    "GenerationIntegrityEvent",
    "GoalContract",
    "IntentScope",
    "Lease",
    "Task",
    "TaskGraph",
    "TERMINAL_TASK_STATES",
    "TASK_STATES",
    "VERDICTS",
    "WATCHDOG_VERDICTS",
    "VersionedModel",
    "WorkerCapability",
]
