import test from "node:test";
import assert from "node:assert/strict";
import { splitSentences, wordRangeAt, parseVoiceCommand } from "../text-utils.mjs";

test("sentence splitting keeps Russian and English punctuation", () => {
  assert.deepEqual(
    splitSentences("Привет! How are you? Всё хорошо."),
    ["Привет!", "How are you?", "Всё хорошо."]
  );
});

test("word range handles unicode character positions", () => {
  assert.deepEqual(wordRangeAt("Привет, мир!", 9), {
    word: "мир",
    start: 8,
    end: 11
  });
});

test("voice commands support Russian, English and optional wake phrase", () => {
  assert.equal(parseVoiceCommand("Миниатюра, пауза"), "pause");
  assert.equal(parseVoiceCommand("continue"), "resume");
  assert.equal(parseVoiceCommand("стоп"), "stop");
  assert.equal(parseVoiceCommand("Начни запись"), "record_start");
  assert.equal(parseVoiceCommand("пауза записи"), "record_pause");
  assert.equal(parseVoiceCommand("продолжи запись"), "record_resume");
  assert.equal(parseVoiceCommand("останови запись"), "record_stop");
  assert.equal(parseVoiceCommand("выключи микрофон"), "mic_stop");
  assert.equal(parseVoiceCommand("это моя новая мысль"), null);
});
