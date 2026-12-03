const $ = (id) => document.getElementById(id);
const DEFAULT_SERVER = "http://127.0.0.1:8765";

function setStatus(message) {
  $("status").textContent = message;
}

function normalizeServer(value) {
  const parsed = new URL(value);
  if (parsed.protocol !== "http:" ||
      !["127.0.0.1", "localhost"].includes(parsed.hostname) ||
      parsed.username || parsed.password || parsed.search || parsed.hash) {
    throw new Error("Server must be a plain HTTP loopback URL");
  }
  return parsed.origin;
}

async function settings() {
  const saved = await chrome.storage.local.get(["serverUrl", "captureToken"]);
  $("server").value = saved.serverUrl || DEFAULT_SERVER;
  $("token").value = saved.captureToken || "";
  const state = await chrome.storage.local.get(["musicCaptureActive", "musicCaptureMessage"]);
  $("stop").disabled = !state.musicCaptureActive;
  $("start").disabled = !!state.musicCaptureActive;
  if (state.musicCaptureMessage) setStatus(state.musicCaptureMessage);
}

$("save").addEventListener("click", async () => {
  try {
    const serverUrl = normalizeServer($("server").value.trim());
    const captureToken = $("token").value.trim();
    if (captureToken.length < 24 || captureToken.length > 200) {
      throw new Error("Paste the local pairing token printed by Laya Desk");
    }
    await chrome.storage.local.set({serverUrl, captureToken});
    setStatus("Settings saved locally in this Chrome profile.");
  } catch (error) {
    setStatus(error.message);
  }
});

$("start").addEventListener("click", async () => {
  try {
    const serverUrl = normalizeServer($("server").value.trim());
    const captureToken = $("token").value.trim();
    if (captureToken.length < 24) throw new Error("Pair this extension with the Laya token first.");
    const [tab] = await chrome.tabs.query({active: true, currentWindow: true});
    if (!tab?.id || !/^https?:\/\//i.test(tab.url || "")) {
      throw new Error("Select a normal HTTP(S) tab before starting capture.");
    }
    await chrome.storage.local.set({serverUrl, captureToken});
    const streamId = await new Promise((resolve, reject) => {
      chrome.tabCapture.getMediaStreamId({targetTabId: tab.id}, (value) => {
        if (chrome.runtime.lastError) reject(new Error(chrome.runtime.lastError.message));
        else resolve(value);
      });
    });
    const contexts = await chrome.runtime.getContexts({
      contextTypes: ["OFFSCREEN_DOCUMENT"],
      documentUrls: [chrome.runtime.getURL("offscreen.html")]
    });
    if (contexts.length === 0) {
      await chrome.offscreen.createDocument({
        url: "offscreen.html",
        reasons: ["USER_MEDIA"],
        justification: "Capture audio from the user-selected active tab after an explicit Start click."
      });
    }
    const acknowledgement = await chrome.runtime.sendMessage({
      target: "offscreen",
      type: "start",
      streamId,
      serverUrl,
      captureToken,
      sourceUrl: tab.url,
      sourceTitle: tab.title || "",
      sessionId: crypto.randomUUID()
    });
    if (!acknowledgement?.ok) {
      throw new Error(acknowledgement?.error || "Offscreen capture did not start.");
    }
    $("start").disabled = true;
    $("stop").disabled = false;
    await chrome.storage.local.set({
      musicCaptureActive: true,
      musicCaptureMessage: "Capturing the selected tab. Use Stop to end and release the stream."
    });
    setStatus("Capturing this tab. Playback should remain audible.");
  } catch (error) {
    setStatus("Start failed: " + error.message);
  }
});

$("stop").addEventListener("click", async () => {
  try {
    const acknowledgement = await chrome.runtime.sendMessage({target: "offscreen", type: "stop"});
    if (!acknowledgement?.ok) {
      throw new Error(acknowledgement?.error || "Offscreen capture did not stop cleanly.");
    }
    if (await chrome.offscreen.hasDocument()) await chrome.offscreen.closeDocument();
    $("start").disabled = false;
    $("stop").disabled = true;
    await chrome.storage.local.set({
      musicCaptureActive: false,
      musicCaptureMessage: "Capture stopped and the tab stream released."
    });
    setStatus("Capture stopped.");
  } catch (error) {
    setStatus("Stop warning: " + error.message);
  }
});

chrome.storage.onChanged.addListener((changes, area) => {
  if (area !== "local") return;
  if (changes.musicCaptureMessage?.newValue) {
    setStatus(changes.musicCaptureMessage.newValue);
  }
  if (changes.musicCaptureActive) {
    const active = !!changes.musicCaptureActive.newValue;
    $("start").disabled = active;
    $("stop").disabled = !active;
  }
});

settings().catch((error) => setStatus(error.message));
