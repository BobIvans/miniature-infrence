from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone, timedelta

import pytest

from inference_factory.laya.chrome_history import (
    MAX_LIMIT,
    chrome_time_to_iso,
    export_chrome_history,
    sanitize_url,
    write_export,
)


def _chrome_time(year: int, month: int, day: int, hour: int = 0) -> int:
    value = datetime(year, month, day, hour, tzinfo=timezone.utc)
    epoch = datetime(1601, 1, 1, tzinfo=timezone.utc)
    delta = value - epoch
    return (
        (delta.days * 86400 + delta.seconds) * 1_000_000
        + delta.microseconds
    )


def _make_history(path, *, include_visits=True):
    db = sqlite3.connect(path)
    db.execute(
        """CREATE TABLE urls (
            id INTEGER PRIMARY KEY,
            url TEXT,
            title TEXT,
            visit_count INTEGER DEFAULT 0,
            typed_count INTEGER DEFAULT 0,
            last_visit_time INTEGER NOT NULL,
            hidden INTEGER DEFAULT 0
        )"""
    )
    if include_visits:
        db.execute(
            """CREATE TABLE visits (
                id INTEGER PRIMARY KEY,
                url INTEGER NOT NULL,
                visit_time INTEGER NOT NULL,
                from_visit INTEGER,
                transition INTEGER DEFAULT 0,
                visit_duration INTEGER DEFAULT 0
            )"""
        )
    stamp = _chrome_time(2026, 12, 3)
    for index in range(1, 106):
        url = f"https://example.test/page/{index}"
        db.execute(
            "INSERT INTO urls VALUES (?, ?, ?, ?, ?, ?, 0)",
            (index, url, f"Page {index}", index, 1, stamp + index),
        )
        if include_visits:
            db.execute(
                "INSERT INTO visits VALUES (?, ?, ?, NULL, 0, 0)",
                (index, index, stamp + index),
            )
    db.commit()
    db.close()


def test_exports_latest_100_visit_events_ordered_newest_first(tmp_path):
    history = tmp_path / "History"
    _make_history(history)
    source_before = history.read_bytes()

    export = export_chrome_history(history)

    assert export["schema_version"] == "krypton.chrome_history.v1"
    assert export["item_count"] == 100
    assert export["source"]["selection_mode"] == "LATEST_VISIT_EVENTS"
    assert export["entries"][0]["url"].endswith("/page/105")
    assert export["entries"][-1]["url"].endswith("/page/6")
    assert export["entries"][0]["rank"] == 1
    assert export["privacy"]["automatic_upload"] is False
    assert history.read_bytes() == source_before


def test_visit_history_preserves_repeated_visits_as_distinct_events(tmp_path):
    history = tmp_path / "History"
    db = sqlite3.connect(history)
    db.execute(
        """CREATE TABLE urls (
            id INTEGER PRIMARY KEY, url TEXT, title TEXT,
            visit_count INTEGER, typed_count INTEGER, last_visit_time INTEGER NOT NULL
        )"""
    )
    db.execute(
        """CREATE TABLE visits (
            id INTEGER PRIMARY KEY, url INTEGER NOT NULL, visit_time INTEGER NOT NULL
        )"""
    )
    db.execute(
        "INSERT INTO urls VALUES (1, 'https://example.test/', 'Home', 3, 1, ?)",
        (_chrome_time(2026, 12, 3),),
    )
    db.executemany(
        "INSERT INTO visits VALUES (?, 1, ?)",
        [
            (1, _chrome_time(2026, 12, 1)),
            (2, _chrome_time(2026, 12, 2)),
            (3, _chrome_time(2026, 12, 3)),
        ],
    )
    db.commit()
    db.close()

    export = export_chrome_history(history, limit=3)

    assert export["item_count"] == 3
    assert len({item["url"] for item in export["entries"]}) == 1


def test_falls_back_to_latest_distinct_urls_when_visits_table_absent(tmp_path):
    history = tmp_path / "History"
    _make_history(history, include_visits=False)

    export = export_chrome_history(history, limit=3)

    assert export["source"]["selection_mode"] == "LATEST_DISTINCT_URLS_FALLBACK"
    assert export["entries"][0]["url"].endswith("/page/105")
    assert export["item_count"] == 3


def test_redacts_sensitive_query_parameters_userinfo_and_fragment():
    url, count = sanitize_url(
        "https://user:pass@example.test/private"
        "?search=hello&access_token=secret&code=abc#fragment"
    )

    assert url is not None
    assert "user" not in url and "pass" not in url
    assert "secret" not in url and "abc" not in url and "fragment" not in url
    assert "search=hello" in url
    assert count == 2


def test_rejects_non_http_schemes_and_invalid_urls():
    assert sanitize_url("chrome://history")[0] is None
    assert sanitize_url("file:///C:/secret.txt")[0] is None
    assert sanitize_url("not a url")[0] is None


def test_chrome_time_conversion_is_utc_and_handles_invalid_values():
    assert chrome_time_to_iso(None) is None
    assert chrome_time_to_iso(0) is None
    stamp = chrome_time_to_iso(_chrome_time(2026, 12, 3, 7))
    assert stamp == "2026-12-03T07:00:00.000000Z"


@pytest.mark.parametrize("limit", [0, -1, MAX_LIMIT + 1])
def test_rejects_out_of_range_limit(tmp_path, limit):
    history = tmp_path / "History"
    _make_history(history)
    with pytest.raises(ValueError, match="limit must be between"):
        export_chrome_history(history, limit=limit)


def test_export_does_not_overwrite_without_explicit_flag(tmp_path):
    output = tmp_path / "export.json"
    output.write_text("keep", encoding="utf-8")

    with pytest.raises(FileExistsError):
        write_export({"hello": "world"}, output)
    assert output.read_text(encoding="utf-8") == "keep"

    write_export({"hello": "world"}, output, overwrite=True)
    assert json.loads(output.read_text(encoding="utf-8")) == {"hello": "world"}
