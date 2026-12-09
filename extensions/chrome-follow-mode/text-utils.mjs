const WORD_RE = /[\p{L}\p{N}_'-]+/gu;

export function splitSentences(value) {
  const text = String(value ?? "").replace(/\r\n?/g, "\n");
  const matches = text.match(/[^.!?。！？\n]+(?:[.!?。！？]+|$)|\n+/gu) ?? [];
  return matches.map((part) => part.trim()).filter(Boolean);
}

export function wordRangeAt(text, charIndex) {
  const value = String(text ?? "");
  const index = Math.max(0, Math.min(Number(charIndex) || 0, value.length));
  WORD_RE.lastIndex = 0;
  let match;
  while ((match = WORD_RE.exec(value)) !== null) {
    const start = match.index;
    const end = start + match[0].length;
    if (index >= start && index <= end) {
      return { word: match[0], start, end };
    }
  }
  return null;
}

export function parseVoiceCommand(value) {
  let text = String(value ?? "")
    .toLocaleLowerCase()
    .replace(/[.,!?;:，。！？]/g, " ")
    .replace(/\s+/g, " ")
    .trim();

  for (const prefix of ["миниатюра ", "miniature "]) {
    if (text.startsWith(prefix)) text = text.slice(prefix.length).trim();
  }

  const commands = new Map([
    ["pause", ["пауза", "поставь на паузу", "останови чтение", "pause", "pause reading"]],
    ["resume", ["продолжай", "продолжить", "возобнови", "continue", "resume", "resume reading"]],
    ["stop", ["стоп", "останови", "прекрати", "stop", "stop reading"]],
    ["record_start", ["начни запись", "запиши", "start recording"]],
    ["record_pause", ["пауза записи", "приостанови запись", "pause recording"]],
    ["record_resume", ["продолжи запись", "возобнови запись", "resume recording"]],
    ["record_stop", ["закончи запись", "останови запись", "stop recording"]],
    ["mic_stop", ["выключи микрофон", "отключи микрофон", "stop microphone"]]
  ]);
  for (const [command, phrases] of commands) {
    if (phrases.includes(text)) return command;
  }
  return null;
}
