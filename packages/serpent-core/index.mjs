/**
 * Serpent AI policy core: dependency-free Node.js module.
 * No network, credentials, wallet signer, browser scraping, or payment sender.
 * Miniature Inference remains the sole scheduler and policy authority.
 */
export const PROVIDER_CLASSES = Object.freeze([
  "official_free_api", "customer_byok", "platform_owned_commercial",
  "contracted_commercial", "local_open_model", "personal_consumer_subscription",
  "promotional_credit", "research_grant"
]);
export const EXECUTION_FLAGS = Object.freeze({
  live_enabled: false, sign_enabled: false, send_enabled: false,
  borrow_enabled: false, custody_enabled: false, execution_authority: "NONE"
});
export const BLOCKED_ACTIONS = Object.freeze(new Set([
  "browser.cookie.read", "browser.session.read", "browser.password.read", "wallet.secret.read",
  "wallet.sign", "web3.transaction.broadcast", "web3.custody.accept",
  "finance.loan.disburse", "finance.credit_decision", "provider.quota.rotate_accounts",
  "provider.consumer_subscription.proxy", "provider.google_ai_mode.scrape",
  "provider.chatgpt_session.scrape", "device.hidden_capture", "agent.disable_policy"
]));
const SECRET_FIELD = /^(api_?key|access_?token|refresh_?token|password|secret|private_?key|seed_?phrase|cookie|session_?cookie)$/i;
const FORBIDDEN_PATH_PARTS = new Set([
  ".ssh", ".aws", ".azure", ".gnupg", ".config", "gcloud", "credentials",
  "wallet", "keystore", "chrome", "chromium", "user data", "login data",
  "cookies", "local state", ".env", "secrets", "private-keys"
]);
function assert(condition, message) { if (!condition) throw new TypeError(message); }
function finiteNonNegative(value, field) {
  assert(Number.isFinite(value) && value >= 0, field + " must be a non-negative finite number");
  return value;
}
function hasSecretFields(value) {
  if (!value || typeof value !== "object") return false;
  return Object.entries(value).some(([key, child]) =>
    SECRET_FIELD.test(key) || (child && typeof child === "object" && hasSecretFields(child)));
}
function safeId() { return Math.random().toString(36).slice(2, 10); }

/**
 * Store provider/project references only. Never store raw API keys.
 * Quotas must be imported from current provider dashboard/API evidence.
 */
export function createProviderEntitlement(input) {
  assert(input && typeof input === "object", "entitlement is required");
  assert(!hasSecretFields(input), "secrets must not enter the provider registry");
  assert(PROVIDER_CLASSES.includes(input.providerClass), "unsupported providerClass");
  assert(typeof input.providerId === "string" && input.providerId.trim(), "providerId is required");
  assert(typeof input.accountOwnerId === "string" && input.accountOwnerId.trim(), "accountOwnerId is required");
  assert(typeof input.tenantId === "string" && input.tenantId.trim(), "tenantId is required");
  const commercialUseAllowed = input.commercialUseAllowed === true;
  const contractRef = typeof input.contractRef === "string" && input.contractRef.trim() ? input.contractRef.trim() : null;
  if (["platform_owned_commercial", "contracted_commercial"].includes(input.providerClass)) {
    assert(commercialUseAllowed && contractRef, "commercial capacity requires explicit rights and contract evidence");
  }
  if (input.providerClass === "local_open_model") {
    assert(input.modelLicenseId && input.modelCommercialUseAllowed === true,
      "local model requires a verified commercial-use license record");
  }
  return Object.freeze({
    entitlementId: input.entitlementId || "ent_" + safeId(),
    providerId: input.providerId.trim(),
    providerClass: input.providerClass,
    accountOwnerId: input.accountOwnerId.trim(),
    tenantId: input.tenantId.trim(),
    projectRef: input.projectRef || null,
    status: input.status || "active",
    credentialRef: input.credentialRef || null,
    commercialUseAllowed,
    contractRef,
    modelLicenseId: input.modelLicenseId || null,
    modelCommercialUseAllowed: input.modelCommercialUseAllowed === true,
    quotaSnapshot: input.quotaSnapshot || null,
    observedAt: input.observedAt || null,
    verifiedAt: input.verifiedAt || null,
    hardwareVerified: input.hardwareVerified === true,
    runtime: input.runtime || "api"
  });
}

/** Evaluates one entitlement for one tenant; never rotates other accounts on quota exhaustion. */
export function evaluateProviderEntitlement(entitlement, request) {
  const deny = (reason) => ({ allowed: false, reason, billable: false });
  if (!entitlement || entitlement.status !== "active") return deny("entitlement_inactive");
  if (!request || !request.tenantId || !request.accountOwnerId) return deny("request_identity_missing");
  if (entitlement.tenantId !== request.tenantId) return deny("cross_tenant_access_denied");
  switch (entitlement.providerClass) {
    case "personal_consumer_subscription":
      if (request.accountOwnerId !== entitlement.accountOwnerId) return deny("personal_subscription_owner_mismatch");
      if (request.runtime !== "owner_local_cli") return deny("personal_subscription_owner_local_only");
      if (request.customerFacing === true || request.resale === true) return deny("personal_subscription_not_resellable");
      return { allowed: true, reason: "owner_local_personal_use", billable: false, resaleAllowed: false };
    case "customer_byok":
      if (request.accountOwnerId !== entitlement.accountOwnerId) return deny("byok_owner_mismatch");
      return { allowed: true, reason: "customer_owned_key_in_own_tenant", billable: true, resaleAllowed: false };
    case "official_free_api":
      if (request.projectRef && entitlement.projectRef !== request.projectRef) return deny("provider_project_mismatch");
      if (request.resale === true && !entitlement.commercialUseAllowed) return deny("free_tier_resale_not_authorized");
      if (request.customerFacing === true && !entitlement.commercialUseAllowed) return deny("customer_facing_use_requires_terms_review");
      return { allowed: true, reason: "official_project_scoped_free_tier", billable: false, resaleAllowed: false };
    case "platform_owned_commercial":
    case "contracted_commercial":
      if (!entitlement.commercialUseAllowed || !entitlement.contractRef) return deny("commercial_rights_not_evidenced");
      return { allowed: true, reason: "commercial_capacity_rights_verified", billable: true, resaleAllowed: true };
    case "local_open_model":
      if (!entitlement.modelCommercialUseAllowed || !entitlement.modelLicenseId) return deny("model_license_not_verified");
      if (!entitlement.hardwareVerified && request.requiresGpu === true) return deny("gpu_hardware_not_verified");
      return { allowed: true, reason: "local_model_license_and_hardware_scope_checked", billable: true, resaleAllowed: true };
    case "promotional_credit":
      if (request.resale === true || request.customerFacing === true) return deny("promotional_credit_not_resellable_by_default");
      return { allowed: true, reason: "owner_project_internal_use_only", billable: false, resaleAllowed: false };
    case "research_grant":
      if (request.resale === true || request.customerFacing === true) return deny("research_grant_not_commercial_capacity");
      return { allowed: true, reason: "grant_scope_internal_research_only", billable: false, resaleAllowed: false };
    default: return deny("unknown_provider_class");
  }
}
export function selectProvider(entitlements, request) {
  for (const entitlement of entitlements || []) {
    const decision = evaluateProviderEntitlement(entitlement, request);
    if (decision.allowed) return { entitlementId: entitlement.entitlementId, providerId: entitlement.providerId, ...decision };
  }
  return { allowed: false, reason: "no_eligible_provider", billable: false };
}
export function quotaFailureAction(statusCode) {
  if (statusCode === 429 || statusCode === 403) return Object.freeze({
    action: "pause_entitlement_and_surface_status",
    createNewAccount: false, rotateIdentity: false, retryAutomatically: false
  });
  return Object.freeze({ action: "record_error", createNewAccount: false, rotateIdentity: false, retryAutomatically: false });
}

/** Cached input is not newly generated output. All counters are explicit. */
export function normalizeUsageReceipt(input) {
  assert(input && !hasSecretFields(input), "usage receipt must not contain credentials or secrets");
  const inputTokens = finiteNonNegative(input.inputTokens, "inputTokens");
  const cachedInputTokens = finiteNonNegative(input.cachedInputTokens || 0, "cachedInputTokens");
  const outputTokens = finiteNonNegative(input.outputTokens, "outputTokens");
  const codeOutputTokens = finiteNonNegative(input.codeOutputTokens || 0, "codeOutputTokens");
  assert(cachedInputTokens <= inputTokens, "cached input cannot exceed total input");
  assert(codeOutputTokens <= outputTokens, "code output cannot exceed committed output");
  return Object.freeze({
    taskId: input.taskId || null, providerId: input.providerId, modelId: input.modelId,
    inputTokens, cachedInputTokens, uncachedPrefillTokens: inputTokens - cachedInputTokens,
    committedOutputTokens: outputTokens, codeOutputTokens,
    reasoningOutputTokens: finiteNonNegative(input.reasoningOutputTokens || 0, "reasoningOutputTokens"),
    costUsd: input.costUsd == null ? null : finiteNonNegative(input.costUsd, "costUsd"),
    costStatus: input.costStatus || "unpriced", sourceClass: input.sourceClass,
    observedAt: input.observedAt || new Date().toISOString(), synthetic: input.synthetic === true
  });
}

/** Only explicitly selected workspace-relative paths may be referenced. No Chrome profile or secrets. */
export function validateLocalArtifactRef(ref) {
  assert(ref && typeof ref.workspaceId === "string" && ref.workspaceId, "workspaceId is required");
  assert(typeof ref.relativePath === "string" && ref.relativePath.trim(), "relativePath is required");
  const path = ref.relativePath.replaceAll("\\", "/");
  assert(!path.startsWith("/") && !/^[a-zA-Z]:/.test(path), "absolute paths are not accepted");
  const segments = path.split("/").filter(Boolean).map(part => part.toLowerCase());
  assert(segments.every(part => part !== ".." && !FORBIDDEN_PATH_PARTS.has(part)), "path leaves workspace or targets a protected directory");
  assert(ref.userSelected === true, "file reference must be explicitly user-selected");
  return Object.freeze({ workspaceId: ref.workspaceId, relativePath: path, userSelected: true, contentRead: false });
}

export const TASK_TYPES = Object.freeze([
  "software.code", "software.test", "music.compose", "music.lyrics_translate", "media.video_edit",
  "home.food_order", "home.laundry_schedule", "home.delivery_track", "calendar.schedule",
  "compute.quote", "web3.compute_payment", "finance.compare_funding"
]);
const HUMAN_CONFIRMATION_TASKS = new Set([
  "home.food_order", "home.laundry_schedule", "home.delivery_track", "calendar.schedule", "web3.compute_payment"
]);
export function createTaskIntent(input) {
  assert(input && TASK_TYPES.includes(input.type), "unsupported task type");
  if (BLOCKED_ACTIONS.has(input.type)) throw new Error("blocked_action");
  const requiresHumanApproval = HUMAN_CONFIRMATION_TASKS.has(input.type) || input.externalSideEffect === true;
  if (input.type === "music.compose" && input.rightsConfirmed !== true) {
    return Object.freeze({ status: "BLOCKED_MISSING_RIGHTS", externalExecution: false, requiresHumanApproval: true });
  }
  return Object.freeze({
    intentId: input.intentId || "task_" + safeId(), type: input.type, tenantId: input.tenantId,
    sourceRefs: Array.isArray(input.sourceRefs) ? input.sourceRefs : [],
    status: requiresHumanApproval ? "DRAFT_AWAITING_HUMAN" : "DRAFT",
    externalExecution: false, requiresHumanApproval, scheduler: "Miniature Inference",
    createdAt: input.createdAt || new Date().toISOString()
  });
}
export function createPaymentIntent(input) {
  assert(input && typeof input.invoiceId === "string" && input.invoiceId, "invoiceId is required");
  assert(typeof input.idempotencyKey === "string" && input.idempotencyKey.length >= 16, "idempotencyKey must be at least 16 characters");
  assert(Number.isFinite(input.amount) && input.amount > 0, "amount must be positive");
  assert(typeof input.currency === "string" && /^[A-Z]{3}$/.test(input.currency), "currency must be an ISO 4217 code");
  assert(["licensed_psp", "user_wallet_provider"].includes(input.providerMode), "providerMode must be licensed_psp or user_wallet_provider");
  assert(input.recipientRef && input.tenantId, "recipientRef and tenantId are required");
  return Object.freeze({
    paymentIntentId: input.paymentIntentId || "pay_" + safeId(),
    invoiceId: input.invoiceId, idempotencyKey: input.idempotencyKey, tenantId: input.tenantId,
    recipientRef: input.recipientRef, amount: input.amount, currency: input.currency,
    providerMode: input.providerMode, asset: input.asset || null, chain: input.chain || null,
    status: "DRAFT_AWAITING_HUMAN", customerAssetCustody: false,
    signingEnabled: false, broadcastEnabled: false, executionAuthority: "NONE"
  });
}
export const TAX_REFERENCE = Object.freeze({
  CH: Object.freeze({
    label: "Switzerland",
    corporateTax: "Federal 8.5% nominal on after-tax profit plus cantonal/communal taxes; combined effective rate varies by location.",
    federalNominalProfitRate: 0.085, vatStandardRate: 0.081, blanketOnePercentRegime: false,
    officialSources: [
      "https://www.kmu.admin.ch/en/taxation-of-share-capital-companies",
      "https://www.estv.admin.ch/en/vat-rates-switzerland"
    ]
  }),
  AE: Object.freeze({
    label: "United Arab Emirates",
    corporateTax: "0% up to AED 375,000 taxable income under the ordinary regime; 9% above. Qualifying Free Zone Persons: 0% qualifying income and 9% non-qualifying taxable income, subject to conditions.",
    ordinaryZeroBandAed: 375000, ordinaryRateAboveBand: 0.09,
    qualifyingFreeZoneRate: 0, nonQualifyingFreeZoneRate: 0.09, vatStandardRate: 0.05,
    blanketZeroTaxRegime: false,
    freeZoneConditions: ["adequate UAE substance", "qualifying income", "transfer-pricing compliance", "no election out of the regime"],
    officialSources: [
      "https://tax.gov.ae/en/faq.aspx?keyword=Free+Zone+Person",
      "https://tax.gov.ae/en/faq.aspx?keyword=What+is+the+standard+rate+of+VAT+in+the+UAE%3F"
    ]
  })
});
export function evaluateTaxScenario(input) {
  assert(input && ["CH", "AE"].includes(input.jurisdiction), "jurisdiction must be CH or AE");
  if (input.adviserReviewed !== true || input.companyResidenceConfirmed !== true || input.incomeClassificationConfirmed !== true) {
    return Object.freeze({ jurisdiction: input.jurisdiction, status: "REFERENCE_ONLY_NOT_TAX_ADVICE", appliedCorporateRate: null, appliedVatRate: null });
  }
  if (input.jurisdiction === "AE" && input.freeZonePerson === true) {
    const qualifies = input.substanceConfirmed === true && input.qualifyingIncomeConfirmed === true &&
      input.transferPricingCompliant === true && input.electedOut !== true;
    if (!qualifies) return Object.freeze({ jurisdiction: "AE", status: "REVIEW_REQUIRED", appliedCorporateRate: null, appliedVatRate: TAX_REFERENCE.AE.vatStandardRate });
    return Object.freeze({ jurisdiction: "AE", status: "ADVISER_REVIEWED_QUALIFYING_FREE_ZONE", appliedCorporateRate: 0, appliedVatRate: TAX_REFERENCE.AE.vatStandardRate });
  }
  return Object.freeze({ jurisdiction: input.jurisdiction, status: "ADVISER_REVIEWED_BUT_CALCULATION_OUT_OF_SCOPE", appliedCorporateRate: null, appliedVatRate: TAX_REFERENCE[input.jurisdiction].vatStandardRate });
}
