"""Build a local Krypton import bundle from Chrome history and selected media files.

The default mode is a dry-run. With --submit-local, the bundle is sent only to
the user's loopback Laya Desk, which stores history/transcript artifacts locally.
No external API, proxy, cloud endpoint, or browser automation is used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import re
import sqlite3
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.request import HTTPRedirectHandler

from inference_factory.laya.chrome_history import (
    DEFAULT_LIMIT,
    export_chrome_history,
    write_export,
)
from inference_factory.laya.media import SUPPORTED_MEDIA_SUFFIXES

SUPPORTED_IMPORT_SUFFIXES = SUPPORTED_MEDIA_SUFFIXES | {".txt", ".srt", ".vtt"}
MAX_MEDIA_BYTES = 200 * 1024 * 1024
MAX_MEDIA_FILES = 100
LOCAL_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})


class ImportErrorSafe(ValueError):
    """Invalid or unsafe local import request."""


class _RejectRedirect(HTTPRedirectHandler):
    handler_order = 1

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ImportErrorSafe("redirects are forbidden for loopback-only import")


def _local_base_url(value: str) -> str:
    parsed = urllib.parse.urlsplit(value)
    try:
        port = parsed.port
    except ValueError as exc:
        raise ImportErrorSafe("invalid Laya port") from exc
    if (
        parsed.scheme != "http"
        or parsed.hostname not in LOCAL_HOSTS
        or port is None
        or parsed.username
        or parsed.password
        or parsed.query
        or parsed.fragment
    ):
        raise ImportErrorSafe(
            "Laya URL must be an explicit http://127.0.0.1:<port> loopback URL"
        )
    return value.rstrip("/")


def _local_request(
    url: str,
    *,
    method: str = "GET",
    data: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 30,
) -> dict[str, Any]:
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _RejectRedirect(),
    )
    request = urllib.request.Request(
        url, data=data, headers=headers or {}, method=method
    )
    try:
        with opener.open(request, timeout=timeout) as response:
            raw = response.read(4 * 1024 * 1024)
    except (OSError, urllib.error.URLError) as exc:
        raise ImportErrorSafe(f"loopback Laya request failed: {exc}") from exc
    try:
        result = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ImportErrorSafe("loopback Laya returned invalid JSON") from exc
    if not isinstance(result, dict):
        raise ImportErrorSafe("loopback Laya response must be a JSON object")
    return result


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _is_hidden(path: Path) -> bool:
    return any(part.startswith(".") for part in path.parts)


def collect_selected_media(
    media_files: list[str] | None = None,
    media_dirs: list[str] | None = None,
    *,
    max_files: int = MAX_MEDIA_FILES,
) -> tuple[list[Path], list[dict[str, str]]]:
    """Collect supported files only from explicitly selected files/directories."""
    selected: dict[str, Path] = {}
    rejected: list[dict[str, str]] = []

    for raw in media_files or []:
        try:
            path = Path(raw).expanduser().resolve(strict=True)
            if path.is_symlink() or not path.is_file():
                raise ImportErrorSafe("not a regular file")
            if path.suffix.lower() not in SUPPORTED_IMPORT_SUFFIXES:
                raise ImportErrorSafe("unsupported media/transcript extension")
            if path.stat().st_size > MAX_MEDIA_BYTES:
                raise ImportErrorSafe("file exceeds 200 MB limit")
            selected[str(path).casefold()] = path
        except (OSError, ImportErrorSafe) as exc:
            rejected.append({"name": Path(raw).name, "reason": str(exc)})

    for raw in media_dirs or []:
        try:
            root = Path(raw).expanduser().resolve(strict=True)
            if root.is_symlink() or not root.is_dir():
                raise ImportErrorSafe("selected media directory is not a real directory")
            if root == Path(root.anchor) or root == Path.home().resolve():
                raise ImportErrorSafe(
                    "refusing to scan a filesystem root or the entire home directory"
                )
            for path in sorted(root.rglob("*")):
                try:
                    if path.is_symlink() or not path.is_file() or _is_hidden(path.relative_to(root)):
                        continue
                    if path.suffix.lower() not in SUPPORTED_IMPORT_SUFFIXES:
                        continue
                    if path.stat().st_size > MAX_MEDIA_BYTES:
                        rejected.append({
                            "name": path.name,
                            "reason": "file exceeds 200 MB limit",
                        })
                        continue
                    selected[str(path.resolve()).casefold()] = path.resolve(strict=True)
                except OSError as exc:
                    rejected.append({"name": path.name, "reason": str(exc)})
        except (OSError, ImportErrorSafe) as exc:
            rejected.append({"name": Path(raw).name, "reason": str(exc)})

    paths = sorted(selected.values(), key=lambda item: (item.stat().st_mtime, item.name.lower()))
    if len(paths) > max_files:
        rejected.extend(
            {"name": path.name, "reason": f"more than {max_files} media files selected"}
            for path in paths[max_files:]
        )
        paths = paths[:max_files]
    return paths, rejected


def build_import_bundle(
    history_export: dict[str, Any],
    media_paths: list[Path],
) -> dict[str, Any]:
    """Build a local manifest without embedding source media bytes or transcripts."""
    media_items: list[dict[str, Any]] = []
    for path in media_paths:
        stat = path.stat()
        media_items.append({
            "filename": path.name,
            "extension": path.suffix.lower(),
            "size_bytes": stat.st_size,
            "modified_at": datetime.fromtimestamp(
                stat.st_mtime, timezone.utc
            ).isoformat(timespec="seconds").replace("+00:00", "Z"),
            "source_sha256": _sha256_file(path),
            "selected_by_user": True,
            "processing_status": "PENDING_LOCAL_LAYA_IMPORT",
        })
    return {
        "schema_version": "krypton.personal_import_bundle.v1",
        "created_at": datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        ).replace("+00:00", "Z"),
        "privacy": {
            "chrome_history_limit": DEFAULT_LIMIT,
            "page_bodies_downloaded": False,
            "selected_media_only": True,
            "whole_disk_scan": False,
            "ram_or_screen_dump": False,
            "cookies_passwords_or_credentials": False,
            "external_network_upload": False,
        },
        "chrome_history": history_export,
        "media_files": media_items,
        "local_memory_artifacts": {
            "chrome_history_artifact_id": None,
            "media_artifact_ids": [],
        },
    }


def submit_bundle_to_laya(
    bundle: dict[str, Any],
    media_paths: list[Path],
    *,
    laya_url: str,
    language: str,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, str]]]:
    """Store URL metadata and selected media transcripts using loopback Laya only."""
    base_url = _local_base_url(laya_url)
    state = _local_request(base_url + "/api/state")
    if state.get("hardware_status") not in {"QUALIFICATION_REQUIRED", "QUALIFIED"}:
        raise ImportErrorSafe("Laya hardware state is unknown; refusing import")
    history_result = _local_request(
        base_url + "/api/browser/history/import",
        method="POST",
        data=json.dumps(
            {"export": bundle["chrome_history"]}, ensure_ascii=False
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        timeout=30,
    )
    failures: list[dict[str, str]] = []
    media_results: list[dict[str, Any]] = []
    for path in media_paths:
        try:
            content = path.read_bytes()
            if not content or len(content) > MAX_MEDIA_BYTES:
                raise ImportErrorSafe("file size must be 1 byte..200 MB")
            content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            result = _local_request(
                base_url + "/api/media/import",
                method="POST",
                data=content,
                headers={
                    "Content-Type": content_type,
                    "Content-Length": str(len(content)),
                    "X-Media-Filename": urllib.parse.quote(path.name),
                    "X-Media-Language": language,
                },
                timeout=300,
            )
            document = result.get("document")
            if not isinstance(document, dict):
                raise ImportErrorSafe("Laya media endpoint returned no transcript document")
            media_results.append({
                "filename": path.name,
                "source_sha256": document.get("source_sha256"),
                "document_id": document.get("document_id"),
                "artifact_id": result.get("artifact_id"),
                "segment_count": result.get("segment_count"),
                "timing_status": result.get("timing_status"),
                "raw_media_retained": result.get("raw_media_retained"),
            })
        except (OSError, ImportErrorSafe) as exc:
            failures.append({"name": path.name, "reason": str(exc)})

    return history_result, media_results, failures


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="krypton-personal-import",
        description=(
            "Collect the latest Chrome URLs plus explicitly selected local media. "
            "Dry-run by default; local Laya ingestion requires --submit-local."
        ),
    )
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--history-db", help="explicit Chrome History SQLite file")
    source.add_argument("--profile-path", help="Chrome profile directory from chrome://version")
    parser.add_argument("--profile-name", default="Default")
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT, choices=range(1, DEFAULT_LIMIT + 1))
    parser.add_argument("--media-file", action="append", default=[], help="selected audio/video/TXT/SRT/VTT file; repeatable")
    parser.add_argument("--media-dir", action="append", default=[], help="explicitly selected folder to scan recursively; repeatable")
    parser.add_argument("--laya-url", default="http://127.0.0.1:8765")
    parser.add_argument("--language", choices=("auto", "en", "ru", "lv"), default="auto")
    parser.add_argument("--submit-local", action="store_true", help="send only to the loopback Laya Desk EventStore")
    parser.add_argument("--output", required=True, help="local JSON bundle path")
    parser.add_argument("--overwrite", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.history_db:
            history_db = Path(args.history_db)
        else:
            from inference_factory.laya.chrome_history import default_chrome_profile_path
            profile = (
                Path(args.profile_path).expanduser()
                if args.profile_path
                else default_chrome_profile_path()
            )
            history_db = profile / "History"

        history_export = export_chrome_history(
            history_db, limit=args.limit, profile_name=args.profile_name
        )
        media_paths, rejected = collect_selected_media(
            args.media_file, args.media_dir
        )
        bundle = build_import_bundle(history_export, media_paths)

        local_receipts: dict[str, Any] = {}
        media_results: list[dict[str, Any]] = []
        failures = list(rejected)
        if args.submit_local:
            history_result, media_results, media_failures = submit_bundle_to_laya(
                bundle,
                media_paths,
                laya_url=args.laya_url,
                language=args.language,
            )
            local_receipts["chrome_history_artifact_id"] = history_result.get("artifact_id")
            local_receipts["media_artifact_ids"] = [
                item.get("artifact_id") for item in media_results if item.get("artifact_id")
            ]
            failures.extend(media_failures)
            bundle["local_memory_artifacts"] = local_receipts
            bundle["media_import_results"] = media_results
            bundle["ingestion_mode"] = "LOOPBACK_LAYA_EVENTSTORE"
        else:
            bundle["ingestion_mode"] = "LOCAL_DRY_RUN"
            bundle["media_import_results"] = []
        bundle["rejected_media"] = failures

        output = Path(args.output).expanduser().resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        mode = "w" if args.overwrite else "x"
        with output.open(mode, encoding="utf-8", newline="\n") as handle:
            json.dump(bundle, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        if os.name == "posix":
            output.chmod(0o600)
        print(json.dumps({
            "status": "IMPORTED_LOCAL" if args.submit_local else "DRY_RUN_READY",
            "output": str(output),
            "chrome_urls": history_export["item_count"],
            "selected_media": len(media_paths),
            "media_imported": len(media_results),
            "rejected_media": len(failures),
            "automatic_external_upload": False,
            "local_laya_only": bool(args.submit_local),
        }, ensure_ascii=False))
        return 1 if args.submit_local and failures else 0
    except (OSError, RuntimeError, ImportErrorSafe, ValueError, sqlite3.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
