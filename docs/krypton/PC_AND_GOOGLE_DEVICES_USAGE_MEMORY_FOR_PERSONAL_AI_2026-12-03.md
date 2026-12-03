# Consent-First PC + Google Devices Usage Memory Retrieval
## for Training / Fine-Tuning Our Own Personal AI

**Date:** 2026-12-03  
**Status:** Draft specification only. No runtime code, no data accessed, no training jobs started, no Google API calls, no background services.

## Purpose

Define a safe, user-controlled pipeline that retrieves **PC usage signals** and **Google devices / account usage memory** so the resulting structured corpus can be used to train or continually adapt **our own personal AI** (local fine-tunes, RAG memory, preference models, or agent personality).

This is **not** a silent surveillance system. Every source is opt-in, previewable, deletable, and bounded.

## Relationship to existing work

| Existing PR / component | Role |
|-------------------------|------|
| #32 Laya Chrome Agent Workbench | Browser / media / voice surface |
| #70 Chrome history + selected media import | Already specifies latest-100 Chrome visits + explicit file picker |
| #66 Consent-first 24×7 session capture | Continuous capture design (still Draft) |
| #72 Windows PC capture + local Whisper | One-shot microphone / system audio |
| #25 Memory owner | Canonical memory / import store |
| #38 Google-first personal-data DAG | High-level Google-first beta framing |
| This document | Focused usage-memory → personal-AI-training contract |

## Target data sources (opt-in only)

### 1. PC (Windows-first)

- **Chrome / Edge history** (already partially specified in #70) — visit timestamps, titles, URLs (redacted by default).
- **Selected local media** — user-picked audio/video/voice files only.
- **Application usage signals** (new):
  - Foreground app title + process name + duration (Windows UI Automation / Accessibility APIs or Event Tracing, user-approved).
  - Optional: recent file open events from user-selected folders only.
- **Explicit session recordings** — one-shot or scheduled, never silent 24×7 unless #66 is enabled by the user with visible indicator.
- **Local AI chat exports** — ChatGPT / Claude / Gemini conversation exports that the user manually downloads and points the importer at.

**Hard prohibitions on PC side**
- No reading of passwords, cookies, tokens, clipboard, full RAM, or other processes’ private memory.
- No keylogging.
- No automatic screenshot loops without per-session visible indicator + confirmation.
- No access to system credential stores.

### 2. Google devices & account

All Google sources require **explicit OAuth consent** with the narrowest possible scopes and a clear “what we will read” preview before any data leaves the device or Google’s servers.

Recommended sources (priority order):

1. **Google Takeout** (preferred for bulk historical memory)
   - User initiates Takeout for selected products (Chrome, My Activity, YouTube, Maps Timeline, Assistant, etc.).
   - Local importer processes the downloaded archive only.
   - No continuous Google API polling required for the first version.

2. **Google My Activity** (via Takeout or limited Activity API if approved)
   - Search, YouTube, Assistant, Maps, etc. activity.

3. **Chrome Sync / History** (already partially covered via local SQLite + #70).

4. **Android device usage** (future)
   - Only via user-exported Digital Wellbeing / usage access reports or Google Takeout.
   - No silent Accessibility Service that reads everything.

5. **Google Home / Nest / Assistant device history** — only via Takeout or official export; never direct device polling without separate high-friction consent.

6. **Gmail / Calendar / Drive** — **out of scope for v1** of this usage-memory track (too sensitive; separate future consent packages if ever needed).

## Pipeline stages (all local-first where possible)

```
User opt-in per source
        ↓
Preview + sample (first 20–50 events)
        ↓
Explicit “Import & keep” confirmation
        ↓
Normalize → redaction rules → SHA-256 provenance
        ↓
Write into canonical Memory store (#25)
        ↓
Optional: local embedding / summarization (no remote model by default)
        ↓
Exportable training corpus (JSONL / ShareGPT / custom format)
        ↓
User-triggered local fine-tune or RAG index build
```

## Training / personal AI use cases (explicit)

The resulting memory corpus is intended for:

1. **Personal RAG / long-term memory** for the user’s own agents (Mneme-style or Laya memory).
2. **Preference / style fine-tuning** of a local open model (LoRA / QLoRA on the user’s own hardware or approved Compute OS jobs).
3. **Agent personality & workflow memory** — “how I usually work”, recurring projects, preferred tools, language mix (RU/EN/LV).
4. **Evaluation set** for measuring how well the personal AI matches the user’s real history.

**Not** intended for:
- Training a public model.
- Sharing raw data with third parties.
- Automatic continuous fine-tuning without human review of the dataset.

## Safety & consent invariants (non-negotiable)

- Every source starts **off**.
- Visible status indicator whenever any capture or import is active.
- One-click “delete all imported data from source X”.
- Default retention: user-configurable; recommend 90 days rolling + permanent archive only on explicit request.
- Redaction by default for URLs containing tokens, private IPs, or high-entropy strings.
- No data leaves the local machine except:
  - Explicit user-triggered export of the training corpus.
  - Explicitly approved Compute OS training jobs (with budget + evidence ledger).
- Training jobs themselves are fail-closed until the user reviews the exact dataset slice and confirms.

## Implementation order (recommended)

**Phase 0 – Spec & dry-run (this PR)**  
Document + acceptance criteria only.

**Phase 1 – PC local sources**  
- Finish / harden #70 Chrome history + media picker.  
- Add optional foreground-app usage logger (opt-in, visible).  
- Manual import of ChatGPT/Claude/Gemini exports.

**Phase 2 – Google Takeout importer**  
- Robust local parser for common Takeout archives.  
- Preview UI + selective product import.  
- Mapping into the same Memory schema used by #25.

**Phase 3 – Training corpus exporter + local fine-tune recipe**  
- Export filtered JSONL / ShareGPT.  
- Documented LoRA recipe that runs only on user-approved hardware / Compute OS job.

**Phase 4 – Continuous signals (optional)**  
Only after Phases 1–3 are stable and the user has exercised delete/preview controls. Ties into #66.

## Acceptance criteria for this specification PR

- [ ] Document exists and is linked from the main consolidation / #71-style hub.
- [ ] Explicit list of allowed vs prohibited data sources.
- [ ] Clear ownership: Memory #25 remains the store; Laya remains the capture surface; this track only defines the usage-memory → personal-AI path.
- [ ] No claim of implemented importers or training runs.
- [ ] Cross-links to #32, #66, #70, #72, #25, #38.

## Out of scope / future separate PRs

- Any Gmail / Drive / Calendar continuous sync.
- Android Accessibility Service that reads other apps.
- Real-time Google API polling without Takeout.
- Automatic upload of training data to any third-party service.
- Public model training or data contribution.

---

*This document is intentionally conservative. The goal is a personal AI that knows the user because the user chose to teach it, not because the system watched in the background.*
