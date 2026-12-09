# ChatGPT Read-Along, Transcript and Hands-Free Audio Companion

**Date:** 2026-12-09  
**Status:** PRODUCT / TECHNICAL SPECIFICATION; not implemented.  
**Target:** Chrome/Chromium extension + Miniature web app/side panel.  
**Purpose:** Let a user follow spoken text visually, jump to the currently spoken passage, pause/resume where supported, record their own voice and stream transcription into a draft for ChatGPT or another selected model.

## 1. User experience

### Desired interaction

1. The user opens a ChatGPT conversation and chooses Read Aloud, or starts Miniature's own reader.
2. Miniature follows the visible assistant message.
3. The viewport scrolls to the sentence currently being spoken.
4. The current sentence/word is highlighted; previous text remains readable.
5. The user can speak commands such as:
   - "Miniature, пауза"
   - "Miniature, продолжай"
   - "Miniature, запомни этот момент"
   - "Miniature, начни запись"
   - "Miniature, останови запись"
   - "Miniature, покажи расшифровку"
   - "Miniature, подготовь это для ChatGPT"
6. The user's microphone is transcribed incrementally into a visible editable draft.
7. The user can inspect/correct the transcript before sending it to ChatGPT. Automatic submission is off by default.

### Hands-free, not hidden

The user should not need to click a new set of buttons for every action after configuring the session. However:
- First-time installation and permissions require an explicit user gesture.
- A capture session must be visibly active with an unmistakable indicator.
- Voice activation and hotkeys are available only after the user deliberately enables the session.
- A persistent stop/pause affordance and an emergency stop hotkey must remain available.
- No continuous recording while the feature is not active; no background capture of unrelated tabs.

## 2. Important platform boundary

Chrome's `chrome.tabCapture` can access the current tab's audio/video MediaStream, but the API requires the user to invoke the extension (for example, its action button) before capture begins. Capturing a tab can stop its audio from playing through the normal output; the extension must route the captured stream through an AudioContext to let the user continue hearing it. See:
- https://developer.chrome.com/docs/extensions/reference/api/tabCapture
- https://developer.chrome.com/docs/extensions/how-to/web-platform/screen-capture

This means the extension cannot silently start capturing ChatGPT audio merely because the user clicked ChatGPT's own Read Aloud control. Proposed workflow: one explicit Miniature "Enable follow mode" gesture for the current tab, then automatic audio-activity detection and voice commands for the remainder of that authorized session.

The extension may inspect the visible, rendered message text using the granted tab access and approved DOM content. It must not call undocumented ChatGPT endpoints, extract cookies, access hidden account data or rely on brittle private selectors. If the current page structure changes or text cannot be mapped confidently, show "follow alignment unavailable" and keep the transcript without pretending the scroll location is exact.

## 3. Two playback adapters

### A. Miniature-native reader — reliable full control (MVP)

Miniature owns the text-to-speech playback and receives timing metadata from the TTS engine.

Required:
- Sentence and word timing events.
- Exact scroll-to-anchor and highlight.
- Pause/resume, seek, speed, replay sentence and bookmark.
- Persist last position and continue later.
- Voice commands control the Miniature-owned media element.
- Captions and transcript remain linked to source text.

This is the path where precise synchronisation can be guaranteed and tested.

### B. ChatGPT Read Aloud bridge — best effort

The extension obtains the tab audio stream after user invocation, runs streaming speech recognition and aligns the partial transcript to the visible assistant text.

Proposed alignment:
1. Extract visible text blocks with stable local IDs and normalized text.
2. Capture audio chunks and a monotonic timestamp.
3. Produce partial/final ASR segments with timestamps.
4. Match ASR phrases to a sliding window over the visible message using token/phonetic matching.
5. Maintain confidence and alignment drift.
6. Scroll/highlight only when confidence exceeds a configured threshold.
7. Re-sync after pause, page scroll, message changes or dropped audio chunks.

Important limitations:
- Capturing output audio does not automatically expose ChatGPT's player timestamp or word-boundary events.
- A transcript-to-text aligner can be approximate, especially with numbers, code, acronyms, Russian/English switching or TTS pronunciation.
- The extension cannot promise to pause ChatGPT's own Read Aloud unless that player exposes a supported control or the browser's media-key route works for that session.
- Muting or disabling the extension's captured audio track is not equivalent to pausing the source player.
- For reliable pause/resume and exact seek, the user should use Miniature-native playback, or the native ChatGPT control when available.

The OpenAI Help Center describes Voice as spoken responses alongside text, and Live Dictation as incremental speech-to-text. It does not document a public browser API that gives third-party extensions exact Read Aloud word timestamps or player-control methods. A ChatGPT community support response in September 2026 said pause/resume, seeking and text highlighting feedback would be passed along, with no timeline. See:
- https://help.openai.com/en/articles/20001274-chatgpt-voice
- https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- https://community.openai.com/t/feature-request-pause-resume-for-read-aloud-in-chatgpt-desktop-app/1110828/6

## 4. Microphone and live transcription

- Request microphone permission only after a clear user action.
- Record only the selected session and show microphone status continuously.
- Use browser-supported media capture and chunked streaming to a selected ASR provider or local model.
- Apply echo cancellation/noise suppression where available; headphones are recommended when capturing both tab playback and microphone audio.
- Separate speaker channels when possible: ChatGPT/tab audio vs user's microphone.
- Display partial transcript, final transcript, timestamps and language detection confidence.
- Permit correction, discard, export, copy and "insert into ChatGPT composer" only through an explicitly enabled adapter.
- Never auto-send a transcript or issue commands inferred from third-party audio without explicit user confirmation.
- Do not record other people without appropriate notice/consent.

ChatGPT already has Live Dictation that streams the user's speech into text as they talk. It rolled out globally to ChatGPT plans on web, iOS, Android and desktop in the November 18, 2026 release note, and the same note says the former 10-minute limit was removed. Miniature's differentiation is source-linked transcript memory, alignment to the spoken answer, bookmarks, cross-provider capture and task handoff—not claiming to replace native dictation. Source: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## 5. Suggested architecture

- `FollowSessionController`: lifecycle, source type, permissions, current state and stop.
- `TabAudioAdapter`: user-initiated `chrome.tabCapture`, audio routing and bounded chunking.
- `VisibleTextAdapter`: visible message blocks and stable anchors only.
- `MiniatureTTSAdapter`: first-party TTS with word/segment timing metadata.
- `TranscriptStream`: VAD, ASR chunks, partial/final text, language and speaker labels.
- `AlignmentEngine`: match spoken transcript to visible text and estimate confidence/drift.
- `ViewportFollower`: scroll/highlight, pause follow when user manually scrolls, resume on command.
- `VoiceCommandRouter`: bounded local command vocabulary; commands cannot bypass normal authorization.
- `ComposerDraftAdapter`: prepare/edit text; never submit automatically.
- `ConsentAndPrivacyGuard`: visible recording status, active source, retention, delete and export.
- `UsageRecorder`: provider usage fields from actual reports; no new parallel token ledger.

## 6. Event contract

Minimum normalized events:
- `FOLLOW_SESSION_ENABLED`
- `PLAYBACK_ACTIVITY_STARTED`
- `AUDIO_CHUNK_CAPTURED`
- `TRANSCRIPT_PARTIAL`
- `TRANSCRIPT_FINAL`
- `TEXT_ALIGNMENT_UPDATED`
- `VIEWPORT_ANCHOR_CHANGED`
- `FOLLOW_PAUSED`
- `FOLLOW_RESUMED`
- `MICROPHONE_CAPTURE_STARTED`
- `MICROPHONE_CAPTURE_STOPPED`
- `COMPOSER_DRAFT_PREPARED`
- `USER_CONFIRMED_SEND`
- `FOLLOW_SESSION_STOPPED`

Each event records session ID, monotonic timestamp, source ID, permission snapshot and provenance. Do not store raw audio by default after transcription unless the user chooses to retain it.

## 7. Incremental implementation sequence

1. Prototype Miniature-native reader with exact text/word timing and scroll/highlight.
2. Add voice commands and persistent position for the native reader.
3. Add microphone capture and live partial transcription with editable draft.
4. Build Chrome MV3 extension shell and one-time per-session explicit tab-capture activation.
5. Prove tab audio can be routed to headphones/speakers without loss or echo.
6. Build visible-text extraction and robust phrase alignment on synthetic pages and user-owned pages.
7. Add ChatGPT visible-page adapter behind a feature flag; never depend on private APIs.
8. Add best-effort ChatGPT audio bridge; fail closed on low alignment confidence.
9. Add regression tests for SPA navigation, page refresh, scrolling, code blocks, long answers, multilingual speech, tab switching and permissions.
10. Only publish a compatibility claim after tests on supported Chrome versions and ChatGPT UI variants.

## 8. Acceptance criteria

- Native Miniature TTS: current sentence and word highlight match the actual playback timing; pause/resume/seek do not lose position.
- Scroll follows only when the user has enabled follow mode; manual scrolling temporarily suspends auto-follow.
- Browser capture starts only after explicit extension invocation and required permissions.
- Original tab audio remains audible while being captured.
- Microphone status is visible; stopping ends all capture tracks.
- Voice commands do not execute external actions without their independent approval.
- Partial transcripts are visibly marked as provisional; final text can be edited before insertion.
- Low-confidence alignment does not force the viewport to the wrong paragraph.
- No cookie extraction, undocumented endpoints, hidden recording or silent auto-send.
- Tests verify the ChatGPT bridge separately from Miniature-native playback; failure of the bridge does not break the core reader.

## 9. Related product metrics

- Median and p95 alignment lag.
- Word/segment alignment precision and recall.
- Scroll jump errors and manual correction rate.
- Transcription latency and word error rate by language.
- Echo/crosstalk rate.
- User stop/consent reversals.
- Minutes of useful follow-along per session.
- Token/audio cost per saved, corrected and reused transcript.
