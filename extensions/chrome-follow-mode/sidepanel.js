import { splitSentences, wordRangeAt, parseVoiceCommand } from "./text-utils.mjs";

const $ = (id) => document.getElementById(id);
const textField = $("text");
const transcriptField = $("transcript");
const currentField = $("current");
const playButton = $("play");
const pauseButton = $("pause");
const resumeButton = $("resume");
const stopButton = $("stop");
const micStartButton = $("micStart");
const micStopButton = $("micStop");

let sourceTabId = null;
let sourceText = "";
let utterances = [];
let sentenceIndex = 0;
let currentUtterance = null;
let recognition = null;
let micActive = false;
let micStream = null;
let mediaRecorder = null;
let recordedChunks = [];
let recordedUrl = null;
let sourceKind = "selected_visible_text";
let voices = [];

function setPlayState(playing) {
  pauseButton.disabled = !playing;
  resumeButton.disabled = !window.speechSynthesis?.paused;
  stopButton.disabled = !playing && !window.speechSynthesis?.paused;
}

function refreshVoices() {
  voices = window.speechSynthesis?.getVoices?.() ?? [];
  const select = $("voice");
  const previous = select.value;
  select.replaceChildren();
  for (const voice of voices) {
    const option = document.createElement("option");
    option.value = voice.voiceURI;
    option.textContent = `${voice.name} (${voice.lang})`;
    select.append(option);
  }
  if (previous && voices.some((voice) => voice.voiceURI === previous)) select.value = previous;
}
window.speechSynthesis?.addEventListener?.("voiceschanged", refreshVoices);
refreshVoices();

async function activeTab() {
  const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
  const tab = tabs[0];
  if (!tab?.id) throw new Error("Не удалось определить активную вкладку.");
  return tab;
}

function captureRenderedText() {
  const selection = window.getSelection?.()?.toString().trim() ?? "";
  if (selection) {
    return { text: selection, method: "user_selection", title: document.title };
  }
  const visible = (element) => {
    if (!element || !element.isConnected) return false;
    const style = window.getComputedStyle(element);
    const rect = element.getBoundingClientRect();
    return style.display !== "none" && style.visibility !== "hidden" &&
      Number(style.opacity) !== 0 && rect.width > 0 && rect.height > 0;
  };
  const articles = [...document.querySelectorAll("main article, article, [role='article']")]
    .filter(visible)
    .map((element) => ({ element, text: element.innerText?.trim() ?? "" }))
    .filter((entry) => entry.text.length > 80);
  const target = articles.at(-1);
  if (target) {
    return {
      text: target.text.slice(-30000),
      method: "last_visible_semantic_article",
      title: document.title
    };
  }
  const main = document.querySelector("main");
  if (visible(main) && main.innerText?.trim()) {
    return { text: main.innerText.trim().slice(-30000), method: "visible_main_region", title: document.title };
  }
  return { text: "", method: "not_found", title: document.title };
}

function followRenderedText(phrase) {
  const target = String(phrase ?? "").trim();
  if (!target) return { matched: false, reason: "empty" };
  const roots = [...document.querySelectorAll("main article, article, [role='article'], main")]
    .filter((element) => {
      const rect = element.getBoundingClientRect();
      return rect.width > 0 && rect.height > 0;
    });
  const root = roots.at(-1) ?? document.body;
  const candidates = [...root.querySelectorAll("p, li, blockquote, pre, code, h1, h2, h3, div")]
    .filter((element) => element.childElementCount === 0 || ["P", "PRE", "LI", "BLOCKQUOTE"].includes(element.tagName));
  const needle = target.replace(/\s+/g, " ").trim().toLocaleLowerCase();
  const search = needle.length > 80 ? needle.slice(0, 80) : needle;
  for (const element of candidates) {
    const value = (element.textContent ?? "").replace(/\s+/g, " ").trim();
    const offset = value.toLocaleLowerCase().indexOf(search);
    if (offset < 0) continue;
    const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
    let node;
    let consumed = 0;
    while ((node = walker.nextNode())) {
      const nodeText = node.textContent ?? "";
      const local = nodeText.toLocaleLowerCase().indexOf(search);
      if (local >= 0) {
        const range = document.createRange();
        range.setStart(node, local);
        range.setEnd(node, Math.min(nodeText.length, local + search.length));
        const parent = node.parentElement;
        parent?.scrollIntoView({ block: "center", behavior: "smooth" });
        try {
          if (window.CSS?.highlights && window.Highlight) {
            const styleId = "miniature-follow-style";
            if (!document.getElementById(styleId)) {
              const style = document.createElement("style");
              style.id = styleId;
              style.textContent = "::highlight(miniature-follow) { background: rgba(38,136,220,.45); color: inherit; }";
              document.documentElement.append(style);
            }
            window.CSS.highlights.set("miniature-follow", new Highlight(range));
          }
        } catch { /* Scroll still works if CSS Custom Highlight is unavailable. */ }
        return { matched: true };
      }
      consumed += nodeText.length;
    }
  }
  return { matched: false, reason: "phrase_not_found" };
}

async function injectFollow(phrase) {
  if (sourceTabId === null || !phrase) return;
  try {
    await chrome.scripting.executeScript({
      target: { tabId: sourceTabId },
      func: followRenderedText,
      args: [phrase]
    });
  } catch {
    $("playStatus").textContent = "Не удалось прокрутить исходную страницу; чтение продолжается в панели.";
  }
}

async function capture() {
  try {
    const tab = await activeTab();
    sourceTabId = tab.id;
    const [result] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: captureRenderedText
    });
    const data = result?.result;
    if (!data?.text) throw new Error("Не найден видимый текст. Выдели нужный фрагмент на странице и повтори.");
    sourceText = data.text;
    sourceKind = data.method;
    textField.value = sourceText;
    utterances = splitSentences(sourceText);
    sentenceIndex = 0;
    playButton.disabled = utterances.length === 0;
    $("source").textContent = `${data.title || tab.title || "Вкладка"} · ${data.method} · ${sourceText.length.toLocaleString()} символов`;
    $("playStatus").textContent = `Захвачено ${utterances.length} фрагментов`;
    currentField.textContent = "Готово к чтению.";
  } catch (error) {
    $("playStatus").textContent = error.message || String(error);
  }
}

function renderBoundary(sentence, charIndex) {
  const range = wordRangeAt(sentence, charIndex);
  currentField.textContent = range ? sentence.slice(0, range.start) + "【" + range.word + "】" + sentence.slice(range.end) : sentence;
}

function selectedVoice() {
  const voiceURI = $("voice").value;
  return voices.find((voice) => voice.voiceURI === voiceURI) ?? null;
}

function speakNext() {
  if (sentenceIndex >= utterances.length) {
    currentField.textContent = "Чтение завершено.";
    $("playStatus").textContent = "Готово";
    setPlayState(false);
    return;
  }
  const sentence = utterances[sentenceIndex];
  const utterance = new SpeechSynthesisUtterance(sentence);
  utterance.lang = selectedVoice()?.lang || "ru-RU";
  const voice = selectedVoice();
  if (voice) utterance.voice = voice;
  currentUtterance = utterance;
  currentField.textContent = sentence;
  void injectFollow(sentence);

  utterance.onboundary = (event) => {
    renderBoundary(sentence, event.charIndex);
  };
  utterance.onend = () => {
    if (currentUtterance !== utterance) return;
    sentenceIndex += 1;
    speakNext();
  };
  utterance.onerror = (event) => {
    $("playStatus").textContent = `Ошибка синтеза речи: ${event.error || "unknown"}`;
    setPlayState(false);
  };
  window.speechSynthesis.speak(utterance);
  $("playStatus").textContent = `Читается фрагмент ${sentenceIndex + 1} из ${utterances.length}`;
  setPlayState(true);
}

function startReading() {
  if (!textField.value.trim()) return;
  window.speechSynthesis.cancel();
  sourceText = textField.value;
  utterances = splitSentences(sourceText);
  sentenceIndex = 0;
  speakNext();
}

function pauseReading() {
  window.speechSynthesis.pause();
  $("playStatus").textContent = "Пауза";
  pauseButton.disabled = true;
  resumeButton.disabled = false;
}

function resumeReading() {
  window.speechSynthesis.resume();
  $("playStatus").textContent = "Продолжение";
  pauseButton.disabled = false;
  resumeButton.disabled = true;
}

function stopReading() {
  window.speechSynthesis.cancel();
  currentUtterance = null;
  sentenceIndex = 0;
  $("playStatus").textContent = "Остановлено";
  setPlayState(false);
}

function appendTranscript(text) {
  const clean = text.trim();
  if (!clean) return;
  transcriptField.value += (transcriptField.value ? "\n" : "") + clean;
  transcriptField.scrollTop = transcriptField.scrollHeight;
}


async function ensureMicStream() {
  if (micStream?.active) return micStream;
  if (!navigator.mediaDevices?.getUserMedia) {
    throw new Error("Запись с микрофона недоступна в этом браузере.");
  }
  micStream = await navigator.mediaDevices.getUserMedia({ audio: true });
  return micStream;
}

function refreshRecordingControls() {
  const state = mediaRecorder?.state ?? "inactive";
  $("recordStart").disabled = state === "recording" || state === "paused";
  $("recordPause").disabled = state !== "recording";
  $("recordResume").disabled = state !== "paused";
  $("recordStop").disabled = state === "inactive";
}

async function startRecording() {
  try {
    if (mediaRecorder && mediaRecorder.state !== "inactive") return;
    if (typeof MediaRecorder === "undefined") {
      throw new Error("Запись аудио MediaRecorder не поддерживается этим браузером.");
    }
    const stream = await ensureMicStream();
    const mimeType = ["audio/webm;codecs=opus", "audio/webm", "audio/ogg"]
      .find((candidate) => MediaRecorder.isTypeSupported?.(candidate));
    mediaRecorder = mimeType
      ? new MediaRecorder(stream, { mimeType })
      : new MediaRecorder(stream);
    recordedChunks = [];
    mediaRecorder.ondataavailable = (event) => {
      if (event.data?.size) recordedChunks.push(event.data);
    };
    mediaRecorder.onstop = () => {
      const type = mediaRecorder?.mimeType || "audio/webm";
      const blob = new Blob(recordedChunks, { type });
      if (recordedUrl) URL.revokeObjectURL(recordedUrl);
      recordedUrl = URL.createObjectURL(blob);
      $("recordedAudio").src = recordedUrl;
      $("recordedAudio").hidden = false;
      $("saveAudio").href = recordedUrl;
      $("saveAudio").download = `miniature-voice-${new Date().toISOString().replaceAll(":", "-")}.webm`;
      $("saveAudio").textContent = `Сохранить запись (${Math.round(blob.size / 1024)} KiB)`;
      $("saveAudio").hidden = false;
      $("recordStatus").textContent = "● Запись остановлена — прослушай и сохрани файл вручную";
      refreshRecordingControls();
      if (!micActive) releaseMicStream();
    };
    mediaRecorder.start(1000);
    $("recordStatus").textContent = "● ИДЁТ ЗАПИСЬ — аудио остаётся в памяти этой панели";
    refreshRecordingControls();
  } catch (error) {
    $("recordStatus").textContent = error.message || String(error);
  }
}

function pauseRecording() {
  if (mediaRecorder?.state !== "recording") return;
  mediaRecorder.pause();
  $("recordStatus").textContent = "Ⅱ Запись на паузе";
  refreshRecordingControls();
}

function resumeRecording() {
  if (mediaRecorder?.state !== "paused") return;
  mediaRecorder.resume();
  $("recordStatus").textContent = "● ИДЁТ ЗАПИСЬ";
  refreshRecordingControls();
}

function stopRecording() {
  if (mediaRecorder && mediaRecorder.state !== "inactive") {
    mediaRecorder.stop();
  } else {
    $("recordStatus").textContent = "● Запись выключена";
    refreshRecordingControls();
  }
}

function releaseMicStream() {
  if (!micStream) return;
  for (const track of micStream.getTracks()) track.stop();
  micStream = null;
}

function stopRecognition() {
  if (!recognition) return;
  try { recognition.stop(); } catch { /* It may already be stopped. */ }
  recognition = null;
  micActive = false;
  if (!mediaRecorder || mediaRecorder.state === "inactive") releaseMicStream();
  document.body.classList.remove("mic-active");
  $("micStatus").textContent = "Микрофон выключен";
  micStartButton.disabled = false;
  micStopButton.disabled = true;
}

async function startRecognition() {
  const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!Recognition) {
    $("micStatus").textContent = "Распознавание речи недоступно в этом браузере.";
    return;
  }
  if (micActive) return;
  const instance = new Recognition();
  instance.lang = $("recognitionLanguage").value || "ru-RU";
  instance.continuous = true;
  instance.interimResults = true;
  recognition = instance;
  micActive = true;
  document.body.classList.add("mic-active");
  $("micStatus").textContent = "● Микрофон активен — говори команды или заметки";
  micStartButton.disabled = true;
  micStopButton.disabled = false;

  instance.onresult = (event) => {
    const interim = [];
    for (let index = event.resultIndex; index < event.results.length; index += 1) {
      const item = event.results[index];
      const text = item[0]?.transcript ?? "";
      if (!item.isFinal) {
        interim.push(text);
        continue;
      }
      const command = parseVoiceCommand(text);
      if (command === "pause") pauseReading();
      else if (command === "resume") resumeReading();
      else if (command === "stop") stopReading();
      else if (command === "record_start") void startRecording();
      else if (command === "record_pause") pauseRecording();
      else if (command === "record_resume") resumeRecording();
      else if (command === "record_stop") stopRecording();
      else if (command === "mic_stop") stopRecognition();
      else appendTranscript(text);
    }
    if (micActive && interim.length) {
      $("micStatus").textContent = "● Микрофон активен · " + interim.join(" ");
    } else if (micActive) {
      $("micStatus").textContent = "● Микрофон активен — слушаю команды";
    }
  };
  instance.onerror = (event) => {
    $("micStatus").textContent = `Ошибка распознавания: ${event.error || "unknown"}`;
    if (["not-allowed", "service-not-allowed", "audio-capture"].includes(event.error)) stopRecognition();
  };
  instance.onend = () => {
    if (micActive && recognition === instance) {
      try { instance.start(); } catch { stopRecognition(); }
    }
  };
  try {
    await ensureMicStream();
    instance.start();
  } catch (error) {
    $("micStatus").textContent = error.message || String(error);
    stopRecognition();
  }
}

$("capture").addEventListener("click", capture);
$("play").addEventListener("click", startReading);
$("pause").addEventListener("click", pauseReading);
$("resume").addEventListener("click", resumeReading);
$("stop").addEventListener("click", stopReading);
$("micStart").addEventListener("click", startRecognition);
$("micStop").addEventListener("click", stopRecognition);
$("recordStart").addEventListener("click", startRecording);
$("recordPause").addEventListener("click", pauseRecording);
$("recordResume").addEventListener("click", resumeRecording);
$("recordStop").addEventListener("click", stopRecording);
$("copyTranscript").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(transcriptField.value);
    $("micStatus").textContent = "Расшифровка скопирована.";
  } catch {
    transcriptField.select();
    $("micStatus").textContent = "Выдели текст и скопируй вручную.";
  }
});
$("clearTranscript").addEventListener("click", () => { transcriptField.value = ""; });
textField.addEventListener("input", () => {
  playButton.disabled = !textField.value.trim();
  sourceText = textField.value;
});

window.addEventListener("pagehide", () => {
  stopReading();
  if (mediaRecorder && mediaRecorder.state !== "inactive") {
    try { mediaRecorder.stop(); } catch { /* Panel is closing. */ }
  }
  stopRecognition();
  if (recordedUrl) URL.revokeObjectURL(recordedUrl);
});
