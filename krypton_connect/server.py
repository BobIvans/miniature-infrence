"""Loopback-only preview server for Krypton Connect."""
from __future__ import annotations

import argparse
import ipaddress
import json
from decimal import Decimal, InvalidOperation
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from .core import MAX_SUMMARY_CHARS, PLANS, calculate_unit_economics, economics_json, public_plans, summarize_selected_text

WEB = Path(__file__).parent / "web"
MAX_BODY = 256_000

def encode(payload: Any) -> bytes:
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

class Handler(BaseHTTPRequestHandler):
    server_version = "KryptonConnectPilot/0.1"

    def log_message(self, fmt: str, *args: object) -> None:
        return

    def send_bytes(self, status: int, body: bytes, content_type: str = "application/json; charset=utf-8") -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'self'; connect-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status: int, payload: Any) -> None:
        self.send_bytes(status, encode(payload))

    def read_json(self) -> dict[str, Any]:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError as exc:
            raise ValueError("Invalid Content-Length.") from exc
        if length < 1 or length > MAX_BODY:
            raise ValueError("Request body must be between 1 byte and 256 KB.")
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("Body must be valid UTF-8 JSON.") from exc
        if not isinstance(payload, dict):
            raise ValueError("JSON request body must be an object.")
        return payload

    def do_GET(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            self.send_bytes(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif path == "/api/health":
            self.send_json(200, {
                "status": "LOCAL_PREVIEW_ONLY",
                "esim_issuance_enabled": False,
                "payments_enabled": False,
                "external_provider_calls_enabled": False,
                "wallet_or_transaction_execution_enabled": False,
                "persistent_memory_store": False,
            })
        elif path == "/api/plans":
            self.send_json(200, {"plans": public_plans()})
        elif path == "/api/economics":
            self.send_json(200, {
                "assumptions": "ILLUSTRATIVE_NOT_QUOTED",
                "plans": [economics_json(calculate_unit_economics(p.plan_id)) for p in PLANS],
            })
        else:
            self.send_json(404, {"error": "Not found."})

    def do_POST(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0]
        try:
            data = self.read_json()
            if path == "/api/economics":
                plan_id = str(data.get("plan_id", "connect"))
                rate = Decimal(str(data.get("wholesale_data_eur_per_gb", "0.40")))
                if rate < 0 or rate > Decimal("100"):
                    raise ValueError("Wholesale price must be between 0 and 100 EUR/GB.")
                self.send_json(200, {
                    "assumptions": "ILLUSTRATIVE_NOT_QUOTED",
                    "result": economics_json(calculate_unit_economics(plan_id, rate)),
                })
            elif path == "/api/memory/summarize":
                text = data.get("text", "")
                if not isinstance(text, str) or len(text) > MAX_SUMMARY_CHARS:
                    raise ValueError("Selected text must be a string up to 100,000 characters.")
                self.send_json(200, summarize_selected_text(text, str(data.get("source_label", "selected-text"))))
            else:
                self.send_json(404, {"error": "Not found."})
        except (ValueError, KeyError, InvalidOperation) as exc:
            self.send_json(400, {"error": str(exc)})
        except Exception:
            self.send_json(500, {"error": "Internal preview error."})

def main() -> None:
    parser = argparse.ArgumentParser(description="Run the local Krypton Connect pilot preview.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    try:
        address = ipaddress.ip_address(args.host)
    except ValueError as exc:
        raise SystemExit("--host must be a loopback IP address.") from exc
    if not address.is_loopback:
        raise SystemExit("Refusing to bind outside loopback; public deployment is not implemented.")
    if not 1024 <= args.port <= 65535:
        raise SystemExit("--port must be between 1024 and 65535.")
    server = ThreadingHTTPServer((str(address), args.port), Handler)
    print("Krypton Connect local preview: http://%s:%s" % (address, args.port))
    print("No real eSIM, payments, provider API, wallet, or chain execution.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping preview.")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
