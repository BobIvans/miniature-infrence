# Russian Music & Voice-to-Rhyme Workbench

**Status:** PROPOSED / SPECIFICATION ONLY  
**Capability family:** MUS-001..MUS-025 (provisional until cross-repository ID collision scan)  
**Product:** Private-first Russian-language recording, transcription, lyric memory and music workflow assistant.

## 1. User outcome

Record a spontaneous Russian rhyme, rap verse, melody idea or voice memo live on PC/phone. Preserve the original audio, transcribe it, segment it into lines/bars, find and suggest rhymes without overwriting the user's words, link the recording to the lyric version and make the material searchable later.

The system should also help the user learn and operate in the Russian-language music and creator ecosystem: production workflows, collaboration, distribution, rights, release planning and evidence-based industry research. It must not impersonate an artist, fabricate credentials, copy lyrics or produce deceptive endorsements.

## 2. First vertical slice

1. **Record:** explicit start/stop, push-to-record, visible recording indicator, input-device selector, pause and delete.
2. **Preserve:** save the original audio unchanged with timestamp, sample rate, duration, source device and local content hash.
3. **Transcribe:** streaming or chunked Russian ASR with timestamps and confidence; allow manual correction.
4. **Dual text:** preserve a verbatim transcript and a separate corrected/structured lyric draft. Never silently normalize slang, profanity, grammar or unusual wording.
5. **Segment:** propose line, breath, bar and section boundaries; user can correct them.
6. **Analyse:** syllable count, stress candidates, end rhyme, internal rhyme, multisyllabic rhyme, assonance/consonance and repetition.
7. **Recall:** search prior recordings and lyric versions by phrase, sound, topic, date, rhythm or project.
8. **Improve:** offer alternative rhymes and flow variants that preserve intended meaning and the user's own voice; save suggestions separately from original text.
9. **Export:** copy lyrics, audio, transcript with timestamps, and a compact session archive.
10. **Verify:** compare recognition and analysis output with user corrections; record confidence and avoid presenting uncertain stress as fact.

Do not wait for MI300X qualification to build this vertical slice. A local recording UI + CPU/available-device ASR + private local archive can prove the workflow. GPU acceleration can be added later if measured latency or throughput needs it.

## 3. Provisional function list

| ID | Function |
|---|---|
| MUS-001 | Start/stop/pause a consent-based live voice recording |
| MUS-002 | Detect microphone/input device and show recording status |
| MUS-003 | Stream or chunk Russian speech recognition |
| MUS-004 | Preserve original audio and a cryptographic content hash |
| MUS-005 | Produce word/segment timestamps and confidence |
| MUS-006 | Preserve verbatim transcript separately from edited lyrics |
| MUS-007 | Correct transcription using a user-maintained Russian vocabulary |
| MUS-008 | Segment lyrics into lines, bars, breaths and sections |
| MUS-009 | Estimate syllable count and syllabification |
| MUS-010 | Estimate Russian lexical stress with uncertainty and manual overrides |
| MUS-011 | Detect end rhymes and rhyme families phonetically |
| MUS-012 | Detect internal, multisyllabic and slant rhymes |
| MUS-013 | Search the user's private rhyme/phrase bank |
| MUS-014 | Suggest original rhymes conditioned on meaning, stress and syllable count |
| MUS-015 | Analyse flow and syllable placement against an imported beat |
| MUS-016 | Estimate BPM and beat/bar alignment where an audio beat is supplied |
| MUS-017 | Maintain takes, drafts and version history |
| MUS-018 | Compare lyric revisions and explain changed words/rhyme/flow |
| MUS-019 | Search the user's recordings by phrase, theme, phonetics and date |
| MUS-020 | Organize song structure: intro, verse, hook, bridge and outro |
| MUS-021 | Export lyrics, timestamps, subtitles and session metadata |
| MUS-022 | Track authorship, co-writers, samples, beat licences and usage permissions |
| MUS-023 | Research Russian-language music workflows, distributors and release requirements from permitted sources |
| MUS-024 | Prepare release metadata, content calendar and promotional asset briefs |
| MUS-025 | Track release experiments and campaign results without fake streams, reviews or engagement |

## 4. Architecture and ownership

- Capture, recording UI and audio archive are a bounded module in the product/UI layer.
- ASR and audio analysis are inference workers behind explicit interfaces; keep transcription separate from creative generation.
- Studious Pancake remains the canonical code/repository intelligence owner. Do not copy its RepoIntel graph.
- miniature-infrence remains the task/worker/inference control-plane owner. Music tasks should be submitted through its existing worker/task contracts once the relevant runtime is implemented.
- Use the existing memory/context store for cross-project retrieval where suitable; do not make a competing memory service.
- Store audio in private object/file storage; structured metadata and versions in the existing selected database; embeddings are an optional index, not the source of truth.

## 5. Russian-language details

Russian rhyme matching must use pronunciation-aware phonetic representations rather than string endings alone. It should account for stress, reduction of unstressed vowels, soft/hard consonants, voicing assimilation, ё/е ambiguity, inflection and colloquial pronunciation. Syllable counts and lexical stress can be ambiguous, especially in slang, names, loanwords and invented words; all inferred values need confidence and user correction.

Preserve slang, non-standard grammar, code-switching, profanity and intentional wordplay. Never “clean up” a bar without keeping the verbatim version.

Do not scrape or copy copyrighted lyrics into a training or suggestion corpus without a suitable legal basis. The user's own recordings and user-supplied/licensed material can form a private personal corpus. Public music-industry research must respect platform terms and copyright.

## 6. Proposed data model

Each recording session links:
- session ID, project/song ID, local creation time and timezone;
- original audio path/object ID, SHA-256, duration, codec and sample rate;
- transcript segments with start/end time, verbatim text, language and ASR confidence;
- corrected text as a separate version, editor and timestamp;
- line/bar/section boundaries and their origin (ASR guess, model suggestion or user-confirmed);
- syllables, stress hypotheses, phonetic rhyme keys and confidence;
- beat/audio reference, estimated BPM, alignment offset and uncertainty;
- generated suggestions linked to their source prompt and model/version;
- ownership/licence notes and permission status;
- deletion/retention policy and export references.

No private recording or lyric archive should be committed to public GitHub. Default to local/private storage; cloud processing requires an explicit provider and privacy choice.

## 7. Acceptance tests for the first slice

- 10-minute Russian recording is saved without truncation and its hash verifies.
- Transcription keeps the original audio and source timestamps.
- Verbatim and corrected transcripts remain separately recoverable.
- User correction persists and becomes a custom vocabulary hint for later sessions.
- Line segmentation and rhyme suggestions never mutate source lyrics.
- Stress/syllable analysis exposes uncertainty and accepts manual override.
- Search retrieves a known phrase from prior sessions with source timestamp.
- Restart/recovery restores an interrupted session as incomplete, not silently complete.
- Delete operation removes the selected recording and derived data according to the configured retention policy.
- Tests use synthetic/sample audio or user-authorized recordings; no personal recording is uploaded to an external provider by default.

## 8. Suggested build order

1. Recording UI + local audio archive + transcript editor.
2. Russian ASR adapter + timestamped transcript.
3. Verbatim/corrected versioning and phrase search.
4. Syllable/stress/rhyme analysis with confidence.
5. Beat/BPM and flow alignment.
6. Music-industry research and release/creator operations.
7. Optional cloud model, GPU inference and DAW integrations after measured need.

The first useful success metric is **time from spontaneous idea to searchable, corrected lyric**, not raw token throughput.
