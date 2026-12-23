import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import vm from "node:vm";

const root = new URL("../", import.meta.url);
const mainHtml = await readFile(new URL("prototypes/krypton-control-center/index.html", root), "utf8");
const voiceHtml = await readFile(new URL("prototypes/krypton-control-center/provider-workstation.html", root), "utf8");
const providerSpec = await readFile(new URL("docs/product/KRYPTON_PROVIDER_AGGREGATION_AND_VOICE_WORKSTATION.md", root), "utf8");

function inlineScript(html, label) {
  const match = html.match(/<script>([\s\S]*?)<\/script>/);
  assert.ok(match, label + ": inline script is present");
  return match[1];
}

const mainJs = inlineScript(mainHtml, "Control Center");
const voiceJs = inlineScript(voiceHtml, "Provider Workstation");

test("main Control Center JavaScript parses", () => {
  assert.doesNotThrow(() => new vm.Script(mainJs, { filename: "control-center-inline.js" }));
});

test("Provider Workstation JavaScript parses", () => {
  assert.doesNotThrow(() => new vm.Script(voiceJs, { filename: "provider-workstation-inline.js" }));
});

test("main dashboard clearly discloses demo and frozen dispatch", () => {
  assert.match(mainHtml, /РЕЖИМ: ДЕМО/);
  assert.match(mainHtml, /4 GPU: НЕ ПОДКЛЮЧЕНЫ/);
  assert.match(mainHtml, /Dispatch: ЗАПРЕЩЁН/);
  assert.match(mainHtml, /PR #127: FROZEN/);
  assert.match(mainHtml, /Запустить 4 GPU[^<]*ЗАБЛОКИРОВАНО/);
});

test("GPU telemetry is synthetic and real launch is disabled", () => {
  assert.match(mainHtml, /MOCK · EXAMPLE/);
  assert.match(mainHtml, /AMD Instinct MI300X · CANDIDATE ONLY/);
  assert.match(mainHtml, /0 \/ 4/);
  assert.match(mainHtml, /NOT QUALIFIED/);
  assert.match(mainHtml, /Запустить 4 GPU · ЗАБЛОКИРОВАНО/);
  assert.match(mainHtml, /Реальный запуск заблокирован: PR #127 FROZEN/);
  assert.match(mainHtml, /id="simulate-gpu"/);
});

test("demo queue controls and global STOP are present", () => {
  for (const id of ["pause-queue", "resume-queue", "swarm-pause", "swarm-resume", "swarm-stop", "global-stop"]) {
    assert.ok(mainHtml.includes('id="' + id + '"'), "control present: " + id);
  }
  assert.match(mainJs, /Остановлено только локальное демо/);
});

test("Function Lab is marked demo-only and has no runtime dispatch", () => {
  assert.match(mainHtml, /AI Function Lab/);
  assert.match(mainHtml, /NO EXTERNAL EXECUTION/);
  assert.match(mainJs, /DEMO PASS; fixture only/);
  assert.match(mainHtml, /Запустить CI · недоступно/);
});

test("flashloan calculator includes premium basis points and break-even", () => {
  assert.match(mainHtml, /id="flashloan-premium-bps"/);
  assert.match(mainJs, /flashCost=size\*premium\/10000/);
  assert.match(mainJs, /breakEvenPct/);
  assert.match(mainHtml, /Только анализ\/симуляция/);
});

test("Web3 actions are paper/read-only and execution is disabled", () => {
  assert.match(mainHtml, /READ-ONLY \/ PAPER/);
  assert.match(mainHtml, /Execute route · disabled/);
  assert.match(mainHtml, /no signer/);
});

test("provider catalog separates user plan, BYOK, grants and commercial capacity", () => {
  for (const provider of ["OpenAI", "Codex CLI", "Lovable", "Picsart", "AMD"]) {
    assert.ok(voiceHtml.includes(provider), "provider listed: " + provider);
  }
  assert.match(voiceHtml, /Лимиты личного плана не продаются и не объединяются/);
  for (const supplyClass of ["USER_PLAN_DELEGATED", "CUSTOMER_BYOK", "OWNED_COMMERCIAL", "CONTRACTED_COMMERCIAL"]) {
    assert.ok(providerSpec.includes(supplyClass), "supply class defined: " + supplyClass);
  }
});

test("voice capture requires explicit user-selected media permissions", () => {
  assert.match(voiceJs, /getUserMedia\(\{audio:true\}\)/);
  assert.match(voiceJs, /getDisplayMedia\(\{video:true,audio:true\}\)/);
  assert.match(voiceHtml, /Начать запись/);
  assert.match(voiceJs, /recorder\.start\(10000\)/);
});

test("one-hour capture cap and resumable local storage safeguards exist", () => {
  assert.match(voiceJs, /3600000/);
  assert.match(voiceJs, /indexedDB\.open/);
  assert.match(voiceJs, /writeQueue=writeQueue\.then/);
  assert.match(voiceJs, /sha256Blob/);
  assert.match(voiceJs, /exportManifest/);
  assert.match(voiceJs, /deleteSession/);
});

test("browser prototypes prohibit outbound network connections", () => {
  assert.match(mainHtml, /connect-src 'none'/);
  assert.match(voiceHtml, /connect-src 'none'/);
  assert.doesNotMatch(mainJs, /\b(fetch|XMLHttpRequest|WebSocket|EventSource)\s*\(/);
  assert.doesNotMatch(voiceJs, /\b(fetch|XMLHttpRequest|WebSocket|EventSource)\s*\(/);
});

test("voice-to-code creates a TaskSpec preview but cannot dispatch", () => {
  assert.match(voiceHtml, /TASKSPEC_DRAFT/);
  assert.match(voiceJs, /dispatch_enabled:false/);
  assert.match(voiceJs, /requires_owner_approval:true/);
  assert.match(voiceJs, /external_calls:0/);
});

test("Russian navigation and roadmap remain available", () => {
  for (const text of ["Центр управления", "Голос", "Creator Studio", "Разработка", "Compute & Funding"]) {
    assert.ok(mainHtml.includes(text), "RU UI label present: " + text);
  }
  assert.match(mainHtml, /M0/);
  assert.match(mainHtml, /M8/);
});
