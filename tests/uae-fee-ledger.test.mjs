import test from "node:test";
import assert from "node:assert/strict";
import {
  calculateAiTaskFee,
  calculatePaperFinancingQuote,
  getUaeTaxReference,
  FINANCING_EXECUTION_FLAGS,
  DEFAULT_AI_TASK_PLATFORM_FEE_RATE
} from "../packages/uae-fee-ledger/index.mjs";

test("USD 10 AI task uses a 1% platform fee, not a statutory tax", () => {
  const quote = calculateAiTaskFee({ subtotalUsd: 10, providerCostUsd: 0.04 });
  assert.equal(quote.platformFeeRate, 0.01);
  assert.equal(quote.platformFeeUsd, 0.1);
  assert.equal(quote.vatTreatment, "UNKNOWN");
  assert.equal(quote.customerTotalBeforeVatUsd, 10.1);
  assert.equal(quote.customerTotalUsd, null);
  assert.equal(quote.statutoryCorporateTaxCalculated, false);
  assert.equal(quote.statutoryTaxLabel, null);
  assert.equal(quote.externalChargeEnabled, false);
});

test("USD 1 fixed task fee is an alternative and is not added to the 1% default", () => {
  const quote = calculateAiTaskFee({
    subtotalUsd: 100,
    platformFeeMode: "fixed",
    fixedPlatformFeeUsd: 1
  });
  assert.equal(quote.platformFeeUsd, 1);
  assert.equal(quote.platformFeeMode, "fixed");
  assert.equal(quote.platformFeeRate, 0);
});

test("percentage plus fixed fee requires an explicit combined mode", () => {
  const quote = calculateAiTaskFee({
    subtotalUsd: 100,
    platformFeeMode: "percentage_plus_fixed",
    platformFeeRate: 0.01,
    fixedPlatformFeeUsd: 1,
    vatTreatment: "EXEMPT"
  });
  assert.equal(quote.platformFeeUsd, 2);
  assert.equal(quote.vatAmountUsd, 0);
  assert.equal(quote.customerTotalUsd, 102);
});

test("confirmed taxable treatment applies VAT separately to the task platform fee", () => {
  const quote = calculateAiTaskFee({
    subtotalUsd: 100,
    platformFeeRate: 0.01,
    vatTreatment: "TAXABLE",
    vatRate: 0.05
  });
  assert.equal(quote.platformFeeUsd, 1);
  assert.equal(quote.vatAmountUsd, 0.05);
  assert.equal(quote.customerTotalUsd, 101.05);
  assert.equal(quote.statutoryCorporateTaxCalculated, false);
});

test("paper lending quote separates simple interest, lender fee and platform fee", () => {
  const quote = calculatePaperFinancingQuote({
    principalUsd: 100,
    apr: 0.12,
    durationDays: 365,
    lenderFeeUsd: 2,
    paymentFeeUsd: 1,
    platformFeeMode: "percentage",
    platformFeeRate: 0.01
  });
  assert.equal(quote.status, "PAPER_ONLY_REGULATORY_REVIEW_REQUIRED");
  assert.equal(quote.interestUsd, 12);
  assert.equal(quote.platformFeeUsd, 1);
  assert.equal(quote.repaymentTotalBeforeVatUsd, 116);
  assert.equal(quote.repaymentTotalUsd, null);
  assert.equal(quote.platformFeeVatTreatment, "UNKNOWN");
  assert.equal(quote.executionFlags.loanDisbursementEnabled, false);
  assert.equal(quote.executionFlags.executionAuthority, "NONE");
});

test("USD 1 fixed financing fee is a separate alternative to the 1% fee", () => {
  const quote = calculatePaperFinancingQuote({
    principalUsd: 1000,
    durationDays: 30,
    platformFeeMode: "fixed",
    fixedPlatformFeeUsd: 1
  });
  assert.equal(quote.platformFeeUsd, 1);
  assert.equal(quote.platformFeeRate, 0);
  assert.equal(quote.repaymentTotalBeforeVatUsd, 1001);
});

test("fee VAT on a paper financing platform fee is separate from lending interest", () => {
  const quote = calculatePaperFinancingQuote({
    principalUsd: 100,
    apr: 0.12,
    durationDays: 365,
    platformFeeMode: "percentage",
    platformFeeRate: 0.01,
    platformFeeVatTreatment: "TAXABLE",
    platformFeeVatRate: 0.05,
    interestVatTreatment: "EXEMPT_REFERENCE"
  });
  assert.equal(quote.interestUsd, 12);
  assert.equal(quote.interestVatTreatment, "EXEMPT_REFERENCE");
  assert.equal(quote.platformFeeVatUsd, 0.05);
  assert.equal(quote.repaymentTotalUsd, 113.05);
});

test("financing execution remains completely disabled", () => {
  assert.deepEqual(FINANCING_EXECUTION_FLAGS, {
    paperOnly: true,
    lenderMatchingEnabled: false,
    borrowerSolicitationEnabled: false,
    creditDecisionEnabled: false,
    loanDisbursementEnabled: false,
    clientMoneyCustodyEnabled: false,
    walletSigningEnabled: false,
    paymentSettlementEnabled: false,
    executionAuthority: "NONE"
  });
});

test("UAE tax reference is reference-only and does not default to a 1% tax", () => {
  const reference = getUaeTaxReference();
  assert.equal(reference.jurisdiction, "AE");
  assert.equal(reference.corporateTax.thresholdAed, 375000);
  assert.equal(reference.corporateTax.standardRateBelowOrAtThreshold, 0);
  assert.equal(reference.corporateTax.standardRateAboveThreshold, 0.09);
  assert.equal(reference.vat.generalRate, 0.05);
  assert.equal(reference.status, "REFERENCE_ONLY_REQUIRES_ADVISER_REVIEW");
  assert.notEqual(DEFAULT_AI_TASK_PLATFORM_FEE_RATE, reference.corporateTax.standardRateAboveThreshold);
});

test("invalid amounts, fee rates and fee modes are rejected", () => {
  assert.throws(() => calculateAiTaskFee({ subtotalUsd: -1 }), /non-negative/);
  assert.throws(() => calculateAiTaskFee({ subtotalUsd: 10, platformFeeRate: 1.5 }), /between 0 and 1/);
  assert.throws(() => calculatePaperFinancingQuote({ principalUsd: 10, durationDays: 1.5 }), /integer/);
  assert.throws(() => calculateAiTaskFee({ subtotalUsd: 10, platformFeeMode: "auto" }), /unsupported/);
});

test("unknown VAT cannot be paired with an assumed rate", () => {
  assert.throws(() => calculateAiTaskFee({
    subtotalUsd: 10,
    vatTreatment: "UNKNOWN",
    vatRate: 0.05
  }), /omitted while VAT treatment is UNKNOWN/);
});
