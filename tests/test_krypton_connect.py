import hashlib
import json
import unittest
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from krypton_connect.core import MAX_SUMMARY_CHARS, calculate_unit_economics, public_plans, redact_sensitive, summarize_selected_text
from krypton_connect.server import (
    LayaBridgeError,
    call_laya_draft,
    is_local_same_origin,
    validate_laya_base_url,
)

class LayaBridgeTests(unittest.TestCase):
    def test_only_explicit_loopback_urls_are_accepted(self):
        self.assertEqual(
            validate_laya_base_url("http://127.0.0.1:8765/"),
            "http://127.0.0.1:8765",
        )
        for value in ("https://example.com:8765", "http://example.com:8765",
                      "http://localhost:8765", "http://127.0.0.1",
                      "http://user:pass@127.0.0.1:8765", "http://127.0.0.1:8765/api"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_laya_base_url(value)

    def test_post_api_requires_same_origin_loopback(self):
        self.assertTrue(is_local_same_origin(
            "127.0.0.1:8766", "http://127.0.0.1:8766", 8766
        ))
        self.assertTrue(is_local_same_origin("127.0.0.1:8766", None, 8766))
        self.assertFalse(is_local_same_origin(
            "127.0.0.1:8766", "https://attacker.example", 8766
        ))
        self.assertFalse(is_local_same_origin(
            "127.0.0.1:8766", "http://127.0.0.1:8765", 8766
        ))
        self.assertFalse(is_local_same_origin(
            "127.0.0.1:8766", "http://127.0.0.2:8766", 8766
        ))
        self.assertFalse(is_local_same_origin(
            "attacker.example:8766", "http://attacker.example:8766", 8766
        ))

    def test_draft_is_forwarded_to_existing_laya_endpoint(self):
        captured = {}

        class DraftHandler(BaseHTTPRequestHandler):
            def do_POST(self):
                captured["path"] = self.path
                captured["payload"] = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                body = json.dumps({
                    "script": {"title": "Validated draft", "tasks": []},
                    "report": {"label": "VALIDATED_PLAN_ONLY", "execution": "NOT_STARTED",
                               "repo_sha": "a" * 40, "task_count": 0},
                    "requires_user_review": True,
                }).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, fmt, *args):
                pass

        upstream = ThreadingHTTPServer(("127.0.0.1", 0), DraftHandler)
        thread = Thread(target=upstream.serve_forever, daemon=True)
        thread.start()
        try:
            result = call_laya_draft(
                f"http://127.0.0.1:{upstream.server_port}",
                "Create a small local-first task plan",
                {"source_sha256": "b" * 64},
            )
        finally:
            upstream.shutdown()
            upstream.server_close()
            thread.join(timeout=2)

        self.assertEqual(captured["path"], "/api/laya/draft")
        self.assertEqual(captured["payload"]["transcript"], "Create a small local-first task plan")
        self.assertEqual(captured["payload"]["media_context"]["source_sha256"], "b" * 64)
        self.assertTrue(result["requires_user_review"])
        self.assertEqual(result["report"]["label"], "VALIDATED_PLAN_ONLY")

    def test_redirects_are_rejected(self):
        class RedirectHandler(BaseHTTPRequestHandler):
            def do_POST(self):
                self.send_response(302)
                self.send_header("Location", "https://example.invalid/should-not-be-followed")
                self.end_headers()

            def log_message(self, fmt, *args):
                pass

        upstream = ThreadingHTTPServer(("127.0.0.1", 0), RedirectHandler)
        thread = Thread(target=upstream.serve_forever, daemon=True)
        thread.start()
        try:
            with self.assertRaises(LayaBridgeError) as raised:
                call_laya_draft(f"http://127.0.0.1:{upstream.server_port}", "draft this task")
            self.assertEqual(raised.exception.status_code, 502)
            self.assertIn("redirects are forbidden", str(raised.exception))
        finally:
            upstream.shutdown()
            upstream.server_close()
            thread.join(timeout=2)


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
        source = (
            "Decision: keep live_enabled=false.\n"
            "Next step: test the draft.\n"
            "Risk: operator contract is unknown.\n"
            "Question: who owns support?"
        )
        result = summarize_selected_text(source, "selected export")
        self.assertEqual(result["source"]["sha256"], hashlib.sha256(source.encode()).hexdigest())
        refs = {
            x["source_ref"]
            for x in (
                result["decisions"]
                + result["next_actions"]
                + result["risks_and_blockers"]
                + result["open_questions"]
            )
        }
        for number in range(1, 5):
            self.assertTrue(any(ref.endswith(":L" + str(number)) for ref in refs))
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
