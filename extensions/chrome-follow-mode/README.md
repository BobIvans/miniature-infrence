# Miniature Audio Follow Mode — Chrome extension MVP

## Load in Chrome

1. Open `chrome://extensions`.
2. Enable **Developer mode**.
3. Choose **Load unpacked**.
4. Select this directory: `extensions/chrome-follow-mode`.
5. Open a page with text you are authorized to read and click the Miniature extension toolbar icon.
6. In the side panel, click **Захватить видимый текст**. The extension captures a visible semantic article, the main region, or the user's explicit text selection.
7. Click **Читать**. Miniature's own speech synthesis reads the captured text and scrolls the source page to matching sentence fragments where possible.
8. Click **Включить голосовое управление** to opt into browser speech recognition. Commands include `пауза`, `продолжай`, `стоп`. Other recognized speech is appended to the editable transcript.

## What this MVP does

- Uses Manifest V3 with only `activeTab`, `scripting`, `sidePanel` and `storage` permissions.
- No permanent host permissions, background page capture, cookies, account APIs or remote network calls.
- User action is required to open the panel and explicitly capture visible text.
- The extension reads the selected/visible text aloud using browser `speechSynthesis`.
- Sentence-level follow/scroll uses a best-effort match against the rendered source DOM.
- Word progress is highlighted in the side panel using speech synthesis boundary events when the browser emits them.
- Microphone recognition starts only after the user presses the start control; an active red status remains visible.
- Nothing is automatically submitted to ChatGPT or any other app.

## Critical limitation

This first extension reads the captured text with **Miniature's own TTS**. It does not intercept ChatGPT's native Read Aloud stream, does not know the native player's exact timestamp and cannot promise to pause/resume ChatGPT's internal player. That requires an independently evaluated, user-initiated tab-audio bridge and remains a later PR.

Browser SpeechRecognition availability and privacy behaviour depend on Chrome and its speech service. Audio may be processed by the browser's provider; it is not guaranteed local-only. Use headphones to avoid the reader being picked up by the microphone.

## Tests

From this directory:

```powershell
npm test
```

The tests cover deterministic text splitting, Unicode word boundaries and Russian/English voice command parsing. Browser end-to-end testing still requires loading the extension in a supported Chrome build and manually testing the capture, TTS, scroll and microphone permission flows.
