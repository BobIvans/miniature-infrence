"""Backlog DAG validation (docs/roadmap/WORK_PACKAGE_BACKLOG.json).

Guards the roadmap contract: unique IDs, resolvable dependencies, acyclic
graph, known statuses/priorities, and the exact Piece B additions.
"""

from __future__ import annotations

import json
from pathlib import Path

BACKLOG_PATH = Path(__file__).resolve().parents[1] / "docs" / "roadmap" / "WORK_PACKAGE_BACKLOG.json"

ALLOWED_STATUSES = {"proposed", "mock_implemented", "superseded"}
ALLOWED_PRIORITIES = {"P0", "P1", "P2"}


def load_backlog() -> dict:
    return json.loads(BACKLOG_PATH.read_text(encoding="utf-8"))


def test_backlog_parses_and_has_required_shape():
    data = load_backlog()
    assert data["schema_version"] == "2.0.0"
    assert data["lifecycle"] == "ACTIVE"
    assert isinstance(data["work_packages"], list) and len(data["work_packages"]) >= 33


def test_ids_are_unique():
    data = load_backlog()
    ids = [p["id"] for p in data["work_packages"]]
    assert len(ids) == len(set(ids))


def test_dependencies_resolve_and_acyclic():
    data = load_backlog()
    ids = {p["id"] for p in data["work_packages"]}
    deps = {p["id"]: list(p.get("depends_on", [])) for p in data["work_packages"]}
    for pkg_id, pkg_deps in deps.items():
        unknown = [d for d in pkg_deps if d not in ids]
        assert not unknown, f"{pkg_id} depends on unknown packages: {unknown}"
        assert pkg_id not in pkg_deps, f"{pkg_id} depends on itself"

    # Iterative DFS cycle check (white/grey/black).
    WHITE, GREY, BLACK = 0, 1, 2
    color = {pkg_id: WHITE for pkg_id in deps}

    def visit(node: str, stack: list[str]) -> None:
        color[node] = GREY
        stack.append(node)
        for dep in deps[node]:
            if color[dep] == GREY:
                cycle = stack[stack.index(dep):] + [dep]
                raise AssertionError(f"dependency cycle: {' -> '.join(cycle)}")
            if color[dep] == WHITE:
                visit(dep, stack)
        stack.pop()
        color[node] = BLACK

    for pkg_id in deps:
        if color[pkg_id] == WHITE:
            visit(pkg_id, [])


def test_statuses_and_priorities_are_known_values():
    data = load_backlog()
    for pkg in data["work_packages"]:
        assert pkg["status"] in ALLOWED_STATUSES, f"{pkg['id']}: {pkg['status']}"
        assert pkg["priority"] in ALLOWED_PRIORITIES, f"{pkg['id']}: {pkg['priority']}"
        assert pkg["status"] != "superseded" or pkg["id"] == "INF-079"


def test_piece_b_additions_exist_exactly_once_with_expected_deps():
    data = load_backlog()
    by_id = {p["id"]: p for p in data["work_packages"]}
    expected = {
        "INF-091": ["INF-066", "INF-074"],
        "INF-092": ["INF-058", "INF-060", "INF-064", "INF-071"],
        "INF-093": ["INF-060", "INF-062", "INF-065"],
    }
    for pkg_id, expected_deps in expected.items():
        assert pkg_id in by_id, f"{pkg_id} missing from backlog"
        pkg = by_id[pkg_id]
        assert sorted(pkg["depends_on"]) == sorted(expected_deps), (
            f"{pkg_id} deps: {pkg['depends_on']} != {expected_deps}"
        )
        assert pkg["status"] == "proposed"  # hardware/integration work ahead
    ids = [p["id"] for p in data["work_packages"]]
    for pkg_id in expected:
        assert ids.count(pkg_id) == 1


def test_mock_implemented_status_matches_the_implemented_set():
    data = load_backlog()
    by_id = {p["id"]: p for p in data["work_packages"]}
    expected_mock = {
        "INF-058", "INF-059", "INF-060", "INF-061", "INF-062", "INF-063",
        "INF-064", "INF-065", "INF-071", "INF-072", "INF-074", "INF-076",
        "INF-087", "INF-090",
    }
    actual_mock = {pid for pid, p in by_id.items() if p["status"] == "mock_implemented"}
    assert actual_mock == expected_mock
    # Hardware-only work stays proposed (never mock_implemented).
    for pkg_id in ("INF-066", "INF-067", "INF-068", "INF-069", "INF-083",
                   "INF-084", "INF-085", "INF-086", "INF-088", "INF-089", "INF-091"):
        assert by_id[pkg_id]["status"] == "proposed"


def test_validation_note_bumped_and_engine_priority_updated():
    data = load_backlog()
    note = data["validation_note"]
    assert "INF-093" in note and "mock_implemented" in note
    assert "Radiance" in note and "Seekr" in note
    assert "unqualified" in data["active_scope"]["primary_engine"].lower()
