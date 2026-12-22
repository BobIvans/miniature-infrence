import test from "node:test";
import assert from "node:assert/strict";
import {
  createActionPlan,
  evaluateTypedDecision,
  classifyCommerceCategory,
  getFunctionRegistry,
  getDecisionCapacity,
  DecisionPolicyError,
} from "../packages/serpent-decisions/index.mjs";

const now = Date.parse("2026-12-22T18:00:00.000Z");
const base = {
  actionId: "action-001",
  requestId: "request-001",
  actorId: "owner-1",
  tenantId: "tenant-1",
  workspaceId: "workspace-1",
  functionId: "repo.inspect",
  target: { kind: "repository", ref: "BobIvans/miniature-infrence" },
  purpose: "Inspect the selected code path and return evidence.",
  requiredScopes: ["repo.read"],
  estimatedCostEurMinor: 0,
  maxSpendEurMinor: 0,
  reversible: true,
  validation: ["Pin exact repository SHA", "Return evidence refs"],
  idempotencyKey: "idem-001",
  source: { kind: "selected_context", ref: "ctx_001", sha256: "a".repeat(64) },
  createdAt: new Date(now).toISOString(),
  expiresAt: new Date(now + 5 * 60 * 1000).toISOString(),
};

test("registry exposes schemas, single owner, budgets, timeouts and retry semantics", () => {
  const registry = getFunctionRegistry();
  assert.ok(registry.length >= 8);
  assert.ok(registry.every((fn) => fn.ownerService && fn.timeoutMs > 0 && fn.testStatus === "TESTS_DEFINED"));
  assert.equal(registry.find((fn) => fn.id === "web3.payment.intent").decisionMode, "step_up");
});

test("YES records an approval for Miniature review but never dispatches", () => {
  const plan = createActionPlan(base, { now });
  const result = evaluateTypedDecision(plan, { choice: "YES", actorId: "owner-1" }, { now });
  assert.equal(result.status, "APPROVED_FOR_MINIATURE_REVIEW");
  assert.equal(result.dispatchAuthority, "NONE");
  assert.equal(result.grantRequired, true);
});

test("NO rejects the proposal", () => {
  const plan = createActionPlan(base, { now });
  const result = evaluateTypedDecision(plan, { choice: "NO", actorId: "owner-1" }, { now });
  assert.equal(result.status, "REJECTED");
});

test("EDIT requires rebuilding and revalidating the plan", () => {
  const plan = createActionPlan(base, { now });
  const result = evaluateTypedDecision(plan, { choice: "EDIT", actorId: "owner-1" }, { now });
  assert.equal(result.status, "EDIT_REQUIRED");
  assert.equal(result.mustRebuildPlan, true);
});

test("payment intent requires step-up and never creates a grant", () => {
  const plan = createActionPlan({
    ...base,
    functionId: "web3.payment.intent",
    target: { kind: "provider", ref: "licensed-psp-account" },
    requiredScopes: ["billing.payment_intent.prepare"],
    reversible: false,
    estimatedCostEurMinor: 0,
    maxSpendEurMinor: 0,
  }, { now });
  const result = evaluateTypedDecision(plan, { choice: "YES", actorId: "owner-1" }, { now });
  assert.equal(result.status, "STEP_UP_REQUIRED");
  assert.equal(result.dispatchAuthority, "NONE");
});

test("live trading, loans, token mint and arbitrary shell functions are denied", () => {
  for (const functionId of [
    "defi.flashloan.execute",
    "web3.transaction.sign",
    "web3.transaction.broadcast",
    "finance.loan.disburse",
    "prediction.market.place_order",
    "token.mint",
    "device.shell.execute",
  ]) {
    assert.throws(() => createActionPlan({ ...base, functionId }), (error) =>
      error instanceof DecisionPolicyError && error.code === "FUNCTION_DENIED");
  }
});

test("unknown functions, widened scopes and excess budget fail closed", () => {
  assert.throws(() => createActionPlan({ ...base, functionId: "agent.run_anything" }, { now }), /not registered/);
  assert.throws(() => createActionPlan({ ...base, requiredScopes: ["repo.read", "device.shell.execute"] }, { now }), /exactly match/);
  assert.throws(() => createActionPlan({
    ...base,
    functionId: "repo.run_tests",
    requiredScopes: ["repo.read", "repo.tests.run"],
    estimatedCostEurMinor: 101,
    maxSpendEurMinor: 101,
  }, { now }), /cap/);
});

test("expired plans, edited digests, and wrong decision actors are rejected", () => {
  const plan = createActionPlan(base, { now });
  assert.equal(evaluateTypedDecision(plan, { choice: "YES", actorId: "owner-1" }, { now: now + 16 * 60 * 1000 }).status, "EXPIRED");
  assert.throws(() => evaluateTypedDecision({ ...plan, purpose: "tampered" }, { choice: "YES", actorId: "owner-1" }, { now }), /digest mismatch/);
  assert.throws(() => evaluateTypedDecision(plan, { choice: "YES", actorId: "other-user" }, { now }), /does not match/);
});

test("plan TTL, secret fields and unsafe targets are rejected", () => {
  assert.throws(() => createActionPlan({ ...base, expiresAt: new Date(now + 60 * 60 * 1000).toISOString() }, { now }), /15 minutes/);
  assert.throws(() => createActionPlan({ ...base, apiKey: "nope" }, { now }), /Secret material/);
  assert.throws(() => createActionPlan({ ...base, target: { kind: "repository", ref: "https://u:p@example.com/repo" } }, { now }), /unsafe/);
});

test("commerce allowlist permits normal hotel, laundry, water and steel/glass goods only as drafts", () => {
  for (const category of ["hotel_service", "laundry_service", "water_filter", "stainless_steel_coffee", "glass_home_goods", "saas"]) {
    assert.equal(classifyCommerceCategory(category).status, "ALLOWED_FOR_DRAFT_ONLY");
  }
  for (const category of ["cannabis", "controlled_substance", "prescription_medicine", "psychoactive_smartshop_goods", "unapproved_supplement", "prediction_market_order", "token_issuance"]) {
    assert.equal(classifyCommerceCategory(category).status, "BLOCKED");
  }
  assert.equal(classifyCommerceCategory("unknown_product").status, "REVIEW_REQUIRED");
});

test("1000 is a pending proposal limit, not a live agent count", () => {
  const capacity = getDecisionCapacity();
  assert.equal(capacity.maxPendingProposals, 1000);
  assert.equal(capacity.recommendedActiveWorkers.max, 5);
  assert.match(capacity.meaning, /not live agent sessions/);
});
