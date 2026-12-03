async function ensureOffscreenDocument() {
  const offscreenUrl = chrome.runtime.getURL("offscreen.html");
  const contexts = await chrome.runtime.getContexts({
    contextTypes: ["OFFSCREEN_DOCUMENT"],
    documentUrls: [offscreenUrl]
  });
  if (contexts.length === 0) {
    await chrome.offscreen.createDocument({
      url: "offscreen.html",
      reasons: ["USER_MEDIA"],
      justification: "Capture audio from a tab explicitly selected by the user."
    });
  }
}

async function stopSelectedTabCapture() {
  const offscreenUrl = chrome.runtime.getURL("offscreen.html");
  const contexts = await chrome.runtime.getContexts({
    contextTypes: ["OFFSCREEN_DOCUMENT"],
    documentUrls: [offscreenUrl]
  });
  if (contexts.length > 0) {
    const acknowledgement = await chrome.runtime.sendMessage({
      target: "offscreen",
      type: "stop"
    });
    if (!acknowledgement?.ok) {
      throw new Error(acknowledgement?.error || "Offscreen cleanup failed.");
    }
    await chrome.offscreen.closeDocument();
  }
  await chrome.storage.local.set({
    musicCaptureActive: false,
    musicCaptureMessage: "Capture stopped and the selected-tab stream released."
  });
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message?.target === "popup" && message.type === "status") {
    chrome.storage.local.set({
      musicCaptureActive: !!message.active,
      musicCaptureMessage: String(message.message || "").slice(0, 500)
    });
    return false;
  }

  if (sender.id !== chrome.runtime.id || message?.target !== "service_worker") {
    return false;
  }

  if (message.type === "start") {
    (async () => {
      if (!Number.isInteger(message.tabId) || message.tabId < 0) {
        throw new Error("The selected tab ID is invalid.");
      }
      if (typeof message.captureToken !== "string" ||
          message.captureToken.length < 24 ||
          typeof message.serverUrl !== "string" ||
          typeof message.sessionId !== "string") {
        throw new Error("Pairing settings or capture session are invalid.");
      }

      // The stream ID is deliberately obtained here: Chrome documents that an
      // ID created in the extension service worker can be consumed offscreen.
      const streamId = await chrome.tabCapture.getMediaStreamId({
        targetTabId: message.tabId
      });
      await ensureOffscreenDocument();
      const acknowledgement = await chrome.runtime.sendMessage({
        target: "offscreen",
        type: "start",
        streamId,
        serverUrl: message.serverUrl,
        captureToken: message.captureToken,
        sourceUrl: message.sourceUrl,
        sourceTitle: message.sourceTitle || "",
        sessionId: message.sessionId
      });
      if (!acknowledgement?.ok) {
        throw new Error(acknowledgement?.error || "Offscreen capture failed to start.");
      }
      await chrome.storage.local.set({
        musicCaptureActive: true,
        musicCaptureMessage: "Selected-tab capture is active."
      });
      sendResponse({ok: true});
    })().catch((error) => {
      sendResponse({ok: false, error: String(error?.message || error)});
    });
    return true;
  }

  if (message.type === "stop") {
    stopSelectedTabCapture().then(
      () => sendResponse({ok: true}),
      (error) => sendResponse({ok: false, error: String(error?.message || error)})
    );
    return true;
  }

  return false;
});
