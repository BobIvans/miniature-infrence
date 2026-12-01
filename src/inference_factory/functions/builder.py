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
    RelatedArtifact,
    ReverseCallRef,
    compute_card_id,
    symbol_id_for,
)

SKIP_DIRS = {
    ".git", "__pycache__", ".venv", "venv", "node_modules", ".mypy_cache",
    ".pytest_cache", "build", "dist", ".zcode",
}

# Source suffixes the Python parser cannot analyze; each is an explicit gap,
# never a silent omission (V2 §2: no complete-inventory claims while a
# language or source path remains unparsed).
_UNPARSED_SOURCE_SUFFIXES = (
    ".c", ".cc", ".cpp", ".cxx", ".h", ".hpp", ".hip", ".cu", ".cuh",
    ".triton", ".rs", ".go", ".js", ".ts", ".java", ".kt", ".swift",
)


def _language_of(suffix: str) -> str:
    return {
        ".c": "c", ".cc": "cpp", ".cpp": "cpp", ".cxx": "cpp", ".h": "cpp",
        ".hpp": "cpp", ".hip": "hip", ".cu": "cuda", ".cuh": "cuda",
        ".triton": "triton", ".rs": "rust", ".go": "go", ".js": "javascript",
        ".ts": "typescript", ".java": "java", ".kt": "kotlin", ".swift": "swift",
    }.get(suffix, suffix.lstrip(".") or "unknown")

# Side-effect markers: call prefix → effect. Absence of a marker is NOT purity
# evidence; unmatched symbols stay "unknown" and require a typed adapter.
_SIDE_EFFECT_PREFIXES: tuple[tuple[str, str], ...] = (
    ("os.system", "subprocess"),
    ("os.popen", "subprocess"),
    ("subprocess.", "subprocess"),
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

# Final-segment write markers (e.g. ``handle.write``, ``path.write_text``).
_WRITE_SUFFIXES = frozenset({
    "write", "write_text", "write_bytes", "unlink", "remove", "rename",
    "mkdir", "makedirs", "rmtree",
})

_DYNAMIC_CALLS = ("getattr", "eval", "exec")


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


def _acceptable(path: Path, repo_root: Path) -> bool:
    rel_parts = path.relative_to(repo_root).parts
    return not any(part in SKIP_DIRS or part.endswith(".egg-info") for part in rel_parts)


def _card_id_for(fields: dict) -> str:
    """Derive card_id from a JSON-mode dump of the raw field dict."""
    provisional = FunctionCard.model_construct(card_id="", **fields)
    payload = provisional.model_dump(mode="json")
    payload.pop("card_id")
    return compute_card_id(payload)


def _iter_python_files(repo_root: Path, paths: tuple[str, ...] | None) -> list[Path]:
    out: list[Path] = []
    if paths is not None:
        for entry in sorted(paths):
            target = repo_root / entry
            if target.is_dir():
                out.extend(p for p in sorted(target.rglob("*.py"))
                           if _acceptable(p, repo_root))
            elif target.is_file() and target.suffix == ".py" and _acceptable(target, repo_root):
                out.append(target)
        return sorted(set(out))
    for path in sorted(repo_root.rglob("*.py")):
        if _acceptable(path, repo_root):
            out.append(path)
    return out


def _module_imports(tree: ast.Module) -> tuple[str, ...]:
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.name)
                if alias.asname:
                    names.add(f"{alias.name}.{alias.asname}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                names.add(f"{node.module}.{alias.name}")
    return tuple(sorted(names))


def _params(node: ast.FunctionDef | ast.AsyncFunctionDef) -> tuple[ParameterSpec, ...]:
    a = node.args
    specs: list[ParameterSpec] = []
    positional = a.posonlyargs + a.args
    # Defaults align to the TAIL of the positional list.
    pos_defaults: list[ast.expr | None] = (
        [None] * (len(positional) - len(a.defaults)) + list(a.defaults)
    )
    for arg, default in zip(positional, pos_defaults):
        specs.append(ParameterSpec(
            name=arg.arg,
            annotation=ast.unparse(arg.annotation) if arg.annotation else None,
            default=ast.unparse(default) if default is not None else None,
            kind="positional",
        ))
    if a.vararg:
        specs.append(ParameterSpec(name=a.vararg.arg, kind="var_positional"))
    for arg, default in zip(a.kwonlyargs, a.kw_defaults):
        specs.append(ParameterSpec(
            name=arg.arg,
            annotation=ast.unparse(arg.annotation) if arg.annotation else None,
            default=ast.unparse(default) if default is not None else None,
            kind="keyword",
        ))
    if a.kwarg:
        specs.append(ParameterSpec(name=a.kwarg.arg, kind="var_keyword"))
    return tuple(specs)


def _signature(node: ast.FunctionDef | ast.AsyncFunctionDef, qualified_name: str) -> str:
    parts: list[str] = []
    for spec in _params(node):
        piece = spec.name
        if spec.annotation:
            piece += f": {spec.annotation}"
        if spec.default is not None:
            piece += f" = {spec.default}"
        parts.append(piece)
    ret = ast.unparse(node.returns) if node.returns else None
    prefix = "def" if isinstance(node, ast.FunctionDef) else "async def"
    sig = f"{prefix} {qualified_name}({', '.join(parts)})"
    return sig + (f" -> {ret}" if ret else "")


def _call_sites_and_effects(
    node: ast.AST,
    local_symbols: set[str],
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
                    callee, resolved = func.id, func.id in local_symbols
                    if func.id in _DYNAMIC_CALLS:
                        dynamic_unknown = True
                    if func.id == "open" and len(child.args) >= 2:
                        try:
                            mode = ast.literal_eval(child.args[1])
                        except (ValueError, TypeError):
                            mode = None
                        if isinstance(mode, str) and any(m in mode for m in "wax+"):
                            effects.add("write_fs")
                elif isinstance(func, ast.Attribute):
                    callee, resolved = ast.unparse(func), False
                else:
                    callee, resolved = ast.unparse(func), False
                    dynamic_unknown = True
                key = (callee, resolved)
                if key not in calls:
                    calls[key] = CallSite(callee=callee, callee_resolved=resolved,
                                          confidence=0.6 if resolved else 0.5)
                for prefix, effect in _SIDE_EFFECT_PREFIXES:
                    if callee.startswith(prefix):
                        effects.add(effect)
                if callee.rsplit(".", 1)[-1] in _WRITE_SUFFIXES:
                    effects.add("write_fs")
            visit(child)

    visit(node)
    return (
        tuple(calls[k] for k in sorted(calls, key=lambda k: (k[0], k[1]))),
        tuple(sorted(effects)),
        dynamic_unknown,
    )


def _surface_of(decorators: tuple[str, ...]) -> str:
    joined = " ".join(decorators).lower()
    if "mcp" in joined and "tool" in joined:
        return "mcp_tool"
    if "cli" in joined or "command" in joined or "argparse" in joined:
        return "cli"
    return "module_api"


def _related(repo_root: Path, path: Path, bare_name: str) -> tuple[RelatedArtifact, ...]:
    """Filename heuristics only — imports remain authoritative (relation_basis)."""
    stem = path.stem
    related: list[RelatedArtifact] = []
    tests_root = repo_root / "tests"
    if tests_root.is_dir():
        for test_path in sorted(tests_root.rglob("test_*.py")):
            tname = test_path.stem
            if tname in (f"test_{stem}", f"test_{bare_name}") or bare_name in tname:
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
        self._record_language_gaps(result, paths)
        module_symbols = self._collect_module_symbols(paths)
        for path in _iter_python_files(self._root, paths):
            rel = path.relative_to(self._root).as_posix()
            data = path.read_bytes()
            if len(data) > self._max_file_bytes:
                result.gaps.append(CoverageGap(path=rel, reason="OVERSIZED_FILE"))
                continue
            try:
                tree = ast.parse(data.decode("utf-8-sig"))
            except UnicodeDecodeError as exc:
                result.gaps.append(CoverageGap(path=rel, reason="UNSUPPORTED_ENCODING",
                                               detail=str(exc)))
                continue
            except SyntaxError as exc:
                result.gaps.append(CoverageGap(path=rel, reason="PARSE_ERROR", detail=str(exc)))
                continue

            canonical = self._canonical.get(rel)
            if canonical is not None:
                source_hash = canonical.get("sha256") or hashlib.sha256(data).hexdigest()
                imports = tuple(sorted(canonical.get("imports") or ()))
                basis = "canonical_studious"
            else:
                source_hash = hashlib.sha256(data).hexdigest()
                imports = _module_imports(tree)
                basis = "local_ast_fallback"

            offsets, lines = _line_offsets(data)
            for qualified, node, kind in self._symbols_of(tree):
                result.cards.append(self._card_for(
                    rel, path, qualified, node, kind, source_hash, imports, basis,
                    offsets, lines, len(data), module_symbols.get(rel, set()),
                ))
        self._link_reverse_calls(result.cards)
        return result

    # ----------------------------------------------------------------- helpers
    def _record_language_gaps(
        self, result: BuilderResult, paths: tuple[str, ...] | None,
    ) -> None:
        """Every unparsed source path is an explicit gap (never a silent omission)."""
        if paths is not None:
            targets = [self._root / p for p in paths]
        else:
            targets = [
                p for suffix in _UNPARSED_SOURCE_SUFFIXES
                for p in self._root.rglob(f"*{suffix}")
                if _acceptable(p, self._root)
            ]
        for target in sorted(set(targets)):
            if not target.is_file() or target.suffix == ".py":
                continue
            rel = target.relative_to(self._root).as_posix()
            result.gaps.append(CoverageGap(
                path=rel,
                reason="UNSUPPORTED_LANGUAGE",
                language=_language_of(target.suffix),
                detail="Python-only builder; language coverage requires the canonical "
                       "parser abstraction to be extended for this language",
            ))

    def _collect_module_symbols(
        self, paths: tuple[str, ...] | None,
    ) -> dict[str, set[str]]:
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
                if isinstance(child, (ast.AsyncFunctionDef, ast.FunctionDef, ast.ClassDef)):
                    kind = ("async_function" if isinstance(child, ast.AsyncFunctionDef)
                            else "function" if isinstance(child, ast.FunctionDef)
                            else "class")
                    qualified = f"{prefix}.{child.name}" if prefix else child.name
                    out.append((qualified, child, kind))
                    walk(child, qualified)

        walk(tree, "")
        out.sort(key=lambda item: (item[0], getattr(item[1], "lineno", 0)))
        return out

    def _owner_for(self, rel: str, qualified: str) -> str:
        exact = self._owner_map.get(f"{rel}::{qualified}")
        if exact:
            return exact
        best_prefix, best_owner = "", "unassigned"
        for prefix, owner in self._owner_map.items():
            if "::" in prefix:
                continue
            if (rel == prefix or rel.startswith(prefix + "/")) and len(prefix) > len(best_prefix):
                best_prefix, best_owner = prefix, owner
        return best_owner

    def _card_for(
        self, rel: str, path: Path, qualified: str, node: ast.AST, kind: str,
        source_hash: str, imports: tuple[str, ...], basis: str,
        offsets: list[int], lines: list[bytes], total_bytes: int,
        local_symbols: set[str],
    ) -> FunctionCard:
        bare = qualified.split(".")[-1]
        start = getattr(node, "lineno", 1)
        end = getattr(node, "end_lineno", start)
        decorators = tuple(ast.unparse(d) for d in getattr(node, "decorator_list", ()))
        call_sites, effects, dynamic_unknown = _call_sites_and_effects(node, local_symbols)
        confidence = 0.6 if basis == "canonical_studious" else 0.4
        if dynamic_unknown:
            confidence = max(0.1, confidence - 0.2)

        fields = {
            "symbol_id": symbol_id_for(self._repo_sha, rel, qualified),
            "repo_sha": self._repo_sha,
            "source_hash": source_hash,
            "path": rel,
            "qualified_name": qualified,
            "kind": kind,
            "signature": (_signature(node, qualified) if kind != "class"
                          else f"class {qualified}"),
            "byte_start": offsets[start - 1],
            "byte_end": _byte_end(offsets, lines, end, total_bytes),
            "parameters": _params(node) if kind != "class" else (),
            "return_annotation": (
                ast.unparse(node.returns) if getattr(node, "returns", None) else None
            ),
            "docstring": ast.get_docstring(node),
            "decorators": decorators,
            "direct_imports": imports,
            "call_sites": call_sites,
            "dynamic_dispatch_unknown": dynamic_unknown,
            "related": _related(self._root, path, bare),
            "owner": self._owner_for(rel, qualified),
            "change_scope": "module_local",
            "surface": self._surface_map.get((rel, qualified))
            or _surface_of(decorators),
            "binding_status": "PARTIAL" if dynamic_unknown else "RESOLVED_STATIC",
            "composition_status": "module_api",
            "side_effects": effects or ("unknown",),
            "evidence_status": "unvalidated",
            "confidence": confidence,
            "analysis_basis": basis,
            "notes": (
                "symbols enriched via local AST; canonical file facts consumed"
                if basis == "canonical_studious" else ""
            ),
        }
        return FunctionCard(card_id=_card_id_for(fields), **fields)

    def _link_reverse_calls(self, cards: list[FunctionCard]) -> None:
        """Static-only reverse references. Unresolvable callees are skipped."""
        bare_index: dict[str, list[int]] = {}
        qualified_index: dict[str, list[int]] = {}
        for i, card in enumerate(cards):
            if "." not in card.qualified_name:
                bare_index.setdefault(card.qualified_name, []).append(i)
            qualified_index.setdefault(card.qualified_name, []).append(i)

        additions: dict[int, list[ReverseCallRef]] = {}
        caller_modules: dict[int, set[str]] = {}
        for i, card in enumerate(cards):
            for site in card.call_sites:
                if "." not in site.callee:
                    # Bare-name call: same-module definition is strong evidence;
                    # a unique repo-wide module-level symbol is weaker evidence;
                    # an ambiguous name is weaker still. All matches are static
                    # name evidence — nothing is fabricated.
                    same = [j for j in bare_index.get(site.callee, [])
                            if cards[j].path == card.path and j != i]
                    others = [j for j in bare_index.get(site.callee, [])
                              if cards[j].path != card.path]
                    conf_others = 0.5 if len(others) == 1 else 0.3
                    matches = [(j, 0.7) for j in same] + [(j, conf_others) for j in others]
                else:
                    matches = []
                    for qname, idxs in qualified_index.items():
                        if (qname.endswith("." + site.callee)
                                or qname == site.callee):
                            matches.extend((j, 0.6) for j in idxs if j != i)
                for j, conf in matches:
                    additions.setdefault(j, []).append(ReverseCallRef(
                        caller_path=card.path,
                        caller_name=card.qualified_name,
                        caller_symbol_id=card.symbol_id,
                        confidence=conf,
                    ))
                    caller_modules.setdefault(j, set()).add(card.path)

        for j, refs in additions.items():
            card = cards[j]
            seen: set[tuple[str, str]] = set()
            deduped: list[ReverseCallRef] = []
            for ref in sorted(refs, key=lambda r: (r.caller_path, r.caller_name)):
                key = (ref.caller_path, ref.caller_name)
                if key not in seen:
                    seen.add(key)
                    deduped.append(ref)
            updated = card.model_copy(update={
                "reverse_calls": tuple(deduped),
                "change_scope": ("cross_module_api"
                                 if any(p != card.path for p in caller_modules[j])
                                 else card.change_scope),
            })
            # reverse_calls are part of the hashed card content: re-derive card_id.
            payload = updated.model_dump(mode="json")
            payload.pop("card_id")
            cards[j] = updated.model_copy(update={"card_id": compute_card_id(payload)})
