# Memory Goal Discovery and Source-Linked Mind Map

**Status:** Implemented in branch; pending review and tests.  
**Storage:** Existing EventStore and MemoryArchive events/artifacts.  
**Mode:** Deterministic heuristic extraction; human review required.

## CLI

List candidate goals, questions and follow-ups:

```powershell
infctl memory goals --db .\data\miniature.sqlite3 --project-id miniature --limit 100
```

Show only unreviewed candidates:

```powershell
infctl memory goals --db .\data\miniature.sqlite3 --project-id miniature --proposed-only
```

Accept, defer or dismiss a candidate:

```powershell
infctl memory review-goal goal-<candidate-id> --decision accept --note "Keep in roadmap" --db .\data\miniature.sqlite3
infctl memory review-goal goal-<candidate-id> --decision defer --note "After memory MVP" --db .\data\miniature.sqlite3
infctl memory review-goal goal-<candidate-id> --decision dismiss --note "Superseded" --db .\data\miniature.sqlite3
```

Export a Mermaid map or machine-readable JSON:

```powershell
infctl memory map --db .\data\miniature.sqlite3 --project-id miniature --format mermaid --out .\out\memory-map.mmd
infctl memory map --db .\data\miniature.sqlite3 --project-id miniature --format json --out .\out\memory-map.json
```

## Extraction and provenance

- Scans the most recent bounded source-event window (up to 10,000 saved-source events and 2,000 source artifacts by default).
- Checks each source artifact's SHA-256 before extraction.
- Uses simple Russian/English patterns for explicit goals and questions plus follow-up phrases.
- Records exact source ID, artifact ID, SHA-256, source kind/title/URI, project, language, character offsets and evidence text.
- Candidate IDs are deterministic for the source, span and text.
- Confidence scores are rule-based ordering hints, **not calibrated probabilities** and not a claim that the user intended an action.
- Repeated review events are append-only and idempotent for the same candidate/decision/note.
- Retired sources are excluded from recall.

## Human approval and task safety

- Candidates start in `proposed`.
- Human review can mark `accepted`, `deferred` or `dismissed`.
- Acceptance does not create a GoalContract, Task, worker lease, budget grant or external action.
- The existing Goal/Task planner, deterministic admission, budget governor, permission gate and human approval remain required before execution.
- A candidate can be reviewed again later; the latest review event determines its current state.
- The mind map contains project → source → candidate nodes and source-evidence edges. It exports Mermaid or JSON; a clickable web visualization is a later frontend task.

## Limitations

- This is not semantic AI extraction and does not infer a full task graph. It uses explicit keyword/pattern heuristics and will have false positives and false negatives.
- It does not merge duplicates across different exports/sources, resolve contradictory goals, rank by user priority or infer deadlines.
- Limits are intentionally bounded. Very large archives need a measured rebuildable index before increasing scan limits.
- Source text and review notes remain in the local plaintext SQLite EventStore introduced by the preceding Memory PRs. Do not import secrets or sensitive data before encryption and physical-purge work is complete.
- Hiding/retiring a source is not physical deletion of its stored bytes.

## Next slices

1. Goal clustering and duplicate/contradiction review with source provenance.
2. Priority/freshness model that explains each ranking feature.
3. Interactive browser mind map with node → original source range navigation.
4. Approval bridge that converts one accepted candidate into an explicit GoalContract draft; never auto-submit it to the agent scheduler.
5. Semantic retrieval/reranking only after fixed-corpus recall/precision and token-cost evaluation.
