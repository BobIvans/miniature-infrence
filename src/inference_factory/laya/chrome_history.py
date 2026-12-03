"""Local, read-only importer for recent Chrome History visit records.

Only URL metadata is exported. Page bodies, cookies, passwords, browser sessions,
form data, and credentials are never read. The source database is opened read-only
and copied through SQLite's backup API before querying.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

SCHEMA_VERSION = "krypton.chrome_history.v1"
DEFAULT_LIMIT = 100
MAX_LIMIT = 1000
CHROME_EPOCH = datetime(1601, 1, 1, tzinfo=timezone.utc)

_SENSITIVE_QUERY_KEYS = {
    "access", "accesskey", "accesstoken", "apikey", "auth", "authorization",
    "clientsecret", "code", "credential", "idtoken", "jwt", "key", "password",
    "passwd", "pwd", "refresh", "refreshtoken", "secret", "session",
    "sessionid", "signature", "sig", "sid", "state", "ticket", "token",
}


def chrome_time_to_iso(value: int | None) -> str | None:
    """Convert Chromium/WebKit microseconds since 1601-01-01 UTC to ISO-8601."""
    if value is None or value <= 0:
        return None
    try:
        stamp = CHROME_EPOCH + timedelta(microseconds=int(value))
    except (OverflowError, TypeError, ValueError):
        return None
    return stamp.isoformat(timespec="microseconds").replace("+00:00", "Z")


def _is_sensitive_query_key(key: str) -> bool:
    normalized = re.sub(r"[^a-z0-9]", "", key.lower())
    return (
        normalized in _SENSITIVE_QUERY_KEYS
        or normalized.endswith("token")
        or normalized.endswith("secret")
        or normalized.endswith("password")
        or normalized.endswith("credential")
    )


def sanitize_url(raw_url: str) -> tuple[str | None, int]:
    """Keep HTTP(S) URLs, strip fragments/user-info, redact sensitive query values."""
    if not isinstance(raw_url, str) or not raw_url:
        return None, 0
    try:
        parsed = urlsplit(raw_url)
        scheme = parsed.scheme.lower()
        hostname = parsed.hostname
        port = parsed.port
    except ValueError:
        return None, 0
    if scheme not in {"http", "https"} or not hostname:
        return None, 0

    host = hostname.lower()
    if ":" in host and not host.startswith("["):
        host = f"[{host}]"
    netloc = f"{host}:{port}" if port is not None else host

    pairs: list[tuple[str, str]] = []
    redacted = 0
    for key, value in parse_qsl(parsed.query, keep_blank_values=True):
        if _is_sensitive_query_key(key):
            value = "[REDACTED]"
            redacted += 1
        pairs.append((key, value))

    # User-info is intentionally omitted from netloc and URL fragments are dropped.
    return urlunsplit((scheme, netloc, parsed.path, urlencode(pairs, doseq=True), "")), redacted


def default_chrome_profile_path() -> Path:
    """Return the standard Chrome Stable profile directory for the current OS."""
    if sys.platform == "win32":
        local_app_data = os.environ.get("LOCALAPPDATA")
        if not local_app_data:
            raise FileNotFoundError(
                "LOCALAPPDATA is not set; pass --profile-path or --history-db"
            )
        return Path(local_app_data) / "Google" / "Chrome" / "User Data" / "Default"
    if sys.platform == "darwin":
        return (
            Path.home()
            / "Library"
            / "Application Support"
            / "Google"
            / "Chrome"
            / "Default"
        )
    return Path.home() / ".config" / "google-chrome" / "Default"


def _readonly_sqlite_uri(path: Path) -> str:
    return path.resolve(strict=True).as_uri() + "?mode=ro"


def _snapshot_database(source_path: Path, destination_path: Path) -> None:
    """Copy a consistent SQLite snapshot without writing to Chrome's source DB."""
    try:
        source = sqlite3.connect(
            _readonly_sqlite_uri(source_path), uri=True, timeout=5.0
        )
    except (OSError, sqlite3.Error) as exc:
        raise RuntimeError(
            "Cannot open Chrome History read-only. Close Chrome and retry, "
            "or pass a copied History file."
        ) from exc
    try:
        destination = sqlite3.connect(str(destination_path), timeout=5.0)
        try:
            source.backup(destination, pages=128, sleep=0.05)
        finally:
            destination.close()
    except sqlite3.Error as exc:
        raise RuntimeError(
            "Could not create a consistent History snapshot. Close Chrome and retry."
        ) from exc
    finally:
        source.close()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _columns(connection: sqlite3.Connection, table: str) -> set[str]:
    return {
        str(row[1])
        for row in connection.execute(f"PRAGMA table_info({table})")
    }


def _clean_title(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    cleaned = "".join(
        ch for ch in value if ch in "\t\n" or ord(ch) >= 32
    )
    return cleaned[:2000]


def _read_latest_visits(
    snapshot_path: Path, limit: int
) -> tuple[list[dict[str, Any]], str]:
    connection = sqlite3.connect(
        f"file:{snapshot_path.as_posix()}?mode=ro", uri=True
    )
    connection.row_factory = sqlite3.Row
    try:
        tables = {
            str(row[0])
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        }
        if "urls" not in tables:
            raise RuntimeError("Chrome History database has no urls table")
        url_columns = _columns(connection, "urls")
        if not {"id", "url"}.issubset(url_columns):
            raise RuntimeError("Chrome History urls table has an unsupported schema")

        title_expr = "u.title" if "title" in url_columns else "''"
        count_expr = "u.visit_count" if "visit_count" in url_columns else "0"
        typed_expr = "u.typed_count" if "typed_count" in url_columns else "0"

        if "visits" in tables:
            visit_columns = _columns(connection, "visits")
            if {"url", "visit_time"}.issubset(visit_columns):
                order_expr = (
                    "v.id DESC" if "id" in visit_columns else "v.visit_time DESC"
                )
                query = f"""
                    SELECT v.visit_time AS visited_at,
                           u.url AS url,
                           {title_expr} AS title,
                           {count_expr} AS visit_count,
                           {typed_expr} AS typed_count
                    FROM visits AS v
                    JOIN urls AS u ON u.id = v.url
                    WHERE lower(u.url) LIKE 'http://%'
                       OR lower(u.url) LIKE 'https://%'
                    ORDER BY v.visit_time DESC, {order_expr}
                    LIMIT ?
                """
                rows = connection.execute(query, (limit,)).fetchall()
                return [dict(row) for row in rows], "LATEST_VISIT_EVENTS"

        if "last_visit_time" not in url_columns:
            raise RuntimeError(
                "Chrome History database has no supported visit timestamp column"
            )
        query = f"""
            SELECT last_visit_time AS visited_at,
                   url AS url,
                   {title_expr.replace("u.", "")} AS title,
                   {count_expr.replace("u.", "")} AS visit_count,
                   {typed_expr.replace("u.", "")} AS typed_count
            FROM urls
            WHERE lower(url) LIKE 'http://%'
               OR lower(url) LIKE 'https://%'
            ORDER BY last_visit_time DESC, id DESC
            LIMIT ?
        """
        rows = connection.execute(query, (limit,)).fetchall()
        return [dict(row) for row in rows], "LATEST_DISTINCT_URLS_FALLBACK"
    except sqlite3.Error as exc:
        raise RuntimeError(
            f"Could not read Chrome History snapshot: {exc}"
        ) from exc
    finally:
        connection.close()


def export_chrome_history(
    history_db: str | Path,
    *,
    limit: int = DEFAULT_LIMIT,
    profile_name: str = "Default",
) -> dict[str, Any]:
    """Build a provenance-bearing JSON export of recent HTTP(S) history visits."""
    if not 1 <= limit <= MAX_LIMIT:
        raise ValueError(f"limit must be between 1 and {MAX_LIMIT}")
    source_path = Path(history_db).expanduser().resolve(strict=True)
    if not source_path.is_file():
        raise FileNotFoundError(f"History database is not a file: {source_path}")

    with tempfile.TemporaryDirectory(prefix="krypton-chrome-history-") as temp_dir:
        snapshot_path = Path(temp_dir) / "History.snapshot"
        _snapshot_database(source_path, snapshot_path)
        source_sha256 = _sha256_file(snapshot_path)
        rows, selection_mode = _read_latest_visits(snapshot_path, limit)

    entries: list[dict[str, Any]] = []
    total_redacted = 0
    for row in rows:
        clean_url, redacted_count = sanitize_url(row.get("url", ""))
        if not clean_url:
            continue
        total_redacted += redacted_count
        entries.append(
            {
                "rank": len(entries) + 1,
                "visited_at": chrome_time_to_iso(row.get("visited_at")),
                "url": clean_url,
                "title": _clean_title(row.get("title")),
                "visit_count": max(0, int(row.get("visit_count") or 0)),
                "typed_count": max(0, int(row.get("typed_count") or 0)),
            }
        )

    return {
        "schema_version": SCHEMA_VERSION,
        "created_at": (
            datetime.now(timezone.utc)
            .isoformat(timespec="seconds")
            .replace("+00:00", "Z")
        ),
        "source": {
            "browser": "Chrome/Chromium",
            "profile_name": profile_name,
            "source_kind": "LOCAL_CHROME_HISTORY_SQLITE_SNAPSHOT",
            "source_filename": source_path.name,
            "snapshot_sha256": source_sha256,
            "selection_mode": selection_mode,
            "requested_limit": limit,
        },
        "privacy": {
            "schemes_included": ["http", "https"],
            "query_secret_values_redacted": total_redacted,
            "url_fragments_removed": True,
            "embedded_url_credentials_removed": True,
            "page_content_read": False,
            "cookies_or_passwords_read": False,
            "automatic_upload": False,
        },
        "item_count": len(entries),
        "entries": entries,
    }


def write_export(
    export: dict[str, Any], output_path: str | Path, *, overwrite: bool = False
) -> Path:
    """Write JSON exclusively by default; apply owner-only permissions where supported."""
    target = Path(output_path).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    mode = "w" if overwrite else "x"
    with target.open(mode, encoding="utf-8", newline="\n") as handle:
        json.dump(export, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    if os.name == "posix":
        target.chmod(0o600)
    return target


def validate_history_export(value: Any) -> dict[str, Any]:
    """Validate a Chrome-history export before it enters the local memory ledger."""
    if not isinstance(value, dict) or value.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("unsupported Chrome history export schema")
    entries = value.get("entries")
    if not isinstance(entries, list) or len(entries) > DEFAULT_LIMIT:
        raise ValueError("Chrome history export must contain at most 100 entries")
    if value.get("item_count") != len(entries):
        raise ValueError("Chrome history item_count does not match entries")
    source = value.get("source")
    if not isinstance(source, dict) or source.get("browser") != "Chrome/Chromium":
        raise ValueError("Chrome history source metadata is missing")
    if source.get("source_kind") != "LOCAL_CHROME_HISTORY_SQLITE_SNAPSHOT":
        raise ValueError("unsupported Chrome history source kind")
    snapshot_hash = source.get("snapshot_sha256")
    if not isinstance(snapshot_hash, str) or not re.fullmatch(r"[0-9a-f]{64}", snapshot_hash):
        raise ValueError("Chrome history snapshot SHA-256 is invalid")
    sanitized_entries: list[dict[str, Any]] = []
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            raise ValueError("Chrome history entry must be an object")
        url = entry.get("url")
        clean_url, _ = sanitize_url(url)
        if clean_url is None or clean_url != url:
            raise ValueError("Chrome history entry contains an unsafe or unsanitized URL")
        title = _clean_title(entry.get("title"))
        visited_at = entry.get("visited_at")
        if visited_at is not None and (
            not isinstance(visited_at, str) or len(visited_at) > 40
        ):
            raise ValueError("Chrome history timestamp is invalid")
        visit_count = entry.get("visit_count", 0)
        typed_count = entry.get("typed_count", 0)
        if (
            not isinstance(visit_count, int) or isinstance(visit_count, bool)
            or visit_count < 0
            or not isinstance(typed_count, int) or isinstance(typed_count, bool)
            or typed_count < 0
        ):
            raise ValueError("Chrome history counters must be non-negative integers")
        sanitized_entries.append({
            "rank": index,
            "visited_at": visited_at,
            "url": clean_url,
            "title": title,
            "visit_count": visit_count,
            "typed_count": typed_count,
        })
    result = dict(value)
    result["entries"] = sanitized_entries
    result["item_count"] = len(sanitized_entries)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="krypton-chrome-history",
        description=(
            "Export the latest Chrome History URLs locally; "
            "no upload or page-content scraping."
        ),
    )
    source = parser.add_mutually_exclusive_group()
    source.add_argument(
        "--history-db", help="explicit path to a Chrome History SQLite file"
    )
    source.add_argument(
        "--profile-path",
        help="Chrome profile directory shown by chrome://version",
    )
    parser.add_argument(
        "--profile-name", default="Default", help="label stored in the export"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=DEFAULT_LIMIT,
        help=f"number of recent visits (1..{MAX_LIMIT})",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="new JSON output path; existing files are not overwritten",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="explicitly allow replacing the output file",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.history_db:
        history_db = Path(args.history_db)
    else:
        profile_path = (
            Path(args.profile_path).expanduser()
            if args.profile_path
            else default_chrome_profile_path()
        )
        history_db = profile_path / "History"
    try:
        export = export_chrome_history(
            history_db, limit=args.limit, profile_name=args.profile_name
        )
        output = write_export(export, args.output, overwrite=args.overwrite)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(
        json.dumps(
            {
                "status": "EXPORTED_LOCAL_ONLY",
                "output": str(output),
                "items": export["item_count"],
                "selection_mode": export["source"]["selection_mode"],
                "snapshot_sha256": export["source"]["snapshot_sha256"],
                "automatic_upload": False,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
