chrome.runtime.onMessage.addListener((message) => {
  if (message?.target !== "popup" || message.type !== "status") return;
  chrome.storage.local.set({
    musicCaptureActive: !!message.active,
    musicCaptureMessage: String(message.message || "").slice(0, 500)
  });
});
