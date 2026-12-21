#!/usr/bin/env python3
"""Krypton Video Intelligence: explicitly selected OBS recording -> local knowledge graph.

Core orchestration uses only the Python standard library. FFmpeg/ffprobe are optional
external executables. Network calls are disabled unless an endpoint is supplied.
Remote vision is separately gated and requires an interactive confirmation.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import mimetypes
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

SUPPORTED_VIDEO_SUFFIXES = {".mp4", ".mkv", ".mov", ".webm", ".avi", ".mpeg", ".mpg", ".m4v"}
MAX_VIDEO_BYTES = 8 * 1024 * 1024 * 1024
MAX_DURATION_SECONDS = 2 * 60 * 60
MAX_FRAMES = 120
MAX_FRAME_BYTES = 8 * 1024 * 1024
MAX_REMOTE_FRAMES_BYTES = 50 * 1024 * 1024
MAX_AUDIO_BYTES = 260 * 1024 * 1024
LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1"}


class VideoIntelligenceError(RuntimeError):
    """Expected, user-correctable processing failure."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_selected_video(value: str | Path) -> Path:
    """Resolve one explicit user-selected path; never enumerate directories."""
    raw = Path(value).expanduser()
    if not raw.exists():
        raise VideoIntelligenceError(f"Selected video does not exist: {raw}")
    if raw.is_dir():
        raise VideoIntelligenceError("Select one video file, not a directory")
    path = raw.resolve(strict=True)
    if not path.is_file():
        raise VideoIntelligenceError("Selected input is not a regular file")
    if path.suffix.lower() not in SUPPORTED_VIDEO_SUFFIXES:
        raise VideoIntelligenceError(
            f"Unsupported video format {path.suffix!r}; supported: {', '.join(sorted(SUPPORTED_VIDEO_SUFFIXES))}"
        )
    size = path.stat().st_size
    if size < 1:
        raise VideoIntelligenceError("Selected video is empty")
    if size > MAX_VIDEO_BYTES:
        raise VideoIntelligenceError(f"Video exceeds {MAX_VIDEO_BYTES // (1024**3)} GiB limit")
    return path


def validate_model_url(value: str, *, allow_remote: bool = False) -> str:
    """Require HTTP loopback by default; remote HTTPS needs an explicit CLI gate."""
    parsed = urllib.parse.urlsplit(value)
    if parsed.scheme not in ({"http"} if not allow_remote else {"http", "https"}):
        raise VideoIntelligenceError("Model URL must use HTTP loopback or explicitly approved HTTPS")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise VideoIntelligenceError("Model URL must not contain credentials, query strings or fragments")
    if not parsed.hostname:
        raise VideoIntelligenceError("Model URL has no hostname")
    if parsed.hostname.lower() not in LOCAL_HOSTS and not allow_remote:
        raise VideoIntelligenceError("Remote model endpoints are blocked; use the explicit remote consent flag")
    if parsed.hostname.lower() not in LOCAL_HOSTS and parsed.scheme != "https":
        raise VideoIntelligenceError("Remote model endpoint must use HTTPS")
    if not parsed.path.startswith("/"):
        raise VideoIntelligenceError("Model URL must include an API path")
    return value.rstrip("/")


class _RejectRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        raise VideoIntelligenceError("Redirects are blocked for media processing requests")


def _url_opener() -> urllib.request.OpenerDirector:
    return urllib.request.build_opener(urllib.request.ProxyHandler({}), _RejectRedirect())


def _run_process(
    command: list[str], *, timeout: int, runner: Callable[..., Any] = subprocess.run
) -> subprocess.CompletedProcess:
    try:
        result = runner(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
            shell=False,
        )
    except FileNotFoundError as exc:
        raise VideoIntelligenceError(f"Required executable not found: {command[0]}") from exc
    except subprocess.TimeoutExpired as exc:
        raise VideoIntelligenceError(f"Process timed out: {command[0]}") from exc
    if result.returncode != 0:
        detail = (result.stderr or "").strip()[-2000:]
        raise VideoIntelligenceError(f"{command[0]} failed ({result.returncode}): {detail}")
    return result
