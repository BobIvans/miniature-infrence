"""Subprocess adapter for the canonical Studious Pancake RepoIntel CLI.

The adapter never imports or reimplements Studious's graph. It invokes the
existing CLI against an exact local Git checkout, then reads the verified
snapshot manifest/analysis and a byte-budgeted context export. Target project
code is never executed by the scan/export path.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from inference_factory.repo_intel.provider import (
    RepoIntelEntry,
    RepoIntelRequest,
    RepoIntelResponse,
)


_SHA_RE = re.compile(r"^(?:[a-f0-9]{40}|[a-f0-9]{64})$")
_REPO_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,80}$")
@dataclass(frozen=True)
class _Snapshot:
    repository_id: str
    repo_sha: str
    snapshot_id: str
    index_root: Path
    manifest: dict[str, Any]
    analysis: dict[str, Any]
    coverage: dict[str, Any]


class StudiousPancakeCLIProvider:
    """Read-only provider over the canonical `src.intelligence.cli` CLI.

    `repo_roots` is an allowlist, not a discovery mechanism. The only write
    surface is the dedicated RepoIntel state root outside both source trees.
    """

    def __init__(
        self,
        *,
        studious_root: str | Path,
        repo_roots: dict[str, str | Path],
        state_root: str | Path,
        python_executable: str | None = None,
        timeout_seconds: int = 900,
        max_graph_nodes: int = 256,
        export_budget_bytes: int = 24_000,
        runner=None,
    ) -> None:
        self.studious_root = Path(studious_root).resolve()
        self.repo_roots = {
            key: Path(value).resolve() for key, value in repo_roots.items()
        }
        self.state_root = Path(state_root).resolve()
        self.python_executable = python_executable or sys.executable
        self.timeout_seconds = timeout_seconds
        self.max_graph_nodes = max_graph_nodes
        self.export_budget_bytes = export_budget_bytes
        self._runner = runner or subprocess.run
        self._lock = threading.RLock()
        self._snapshots: dict[tuple[str, str], _Snapshot] = {}

        if "studious-pancake" not in self.repo_roots:
            raise ValueError("repo_roots must include the canonical studious-pancake checkout")
        if self.repo_roots["studious-pancake"] != self.studious_root:
            raise ValueError("studious_root must equal repo_roots['studious-pancake']")
        for repo_id, root in self.repo_roots.items():
            if not _REPO_ID_RE.fullmatch(repo_id):
                raise ValueError(f"unsafe repository identifier: {repo_id!r}")
            if not root.is_dir():
                raise ValueError(f"configured repository root missing: {repo_id}")
            if not (root / ".git").exists() and not self._git(root, "rev-parse", "--git-dir"):
                raise ValueError(f"configured checkout is not a Git repository: {repo_id}")
        for root in self.repo_roots.values():
            if self.state_root == root or root in self.state_root.parents or self.state_root in root.parents:
                raise ValueError("RepoIntel state root must be outside source checkout roots")
        self.state_root.mkdir(parents=True, exist_ok=True)

    def assert_workspace_safe(self, repository_id: str, repo_sha: str) -> None:
        """Reject a writable clone when the snapshot has unverified exclusions."""
        root = self.repo_roots.get(repository_id)
        if root is None:
            raise ValueError("repository is not allowlisted")
        snapshot = self._ensure_snapshot(repository_id, root, repo_sha, "workspace safety preflight")
        unsafe = [
            entry for entry in snapshot.manifest.get("entries", [])
            if entry.get("status") in {"SECRET_METADATA_ONLY", "SYMLINK", "SUBMODULE", "OVERSIZED"}
        ]
        if unsafe:
            counts: dict[str, int] = {}
            for entry in unsafe:
                status = str(entry.get("status", "UNKNOWN"))
                counts[status] = counts.get(status, 0) + 1
            raise ValueError(
                "target checkout contains snapshot entries excluded from safe workspace proof: "
                + json.dumps(counts, sort_keys=True)
            )

    def query(self, request: RepoIntelRequest) -> RepoIntelResponse:
        repo_id = request.repository_id
        root = self.repo_roots.get(repo_id)
        if root is None:
            return self._response(request, "UNAVAILABLE", notes="repository_id is not allowlisted")
        if not _SHA_RE.fullmatch(request.repo_sha):
            return self._response(request, "STALE", staleness="stale",
                                  notes="repo_sha must be an exact 40/64-character lowercase Git SHA")
        try:
            snapshot = self._ensure_snapshot(repo_id, root, request.repo_sha, request.goal)
            return self._project(snapshot, request)
        except subprocess.TimeoutExpired:
            return self._response(request, "UNAVAILABLE", notes="RepoIntel CLI timed out")
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            # Expose reason code/text, never raw environment or command output.
            return self._response(request, "UNAVAILABLE",
                                  notes=f"RepoIntel CLI unavailable or invalid evidence: {type(exc).__name__}: {exc}")

    def _response(
        self,
        request: RepoIntelRequest,
        status: str,
        *,
        staleness: str = "unknown",
        notes: str = "",
    ) -> RepoIntelResponse:
        return RepoIntelResponse(
            request_id=request.request_id,
            repository_id=request.repository_id,
            status=status,
            repo_sha=request.repo_sha,
            staleness=staleness,
            notes=notes,
        )

    def _run_cli(self, state_root: Path, args: list[str]) -> dict[str, Any]:
        command = [
            self.python_executable, "-m", "src.intelligence.cli",
            "--state-root", str(state_root), *args,
        ]
        allowed_env = {
            "PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT",
            "TEMP", "TMP", "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "HOME",
            "APPDATA", "LOCALAPPDATA", "LANG", "LC_ALL",
        }
        env = {
            key: value for key, value in os.environ.items()
            if key.upper() in allowed_env
        }
        env["PYTHONUTF8"] = "1"
        result = self._runner(
            command,
            cwd=str(self.studious_root),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=self.timeout_seconds,
            check=False,
        )
        if result.returncode != 0:
            detail = (result.stderr or result.stdout or "").strip()[-1500:]
            raise ValueError(f"RepoIntel CLI exit {result.returncode}: {detail}")
        try:
            payload = json.loads(result.stdout)
        except json.JSONDecodeError as exc:
            raise ValueError("RepoIntel CLI did not return valid JSON") from exc
        if not isinstance(payload, dict):
            raise ValueError("RepoIntel CLI returned a non-object receipt")
        return payload

    def _git(self, root: Path, *args: str) -> str:
        result = self._runner(
            ["git", "-C", str(root), *args],
            cwd=str(root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
            check=False,
        )
        if result.returncode != 0:
            return ""
        return (result.stdout or "").strip()

    def _ensure_snapshot(
        self, repo_id: str, root: Path, sha: str, goal: str
    ) -> _Snapshot:
        with self._lock:
            key = (repo_id, sha)
            cached = self._snapshots.get(key)
            if cached is not None:
                return cached

            actual = self._git(root, "rev-parse", "--verify", f"{sha}^{{commit}}")
            if actual != sha:
                raise ValueError("requested SHA is not present as the exact commit in the configured checkout")

            state_root = self.state_root / repo_id
            scan = self._run_cli(
                state_root,
                ["repo", "scan", "--repo", str(root), "--ref", sha],
            )
            if scan.get("status") != "COMPLETE" or scan.get("verified") is not True:
                raise ValueError("snapshot scan did not produce COMPLETE+verified evidence")
            snapshot_dir = state_root / "snapshots" / sha
            manifest_path = snapshot_dir / "manifest.json"
            analysis_path = snapshot_dir / "analysis.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
            if manifest.get("repo_sha") != sha or manifest.get("status") != "COMPLETE":
                raise ValueError("snapshot manifest does not match exact requested SHA")
            if manifest.get("snapshot_id") != scan.get("snapshot_id"):
                raise ValueError("snapshot_id disagrees with CLI verification receipt")
            if not isinstance(analysis.get("graph"), dict):
                raise ValueError("canonical RepoIntel graph missing from analysis")
            if not isinstance(analysis.get("reverse_imports"), dict):
                raise ValueError("canonical RepoIntel reverse-import graph missing")
            snapshot = _Snapshot(
                repository_id=repo_id,
                repo_sha=sha,
                snapshot_id=str(manifest["snapshot_id"]),
                index_root=snapshot_dir,
                manifest=manifest,
                analysis=analysis,
                coverage=scan.get("coverage") or {},
            )
            self._snapshots[key] = snapshot
            return snapshot

    def _export_text(self, snapshot: _Snapshot, goal: str, budget: int) -> str:
        with tempfile.TemporaryDirectory(prefix="miniature-repointel-") as temp:
            out = Path(temp) / "export"
            self._run_cli(
                self.state_root / snapshot.repository_id,
                [
                    "repo", "export",
                    "--mode", "WHOLE_REPO_INDEXED",
                    "--goal", goal,
                    "--budget-bytes", str(max(256, min(budget, self.export_budget_bytes))),
                    "--out", str(out),
                ],
            )
            pack = json.loads((out / "CONTEXT.json").read_text(encoding="utf-8"))
        if pack.get("repo_sha") != snapshot.repo_sha or pack.get("snapshot_id") != snapshot.snapshot_id:
            raise ValueError("context export does not match pinned manifest")
        chunks = []
        for part in pack.get("parts", []):
            path = str(part.get("path", ""))
            digest = str(part.get("sha256", ""))
            raw = bytes.fromhex(str(part.get("bytes_hex", "")))
            start_byte = part.get("start_byte")
            end_byte = part.get("end_byte")
            if type(start_byte) is not int or type(end_byte) is not int or start_byte < 0 or end_byte < start_byte:
                raise ValueError(f"invalid exported byte range for {path}")
            blob = (snapshot.index_root / "blobs" / digest).read_bytes()
            if hashlib.sha256(blob).hexdigest() != digest:
                raise ValueError(f"blob hash mismatch for {path}")
            if end_byte > len(blob) or blob[start_byte:end_byte] != raw or len(raw) != end_byte - start_byte:
                raise ValueError(f"context byte range mismatch for {path}")
            chunks.append(
                f"\n--- SOURCE {path} sha256={digest} bytes={part.get('start_byte')}:{part.get('end_byte')} ---\n"
                + raw.decode("utf-8", errors="replace")
            )
        return "\n".join(chunks)

    def _project(self, snapshot: _Snapshot, request: RepoIntelRequest) -> RepoIntelResponse:
        analyses = snapshot.analysis.get("analyses") or []
        by_path = {
            str(row.get("path")): row for row in analyses
            if isinstance(row, dict) and row.get("path")
        }
        manifest = snapshot.manifest
        manifest_rows = {
            str(row.get("path")): row for row in manifest.get("entries", [])
            if isinstance(row, dict) and row.get("path")
        }
        graph = snapshot.analysis.get("graph") or {}
        reverse = snapshot.analysis.get("reverse_imports") or {}
        groups = snapshot.analysis.get("groups") or []
        selected_paths = self._seed_paths(request, by_path)
        missing_requested_paths = [
            requested for requested in request.paths
            if not any(path == requested.rstrip("/") or path.startswith(requested.rstrip("/") + "/")
                       for path in by_path)
        ]

        if request.mode == "recent_diffs":
            return RepoIntelResponse(
                request_id=request.request_id, repository_id=request.repository_id,
                status="PARTIAL", repo_sha=request.repo_sha,
                snapshot_id=snapshot.snapshot_id, index_version=manifest.get("schema"),
                coverage="partial", staleness="current",
                notes="recent_diffs requires an explicit prior SHA; no synthetic diff was created",
            )

        if request.mode == "dependency_closure":
            selected = _closure(selected_paths, graph, self.max_graph_nodes)
            node_map = graph
        elif request.mode == "reverse_dependency_closure":
            selected = _closure(selected_paths, reverse, self.max_graph_nodes)
            node_map = reverse
        elif request.mode == "related_tests":
            selected_groups = [
                group for group in groups
                if set(group.get("paths", ())) & set(selected_paths)
            ]
            related = sorted({
                path for group in selected_groups
                for path in group.get("related_paths", ())
            })
            selected = list(dict.fromkeys(selected_paths + related))[: self.max_graph_nodes]
            node_map = graph
        elif request.mode == "coverage":
            selected = selected_paths[: self.max_graph_nodes]
            node_map = graph
        elif request.mode == "symbols":
            selected = selected_paths[: self.max_graph_nodes]
            node_map = graph
        else:
            return self._response(request, "UNAVAILABLE", notes=f"unsupported RepoIntel mode: {request.mode}")

        entries = []
        for path in selected:
            row = by_path.get(path)
            if not row:
                continue
            for symbol in row.get("symbols", []):
                if request.symbols and symbol.get("name") not in request.symbols:
                    continue
                entries.append(
                    RepoIntelEntry(
                        path=path,
                        symbol=symbol.get("name"),
                        byte_start=symbol.get("start_byte"),
                        byte_end=symbol.get("end_byte"),
                        content_hash=row.get("sha256"),
                        manifest_ref=f"{snapshot.snapshot_id}:{path}",
                    )
                )
                if len(entries) >= 512:
                    break
            if len(entries) >= 512:
                break

        node_rows = []
        selected_set = set(selected)
        for path in selected[: self.max_graph_nodes]:
            row = by_path.get(path, {})
            manifest_row = manifest_rows.get(path, {})
            node_rows.append({
                "path": path,
                "sha256": row.get("sha256") or manifest_row.get("sha256"),
                "bytes": row.get("bytes", manifest_row.get("bytes")),
                "status": row.get("status", manifest_row.get("status", "UNKNOWN")),
                "symbol_count": len(row.get("symbols", [])),
            })
        edges = []
        for path in selected_set:
            for neighbor in node_map.get(path, []):
                if neighbor in selected_set:
                    edges.append({"from": path, "to": neighbor})
                    if len(edges) >= self.max_graph_nodes * 4:
                        break
            if len(edges) >= self.max_graph_nodes * 4:
                break
        selected_groups = [
            group for group in groups
            if set(group.get("paths", ())) & selected_set
        ][:64]
        graph_data = {
            "nodes": node_rows,
            "edges": edges,
            "groups": [
                {
                    "paths": group.get("paths", ()),
                    "related_paths": group.get("related_paths", ()),
                    "status": group.get("status"),
                    "relation_basis": group.get("relation_basis"),
                }
                for group in selected_groups
            ],
            "coverage": snapshot.coverage,
            "repository_id": request.repository_id,
            "repo_sha": request.repo_sha,
            "snapshot_id": snapshot.snapshot_id,
            "truncated": len(selected) > self.max_graph_nodes,
            "missing_requested_paths": missing_requested_paths,
        }
        context_text = ""
        if request.mode == "symbols":
            context_text = self._export_text(
                snapshot,
                " ".join((request.goal, *request.paths)),
                min(request.budget_bytes, self.export_budget_bytes),
            )
        coverage = "partial" if snapshot.coverage.get("gaps") else "full"
        note_parts = []
        if request.mode == "related_tests":
            note_parts.append("related_paths includes filename heuristics; import edges are canonical static dependencies")
        if missing_requested_paths:
            note_parts.append("requested paths not found in Python source analysis: " + ", ".join(missing_requested_paths))
        notes = "; ".join(note_parts)
        return RepoIntelResponse(
            request_id=request.request_id,
            repository_id=request.repository_id,
            status="PARTIAL" if graph_data["truncated"] or coverage != "full" or missing_requested_paths else "OK",
            repo_sha=request.repo_sha,
            entries=tuple(entries),
            index_version=str(manifest.get("schema", "studious.repo-snapshot.v2")),
            snapshot_id=snapshot.snapshot_id,
            coverage=coverage,
            staleness="current",
            graph_data=graph_data,
            context_text=context_text,
            notes=notes,
        )

    def _seed_paths(self, request: RepoIntelRequest, analyses: dict[str, dict]) -> list[str]:
        if request.paths:
            scopes = tuple(path.replace("\\", "/").rstrip("/") for path in request.paths)
            return sorted({
                path for path in analyses
                if any(path == scope or path.startswith(scope + "/") for scope in scopes)
            })
        # Deterministic keyword ranking over paths only; no fabricated semantic match.
        words = {word.lower() for word in re.findall(r"[A-Za-z0-9_]+", request.goal) if len(word) > 2}
        ranked = sorted(
            analyses,
            key=lambda path: (
                -sum(word in path.lower() for word in words),
                path,
            ),
        )
        return ranked[: min(32, self.max_graph_nodes)]


def _closure(
    seeds: list[str],
    adjacency: dict[str, list[str]],
    limit: int,
) -> list[str]:
    seen: set[str] = set()
    queue = deque(seeds)
    while queue and len(seen) < limit:
        current = queue.popleft()
        if current in seen:
            continue
        seen.add(current)
        queue.extend(adjacency.get(current, ()))
    return sorted(seen)
