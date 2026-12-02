"""Local-first Laya Desk: typed voice-to-task planning and a clickable browser UI.

The server binds to loopback only. Voice transcription and LLM planning are optional
adapters and may target loopback endpoints only. No shell, browser-control,
payment, wallet, signing, transaction, commit, push or merge tool is exposed here.
Queueing creates validated tasks in the existing EventStore; it does not start a
worker or provision a GPU.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from typing import Any

from pydantic import Field, ValidationError as PydanticValidationError

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.contracts.validation import (
    ValidationError as PlanValidationError,
    paths_overlap,
    validate_plan,
)
from inference_factory.ledger.store import EventStore
from inference_factory.control_plane.scheduler import AgentScheduler
from inference_factory.functions.cards import FunctionCardIndex
from inference_factory.functions import load_catalog


LOCAL_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
MAX_JSON_BYTES = 1_000_000
MAX_AUDIO_BYTES = 20 * 1024 * 1024
SAFE_WRITE_ROOTS = ("src/", "tests/", "docs/", "tools/")
PROTECTED_PREFIXES = (
    ".git/", ".github/workflows/", ".env", "secrets/", "credentials/",
    "private/", "wallet/", "isolated_signer_service/",
)
SAFE_COMMAND_PREFIXES = (
    "python -m pytest ",
    "pytest ",
    "python -m compileall ",
    "ruff check ",
    "mypy ",
)


class LayaError(ValueError):
    """Invalid or unsafe Laya input."""


class LayaTaskSpec(BudgetEnvelope.__class__):  # replaced below by a Pydantic model
    pass
