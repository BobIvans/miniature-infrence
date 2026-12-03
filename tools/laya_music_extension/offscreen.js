let active = false;
let stream = null;
let audioContext = null;
let audioSource = null;
let currentRecorder = null;
let currentStopTimer = null;
let session = null;
let captureLoopPromise = null;

async function report(message, isActive = active) {
  await chrome.storage.local.set({
    musicCaptureActive: isActive,
    musicCaptureMessage: message
  });
  chrome.runtime.sendMessage({target: "popup", type: "status", message, active: isActive}).catch(() => {});
}

function recorderType() {
  const preferred = "audio/webm;codecs=opus";
  return MediaRecorder.isTypeSupported(preferred) ? preferred : "";
}

async function uploadSample(blob, clipIndex) {
  const headers = {
    "Content-Type": blob.type || "audio/webm",
    "X-Laya-Capture-Token": session.captureToken,
    "X-Laya-Source-Url": encodeURIComponent(session.sourceUrl),
    "X-Laya-Source-Title": encodeURIComponent(session.sourceTitle),
    "X-Laya-Session-ID": session.sessionId,
    "X-Laya-Clip-Index": String(clipIndex)
  };
  const response = await fetch(session.serverUrl + "/api/music/identify", {
    method: "POST",
    headers,
    body: blob,
    cache: "no-store",
    credentials: "omit",
    redirect: "error"
  });
  const result = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(result.error || ("Local Laya HTTP " + response.status));
  const label = result.track_title
    ? result.track_title + (result.artist ? " — " + result.artist : "")
    : "Unidentified sample (" + result.recognition_status + ")";
  await report("Saved locally: " + label, true);
}

async function recordOneClip() {
  if (!active || !stream) return;
  const type = recorderType();
  const recorder = new MediaRecorder(stream, type ? {mimeType: type} : undefined);
  currentRecorder = recorder;
  const chunks = [];
  let stoppedResolve;
  const stopped = new Promise((resolve) => { stoppedResolve = resolve; });
  recorder.addEventListener("dataavailable", (event) => {
    if (event.data && event.data.size) chunks.push(event.data);
  });
  recorder.addEventListener("stop", stoppedResolve, {once: true});
  recorder.start();
  currentStopTimer = setTimeout(() => {
    if (recorder.state === "recording") recorder.stop();
  }, 12000);
  await stopped;
  if (currentStopTimer) clearTimeout(currentStopTimer);
  currentStopTimer = null;
  currentRecorder = null;
  if (!active) return;
  const blob = new Blob(chunks, {type: recorder.mimeType || "audio/webm"});
  if (blob.size > 0) {
    const index = session.clipIndex++;
    try {
      await uploadSample(blob, index);
    } catch (error) {
      await report("Local save/recognition error: " + error.message, true);
    }
  }
}

async function runCaptureLoop() {
  while (active) {
    await recordOneClip();
  }
}

async function startCapture(message) {
  if (active) throw new Error("Capture is already active.");
  if (!message.streamId || !message.captureToken || !message.serverUrl) {
    throw new Error("Missing capture stream or local pairing settings.");
  }
  session = {
    serverUrl: message.serverUrl,
    captureToken: message.captureToken,
    sourceUrl: message.sourceUrl,
    sourceTitle: message.sourceTitle || "",
    sessionId: message.sessionId,
    clipIndex: 0
  };
  stream = await navigator.mediaDevices.getUserMedia({
    audio: {
      mandatory: {
        chromeMediaSource: "tab",
        chromeMediaSourceId: message.streamId
      }
    },
    video: false
  });
  audioContext = new AudioContext();
  audioSource = audioContext.createMediaStreamSource(stream);
  audioSource.connect(audioContext.destination);
  await audioContext.resume();
  active = true;
  await report("Selected-tab audio capture active. Playback is routed back to the speakers.", true);
  captureLoopPromise = runCaptureLoop().catch(async (error) => {
    await report("Capture stopped after error: " + error.message, false);
    await cleanup();
  });
}

async function cleanup() {
  active = false;
  if (currentStopTimer) clearTimeout(currentStopTimer);
  currentStopTimer = null;
  if (currentRecorder?.state === "recording") {
    try { currentRecorder.stop(); } catch (_) {}
  }
  currentRecorder = null;
  if (audioSource) {
    try { audioSource.disconnect(); } catch (_) {}
  }
  audioSource = null;
  if (stream) stream.getTracks().forEach((track) => track.stop());
  stream = null;
  if (audioContext) {
    try { await audioContext.close(); } catch (_) {}
  }
  audioContext = null;
  session = null;
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message?.target !== "offscreen") return false;
  if (message.type === "start") {
    startCapture(message).then(
      () => sendResponse({ok: true}),
      (error) => {
        cleanup().finally(() => sendResponse({ok: false, error: error.message}));
      }
    );
    return true;
  }
  if (message.type === "stop") {
    cleanup().then(() => {
      report("Capture stopped and the selected-tab stream released.", false)
        .finally(() => sendResponse({ok: true}));
    });
    return true;
  }
  return false;
});
