# Laya Selected Tab Music History (Chrome MV3)

## What it does

- Captures audio from **only the active tab** after the user clicks **Start this tab**.
- Routes the captured stream back to the speakers through Web Audio so tab playback remains audible.
- Sends bounded 12-second samples to the explicitly configured Laya loopback server.
- Uses local FFmpeg + Chromaprint `fpcalc` when installed. AcoustID lookup is disabled unless `LAYA_ACOUSTID_API_KEY` is explicitly configured; only the fingerprint and duration are sent to AcoustID, never the raw sample.
- Saves song metadata, source page identity, confidence/status and fingerprint in the existing Laya EventStore. Raw audio is temporary and is not stored.

## Install

1. Start Laya Desk on `127.0.0.1:8765`.
2. Copy the one-time pairing token printed by Laya Desk.
3. In Chrome, open `chrome://extensions`, enable Developer mode, select **Load unpacked**, and choose this folder.
4. Paste the token in the extension popup and select **Save settings**.
5. Open a YouTube/TikTok page, click the extension, then **Start this tab**. Use **Stop** to release capture.

## Local recognition

Install FFmpeg and Chromaprint's `fpcalc` locally and make both executables available on PATH. Without them, the extension still records a local history event for the selected tab, marked `IDENTIFICATION_UNAVAILABLE`; it does not invent a title or artist.

To enable AcoustID fingerprint lookup, set `LAYA_ACOUSTID_API_KEY` for the Laya process. This makes an outbound request containing the Chromaprint fingerprint and duration only. There is no paid fallback and no remote lookup when the variable is absent.

## Permissions and limits

The extension uses only `activeTab`, `tabCapture`, `offscreen`, and `storage`, with a loopback host permission for Laya. It does not request `history`, `cookies`, broad site access, or microphone permission. Capture is visible, tab-scoped, user-started, and stopped by an explicit control. The local pairing token grants write access to this Laya music-history endpoint; keep it private and restart Laya to rotate a generated token.
