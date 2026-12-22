/**
 * Provider-neutral typed decision and function registry for Krypton.
 *
 * This module validates proposals and owner decisions only. It does not execute
 * shell commands, dispatch workers, create payment intents, sign, send, borrow,
 * trade, publish, or persist an approval ledger. Miniature Inference remains the
 * sole control plane and must issue/persist any real ActionGrant separately.
 */
import { createHash, randomUUID } from "node:crypto";

export const DECISION_SCHEMA = "krypton.action-plan.v1";
export const DECISION_RECEIPT_SCHEMA = "krypton.typed-decision.v1";
export const POLICY_VERSION = "serpent-actions-2026-12-22.1";
export const MAX_PLAN_TTL_MS = 15 * 60 * 1000;
export const MAX_PENDING_PROPOSALS = 1000;
export const RECOMMENDED_ACTIVE_WORKERS = Object.freeze({ min: 3, max: 5 });

const defineFunction = (value) => Object.freeze({
  ...value,
  requiredScopes: Object.freeze([...value.requiredScopes]),
  inputSchema: Object.freeze({ ...value.inputSchema }),
  outputSchema: Object.freeze({ ...value.outputSchema }),
});

export const FUNCTION_REGISTRY = Object.freeze({
  "context.capture_selected": defineFunction({
    id: "context.capture_selected",
    title: "Capture selected browser context",
    ownerService: "SUPER_CONTEXT_WORKER",
    inputSchema: { type: "object", required: ["selectedText", "pageUrl"] },
    outputSchema: { type: "object", required: ["contextCardId", "contentSha256"] },
    requiredScopes: ["context.selected.capture"],
    riskTier: "low",
    decisionMode: "chat_confirmation",
    timeoutMs: 5000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "repo.inspect": defineFunction({
    id: "repo.inspect",
    title: "Inspect an explicitly selected repository",
    ownerService: "STUDIOUS_REPO_INTEL",
    inputSchema: { type: "object", required: ["repository", "baseSha", "query"] },
    outputSchema: { type: "object", required: ["contextPackId", "repoSha", "evidenceRefs"] },
    requiredScopes: ["repo.read"],
    riskTier: "low",
    decisionMode: "chat_confirmation",
    timeoutMs: 15000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "repo.run_tests": defineFunction({
    id: "repo.run_tests",
    title: "Run allow-listed tests in an isolated worktree",
    ownerService: "SUPER_CODING_WORKER",
    inputSchema: { type: "object", required: ["repository", "baseSha", "commands", "pathPrefixes"] },
    outputSchema: { type: "object", required: ["runId", "status", "artifactRefs"] },
    requiredScopes: ["repo.read", "repo.tests.run"],
    riskTier: "medium",
    decisionMode: "chat_confirmation",
    timeoutMs: 120000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 100,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "compute.quote": defineFunction({
    id: "compute.quote",
    title: "Quote available and contract-authorized compute",
    ownerService: "MINIATURE_PROVIDER_ROUTER",
    inputSchema: { type: "object", required: ["modelClass", "maxCostEurMinor"] },
    outputSchema: { type: "object", required: ["quoteId", "costStatus", "capacityStatus"] },
    requiredScopes: ["provider.quote.read"],
    riskTier: "low",
    decisionMode: "chat_confirmation",
    timeoutMs: 10000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "web3.payment.verify": defineFunction({
    id: "web3.payment.verify",
    title: "Prepare read-only payment receipt verification",
    ownerService: "STUDIOUS_WEB3_EVIDENCE",
    inputSchema: { type: "object", required: ["chain", "signature", "expectedPaymentIntentId"] },
    outputSchema: { type: "object", required: ["evidenceStatus", "receiptRef"] },
    requiredScopes: ["web3.payment.read"],
    riskTier: "low",
    decisionMode: "chat_confirmation",
    timeoutMs: 15000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "defi.flashloan.simulate": defineFunction({
    id: "defi.flashloan.simulate",
    title: "Run offline flashloan paper simulation",
    ownerService: "STUDIOUS_PAPER_RESEARCH",
    inputSchema: { type: "object", required: ["strategyRef", "marketSnapshotRef", "simulationOnly"] },
    outputSchema: { type: "object", required: ["scenarioId", "pnlStatus", "evidenceRefs"] },
    requiredScopes: ["web3.market.read", "defi.paper.simulate"],
    riskTier: "medium",
    decisionMode: "chat_confirmation",
    timeoutMs: 30000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 50,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "web3.payment.intent": defineFunction({
    id: "web3.payment.intent",
    title: "Prepare a customer payment intent (no charge or broadcast)",
    ownerService: "MINIATURE_BILLING",
    inputSchema: { type: "object", required: ["invoiceId", "amountEurMinor", "asset", "recipientRef"] },
    outputSchema: { type: "object", required: ["paymentIntentDraftId", "status"] },
    requiredScopes: ["billing.payment_intent.prepare"],
    riskTier: "high",
    decisionMode: "step_up",
    timeoutMs: 15000,
    retryPolicy: "never",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: false,
    externalSideEffect: true,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "commerce.order.prepare": defineFunction({
    id: "commerce.order.prepare",
    title: "Prepare a non-regulated commerce order draft",
    ownerService: "MINIATURE_COMMERCE",
    inputSchema: { type: "object", required: ["catalogCategory", "itemRef", "quantity", "deliveryWindow"] },
    outputSchema: { type: "object", required: ["orderDraftId", "status"] },
    requiredScopes: ["commerce.order.draft"],
    riskTier: "medium",
    decisionMode: "chat_confirmation",
    timeoutMs: 15000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "service.laundry.prepare": defineFunction({
    id: "service.laundry.prepare",
    title: "Prepare a hotel or customer laundry-service request",
    ownerService: "MINIATURE_SERVICE_DESK",
    inputSchema: { type: "object", required: ["propertyRef", "serviceWindow", "itemsSummary"] },
    outputSchema: { type: "object", required: ["serviceDraftId", "status"] },
    requiredScopes: ["service.laundry.draft"],
    riskTier: "medium",
    decisionMode: "chat_confirmation",
    timeoutMs: 15000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
  "service.hotel.prepare": defineFunction({
    id: "service.hotel.prepare",
    title: "Prepare a hotel guest-service request",
    ownerService: "MINIATURE_SERVICE_DESK",
    inputSchema: { type: "object", required: ["propertyRef", "roomRef", "requestType"] },
    outputSchema: { type: "object", required: ["serviceDraftId", "status"] },
    requiredScopes: ["service.hotel.draft"],
    riskTier: "medium",
    decisionMode: "chat_confirmation",
    timeoutMs: 15000,
    retryPolicy: "same_idempotency_key_once",
    budgetCapEurMinor: 0,
    idempotent: true,
    reversible: true,
    externalSideEffect: false,
    proposalOnly: true,
    testStatus: "TESTS_DEFINED",
  }),
});

export const DENIED_FUNCTIONS = Object.freeze({
  "web3.transaction.sign": "Wallet signing is never delegated to an agent.",
  "web3.transaction.broadcast": "Transaction broadcast requires a separate owner-controlled wallet flow.",
  "defi.flashloan.execute": "Live flashloan execution is outside this proposal-only module.",
  "finance.loan.disburse": "Automated lending or credit disbursement is not supported.",
  "prediction.market.place_order": "Prediction-market orders are not authorized.",
  "derivatives.create": "Financial derivatives issuance is not authorized.",
  "token.mint": "Token minting and public ticker issuance are not authorized.",
  "commerce.order.submit": "Order submission and payment require provider-hosted owner confirmation.",
  "ads.campaign.launch": "Ad launch and budget changes require a separate manual approval.",
  "device.shell.execute": "Arbitrary local shell execution is not supported by this module.",
});

export const COMMERCE_CATEGORIES = Object.freeze({
  allowed: Object.freeze([
    "hotel_service", "laundry_service", "food_delivery", "water_filter",
    "stainless_steel_coffee", "glass_home_goods", "non_regulated_home_goods", "saas",
  ]),
  blocked: Object.freeze([
    "cannabis", "controlled_substance", "prescription_medicine",
    "psychoactive_smartshop_goods", "unapproved_supplement", "betting",
    "derivative", "prediction_market_order", "token_issuance",
  ]),
});

export class DecisionPolicyError extends Error {
  constructor(message, code = "INVALID_DECISION_PLAN") {
    super(message);
    this.name = "DecisionPolicyError";
    this.code = code;
  }
}

function requireString(value, field, max = 256) {
  if (typeof value !== "string" || value.trim().length === 0 || value.length > max) {
    throw new DecisionPolicyError(field + " must be a non-empty string of at most " + max + " characters");
  }
  return value.trim();
}

function assertNoSecretFields(value, path = "input") {
  if (!value || typeof value !== "object") return;
  const secretKey = /^(api_?key|access_?token|refresh_?token|password|secret|private_?key|seed_?phrase|cookie|session_?cookie)$/i;
  for (const [key, child] of Object.entries(value)) {
    if (secretKey.test(key)) throw new DecisionPolicyError("Secret material is prohibited at " + path + "." + key, "SECRET_FIELD_REJECTED");
    if (child && typeof child === "object") assertNoSecretFields(child, path + "." + key);
  }
}

function stable(value) {
  if (Array.isArray(value)) return "[" + value.map(stable).join(",") + "]";
  if (value && typeof value === "object") {
    return "{" + Object.keys(value).sort().map((key) => JSON.stringify(key) + ":" + stable(value[key])).join(",") + "}";
  }
  return JSON.stringify(value);
}

function digest(value) {
  return createHash("sha256").update(stable(value)).digest("hex");
}

function parseTime(value, field) {
  const ms = Date.parse(value);
  if (!Number.isFinite(ms)) throw new DecisionPolicyError(field + " must be an ISO-8601 timestamp");
  return ms;
}

function exactSet(actual, expected) {
  if (!Array.isArray(actual) || actual.length !== expected.length) return false;
  const sortedExpected = [...expected].sort();
  return [...actual].sort().every((value, index) => value === sortedExpected[index]);
}

function validateTarget(target, allowedKinds) {
  if (!target || typeof target !== "object" || Array.isArray(target)) {
    throw new DecisionPolicyError("target must be an object");
  }
  const keys = Object.keys(target).sort();
  if (keys.join(",") !== "kind,ref") throw new DecisionPolicyError("target must contain exactly kind and ref");
  if (!allowedKinds.includes(target.kind)) throw new DecisionPolicyError("target kind is not allowed for this function");
  const ref = requireString(target.ref, "target.ref", 512);
  if (/[\u0000-\u001f]/.test(ref) || /:\/\/[^/]*@/.test(ref) || /[?&](token|key|secret|password)=/i.test(ref)) {
    throw new DecisionPolicyError("target.ref contains unsafe URL or credential material");
  }
  return Object.freeze({ kind: target.kind, ref });
}

export function classifyCommerceCategory(category) {
  const normalized = requireString(category, "catalogCategory", 80).toLowerCase();
  if (COMMERCE_CATEGORIES.blocked.includes(normalized)) {
    return Object.freeze({ status: "BLOCKED", category: normalized, reason: "regulated_or_financial_category_not_supported" });
  }
  if (COMMERCE_CATEGORIES.allowed.includes(normalized)) {
    return Object.freeze({ status: "ALLOWED_FOR_DRAFT_ONLY", category: normalized, execution: "NOT_CONNECTED" });
  }
  return Object.freeze({ status: "REVIEW_REQUIRED", category: normalized, reason: "category_not_allowlisted" });
}

export function createActionPlan(input, { now = Date.now() } = {}) {
  assertNoSecretFields(input);
  if (!input || typeof input !== "object" || Array.isArray(input)) throw new DecisionPolicyError("action plan input must be an object");
  const allowedFields = new Set([
    "actionId", "requestId", "actorId", "tenantId", "workspaceId", "functionId",
    "target", "purpose", "requiredScopes", "estimatedCostEurMinor", "maxSpendEurMinor",
    "reversible", "validation", "idempotencyKey", "source", "createdAt", "expiresAt",
  ]);
  const unknown = Object.keys(input).filter((key) => !allowedFields.has(key));
  if (unknown.length) throw new DecisionPolicyError("unknown plan fields: " + unknown.sort().join(","));
  const fn = FUNCTION_REGISTRY[input.functionId];
  if (!fn) {
    if (Object.hasOwn(DENIED_FUNCTIONS, input.functionId)) {
      throw new DecisionPolicyError(DENIED_FUNCTIONS[input.functionId], "FUNCTION_DENIED");
    }
    throw new DecisionPolicyError("function is not registered", "FUNCTION_NOT_REGISTERED");
  }
  const actionId = requireString(input.actionId, "actionId", 128);
  const requestId = requireString(input.requestId, "requestId", 128);
  const actorId = requireString(input.actorId, "actorId", 128);
  const tenantId = requireString(input.tenantId, "tenantId", 128);
  const workspaceId = requireString(input.workspaceId, "workspaceId", 128);
  const purpose = requireString(input.purpose, "purpose", 1200);
  const target = validateTarget(target = input.target, fn.targetKinds ?? ["workspace", "repository", "service", "provider", "chain", "market_snapshot"]);
  if (!exactSet(input.requiredScopes, fn.requiredScopes)) {
    throw new DecisionPolicyError("requiredScopes must exactly match the function registry", "SCOPE_MISMATCH");
  }
  if (!Number.isSafeInteger(input.estimatedCostEurMinor) || input.estimatedCostEurMinor < 0 ||
      !Number.isSafeInteger(input.maxSpendEurMinor) || input.maxSpendEurMinor < input.estimatedCostEurMinor) {
    throw new DecisionPolicyError("cost estimates must be non-negative integer euro cents");
  }
  if (input.maxSpendEurMinor > fn.budgetCapEurMinor) {
    throw new DecisionPolicyError("plan budget exceeds the function registry cap", "BUDGET_EXCEEDED");
  }
  if (typeof input.reversible !== "boolean" || input.reversible !== fn.reversible) {
    throw new DecisionPolicyError("reversible flag must match the function registry");
  }
  if (!Array.isArray(input.validation) || input.validation.length < 1 || input.validation.length > 12 ||
      input.validation.some((item) => typeof item !== "string" || !item.trim() || item.length > 240)) {
    throw new DecisionPolicyError("validation must contain 1..12 concise checks");
  }
  const idempotencyKey = requireString(input.idempotencyKey, "idempotencyKey", 128);
  const createdAt = input.createdAt ?? new Date(now).toISOString();
  const expiresAt = requireString(input.expiresAt, "expiresAt", 64);
  const createdMs = parseTime(createdAt, "createdAt");
  const expiresMs = parseTime(expiresAt, "expiresAt");
  if (createdMs > now + 30_000 || expiresMs <= now || expiresMs <= createdMs || expiresMs - createdMs > MAX_PLAN_TTL_MS) {
    throw new DecisionPolicyError("plan expiry must be in the future and no more than 15 minutes after creation", "PLAN_EXPIRED_OR_TTL_INVALID");
  }
  if (Math.abs(createdMs - now) > MAX_PLAN_TTL_MS) {
    throw new DecisionPolicyError("createdAt is outside the accepted clock window");
  }
  if (!input.source || typeof input.source !== "object" || Array.isArray(input.source)) {
    throw new DecisionPolicyError("source provenance is required");
  }
  const sourceKeys = Object.keys(input.source).sort();
  if (sourceKeys.join(",") !== "kind,ref,sha256") throw new DecisionPolicyError("source must contain exactly kind, ref and sha256");
  const source = {
    kind: requireString(input.source.kind, "source.kind", 40),
    ref: requireString(input.source.ref, "source.ref", 512),
    sha256: requireString(input.source.sha256, "source.sha256", 64).toLowerCase(),
  };
  if (!/^[a-f0-9]{64}$/.test(source.sha256)) throw new DecisionPolicyError("source.sha256 must be a SHA-256 digest");
  if (source.ref.includes("?") || source.ref.includes("#") || /:\/\/[^/]*@/.test(source.ref)) {
    throw new DecisionPolicyError("source.ref must not contain URL credentials, query strings or fragments");
  }
  const planBody = {
    schema: DECISION_SCHEMA,
    policyVersion: POLICY_VERSION,
    actionId,
    requestId,
    actorId,
    tenantId,
    workspaceId,
    functionId: fn.id,
    functionOwner: fn.ownerService,
    target,
    purpose,
    riskTier: fn.riskTier,
    decisionMode: fn.decisionMode,
    requiredScopes: [...fn.requiredScopes],
    estimatedCostEurMinor: input.estimatedCostEurMinor,
    maxSpendEurMinor: input.maxSpendEurMinor,
    reversible: fn.reversible,
    externalSideEffect: fn.externalSideEffect,
    timeoutMs: fn.timeoutMs,
    idempotent: fn.idempotent,
    retryPolicy: fn.retryPolicy,
    validation: [...input.validation],
    idempotencyKey,
    source,
    createdAt: new Date(createdMs).toISOString(),
    expiresAt: new Date(expiresMs).toISOString(),
    status: "DRAFT",
    dispatchAuthority: "NONE",
  };
  return Object.freeze({ ...planBody, actionDigest: digest(planBody) });
}

export function evaluateTypedDecision(plan, decision, { now = Date.now() } = {}) {
  if (!plan || typeof plan !== "object" || Array.isArray(plan)) throw new DecisionPolicyError("plan is required");
  const fn = FUNCTION_REGISTRY[plan.functionId];
  if (!fn || plan.schema !== DECISION_SCHEMA || plan.dispatchAuthority !== "NONE") {
    throw new DecisionPolicyError("plan is not a valid proposal-only action plan");
  }
  const { actionDigest, ...planBody } = plan;
  if (typeof actionDigest !== "string" || digest(planBody) !== actionDigest) {
    throw new DecisionPolicyError("action digest mismatch; edited plans must be rebuilt", "ACTION_DIGEST_MISMATCH");
  }
  const choice = requireString(decision?.choice, "decision.choice", 8).toUpperCase();
  const actorId = requireString(decision?.actorId, "decision.actorId", 128);
  const decidedAt = decision?.decidedAt ?? new Date(now).toISOString();
  const decidedMs = parseTime(decidedAt, "decision.decidedAt");
  if (actorId !== plan.actorId) throw new DecisionPolicyError("decision actor does not match the plan owner", "ACTOR_MISMATCH");
  if (!["YES", "EDIT", "NO"].includes(choice)) throw new DecisionPolicyError("choice must be YES, EDIT or NO");
  if (parseTime(plan.expiresAt, "plan.expiresAt") <= now || decidedMs > now + 30_000) {
    return Object.freeze({
      schema: DECISION_RECEIPT_SCHEMA, status: "EXPIRED", choice, actionId: plan.actionId,
      actionDigest, approverId: actorId, decidedAt: new Date(decidedMs).toISOString(),
      singleUse: true, dispatchAuthority: "NONE", reason: "plan_expired",
    });
  }
  const base = {
    schema: DECISION_RECEIPT_SCHEMA,
    decisionId: "decision_" + randomUUID(),
    actionId: plan.actionId,
    requestId: plan.requestId,
    actionDigest,
    approverId: actorId,
    choice,
    decidedAt: new Date(decidedMs).toISOString(),
    expiresAt: plan.expiresAt,
    singleUse: true,
    dispatchAuthority: "NONE",
    policyVersion: POLICY_VERSION,
  };
  if (choice === "NO") {
    return Object.freeze({ ...base, status: "REJECTED", reason: "owner_declined_action" });
  }
  if (choice === "EDIT") {
    return Object.freeze({ ...base, status: "EDIT_REQUIRED", reason: "edited_plan_must_be_revalidated", mustRebuildPlan: true });
  }
  if (fn.decisionMode === "denied" || DENIED_FUNCTIONS[plan.functionId]) {
    return Object.freeze({ ...base, status: "BLOCKED", reason: "function_denied_by_policy" });
  }
  if (fn.decisionMode === "step_up" || fn.externalSideEffect) {
    return Object.freeze({
      ...base,
      status: "STEP_UP_REQUIRED",
      reason: "external_or_financial_effect_requires_separate_owner_authorization",
      requiredAuthentication: ["provider_hosted_authorization", "passkey_or_security_key"],
    });
  }
  return Object.freeze({
    ...base,
    status: "APPROVED_FOR_MINIATURE_REVIEW",
    reason: "owner_decision_recorded_but_no_worker_grant_or_dispatch_created",
    grantRequired: true,
  });
}

export function getFunctionRegistry() {
  return Object.values(FUNCTION_REGISTRY).map((fn) => ({
    ...fn,
    requiredScopes: [...fn.requiredScopes],
    inputSchema: { ...fn.inputSchema },
    outputSchema: { ...fn.outputSchema },
  }));
}

export function getDecisionCapacity() {
  return Object.freeze({
    maxPendingProposals: MAX_PENDING_PROPOSALS,
    recommendedActiveWorkers: { ...RECOMMENDED_ACTIVE_WORKERS },
    meaning: "proposal queue capacity, not live agent sessions or parallel model requests",
  });
}
