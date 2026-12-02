import hashlib
import unittest
from decimal import Decimal

from krypton_connect.core import MAX_SUMMARY_CHARS, calculate_unit_economics, public_plans, redact_sensitive, summarize_selected_text

class CatalogueTests(unittest.TestCase):
    def test_plans_are_preview_only(self):
        for plan in public_plans():
            self.assertFalse(plan["sellable"])
            self.assertEqual(plan["status"], "DESIGN_ONLY_NO_OPERATOR_CONTRACT")

    def test_no_unlimited_claim(self):
        for plan in public_plans():
            self.assertNotIn("unlimited", plan["description"].lower())

class EconomicsTests(unittest.TestCase):
    def test_creator_plan_reconciles(self):
        result = calculate_unit_economics("creator")
        self.assertEqual(result.gross_revenue_eur, Decimal("9.99"))
        self.assertEqual(result.net_revenue_eur, Decimal("8.26"))
        self.assertEqual(result.data_cost_eur, Decimal("2.00"))
        self.assertEqual(result.variable_cost_eur, Decimal("4.18"))
        self.assertEqual(result.contribution_eur, Decimal("4.07"))
        self.assertFalse(result.sellable)

    def test_high_wholesale_rate_can_destroy_margin(self):
        self.assertLess(calculate_unit_economics("power", Decimal("1.20")).contribution_eur, Decimal("0"))

    def test_negative_wholesale_rate_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_unit_economics("connect", Decimal("-0.01"))

    def test_unknown_plan_is_rejected(self):
        with self.assertRaises(KeyError):
            calculate_unit_economics("unlimited")

class MemoryTests(unittest.TestCase):
    def test_summary_has_hash_and_line_citations(self):
        source = "Decision: keep live_enabled=false.\nNext step: test the draft.\nRisk: operator contract is unknown.\nQuestion: who owns support?"
        result = summarize_selected_text(source, "selected export")
        self.assertEqual(result["source"]["sha256"], hashlib.sha256(source.encode()).hexdigest())
        refs = {x["source_ref"] for x in result["decisions"] + result["next_actions"] + result["risks_and_blockers"] + result["open_questions"]}
        for number in range(1, 5):
            self.assertIn(":" + "L" + str(number), {":" + ref.split(":L")[-1] for ref in refs})
        self.assertEqual(result["summary_type"], "EXTRACTIVE_NOT_LLM")

    def test_credentials_and_recovery_lines_are_redacted(self):
        raw = "api_key=sk-abcdefghijklmnop1234\nMy recovery phrase is: alpha beta gamma\nBearer abc.def.ghi"
        clean, count = redact_sensitive(raw)
        self.assertNotIn("sk-abcdefghijklmnop1234", clean)
        self.assertNotIn("alpha beta gamma", clean)
        self.assertNotIn("abc.def.ghi", clean)
        self.assertGreaterEqual(count, 3)

    def test_empty_and_oversized_input_are_rejected(self):
        with self.assertRaises(ValueError):
            summarize_selected_text("  ")
        with self.assertRaises(ValueError):
            summarize_selected_text("x" * (MAX_SUMMARY_CHARS + 1))

if __name__ == "__main__":
    unittest.main()
