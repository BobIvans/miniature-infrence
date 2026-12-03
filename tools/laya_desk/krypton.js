(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const API = { state: "/api/state", functions: "/api/functions", tasks: "/api/tasks" };
  const GITHUB_REPO = "https://github.com/BobIvans/miniature-infrence";
  let runtime = null;
  let functionCards = [];
  let ledgerTasks = [];
  let audioContext = null;
  const audioBuffers = { studio: null, concert: null };
  const audioFiles = { studio: null, concert: null };
  let activeSources = [];
  let micStream = null;
  let micSource = null;
  let micGainNode = null;
  let voiceRecorder = null;
  let voiceChunks = [];
  let voiceObjectUrl = null;
  let screenStream = null;
  let screenRecorder = null;
  let screenChunks = [];
  let screenObjectUrl = null;
  let voiceTimer = null;
  let screenTimer = null;
  let voiceBytes = 0;
  let screenBytes = 0;
  let playlistEntries = [];
  let creatorVideo = null;

  async function getJson(path) {
    const response = await fetch(path, { method: "GET", cache: "no-store", credentials: "same-origin" });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.error || ("HTTP " + response.status));
    return data;
  }

  function setText(id, value) {
    const node = $(id);
    if (node) node.textContent = value == null || value === "" ? "—" : String(value);
  }

  function setPill(node, text, tone) {
    node.textContent = text;
    node.className = "pill " + (tone || "neutral");
  }

  function makeListItem(title, meta, href, linkLabel) {
    const item = document.createElement("article");
    item.className = "list-item";
    const heading = document.createElement("div");
    heading.className = "list-title";
    heading.textContent = title;
    const detail = document.createElement("div");
    detail.className = "list-meta";
    detail.textContent = meta || "";
    item.append(heading, detail);
    if (href) {
      const link = document.createElement("a");
      link.href = href;
      link.target = "_blank";
      link.rel = "noopener";
      link.textContent = linkLabel || "Открыть источник ↗";
      item.append(link);
    }
    return item;
  }

  function sourceHref(card, sha) {
    if (!card || typeof card.path !== "string" || !/^[0-9a-f]{40,64}$/.test(sha || "")) return null;
    const path = card.path.split("/").map(encodeURIComponent).join("/");
    return GITHUB_REPO + "/blob/" + sha + "/" + path;
  }

  function renderFunctions(filter) {
    const root = $("function-list");
    const query = String(filter || "").toLowerCase();
    root.replaceChildren();
    const matches = functionCards.filter((card) =>
      [card.qualified_name, card.path, card.kind, card.evidence_status, card.composition_status]
        .filter(Boolean).join(" ").toLowerCase().includes(query)
    );
    if (!matches.length) {
      root.className = "stack-list";
      root.append(makeListItem("Функции не найдены", "Проверь фильтр или состояние function catalog.", null));
      return;
    }
    for (const card of matches.slice(0, 100)) {
      const effects = Array.isArray(card.side_effects) ? card.side_effects.join(", ") : "unknown";
      const title = card.qualified_name || card.symbol_id || "Unnamed symbol";
      const meta = [card.path, card.kind, card.evidence_status, card.composition_status, "effects: " + effects].filter(Boolean).join(" · ");
      root.append(makeListItem(title, meta, sourceHref(card, runtime && runtime.repo_sha), "Открыть файл на зафиксированном SHA ↗"));
    }
  }

  function renderTasks() {
    const roots = [$("task-list"), $("activity-tasks")];
    for (const root of roots) {
      root.replaceChildren();
      if (!ledgerTasks.length) {
        root.append(makeListItem("Task Ledger пуст", "Новых задач в локальном EventStore не возвращено.", null));
        continue;
      }
      for (const task of ledgerTasks.slice(0, 100)) {
        const id = task.task_id || task.id || "Task";
        const status = task.status || "UNKNOWN_STATUS";
        const goal = task.goal_id || task.title || "No goal title";
        const time = task.updated_at_unix == null ? "timestamp unavailable" : ("updated_at_unix=" + task.updated_at_unix);
        root.append(makeListItem(id, status + " · " + goal + " · " + time, null));
      }
    }
  }

  function renderRuntime() {
    if (!runtime) return;
    const sha = runtime.repo_sha || "UNKNOWN";
    const clean = runtime.workspace_clean === true;
    setPill($("runtime-pill"), clean ? "LOCAL · workspace clean" : "LOCAL · workspace changed / unknown", clean ? "good" : "warn");
    setText("mini-state", clean ? "Clean checkout" : "Dirty or unverified");
    setText("repo-sha", sha);
    setText("queue-state", runtime.queue_enabled ? "Explicit queue enabled" : (runtime.submit_disabled_reason || "DRY RUN"));
    setText("inference-state", runtime.local_inference_configured ? "Loopback configured" : "Not configured");
    setText("execution-state", runtime.execution || "UNKNOWN");
    setText("gpu-state", runtime.hardware_status || "UNAVAILABLE");
    setText("hardware-status", runtime.hardware_status || "UNAVAILABLE");
    setText("model-status", runtime.local_inference_configured ? "Endpoint configured" : "Not configured");
    setText("voice-asr-state", runtime.local_stt_configured ? "Loopback configured" : "Not configured");
    setText("function-count", functionCards.length);
    setText("task-count", ledgerTasks.length);
    const summary = $("evidence-summary");
    summary.replaceChildren(
      makeListItem("Workspace state", clean ? "clean=true" : "clean=false or unavailable", null),
      makeListItem("Repository pin", sha, null),
      makeListItem("Execution boundary", runtime.execution || "UNKNOWN", null),
      makeListItem("GPU status", runtime.hardware_status || "UNKNOWN", null),
      makeListItem("Task ledger", ledgerTasks.length + " task records returned", null),
      makeListItem("Function catalogue", functionCards.length + " symbol records returned", null)
    );
  }

  async function refreshAll() {
    const button = $("refresh-all");
    button.disabled = true;
    button.textContent = "Обновление…";
    const errors = [];
    const results = await Promise.allSettled([getJson(API.state), getJson(API.functions), getJson(API.tasks)]);
    if (results[0].status === "fulfilled") {
      runtime = results[0].value;
      $("state-error").textContent = "";
    } else {
      runtime = null;
      errors.push("state: " + results[0].reason.message);
      $("state-error").textContent = "Local state unavailable: " + results[0].reason.message;
      setPill($("runtime-pill"), "LOCAL API unavailable", "bad");
    }
    if (results[1].status === "fulfilled") {
      functionCards = Array.isArray(results[1].value.cards) ? results[1].value.cards : [];
    } else {
      functionCards = [];
      errors.push("functions: " + results[1].reason.message);
    }
    if (results[2].status === "fulfilled") {
      ledgerTasks = Array.isArray(results[2].value.tasks) ? results[2].value.tasks : [];
    } else {
      ledgerTasks = [];
      errors.push("tasks: " + results[2].reason.message);
    }
    if (runtime) renderRuntime();
    renderFunctions($("function-search").value);
    renderTasks();
    if (errors.length) {
      $("state-error").textContent = errors.join(" | ");
    }
    button.disabled = false;
    button.textContent = "Обновить состояние";
  }

  function setView(name) {
    document.querySelectorAll(".tab").forEach((tab) => tab.classList.toggle("active", tab.dataset.view === name));
    document.querySelectorAll(".view").forEach((view) => view.classList.toggle("active", view.id === "view-" + name));
  }

  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => setView(tab.dataset.view));
  });

  $("refresh-all").addEventListener("click", refreshAll);
  $("refresh-tasks").addEventListener("click", async () => {
    try {
      const data = await getJson(API.tasks);
      ledgerTasks = Array.isArray(data.tasks) ? data.tasks : [];
      renderTasks();
    } catch (error) {
      $("task-list").textContent = "Task ledger unavailable: " + error.message;
    }
  });
  $("refresh-activity").addEventListener("click", async () => {
    try {
      const data = await getJson(API.tasks);
      ledgerTasks = Array.isArray(data.tasks) ? data.tasks : [];
      renderTasks();
      if (runtime) renderRuntime();
    } catch (error) {
      $("activity-tasks").textContent = "Task ledger unavailable: " + error.message;
    }
  });
  $("function-search").addEventListener("input", (event) => renderFunctions(event.target.value));

  function getAudioContext() {
    const Context = window.AudioContext || window.webkitAudioContext;
    if (!Context) throw new Error("Web Audio API недоступен в этом браузере.");
    if (!audioContext || audioContext.state === "closed") {
      audioContext = new Context({ latencyHint: "interactive" });
      audioContext.addEventListener("statechange", renderAudioLatency);
    }
    return audioContext;
  }

  function formatDuration(seconds) {
    if (!Number.isFinite(seconds)) return "unknown";
    const whole = Math.floor(seconds);
    return String(Math.floor(whole / 60)).padStart(2, "0") + ":" + String(whole % 60).padStart(2, "0");
  }

  async function sha256(file) {
    if (!window.crypto || !window.crypto.subtle) return "hash unavailable in this browser context";
    const digest = await window.crypto.subtle.digest("SHA-256", await file.arrayBuffer());
    return Array.from(new Uint8Array(digest)).map((byte) => byte.toString(16).padStart(2, "0")).join("");
  }

  async function loadAudio(key, file) {
    if (!file) return;
    if (file.size > 250 * 1024 * 1024) {
      $("" + key + "-meta").textContent = "Файл больше локального preview лимита 250 MB.";
      return;
    }
    const meta = $(key + "-meta");
    meta.textContent = "Декодирование в памяти вкладки…";
    try {
      const context = getAudioContext();
      const bytes = await file.arrayBuffer();
      const buffer = await context.decodeAudioData(bytes.slice(0));
      audioBuffers[key] = buffer;
      audioFiles[key] = { name: file.name, size: file.size, sha256: await sha256(file) };
      meta.textContent = file.name + " · " + formatDuration(buffer.duration) + " · " +
        buffer.numberOfChannels + " ch · decoded " + buffer.sampleRate + " Hz · " +
        Math.round(file.size / 1024) + " KiB · SHA-256 " + audioFiles[key].sha256;
      $("audio-warning").textContent = "Файлы декодированы локально. Исходные байты не загружены на сервер и не переданы AI.";
    } catch (error) {
      audioBuffers[key] = null;
      audioFiles[key] = null;
      meta.textContent = "Не удалось декодировать файл: " + error.message;
    }
  }

  $("studio-file").addEventListener("change", (event) => loadAudio("studio", event.target.files[0]));
  $("concert-file").addEventListener("change", (event) => loadAudio("concert", event.target.files[0]));

  function stopAudio(updateLabel) {
    for (const entry of activeSources) {
      try { entry.source.stop(); } catch (_) {}
      try { entry.source.disconnect(); } catch (_) {}
      try { entry.gain.disconnect(); } catch (_) {}
    }
    activeSources = [];
    $("stop-audio").disabled = true;
    setPill($("audio-state"), updateLabel || "Остановлено", "neutral");
  }

  function renderAudioLatency() {
    if (!audioContext) {
      $("audio-latency").textContent = "Latency: не измерена.";
      return;
    }
    const parts = [];
    if (Number.isFinite(audioContext.baseLatency)) parts.push("base " + (audioContext.baseLatency * 1000).toFixed(1) + " ms");
    if (Number.isFinite(audioContext.outputLatency)) parts.push("output " + (audioContext.outputLatency * 1000).toFixed(1) + " ms");
    $("audio-latency").textContent = parts.length
      ? "Browser-reported latency: " + parts.join(" · ") + " (not round-trip)."
      : "Browser/device latency metrics unavailable.";
  }

  function createDeckSource(key, when) {
    const context = getAudioContext();
    const source = context.createBufferSource();
    const gain = context.createGain();
    source.buffer = audioBuffers[key];
    gain.gain.value = Number($(key + "-gain").value);
    source.connect(gain);
    gain.connect(context.destination);
    source.onended = () => {
      activeSources = activeSources.filter((entry) => entry.source !== source);
      try { source.disconnect(); } catch (_) {}
      try { gain.disconnect(); } catch (_) {}
      if (!activeSources.length) {
        $("stop-audio").disabled = true;
        setPill($("audio-state"), "Воспроизведение завершено", "neutral");
      }
    };
    source.start(when);
    activeSources.push({ source, gain, key });
  }

  $("studio-gain").addEventListener("input", () => {
    for (const entry of activeSources) if (entry.key === "studio") entry.gain.gain.value = Number($("studio-gain").value);
  });
  $("concert-gain").addEventListener("input", () => {
    for (const entry of activeSources) if (entry.key === "concert") entry.gain.gain.value = Number($("concert-gain").value);
  });
  $("select-studio").addEventListener("click", () => { $("active-deck").value = "studio"; setPill($("audio-state"), "Deck A выбран", "neutral"); });
  $("select-concert").addEventListener("click", () => { $("active-deck").value = "concert"; setPill($("audio-state"), "Deck B выбран", "neutral"); });

  $("mix-mode").addEventListener("change", () => {
    const overlay = $("mix-mode").value === "overlay";
    $("audio-warning").textContent = overlay
      ? "Overlay включён: оба источника будут звучать вместе. Возможны фазовое сложение/подавление и echo при несовпадении записей. Сверь alignment и gain."
      : "A/B режим: воспроизводится только выбранный источник. Непреднамеренное удвоение двух дорожек исключено.";
  });

  $("play-audio").addEventListener("click", async () => {
    try {
      const context = getAudioContext();
      const mode = $("mix-mode").value;
      const selected = $("active-deck").value;
      if (mode === "overlay" && (!audioBuffers.studio || !audioBuffers.concert)) {
        throw new Error("Для Overlay выбери оба аудиофайла.");
      }
      if (mode === "ab" && !audioBuffers[selected]) {
        throw new Error("Выбранный Deck ещё не загружен.");
      }
      if (mode === "overlay" && !window.confirm("Запустить оба файла одновременно? Проверь права на оба файла и будь готов остановить звук.")) return;
      stopAudio("Перезапуск…");
      await context.resume();
      const base = context.currentTime + 0.12;
      if (mode === "ab") {
        createDeckSource(selected, base);
        setPill($("audio-state"), "Играет только " + (selected === "studio" ? "Deck A" : "Deck B"), "good");
      } else {
        const offset = Number($("offset-ms").value);
        if (!Number.isFinite(offset) || offset < -30000 || offset > 30000) throw new Error("Offset должен быть от -30000 до +30000 ms.");
        const shift = Math.abs(offset) / 1000;
        const studioWhen = offset < 0 ? base + shift : base;
        const concertWhen = offset > 0 ? base + shift : base;
        createDeckSource("studio", studioWhen);
        createDeckSource("concert", concertWhen);
        setPill($("audio-state"), "Overlay: два deck запущены по общему AudioContext clock", "warn");
      }
      $("stop-audio").disabled = false;
      renderAudioLatency();
    } catch (error) {
      setPill($("audio-state"), "Preview error", "bad");
      $("audio-warning").textContent = error.message;
    }
  });

  $("stop-audio").addEventListener("click", () => stopAudio("Остановлено пользователем"));
  window.addEventListener("pagehide", () => {
    stopAudio("Страница закрыта");
    if (audioContext && audioContext.state !== "closed") audioContext.close().catch(() => {});
  });


  function chooseMime(candidates) {
    if (!window.MediaRecorder) throw new Error("MediaRecorder API недоступен.");
    for (const candidate of candidates) {
      if (MediaRecorder.isTypeSupported(candidate)) return candidate;
    }
    return "";
  }

  function revokeObjectUrl(value) {
    if (value) URL.revokeObjectURL(value);
  }

  function setAudioDownload(blob, filename, anchorId, playerId, stateId) {
    const link = $(anchorId);
    const player = playerId ? $(playerId) : null;
    if (anchorId === "voice-download") {
      revokeObjectUrl(voiceObjectUrl);
      voiceObjectUrl = URL.createObjectURL(blob);
    } else {
      revokeObjectUrl(screenObjectUrl);
      screenObjectUrl = URL.createObjectURL(blob);
    }
    const url = anchorId === "voice-download" ? voiceObjectUrl : screenObjectUrl;
    link.href = url;
    link.download = filename;
    link.hidden = false;
    if (player) {
      player.src = url;
      player.hidden = false;
    }
    $(stateId).textContent = "Готово: " + filename + " · " + Math.round(blob.size / 1024) + " KiB. Файл остаётся локальным до скачивания.";
  }

  async function populateMicDevices() {
    if (!navigator.mediaDevices || !navigator.mediaDevices.enumerateDevices) return;
    const devices = await navigator.mediaDevices.enumerateDevices();
    const select = $("mic-device");
    const selected = select.value;
    select.replaceChildren();
    const defaultOption = document.createElement("option");
    defaultOption.value = "";
    defaultOption.textContent = "Системный микрофон по умолчанию";
    select.append(defaultOption);
    for (const device of devices.filter((entry) => entry.kind === "audioinput")) {
      const option = document.createElement("option");
      option.value = device.deviceId;
      option.textContent = device.label || ("Микрофон " + (select.length));
      select.append(option);
    }
    if (selected && Array.from(select.options).some((option) => option.value === selected)) select.value = selected;
  }

  async function startMicMonitor() {
    if (micStream) return;
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      throw new Error("Браузер не предоставляет getUserMedia. Открой локальную страницу через localhost/127.0.0.1.");
    }
    const deviceId = $("mic-device").value;
    const audio = {
      echoCancellation: false,
      noiseSuppression: false,
      autoGainControl: false
    };
    if (deviceId) audio.deviceId = { exact: deviceId };
    micStream = await navigator.mediaDevices.getUserMedia({ audio, video: false });
    try {
      const context = getAudioContext();
      await context.resume();
      micSource = context.createMediaStreamSource(micStream);
      micGainNode = context.createGain();
      micGainNode.gain.value = Number($("mic-gain").value);
      micSource.connect(micGainNode);
      micGainNode.connect(context.destination);
      await populateMicDevices();
      setPill($("mic-state"), "Микрофон активен · local monitor", "good");
      $("mic-monitor-info").textContent = "Один программный мониторинг-путь активен. Убедись, что слышишь голос в наушниках ровно один раз.";
      $("mic-start").disabled = true;
      $("mic-stop").disabled = false;
      $("voice-record-start").disabled = false;
    } catch (error) {
      micStream.getTracks().forEach((track) => track.stop());
      micStream = null;
      throw error;
    }
  }

  function stopMicMonitor() {
    if (voiceRecorder && voiceRecorder.state !== "inactive") {
      try { voiceRecorder.stop(); } catch (_) {}
    }
    if (micSource) { try { micSource.disconnect(); } catch (_) {} }
    if (micGainNode) { try { micGainNode.disconnect(); } catch (_) {} }
    micSource = null;
    micGainNode = null;
    if (micStream) micStream.getTracks().forEach((track) => track.stop());
    micStream = null;
    $("mic-start").disabled = false;
    $("mic-stop").disabled = true;
    $("voice-record-start").disabled = true;
    setPill($("mic-state"), "Микрофон выключен", "neutral");
    $("mic-monitor-info").textContent = "Микрофон отключён; поток и audio tracks остановлены.";
  }

  $("mic-start").addEventListener("click", async () => {
    try { await startMicMonitor(); }
    catch (error) {
      setPill($("mic-state"), "Не удалось открыть микрофон", "bad");
      $("mic-monitor-info").textContent = error.message;
    }
  });
  $("mic-stop").addEventListener("click", stopMicMonitor);
  $("mic-gain").addEventListener("input", () => {
    if (micGainNode && audioContext) {
      micGainNode.gain.setTargetAtTime(Number($("mic-gain").value), audioContext.currentTime, 0.015);
    }
  });
  $("mic-device").addEventListener("change", async () => {
    if (!micStream) return;
    stopMicMonitor();
    try { await startMicMonitor(); }
    catch (error) { $("mic-monitor-info").textContent = error.message; }
  });

  $("voice-record-start").addEventListener("click", async () => {
    try {
      if (!micStream) await startMicMonitor();
      const mimeType = chooseMime(["audio/webm;codecs=opus", "audio/webm", "audio/mp4"]);
      voiceChunks = [];
      voiceBytes = 0;
      voiceRecorder = new MediaRecorder(micStream, mimeType ? { mimeType } : undefined);
      voiceRecorder.addEventListener("dataavailable", (event) => {
        if (event.data && event.data.size) {
          voiceBytes += event.data.size;
          voiceChunks.push(event.data);
          if (voiceBytes > 100 * 1024 * 1024 && voiceRecorder.state !== "inactive") {
            $("voice-record-state").textContent = "Достигнут локальный лимит 100 MB; запись остановлена.";
            voiceRecorder.stop();
          }
        }
      });
      voiceRecorder.addEventListener("stop", () => {
        const type = voiceRecorder && voiceRecorder.mimeType ? voiceRecorder.mimeType : "audio/webm";
        const blob = new Blob(voiceChunks, { type });
        const extension = type.includes("mp4") ? "m4a" : "webm";
        setAudioDownload(blob, "krypton-podcast-take." + extension, "voice-download", "voice-playback", "voice-record-state");
        voiceChunks = [];
        voiceBytes = 0;
        if (voiceTimer) window.clearTimeout(voiceTimer);
        voiceTimer = null;
        $("voice-record-start").disabled = !micStream;
        $("voice-record-stop").disabled = true;
      }, { once: true });
      voiceRecorder.start(1000);
      voiceTimer = window.setTimeout(() => {
        if (voiceRecorder && voiceRecorder.state !== "inactive") {
          $("voice-record-state").textContent = "Достигнут лимит записи 10 минут; файл закрывается локально.";
          voiceRecorder.stop();
        }
      }, 10 * 60 * 1000);
      $("voice-record-state").textContent = "REC · микрофон записывается локально. Лимит: 10 минут / 100 MB.";
      $("voice-record-start").disabled = true;
      $("voice-record-stop").disabled = false;
    } catch (error) {
      $("voice-record-state").textContent = "Запись не начата: " + error.message;
    }
  });

  $("voice-record-stop").addEventListener("click", () => {
    if (voiceRecorder && voiceRecorder.state !== "inactive") voiceRecorder.stop();
  });

  async function startScreenRecording() {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getDisplayMedia) {
      throw new Error("Screen Capture API недоступен в этом браузере.");
    }
    screenStream = await navigator.mediaDevices.getDisplayMedia({
      video: { frameRate: { ideal: 30, max: 30 } },
      audio: false
    });
    screenChunks = [];
    screenBytes = 0;
    const mimeType = chooseMime(["video/webm;codecs=vp9", "video/webm;codecs=vp8", "video/webm"]);
    screenRecorder = new MediaRecorder(screenStream, mimeType ? { mimeType } : undefined);
    screenRecorder.addEventListener("dataavailable", (event) => {
      if (event.data && event.data.size) {
        screenBytes += event.data.size;
        screenChunks.push(event.data);
        if (screenBytes > 300 * 1024 * 1024 && screenRecorder.state !== "inactive") {
          $("screen-record-state").textContent = "Достигнут локальный лимит 300 MB; запись остановлена.";
          screenRecorder.stop();
        }
      }
    });
    screenRecorder.addEventListener("stop", () => {
      const blob = new Blob(screenChunks, { type: screenRecorder.mimeType || "video/webm" });
      setAudioDownload(blob, "krypton-screen-session.webm", "screen-download", null, "screen-record-state");
      screenChunks = [];
      screenBytes = 0;
      if (screenTimer) window.clearTimeout(screenTimer);
      screenTimer = null;
      if (screenStream) screenStream.getTracks().forEach((track) => track.stop());
      screenStream = null;
      $("screen-record-start").disabled = false;
      $("screen-record-stop").disabled = true;
    }, { once: true });
    screenStream.getVideoTracks()[0].addEventListener("ended", () => {
      if (screenRecorder && screenRecorder.state !== "inactive") screenRecorder.stop();
    }, { once: true });
    screenRecorder.start(1000);
    screenTimer = window.setTimeout(() => {
      if (screenRecorder && screenRecorder.state !== "inactive") {
        $("screen-record-state").textContent = "Достигнут лимит записи 5 минут; WebM закрывается локально.";
        screenRecorder.stop();
      }
    }, 5 * 60 * 1000);
    $("screen-record-state").textContent = "REC · выбранный экран/вкладка записывается. Аудио не захватывается. Лимит: 5 минут / 300 MB.";
    $("screen-record-start").disabled = true;
    $("screen-record-stop").disabled = false;
  }

  $("screen-record-start").addEventListener("click", async () => {
    try { await startScreenRecording(); }
    catch (error) {
      $("screen-record-state").textContent = "Screen capture не начат: " + error.message;
      $("screen-record-start").disabled = false;
    }
  });
  $("screen-record-stop").addEventListener("click", () => {
    if (screenRecorder && screenRecorder.state !== "inactive") screenRecorder.stop();
  });

  $("playlist-files").addEventListener("change", async (event) => {
    const files = Array.from(event.target.files || []);
    $("playlist-list").replaceChildren();
    playlistEntries = [];
    if (!files.length) {
      $("playlist-list").append(makeListItem("Нет выбранных треков", "Выбери собственные или лицензированные audio files.", null));
      $("playlist-export").disabled = true;
      return;
    }
    if (files.some((file) => file.size > 250 * 1024 * 1024)) {
      $("playlist-list").append(makeListItem("Файл слишком большой", "Лимит одного manifest entry: 250 MB.", null));
      $("playlist-export").disabled = true;
      return;
    }
    $("playlist-list").append(makeListItem("Проверка выбранных файлов…", files.length + " track(s)", null));
    try {
      playlistEntries = [];
      for (const file of files) {
        playlistEntries.push({
          filename: file.name.replace(/[\r\n]/g, "_"),
          size_bytes: file.size,
          media_type: file.type || "unknown",
          sha256: await sha256(file)
        });
      }
      $("playlist-list").replaceChildren(...playlistEntries.map((entry) =>
        makeListItem(entry.filename, entry.media_type + " · " + entry.size_bytes + " bytes · SHA-256 " + entry.sha256, null)
      ));
      $("playlist-export").disabled = false;
    } catch (error) {
      $("playlist-list").replaceChildren(makeListItem("Manifest error", error.message, null));
      $("playlist-export").disabled = true;
    }
  });

  $("playlist-export").addEventListener("click", () => {
    if (!playlistEntries.length) return;
    if (!$("rights-confirm").checked) {
      $("playlist-list").append(makeListItem("Нужно подтверждение прав", "Подтверди разрешение на использование каждого выбранного файла.", null));
      return;
    }
    const title = ($("playlist-title").value || "Krypton playlist").replace(/[\r\n]/g, " ").trim();
    const lines = ["#EXTM3U", "#PLAYLIST:" + title, "#KRYPTON_RIGHTS_DECLARATION:OWNER_ASSERTED"];
    for (const entry of playlistEntries) {
      lines.push("#KRYPTON_SHA256:" + entry.sha256);
      lines.push("#EXTINF:-1," + entry.filename);
      lines.push(entry.filename);
    }
    downloadText(lines.join("\n") + "\n", "krypton-playlist.m3u", "audio/x-mpegurl");
  });

  function downloadText(text, filename, type) {
    const blob = new Blob([text], { type: type || "application/octet-stream" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = filename;
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 1500);
  }

  $("creator-video").addEventListener("change", async (event) => {
    creatorVideo = null;
    const file = event.target.files && event.target.files[0];
    if (!file) {
      $("creator-video-meta").textContent = "Видеофайл не выбран.";
      $("creator-export").disabled = true;
      return;
    }
    if (file.size > 100 * 1024 * 1024) {
      $("creator-video-meta").textContent = "Локальный manifest limit: 100 MB. Выбери меньший файл.";
      $("creator-export").disabled = true;
      return;
    }
    $("creator-video-meta").textContent = "Чтение метаданных и SHA-256 локально…";
    try {
      const url = URL.createObjectURL(file);
      const video = document.createElement("video");
      video.preload = "metadata";
      video.muted = true;
      const metadata = await new Promise((resolve, reject) => {
        video.onloadedmetadata = () => resolve({
          duration_seconds: Number.isFinite(video.duration) ? video.duration : null,
          width: video.videoWidth,
          height: video.videoHeight
        });
        video.onerror = () => reject(new Error("Браузер не смог прочитать видео метаданные."));
        video.src = url;
      }).finally(() => URL.revokeObjectURL(url));
      creatorVideo = {
        filename: file.name.replace(/[\r\n]/g, "_"),
        size_bytes: file.size,
        media_type: file.type || "unknown",
        sha256: await sha256(file),
        ...metadata
      };
      $("creator-video-meta").textContent = creatorVideo.filename + " · " +
        formatDuration(creatorVideo.duration_seconds) + " · " + creatorVideo.width + "×" + creatorVideo.height +
        " · SHA-256 " + creatorVideo.sha256 + " · local only";
      $("creator-export").disabled = false;
    } catch (error) {
      creatorVideo = null;
      $("creator-video-meta").textContent = "Не удалось подготовить manifest: " + error.message;
      $("creator-export").disabled = true;
    }
  });

  $("creator-export").addEventListener("click", () => {
    if (!creatorVideo) return;
    if (!$("rights-confirm").checked) {
      $("creator-video-meta").textContent = "Сначала подтверди права на выбранные видео, аудио и голоса.";
      return;
    }
    const packageDraft = {
      schema_version: "krypton.creator-draft.v1",
      status: "DRAFT_ONLY",
      created_at: new Date().toISOString(),
      source_video: creatorVideo,
      language: $("creator-language").value,
      creative_brief: $("creator-caption").value.trim(),
      rights: { declaration: "OWNER_ASSERTED", independently_verified: false },
      transformations: {
        ai_remix: "NOT_RUN",
        stem_separation: "NOT_RUN",
        subtitles: "NOT_RUN",
        ru_en_translation: "NOT_RUN",
        aspect_ratio_9_16: "NOT_RENDERED"
      },
      publishing: { status: "NOT_PUBLISHED", destination_approval_required: true }
    };
    downloadText(JSON.stringify(packageDraft, null, 2), "krypton-creator-draft.json", "application/json");
    $("creator-video-meta").textContent += " · Draft manifest exported; no video rendered or uploaded.";
  });

  window.addEventListener("pagehide", () => {
    stopMicMonitor();
    if (screenRecorder && screenRecorder.state !== "inactive") {
      try { screenRecorder.stop(); } catch (_) {}
    } else if (screenStream) {
      screenStream.getTracks().forEach((track) => track.stop());
      screenStream = null;
    }
    revokeObjectUrl(voiceObjectUrl);
    revokeObjectUrl(screenObjectUrl);
  });

  refreshAll();
})();