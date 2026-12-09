# ChatGPT Data Export Import

**Status:** Implemented in branch; pending review.  
**Input:** User-selected ChatGPT `conversations.json` or exported ZIP containing one `conversations.json`.  
**Output:** Source-linked, byte-bounded text chunks in the local MemoryArchive.

## CLI

Import the official export after downloading it through ChatGPT's data export controls:

```powershell
infctl memory import-chatgpt .\chatgpt-export.zip --db .\data\miniature.sqlite3 --project-id miniature --language ru --chunk-bytes 65536
```

Search, inspect and build compact context:

```powershell
infctl memory search "forgotten goals agent memory" --db .\data\miniature.sqlite3 --project-id miniature
infctl memory goals --db .\data\miniature.sqlite3 --project-id miniature --proposed-only
infctl memory capsule "agent memory" --db .\data\miniature.sqlite3 --project-id miniature --budget-bytes 8000 --out .\out\capsule.md
infctl memory map --db .\data\miniature.sqlite3 --project-id miniature --format mermaid --out .\out\memory-map.mmd
```

## Parser behaviour

- Accepts a raw UTF-8/UTF-8-BOM `conversations.json` or a ZIP with exactly one `conversations.json` member.
- Enforces compressed and uncompressed export size limits and a conservative ZIP compression-ratio guard.
- Supports ChatGPT's conversation `mapping` structure and a plain `messages[]` fallback.
- When `current_node` exists, follows its parent chain to import the active conversation branch, avoiding abandoned/regenerated alternative branches.
- Otherwise, sorts mapping nodes by message timestamp, preserving original order for ties/missing times.
- Imports text from user, assistant and tool roles; skips service/unknown records and assistant channels marked as hidden reasoning/analysis-style metadata.
- Flattens text parts and text/transcript/caption objects; non-text images, audio and file binaries are not downloaded or interpreted.
- Preserves conversation ID, message ID, parent ID, role, author label, timestamp and recipient in the captured transcript.
- Splits long messages on UTF-8 code-point boundaries; stores each bounded chunk through MemoryArchive.
- Re-importing the same export is idempotent for the same project/metadata.

## Privacy and correctness boundaries

- This reads a file the user selected. It does not connect to a ChatGPT account, inspect browser storage/cookies, call private endpoints, poll chats or bypass product export controls.
- No content is sent to OpenAI or another model by this importer.
- The parser includes textual user/assistant/tool messages from the active branch; it does not import images, video, audio binaries, attachments, custom GPT files or full tool execution state.
- It skips known assistant channels `analysis`, `justify`, `confidence`, `delegate_summary`, `juicepred` and `notification`. This is a conservative filter, not a guarantee about every possible future export schema.
- The importer stores content in the same local plaintext SQLite EventStore as the preceding memory MVP. Do not import secrets, credentials, medical/financial data or other sensitive material until encryption-at-rest and physical deletion are implemented.
- Byte chunk sizes are not exact model token counts. Actual token accounting continues to use provider usage reports.

## Follow-on work

1. A versioned schema fixture suite using anonymized official export samples.
2. Media metadata and user-selected voice-note import, with explicit audio/ASR controls.
3. Encrypted local storage, retention and true physical purge.
4. Goal Discovery deduplication and conflict review across ChatGPT, Telegram and browser sources.
5. A user-facing library/mind-map interface with direct source-range navigation.
