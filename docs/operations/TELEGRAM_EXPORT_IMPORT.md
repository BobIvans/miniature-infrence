# Telegram Desktop Export Import

**Status:** Implemented in this branch; pending review.  
**Input:** User-selected Telegram Desktop JSON export.  
**Output:** Source-linked, byte-bounded records in the existing local MemoryArchive.

## CLI

```powershell
infctl memory import-telegram .\telegram-export\result.json --db .\data\miniature.sqlite3 --project-id miniature --language ru --chunk-bytes 65536
infctl memory search "память агентов" --db .\data\miniature.sqlite3 --project-id miniature
infctl memory capsule "контекст агента" --db .\data\miniature.sqlite3 --project-id miniature --budget-bytes 8000 --out .\out\capsule.md
```

## Import behaviour

- Reads a locally selected JSON file with a root `messages` array.
- Supports Telegram's plain string and rich-text entity-list message bodies.
- Preserves message ID, date and sender label in the captured transcript.
- Skips service messages and records without textual content.
- Splits long messages on UTF-8 character boundaries and groups messages into bounded chunks.
- Stores each chunk through the existing MemoryArchive; duplicate imports are idempotent.
- Reports export SHA-256, total records, imported messages, skipped records, chunk count and new/duplicate source counts.

## Explicit non-features

- No Telegram login, session cookies, MTProto client, Bot API polling or network calls.
- No automatic sync of private chats. The user must export and select the file.
- No media downloads, voice-note transcription, stickers, reactions or attachment processing in this slice.
- The parser does not infer a user's intent or create tasks. It only stores searchable source text.
- The underlying SQLite database is plaintext in this MVP. Do not import secrets, financial credentials, health data or other sensitive material until encryption-at-rest and deletion are implemented.
- Source records retain provenance, but hiding a source from retrieval is not yet a physical deletion of its stored bytes.

## Next steps

1. ChatGPT selected export parser using the same source/capsule contracts.
2. Goal Discovery: source-linked candidate goals and unanswered questions, always requiring human review.
3. Voice notes: a separate explicit audio import + ASR adapter with timestamps and provider disclosure.
4. Encrypted local storage, retention policies and actual purge semantics before broader personal-history ingestion.
