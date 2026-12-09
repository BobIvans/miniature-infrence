# Chrome Audio Follow Mode — functional MVP

**Status:** Implemented in branch; pending local browser verification.  
**Surface:** Chrome Manifest V3 side panel.  
**Permissions:** `activeTab`, `scripting`, `sidePanel` only. No permanent host permissions.

## User workflow

1. Install the unpacked extension from `extensions/chrome-follow-mode`.
2. Click the extension toolbar icon. The action opens the side panel and grants temporary active-tab access for the current page.
3. Press **Захватить видимый текст**. The extension takes the current text selection, the last visible semantic article, or the main page region. Captured text remains editable in the side panel.
4. Press **Читать**. Browser TTS reads the text sentence by sentence. TTS boundary events highlight the current word in the side panel; the source page is scrolled/highlighted on a best-effort match of each spoken sentence.
5. Press **Включить голосовое управление** to grant microphone access and enable live browser speech recognition. Choose Russian or English.
6. Final recognized speech is appended to a separate editable transcript; interim speech appears in the status line.
7. Voice commands:
   - `пауза` / `pause`
   - `продолжай` / `resume`
   - `стоп` / `stop`
   - `начни запись` / `start recording`
   - `пауза записи` / `pause recording`
   - `продолжи запись` / `resume recording`
   - `останови запись` / `stop recording`
   - `выключи микрофон` / `stop microphone`
8. An explicit recording session uses `MediaRecorder`. After stopping, the panel offers a local preview and a user-clicked download link. The extension does not upload the recording.

## Implemented behaviour

- One toolbar user gesture opens the side panel; page access is limited to the active tab.
- User click is required to capture page text and start microphone recognition/recording.
- Miniature's own speech synthesis is controlled through pause/resume/cancel.
- Speech boundaries drive a current-word marker; sentence changes attempt to scroll the source page.
- Live transcription shows provisional interim recognition separately from finalized editable text.
- The recording indicator remains visible while MediaRecorder is active.
- Closing the panel discards any audio that has not been explicitly saved.
- The transcript is copied only after the user clicks the copy action.
- No automatic ChatGPT composer insertion or message submission.

## Important limits

- This reads the captured text using **Miniature's own TTS**. It does not intercept ChatGPT's native Read Aloud stream, query its internal playback timestamp, or invoke its undocumented pause/seek controls.
- DOM matching is best effort. If the current phrase crosses multiple DOM text nodes, is hidden/virtualized, or the page changes, auto-scroll may not find it. Reading continues in the side panel.
- Word-boundary events depend on the selected browser TTS voice. Some voices emit sentence-level or incomplete boundaries.
- Browser SpeechRecognition availability and processing vary by browser, language and provider. It may send speech data to the browser's speech service; this is not guaranteed local-only. The page labels this before starting.
- Microphone recording remains in the side-panel's memory until manually saved. Closing the panel before saving discards it.
- This is not a continuous screen recorder. It captures selected/current page text only after user action.
- Browser end-to-end testing and permission prompts must be verified manually in supported Chrome versions.

## Test

```powershell
cd extensions/chrome-follow-mode
npm test
```

Unit tests cover sentence splitting, Unicode word boundaries, voice commands and manifest permission restrictions. They do not prove Chrome runtime behaviour.

## Next improvement

A separate experiment may investigate a user-initiated `chrome.tabCapture` adapter for ChatGPT Read Aloud. It must route captured audio back to speakers, align a streaming ASR transcript to visible text, expose confidence/drift and stop safely. Until that is proven, do not claim native ChatGPT playback synchronization or player control.
