"""Deterministic function-card builder (consumer side of the canonical parser).

The canonical Studious Pancake parser (``src.intelligence.repo_source``) is the
authority for symbol enumeration, byte ranges and imports when its package is
importable; this builder consumes its per-file ``analyze_source`` output and
ENRICHES each symbol with parameters, return annotations, docstrings, static
call sites and side-effect markers via stdlib ``ast``. When the canonical
package is absent (the normal offline case here) the same extraction runs
locally and every card is labeled ``analysis_basis='local_ast_fallback'``.

No repository graph is built here: no SCCs, no import graph, no task-index
database. Reverse-call references are per-symbol static facts only, and
unresolved dynamic dispatch is recorded as UNKNOWN — never invented.
"""

from __future__ import annotations

import ast
import hashlib
from dataclasses import dataclass, field
from pathlib import Path

from inference_factory.functions.cards import (
    CallSite,
    CoverageGap,
    FunctionCard,
    ParameterSpec,
    symbol_id_for,
)

SKIP_DIRS = {
    ".git", "__pycache__", ".venv", "venv", "node_modules", ".mypy_cache",
    ".pytest_cache", "build", "dist", ".zcode",
}

# Side-effect markers: module prefix → effect. Absence of a marker is NOT
# purity evidence; unmatched symbols stay "unknown".
_SIDE_EFFECT_PREFIXES: tuple[tuple[str, str], ...] = (
    ("os.system", "subprocess"),
    ("os.popen", "subprocess"),
    ("subprocess", "subprocess"),
    ("requests.", "network"),
    ("urllib.", "network"),
    ("socket.", "network"),
    ("httpx.", "network"),
    ("shutil.", "write_fs"),
    ("os.remove", "write_fs"),
    ("os.unlink", "write_fs"),
    ("os.rename", "write_fs"),
    ("os.makedirs", "write_fs"),
    ("os.mkdir", "write_fs"),
)

_DYNAMIC_MARKERS = ("getattr", "eval", "exec", "globals()", "locals()")

_MAX_REVERSE_CONFIDENCE_SAME_MODULE = 0.7
_MAX_REVERSE_CONFIDENCE_CROSS_MODULE = 0.5


@dataclass
class BuilderResult:
    cards: list[FunctionCard] = field(default_factory=list)
    gaps: list[CoverageGap] = field(default_factory=list)


def _line_offsets(data: bytes) -> tuple[list[int], list[bytes]]:
    lines = data.splitlines(keepends=True)
    offsets: list[int] = []
    pos = 0
    for line in lines:
        offsets.append(pos)
        pos += len(line)
    return offsets, lines


def _byte_end(offsets: list[int], lines: list[bytes], end_lineno: int, total: int) -> int:
    if end_lineno <= len(lines):
        return offsets[end_lineno - 1] + len(lines[end_lineno - 1])
    return total


def _iter_python_files(repo_root: Path, paths: tuple[str, ...] | None) -> list[Path]:
    if paths is not None:
        return [repo_root / p for p in sorted(paths)]
    out: list[Path] = []
    for path in sorted(repo_root.rglob("*.py")):
        rel_parts = path.relative_to(repo_root).parts
        if any(part in SKIP_DIRS or part.endswith(".egg-info") for part in rel_parts):
            continue
        out.append(path)
    return out


def _language_of(suffix: str) -> str:
    return {
        ".cpp": "cpp", ".cc": "cpp", ".cxx": "cpp", ".hpp": "cpp", ".h": "cpp",
        ".hip": "hip", ".hip.cpp": "hip",
        ".cu": "cuda", ".cuh": "cuda",
        ".triton": "triton",
    }.get(suffix, suffix.lstrip(".") or "unknown")


def _module_imports(tree: ast.Module) -> tuple[str, ...]:
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.name if alias.asname else alias.name)
                if alias.asname:
                    names.add(f"{alias.name}.{alias.asname}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                names.add(f"{node.module}.{alias.name}")
    return tuple(sorted(names))


def _params(node: ast.FunctionDef | ast.AsyncFunctionDef) -> tuple[ParameterSpec, ...]:
    a = node.args
    specs: list[ParameterSpec] = []
    for arg in a.posonlyargs + a.args:
        specs.append(ParameterSpec(
            name=arg.arg,
            annotation=ast.unparse(arg.annotation) if arg.annotation else None,
            kind="positional",
        ))
    if a.vararg:
        specs.append(ParameterSpec(name=a.vararg.arg, kind="var_positional"))
    for arg in a.kwonlyargs:
        specs.append(ParameterSpec(
            name=arg.arg,
            annotation=ast.unparse(arg.annotation) if arg.annotation else None,
            kind="keyword",
        ))
    if a.kwarg:
        specs.append(ParameterSpec(name=a.kwarg.arg, kind="var_keyword"))
    return tuple(specs)


def _signature(node, qualified_name: str) -> str:
    parts: list[str] = []
    for spec in _params(node):
        piece = spec.name
        if spec.annotation:
            piece += f": {spec.annotation}"
        parts.append(piece)
    ret = ast.unparse(node.returns) if getattr(node, "returns", None) else None
    prefix = "def" if isinstance(node, ast.FunctionDef) else "async def"
    sig = f"{prefix} {qualified_name}({', '.join(parts)})"
    if ret:
        sig += f" -> {ret}"
    return sig


def _call_sites_and_markers(
    node: ast.AST,
    module_symbols: set[str],
) -> tuple[tuple[CallSite, ...], tuple[str, ...], bool]:
    """Static call sites, detected side effects and a dynamic-dispatch flag.

    Nested function/class subtrees belong to their own cards, so they are
    excluded from this symbol's call-site walk.
    """
    calls: dict[tuple[str, bool], CallSite] = {}
    effects: set[str] = set()
    dynamic_unknown = False

    def visit(current: ast.AST) -> None:
        nonlocal dynamic_unknown
        for child in ast.iter_child_nodes(current):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue  # nested symbols own their own cards
            if isinstance(child, ast.Call):
                func = child.func
                if isinstance(func, ast.Name):
                    callee, resolved = func.id, func.id in module_symbols
                elif isinstance(func, ast.Attribute):
                    callee, resolved = ast.unparse(func), False
                else:
                    callee, resolved = ast.unparse(func), False
                    dynamic_unknown = True
                if isinstance(func, ast.Name) and func.id in ("getattr", "eval", "exec"):
                    dynamic_unknown = True
                key = (callee, resolved)
                if key not in calls:
                    calls[key] = CallSite(callee=callee, callee_resolved=resolved,
                                          confidence=0.6 if resolved else 0.5)
                for prefix, effect in _SIDE_EFFECT_PREFIXES:
                    if callee.startswith(prefix):
                        effects.add(effect)
            if isinstance(child, ast.Name) and child.id in ("eval", "exec"):
                dynamic_unknown = True
            visit(child)

    visit(node)
    return (
        tuple(calls[k] for k in sorted(calls, key=lambda k: (k[0], k[1]))),
        tuple(sorted(effects)),
        dynamic_unknown,
    )


def _surface_of(decorators: tuple[str, ...], surface_map: dict[tuple[str, str], str]) -> str:
    joined = " ".join(decorators).lower()
    if "mcp" in joined and "tool" in joined:
        return "mcp_tool"
    if "cli" in joined or "command" in joined or "argparse" in joined:
        return "cli"
    return "module_api"


def _related(
    repo_root: Path, path: Path, bare_name: str,
) -> tuple[tuple[RelatedArtifactLike, ...]]:
    """Filename heuristics only — imports remain authoritative (relation_basis)."""
    from inference_factory.functions.cards import RelatedArtifact  # local: avoid cycle noise

    stem = path.stem
    related: list[RelatedArtifact] = []
    tests_root = repo_root / "tests"
    if tests_root.is_dir():
        for test_path in sorted(tests_root.rglob("test_*.py")):
            tname = test_path.stem
            if tname == f"test_{stem}" or tname == f"test_{bare_name}" \
                    or f"_{bare_name}" in tname or bare_name in tname:
                related.append(RelatedArtifact(
                    path=test_path.relative_to(repo_root).as_posix(),
                    kind="test",
                    relation_basis="filename_heuristic (imports remain authoritative)",
                ))
    arch_root = repo_root / "docs" / "architecture"
    if arch_root.is_dir():
        for doc_path in sorted(arch_root.glob("*.md")):
            if stem in doc_path.stem.lower() or bare_name in doc_path.stem.lower():
                related.append(RelatedArtifact(
                    path=doc_path.relative_to(repo_root).as_posix(),
                    kind="contract",
                    relation_basis="name_match in docs/architecture",
                ))
    return tuple(related)


RelatedArtifactLike = object  # typing convenience for _related return annotation


class CardBuilder:
    """Build cards + gaps for one repo at one exact SHA. Deterministic."""

    def __init__(
        self,
        repo_root: str | Path,
        repo_sha: str,
        *,
        canonical_analyses: dict[str, dict] | None = None,
        owner_map: dict[str, str] | None = None,
        surface_map: dict[tuple[str, str], str] | None = None,
        max_file_bytes: int = 524_288,
    ) -> None:
        self._root = Path(repo_root)
        self._repo_sha = repo_sha
        self._canonical = canonical_analyses or {}
        self._owner_map = owner_map or {}
        self._surface_map = surface_map or {}
        self._max_file_bytes = max_file_bytes

    # ------------------------------------------------------------------ public
    def build(self, paths: tuple[str, ...] | None = None) -> BuilderResult:
        result = BuilderResult()
        module_symbols = self._collect_module_symbols(paths)
        for path in _iter_python_files(self._root, paths):
            rel = path.relative_to(self._root).as_posix()
            canonical = self._canonical.get(rel)
            data = path.read_bytes()
            if len(data) > self._max_file_bytes:
                result.gaps.append(CoverageGap(path=rel, reason="OVERSIZED_FILE"))
                continue
            try:
                text = data.decode("utf-8-sig")
                tree = ast.parse(text)
            except UnicodeDecodeError as exc:
                result.gaps.append(CoverageGap(path=rel, reason="UNSUPPORTED_ENCODING",
                                               detail=str(exc)))
                continue
            except SyntaxError as exc:
                result.gaps.append(CoverageGap(path=rel, reason="PARSE_ERROR", detail=str(exc)))
                continue

            if canonical is not None:
                source_hash = canonical.get("sha256") or hashlib.sha256(data).hexdigest()
                imports = tuple(sorted(canonical.get("imports") or ()))
                basis = "canonical_studious"
            else:
                source_hash = hashlib.sha256(data).hexdigest()
                imports = _module_imports(tree)
                basis = "local_ast_fallback"

            offsets, lines = _line_offsets(data)
            symbols = self._symbols_of(tree)
            for qualified, node, kind in symbols:
                result.cards.append(self._card_for(
                    rel, path, qualified, node, kind, source_hash, imports, basis,
                    offsets, lines, len(data), module_symbols,
                ))
        self._link_reverse_calls(result.cards)
        return result

    # ----------------------------------------------------------------- helpers
    def _collect_module_symbols(self, paths: tuple[str, ...] | None) -> dict[str, set[str]]:
        """Module path → set of module-level symbol names (for call resolution)."""
        out: dict[str, set[str]] = {}
        for path in _iter_python_files(self._root, paths):
            rel = path.relative_to(self._root).as_posix()
            try:
                tree = ast.parse(path.read_bytes().decode("utf-8-sig"))
            except (UnicodeDecodeError, SyntaxError):
                continue
            names: set[str] = set()
            for node in tree.body:
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    names.add(node.name)
                elif isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            names.add(target.id)
            out[rel] = names
        return out

    def _symbols_of(self, tree: ast.Module) -> list[tuple[str, ast.AST, str]]:
        out: list[tuple[str, ast.AST, str]] = []

        def walk(node: ast.AST, prefix: str) -> None:
            for child in ast.iter_child_nodes(node):
                if isinstance(child, ast.AsyncFunctionDef):
                    qualified = f"{prefix}.{child.name}" if prefix else child.name
                    out.append((qualified, child, "async_function"))
                    walk(child, qualified)
                elif isinstance(child, ast.FunctionDef):
                    qualified = f"{prefix}.{child.name}" if prefix else child.name
                    out.append((qualified, child, "function"))
                    walk(child, qualified)
                elif isinstance(child, ast.ClassDef):
                    qualified = f"{prefix}.{child.name}" if prefix else child.name
                    out.append((qualified, child, "class"))
                    walk(child, qualified)

        walk(tree, "")
        out.sort(key=lambda item: (item[0], getattr(item[1], "lineno", 0)))
        return out

    def _owner_for(self, rel: str, qualified: str) -> str:
        exact = self._owner_map.get(f"{rel}::{qualified}")
        if exact:
            return exact
        best: str | None = None
        for prefix, owner in self._owner_map.items():
            if "::" in prefix:
                continue
            if rel == prefix or rel.startswith(prefix + "/") or rel.startswith(prefix):
                if best is None or len(prefix) > len(best):
                    best = prefix
                    owner_best = owner
        return owner_best if best is not None else "unassigned"

    def _card_for(
        self, rel: str, path: Path, qualified: str, node: ast.AST, kind: str,
        source_hash: str, imports: tuple[str, ...], basis: str,
        offsets: list[int], lines: list[bytes], total_bytes: int,
        module_symbols: dict[str, set[str]],
    ) -> FunctionCard:
        bare = qualified.split(".")[-1]
        start = getattr(node, "lineno", 1)
        end = getattr(node, "end_lineno", start)
        byte_start = offsets[start - 1]
        byte_end = _byte_end(offsets, lines, end, total_bytes)
        decorators = tuple(ast.unparse(d) for d in getattr(node, "decorator_list", ()))
        call_sites, effects, dynamic_unknown = _call_sites_and_markers(node, set())
        docstring = ast.get_docstring(node)
        confidence = 0.6 if basis == "canonical_studious" else 0.4
        if dynamic_unknown:
            confidence = max(0.1, confidence - 0.2)
        symbol_id = symbol_id_for(self._repo_sha, rel, qualified)
        return FunctionCard(
            card_id="",  # filled below via validator round-trip
            symbol_id=symbol_id,
            repo_sha=self._repo_sha,
            source_hash=source_hash,
            path=rel,
            qualified_name=qualified,
            kind=kind,
            signature=_signature(node, qualified),
            byte_start=byte_start,
            byte_end=byte_end,
            parameters=_params(node) if kind != "class" else (),
            return_annotation=(
                ast.unparse(node.returns) if getattr(node, "returns", None) else None
            ),
            docstring=docstring,
            decorators=decorators,
            direct_imports=imports,
            call_sites=call_sites,
            dynamic_dispatch_unknown=dynamic_unknown,
            related=_related(self._root, path, bare),
            owner=self._owner_for(rel, qualified),
            change_scope="module_local",
            surface=self._surface_map.get((rel, qualified))
            or _surface_of(decorators, self._surface_map),
            binding_status="PARTIAL" if dynamic_unknown else "RESOLVED_STATIC",
            composition_status="module_api",
            side_effects=effects or ("unknown",),
            evidence_status="static_only" if any(r.kind == "test" for r in ()) else "unvalidated",
            confidence=confidence,
            analysis_basis=basis,
            notes="symbols enriched via local AST; canonical file facts consumed"
            if basis == "canonical_studious" else "",
        )

    def _link_reverse_calls(self, cards: list[FunctionCard]) -> None:
        """Static-only reverse references. Unresolvable callees are skipped."""
        # module-level bare names and qualified names, repo-wide.
        bare_index: dict[str, list[int]] = {}
        qualified_index: dict[str, list[int]] = {}
        for i, card in enumerate(cards):
            if "." not in card.qualified_name:
                bare_index.setdefault(card.qualified_name, []).append(i)
            qualified_index.setdefault(card.qualified_name, []).append(i)

        additions: dict[int, list] = {}
        cross_modules: dict[int, set[str]] = {}
        for i, card in enumerate(cards):
            for site in card.call_sites:
                matches: list[tuple[int, float]] = []
                if site.callee_resolved:
                    matches = [(j, 0.7) for j in bare_index.get(site.callee, [])
                               if cards[j].path == card.path]
                    if not matches:
                        matches = [(j, 0.5) for j in bare_index.get(site.callee, [])]
                elif "." in site.callee:
                    matches = [(j, 0.6) for j, c in enumerate(cards)
                               if c.qualified_name.endswith("." + site.callee)
                               or c.qualified_name == site.callee]
                for j, conf in matches:
                    if j == i:
                        continue
                    ref = ReverseCallRef0(
                        caller_path=card.path,
                        caller_name=card.qualified_name,
                        caller_symbol_id=card.symbol_id,
                        confidence=conf,
                    )
                    additions.setdefault(j, []).append(ref)
                    cross_modules.setdefault(j, set()).add(card.path)

        for j, refs in additions.items():
            card = cards[j]
            seen = {(r.caller_path, r.caller_name) for r in refs}
            deduped = []
            for key in sorted(seen):
                for r in refs:
                    if (r.caller_path, r.caller_name) == key:
                        deduped.append(r)
                        break
            cards[j] = card.model_copy(update={
                "reverse_calls": tuple(deduped),
                "change_scope": "cross_module_api" if len(cross_modules[j]) > 1
                else card.change_scope,
            })


# Imported late to keep the module-level namespace clean for readers.
from inference_factory.functions.cards import RelatedArtifact, ReverseCallRef as ReverseCallRef0  # noqa: E402
