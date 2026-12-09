# Local Memory Archive MVP

**Status:** Implemented in this branch; pending tests and review.  
**Storage:** Existing EventStore SQLite database and immutable artifact table.  
**Mode:** Explicit local text import only; no network calls or automatic background capture.

## Commands

Capture one UTF-8 text file after the user has selected it:

```powershell
infctl memory capture-text .\selected-notes.txt --db .\data\miniature.sqlite3 --source-kind note --project-id miniature --language ru
```

Search captured source metadata and lexical terms:

```powershell
infctl memory search "agent memory" --db .\data\miniature.sqlite3 --project-id miniature --limit 10
```

Build a bounded context capsule with source IDs and artifact references:

```powershell
infctl memory capsule "agent memory" --db .\data\miniature.sqlite3 --project-id miniature --budget-bytes 8000 --out .\out\context.md
```

Supported source-kind labels are `chat_export`, `telegram_export`, `note`, `transcript`, `browser_capture`, `github_reference` and `document`. The current CLI imports plain UTF-8 text only; the labels do not imply that ChatGPT, Telegram or browser connector adapters already exist.

## Data flow

1. The selected text is validated against a 512 KiB default size limit.
2. The exact UTF-8 bytes are stored as a content-addressed artifact.
3. A `memory_source_saved` event stores source kind, title, optional project/language/tags, sanitized URI, full content hash, artifact ID, byte count and a bounded lexical term list.
4. Search scans the most recent bounded set of memory events, applies project/source filters and ranks exact token overlap.
5. Capsule assembly re-loads only matched artifacts, verifies SHA-256, selects matching paragraphs and applies the configured byte budget.
6. No model is called and no content is transmitted to a provider.

The existing EventStore remains the sole durable event and artifact authority. This feature does not create another database, task ledger, RepoIntel graph or orchestration system.

## Current limitations — important

- Search is deterministic lexical matching, not vector search, semantic retrieval, LLM summarization or multilingual semantic understanding.
- Search currently scans at most 10,000 recent saved-source events. This is a bounded first slice, not an index designed for millions of records.
- Capsules use UTF-8 byte budgets. Bytes are not an exact tokenizer count; actual provider token accounting remains the responsibility of the existing usage-report path.
- The SQLite artifact store is plaintext in this implementation. Do not import passwords, API keys, wallet secrets, medical records, financial credentials or other sensitive material. Encryption-at-rest and key lifecycle must be implemented before broad private-account imports.
- The CLI requires explicit user-selected files. No Telegram account scraping, ChatGPT hidden endpoint, browser cookie access, background screen capture or provider API call is implemented.
- Source retirement currently hides a source from retrieval but does **not** physically erase its event or artifact bytes. It is not a privacy deletion feature.
- No automatic task creation or execution occurs from retrieved text. A future Goal Discovery module must present source-linked candidates for human review and use the existing Goal/Task contracts only after approval.

## Next adapters (separate PRs)

1. Telegram Desktop JSON export parser with message ID/time/sender provenance and byte-bounded chunks.
2. User-selected ChatGPT export parser, preserving conversation/message IDs and timestamps.
3. Browser selected-text capture adapter with visible provenance and user action.
4. Goal Discovery candidate extraction with evidence links and review/approve/defer controls.
5. Rebuildable full-text/semantic index only after a measured threshold proves the bounded event scan insufficient.
6. Encrypted private storage and explicit physical deletion/retention operations before broader imports.
