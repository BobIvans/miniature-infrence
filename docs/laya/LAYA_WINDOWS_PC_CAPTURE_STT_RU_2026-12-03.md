# Laya Windows PC Capture + Local STT

**Status:** Draft implementation work package, stacked on Laya Desk PR #32. It is not yet hardware-tested on the user's PC.

## What this adds

- `src/inference_factory/laya/stt_server.py`: local OpenAI-compatible faster-whisper endpoint on loopback port 8001.
- `src/inference_factory/laya/pc_capture.py`: explicit one-shot Windows capture from either the default microphone or default WASAPI system-output loopback; sends WAV bytes to Laya Desk and saves only the returned transcript.
- `tools/laya_desk/start-laya-stack.ps1`: starts local STT, waits for its health endpoint, then starts the existing Laya Desk.
- The existing `/api/voice/transcribe` adapter now chooses a matching filename extension from the uploaded audio MIME type, so WAV recordings are passed to Whisper as WAV rather than mislabeled WebM.

This closes the missing configuration path in PR #32: its browser recorder and media importer only transcribe when a compatible local STT endpoint is already configured. The new stack provides that endpoint.

## Windows 11 setup

From the Miniature Inference repository root in PowerShell:

```powershell
$PY = ".venv\Scripts\python.exe"
& $PY -m pip install faster-whisper PyAudioWPatch
```

The first model start downloads the selected Whisper model weights. Default is `base`, CPU, `int8`; it is a local inference path, but initial download requires internet and CPU transcription may take longer than real time. No paid API key is used. Model storage is under `.cache/laya-whisper`.

Start the combined local stack:

```powershell
.\tools\laya_desk\start-laya-stack.ps1
```

Laya Desk opens at `http://127.0.0.1:8765/`. The STT server is at `http://127.0.0.1:8001/` and exposes only `/health` and `/v1/audio/transcriptions` on loopback.

## Capture a PC recording and transcribe it automatically

Open a second PowerShell window in the same repository.

Capture your spoken voice:

```powershell
& .\.venv\Scripts\python.exe -m inference_factory.laya.pc_capture --source microphone --duration 45
```

Capture audio playing through the default Windows output device (for example, speech played by the ChatGPT desktop app):

```powershell
& .\.venv\Scripts\python.exe -m inference_factory.laya.pc_capture --source system --duration 45
```

The helper shows the selected source and requires typing `RECORD` before each clip. It records up to the requested duration; Ctrl+C stops early and still finalizes the clip. After capture it posts the WAV to local Laya, which calls the local Whisper endpoint, stores a source-hashed transcript artifact, prints the transcript, and saves a text copy under `artifacts/laya-desk/transcripts/`. Raw audio is held in memory by the capture helper and is not written to a persistent recording file. The STT service uses a temporary file for decoding and deletes it in a `finally` block.

## Important scope limits

- `--source microphone` captures the selected/default microphone input.
- `--source system` captures the full mix routed to the default Windows output device. It is not isolated to the ChatGPT process and can include other application audio/notifications.
- This does not read ChatGPT Desktop's private internal recording store or automatically import an already-finished ChatGPT recording. Existing recordings must be exported/downloaded through an official user-controlled path and then imported with the existing Laya media importer.
- The capture helper is visible and one-shot. It is not a hidden background recorder, keylogger, screen recorder, or 24/7 service.
- Use only for your own speech or sessions where all participants have been appropriately notified and consented.
- No microphone/system capture begins until the user types `RECORD`.
- No upload leaves the machine: the helper posts only to `127.0.0.1:8765`, and Laya calls only the configured loopback STT endpoint.
- No worker, GPU provisioning, Git push, PR merge, wallet, flashloan, payment, or external post is started.

## Validation required before merge

- Install on a clean Windows 11 / Python 3.13 environment.
- Verify PyAudioWPatch device enumeration and both capture sources on the target laptop.
- Verify faster-whisper model download, CPU int8 memory use, transcription latency and quality.
- Test 20 MiB rejection, malformed multipart requests, invalid host/path, unsupported file suffixes, temp-file cleanup and empty recordings.
- Run the focused Laya tests and new capture/STT tests.
- Attach exact SHA, test output, local capture sample metadata (not raw private audio), and security review.
- Keep this PR Draft until those checks pass.

## References

- Microsoft WASAPI loopback capture: https://learn.microsoft.com/en-us/windows/win32/coreaudio/loopback-recording
- PyAudioWPatch WASAPI loopback and Python wheel support: https://github.com/s0d3s/PyAudioWPatch
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
