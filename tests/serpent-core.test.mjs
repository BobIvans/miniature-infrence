import test from "node:test";
import assert from "node:assert/strict";
import {
  createProviderEntitlement, evaluateProviderEntitlement, selectProvider, quotaFailureAction,
  normalizeUsageReceipt, validateLocalArtifactRef, createTaskIntent, createPaymentIntent,
  evaluateTaxScenario, TAX_REFERENCE, EXECUTION_FLAGS
} from "../packages/serpent-core/index.mjs";

const base = {
  providerId: "gemini-api", providerClass: "official_free_api",
  accountOwnerId: "owner-1", tenantId: "tenant-1", projectRef: "gcp-project-1", status: "active"
};

test("provider registry rejects raw secrets", () => {
  assert.throws(() => createProviderEntitlement({ ...base, apiKey: "secret" }), /secrets/);
});
test("BYOK is tenant and owner bound", () => {
  const e = createProviderEntitlement({ ...base, providerClass: "customer_byok" });
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1" }).allowed, true);
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-2", accountOwnerId: "owner-1" }).reason, "cross_tenant_access_denied");
});
test("personal ChatGPT/Codex plan is owner-local, never customer-facing", () => {
  const e = createProviderEntitlement({ ...base, providerId: "codex-cli", providerClass: "personal_consumer_subscription" });
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1", runtime: "owner_local_cli" }).allowed, true);
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-2", runtime: "owner_local_cli" }).allowed, false);
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1", runtime: "owner_local_cli", customerFacing: true }).reason, "personal_subscription_not_resellable");
});
test("official free tier stays project-bound and is not resale by default", () => {
  const e = createProviderEntitlement(base);
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1", resale: true }).reason, "free_tier_resale_not_authorized");
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1", projectRef: "other-project" }).reason, "provider_project_mismatch");
});
test("commercial capacity requires explicit contract and rights", () => {
  assert.throws(() => createProviderEntitlement({ ...base, providerClass: "platform_owned_commercial" }), /contract evidence/);
  const e = createProviderEntitlement({ ...base, providerClass: "contracted_commercial", commercialUseAllowed: true, contractRef: "agreement-2026-01" });
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1", customerFacing: true }).resaleAllowed, true);
});
test("local open model requires license evidence and verified GPU for GPU jobs", () => {
  const e = createProviderEntitlement({ ...base, providerClass: "local_open_model", modelLicenseId: "apache-2.0-model-card", modelCommercialUseAllowed: true });
  assert.equal(evaluateProviderEntitlement(e, { tenantId: "tenant-1", accountOwnerId: "owner-1", requiresGpu: true }).reason, "gpu_hardware_not_verified");
});
test("429 and 403 pause the entitlement, do not rotate accounts", () => {
  assert.deepEqual(quotaFailureAction(429), {
    action: "pause_entitlement_and_surface_status", createNewAccount: false, rotateIdentity: false, retryAutomatically: false
  });
});
test("provider selection only uses entitlements eligible for this tenant and purpose", () => {
  const free = createProviderEntitlement(base);
  const local = createProviderEntitlement({
    ...base, providerId: "local-model", providerClass: "local_open_model",
    modelLicenseId: "apache-2.0-model-card", modelCommercialUseAllowed: true, hardwareVerified: true
  });
  assert.equal(selectProvider([free, local], {
    tenantId: "tenant-1", accountOwnerId: "owner-1", customerFacing: true, requiresGpu: true
  }).providerId, "local-model");
});
test("usage receipt counts cached input separately from committed output", () => {
  const receipt = normalizeUsageReceipt({
    taskId: "TASK-1", providerId: "gemini-api", modelId: "model-x",
    inputTokens: 1000, cachedInputTokens: 400, outputTokens: 200, codeOutputTokens: 150,
    costUsd: 0.02, costStatus: "measured", sourceClass: "official_free_api"
  });
  assert.equal(receipt.uncachedPrefillTokens, 600);
  assert.equal(receipt.committedOutputTokens, 200);
  assert.equal(receipt.codeOutputTokens, 150);
});
test("workspace refs reject Chrome profile and secret paths", () => {
  assert.throws(() => validateLocalArtifactRef({ workspaceId: "ws-1", relativePath: "AppData/Google/Chrome/User Data/Default/Cookies", userSelected: true }), /protected directory/);
  assert.throws(() => validateLocalArtifactRef({ workspaceId: "ws-1", relativePath: "../../.ssh/id_rsa", userSelected: true }), /absolute paths|protected directory/);
  assert.equal(validateLocalArtifactRef({ workspaceId: "ws-1", relativePath: "src/index.ts", userSelected: true }).contentRead, false);
});
test("food order and laundry appointment are drafts awaiting human approval", () => {
  for (const type of ["home.food_order", "home.laundry_schedule"]) {
    const intent = createTaskIntent({ type, tenantId: "tenant-1" });
    assert.equal(intent.status, "DRAFT_AWAITING_HUMAN");
    assert.equal(intent.externalExecution, false);
  }
});
test("music generation requires rights/consent evidence", () => {
  assert.equal(createTaskIntent({ type: "music.compose", tenantId: "tenant-1" }).status, "BLOCKED_MISSING_RIGHTS");
});
test("Web3 compute payment creates an unsigned and unsent draft", () => {
  const payment = createPaymentIntent({
    invoiceId: "INV-001", idempotencyKey: "idempotency-key-123456", amount: 5,
    currency: "USD", providerMode: "licensed_psp", recipientRef: "merchant-1", tenantId: "tenant-1"
  });
  assert.equal(payment.status, "DRAFT_AWAITING_HUMAN");
  assert.equal(payment.signingEnabled, false);
  assert.equal(payment.broadcastEnabled, false);
  assert.equal(payment.customerAssetCustody, false);
  assert.equal(payment.executionAuthority, "NONE");
  assert.equal(EXECUTION_FLAGS.send_enabled, false);
});
test("Swiss tax reference is not a blanket 1% regime", () => {
  assert.equal(TAX_REFERENCE.CH.blanketOnePercentRegime, false);
  assert.equal(evaluateTaxScenario({ jurisdiction: "CH" }).appliedCorporateRate, null);
});
test("UAE Free Zone zero rate requires adviser review and all qualifying conditions", () => {
  assert.equal(evaluateTaxScenario({
    jurisdiction: "AE", adviserReviewed: true, companyResidenceConfirmed: true,
    incomeClassificationConfirmed: true, freeZonePerson: true
  }).status, "REVIEW_REQUIRED");
  const approved = evaluateTaxScenario({
    jurisdiction: "AE", adviserReviewed: true, companyResidenceConfirmed: true,
    incomeClassificationConfirmed: true, freeZonePerson: true, substanceConfirmed: true,
    qualifyingIncomeConfirmed: true, transferPricingCompliant: true, electedOut: false
  });
  assert.equal(approved.appliedCorporateRate, 0);
  assert.equal(approved.appliedVatRate, 0.05);
});
