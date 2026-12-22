/**
 * UAE/Dubai fee-ledger prototype for AI tasks and future financing scenarios.
 *
 * Reference calculator only. It does not determine legal tax liability, lend,
 * borrow, match parties, hold client money, charge cards, sign wallets or settle.
 * Miniature Inference remains the sole task/approval/budget authority.
 */

export const FEE_POLICY_VERSION = "uae-fee-ledger-2026-12-22.1";
export const DEFAULT_AI_TASK_PLATFORM_FEE_RATE = 0.01;
export const DEFAULT_AI_TASK_FIXED_FEE_USD = 0;
export const DEFAULT_FINANCING_PLATFORM_FEE_MODE = "percentage";
export const DEFAULT_FINANCING_PLATFORM_FEE_RATE = 0.01;
export const DEFAULT_FINANCING_FIXED_FEE_USD = 1;

export const FINANCING_EXECUTION_FLAGS = Object.freeze({
  paperOnly: true,
  lenderMatchingEnabled: false,
  borrowerSolicitationEnabled: false,
  creditDecisionEnabled: false,
  loanDisbursementEnabled: false,
  clientMoneyCustodyEnabled: false,
  walletSigningEnabled: false,
  paymentSettlementEnabled: false,
  executionAuthority: "NONE",
});

export const UAE_TAX_REFERENCE = Object.freeze({
  jurisdiction: "AE",
  market: "Dubai, United Arab Emirates",
  checkedAt: "2026-12-22",
  status: "REFERENCE_ONLY_REQUIRES_ADVISER_REVIEW",
  corporateTax: Object.freeze({
    standardRateBelowOrAtThreshold: 0,
    thresholdAed: 375000,
    standardRateAboveThreshold: 0.09,
    qualifyingFreeZoneIncomeRate: 0,
    nonQualifyingFreeZoneIncomeRate: 0.09,
    note: "Free-zone 0% treatment depends on Qualifying Free Zone Person and income conditions; incorporation alone is insufficient.",
  }),
  vat: Object.freeze({
    generalRate: 0.05,
    lendingInterestTreatment: "EXEMPT_REFERENCE",
    explicitFinancialServiceFeeTreatment: "TAXABLE_5_PERCENT_REFERENCE",
    note: "Actual treatment depends on the supply, entity, customer, place of supply and applicable rules.",
  }),
  sources: Object.freeze([
    "https://tax.gov.ae/en/faq.aspx?keyword=What+are+the+UAE+CT+rates",
    "https://u.ae/en/information-and-services/finance-and-investment/taxation/corporate-tax",
    "https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/VAT-sectors-En.pdf",
    "https://rulebook.centralbank.ae/en/rulebook/federal-decree-law-no-6-2025-regarding-central-bank-regulation-financial-institutions-and",
    "https://rulebook.centralbank.ae/en/rulebook/loan-based-crowdfunding-activities-regulation",
  ]),
});

function assert(condition, message) {
  if (!condition) throw new TypeError(message);
}

function finiteNonNegative(value, field) {
  assert(Number.isFinite(value) && value >= 0, field + " must be a non-negative finite number");
  return value;
}

function rate(value, field) {
  assert(Number.isFinite(value) && value >= 0 && value <= 1, field + " must be between 0 and 1");
  return value;
}

function toMinor(value, field) {
  finiteNonNegative(value, field);
  return Math.round((value + Number.EPSILON) * 100);
}

function fromMinor(value) {
  return Number((value / 100).toFixed(2));
}

function calculateVat(baseMinor, treatment, vatRate) {
  if (treatment === "UNKNOWN") {
    assert(vatRate === undefined || vatRate === null, "vatRate must be omitted while VAT treatment is UNKNOWN");
    return { status: "UNKNOWN", vatMinor: null, totalMinor: null };
  }
  if (treatment === "EXEMPT" || treatment === "ZERO_RATED") {
    return { status: treatment, vatMinor: 0, totalMinor: baseMinor };
  }
  assert(treatment === "TAXABLE", "vatTreatment must be UNKNOWN, EXEMPT, ZERO_RATED or TAXABLE");
  const appliedRate = rate(vatRate, "vatRate");
  const vatMinor = Math.round(baseMinor * appliedRate);
  return { status: "TAXABLE", vatMinor, totalMinor: baseMinor + vatMinor };
}

function platformFeeMinor({ baseMinor, mode, feeRate, fixedFeeMinor }) {
  assert(["none", "percentage", "fixed", "percentage_plus_fixed"].includes(mode), "unsupported platformFeeMode");
  if (mode === "none") return 0;
  if (mode === "fixed") return fixedFeeMinor;
  const percentage = Math.round(baseMinor * rate(feeRate, "platformFeeRate"));
  return mode === "percentage_plus_fixed" ? percentage + fixedFeeMinor : percentage;
}

/**
 * Calculates an AI coding/task invoice preview.
 * The default is a 1% platform service fee, not a statutory tax.
 * A USD 1 fixed fee is an alternative; it is not added unless selected.
 */
export function calculateAiTaskFee(input = {}) {
  const subtotalMinor = toMinor(input.subtotalUsd, "subtotalUsd");
  const providerCostMinor = toMinor(input.providerCostUsd ?? 0, "providerCostUsd");
  const mode = input.platformFeeMode ?? "percentage";
  const feeRate = input.platformFeeRate ?? DEFAULT_AI_TASK_PLATFORM_FEE_RATE;
  const fixedFeeMinor = toMinor(input.fixedPlatformFeeUsd ?? DEFAULT_AI_TASK_FIXED_FEE_USD, "fixedPlatformFeeUsd");

  const feeMinor = platformFeeMinor({
    baseMinor: subtotalMinor,
    mode,
    feeRate,
    fixedFeeMinor,
  });
  const beforeVatMinor = subtotalMinor + feeMinor;
  const vat = calculateVat(beforeVatMinor - subtotalMinor, input.vatTreatment ?? "UNKNOWN", input.vatRate);
  const grossMarginMinor = feeMinor - providerCostMinor;

  return Object.freeze({
    policyVersion: FEE_POLICY_VERSION,
    status: vat.status === "UNKNOWN" ? "QUOTE_BEFORE_VAT_TAX_REVIEW_REQUIRED" : "QUOTE_WITH_CONFIGURED_VAT_TREATMENT",
    currency: "USD",
    subtotalUsd: fromMinor(subtotalMinor),
    platformFeeMode: mode,
    platformFeeRate: mode === "percentage" || mode === "percentage_plus_fixed" ? feeRate : 0,
    fixedPlatformFeeUsd: mode === "fixed" || mode === "percentage_plus_fixed" ? fromMinor(fixedFeeMinor) : 0,
    platformFeeUsd: fromMinor(feeMinor),
    vatTreatment: vat.status,
    vatRate: input.vatTreatment === "TAXABLE" ? input.vatRate : null,
    vatAmountUsd: vat.vatMinor === null ? null : fromMinor(vat.vatMinor),
    customerTotalBeforeVatUsd: fromMinor(beforeVatMinor),
    customerTotalUsd: vat.totalMinor === null ? null : fromMinor(subtotalMinor + feeMinor + vat.vatMinor),
    providerCostUsd: fromMinor(providerCostMinor),
    platformGrossMarginBeforeTaxUsd: fromMinor(grossMarginMinor),
    statutoryCorporateTaxCalculated: false,
    statutoryTaxLabel: null,
    externalChargeEnabled: false,
  });
}

/**
 * Produces a paper-only simple-interest scenario for product/economics review.
 * APR is a decimal (0.12 = 12%); compounding, lender eligibility and legality
 * are deliberately not inferred. No transaction or offer is created.
 */
export function calculatePaperFinancingQuote(input = {}) {
  const principalMinor = toMinor(input.principalUsd, "principalUsd");
  const lenderFeeMinor = toMinor(input.lenderFeeUsd ?? 0, "lenderFeeUsd");
  const paymentFeeMinor = toMinor(input.paymentFeeUsd ?? 0, "paymentFeeUsd");
  const durationDays = finiteNonNegative(input.durationDays, "durationDays");
  assert(Number.isInteger(durationDays), "durationDays must be an integer");
  const apr = rate(input.apr ?? 0, "apr");
  const interestMinor = Math.round(principalMinor * apr * (durationDays / 365));
  const mode = input.platformFeeMode ?? DEFAULT_FINANCING_PLATFORM_FEE_MODE;
  const fixedFeeMinor = toMinor(input.fixedPlatformFeeUsd ?? DEFAULT_FINANCING_FIXED_FEE_USD, "fixedPlatformFeeUsd");
  const platformFeeMinorValue = platformFeeMinor({
    baseMinor: principalMinor,
    mode,
    feeRate: input.platformFeeRate ?? DEFAULT_FINANCING_PLATFORM_FEE_RATE,
    fixedFeeMinor,
  });

  const platformFeeVat = calculateVat(
    platformFeeMinorValue,
    input.platformFeeVatTreatment ?? "UNKNOWN",
    input.platformFeeVatRate,
  );
  const beforeVatMinor = principalMinor + interestMinor + lenderFeeMinor + paymentFeeMinor + platformFeeMinorValue;

  return Object.freeze({
    policyVersion: FEE_POLICY_VERSION,
    status: "PAPER_ONLY_REGULATORY_REVIEW_REQUIRED",
    currency: "USD",
    principalUsd: fromMinor(principalMinor),
    apr,
    durationDays,
    simpleInterestAssumption: "ACT_365_SIMPLE_NO_COMPOUNDING",
    interestUsd: fromMinor(interestMinor),
    interestVatTreatment: input.interestVatTreatment ?? "UNKNOWN",
    lenderFeeUsd: fromMinor(lenderFeeMinor),
    paymentFeeUsd: fromMinor(paymentFeeMinor),
    platformFeeMode: mode,
    platformFeeRate: mode === "percentage" || mode === "percentage_plus_fixed"
      ? (input.platformFeeRate ?? DEFAULT_FINANCING_PLATFORM_FEE_RATE) : 0,
    fixedPlatformFeeUsd: mode === "fixed" || mode === "percentage_plus_fixed" ? fromMinor(fixedFeeMinor) : 0,
    platformFeeUsd: fromMinor(platformFeeMinorValue),
    platformFeeVatTreatment: platformFeeVat.status,
    platformFeeVatUsd: platformFeeVat.vatMinor === null ? null : fromMinor(platformFeeVat.vatMinor),
    repaymentTotalBeforeVatUsd: fromMinor(beforeVatMinor),
    repaymentTotalUsd: platformFeeVat.totalMinor === null
      ? null
      : fromMinor(beforeVatMinor + platformFeeVat.vatMinor),
    executionFlags: FINANCING_EXECUTION_FLAGS,
  });
}

/** Corporate tax reference only: never calculates a company tax liability. */
export function getUaeTaxReference() {
  return UAE_TAX_REFERENCE;
}
