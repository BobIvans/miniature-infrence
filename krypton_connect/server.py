"""Loopback-only preview server for Krypton Connect."""
from __future__ import annotations

import argparse
import ipaddress
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from decimal import Decimal, InvalidOperation
from urllib.request import HTTPRedirectHandler
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from .core import MAX_SUMMARY_CHARS, PLANS, calculate_unit_economics, economics_json, public_plans, summarize_selected_text

WEB = Path(__file__).parent / "web"
MAX_BODY = 256_000
MAX_LAYA_RESPONSE = 1_000_000
def _is_loopback_host(hostname: str | None) -> bool:
    if hostname is None:
        return False
    try:
        return ipaddress.ip_address(hostname).is_loopback
    except ValueError:
        return False


def is_local_same_origin(host_header: str, origin_header: str | None, server_port: int) -> bool:
    """Reject browser POSTs not addressed to this loopback origin; allow local CLI clients."""
    try:
        host = urllib.parse.urlsplit("//" + host_header)
        if not _is_loopback_host(host.hostname) or host.port != server_port:
            return False
        if origin_header is None:
            return True
        origin = urllib.parse.urlsplit(origin_header)
        return (
            origin.scheme == "http"
            and _is_loopback_host(origin.hostname)
            and origin.hostname == host.hostname
            and origin.port == server_port
            and origin.username is None
            and origin.password is None
            and not origin.query
            and not origin.fragment
        )
    except ValueError:
        return False


class LayaBridgeError(RuntimeError):
    """Safe, user-facing error raised by the optional local Laya Desk bridge."""

    def __init__(self, status_code: int, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code


class _RejectLayaRedirect(HTTPRedirectHandler):
    handler_order = 1

    def redirect_request(self, req, fp, code, msg, headers, new_url):
        raise LayaBridgeError(502, "Laya Desk redirects are forbidden.")


def validate_laya_base_url(value: str) -> str:
    """Accept only an explicit HTTP loopback origin; never a remote provider URL."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Laya URL must be an explicit loopback HTTP URL.")
    parsed = urllib.parse.urlsplit(value.strip())
    try:
        port = parsed.port
    except ValueError as exc:
        raise ValueError("Laya URL contains an invalid port.") from exc
    if (
        parsed.scheme != "http"
        or not _is_loopback_host(parsed.hostname)
        or port is None
        or not 1024 <= port <= 65535
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError(
            "Laya URL must use an explicit loopback IP (127.0.0.1 or [::1]) "
            "without credentials, path, query or fragment."
        )
    return value.strip().rstrip("/")


def call_laya_draft(
    base_url: str,
    transcript: str,
    media_context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Forward user-selected text to Laya's validated, draft-only endpoint."""
    endpoint = validate_laya_base_url(base_url) + "/api/laya/draft"
    if not isinstance(transcript, str) or not transcript.strip() or len(transcript) > 6000:
        raise ValueError("AI request must contain 1..6000 characters.")
    if media_context is not None and not isinstance(media_context, dict):
        raise ValueError("media_context must be a JSON object.")
    payload: dict[str, Any] = {"transcript": transcript.strip()}
    if media_context is not None:
        payload["media_context"] = media_context
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _RejectLayaRedirect(),
    )
    try:
        with opener.open(request, timeout=100) as response:
            raw = response.read(MAX_LAYA_RESPONSE + 1)
    except LayaBridgeError:
        raise
    except urllib.error.HTTPError as exc:
        try:
            error_body = json.loads(exc.read(8192).decode("utf-8"))
            detail = error_body.get("error", "request rejected") if isinstance(error_body, dict) else "request rejected"
        except (UnicodeDecodeError, json.JSONDecodeError):
            detail = "request rejected"
        status = exc.code if exc.code in {400, 403, 409, 503} else 502
        raise LayaBridgeError(status, f"Laya Desk rejected the draft ({exc.code}): {str(detail)[:300]}") from exc
    except (OSError, TimeoutError, urllib.error.URLError) as exc:
        raise LayaBridgeError(
            503,
            "Laya Desk is not reachable. Start its loopback server on the configured port."
        ) from exc
    if len(raw) > MAX_LAYA_RESPONSE:
        raise LayaBridgeError(502, "Laya Desk response exceeded the 1 MB limit.")
    try:
        result = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise LayaBridgeError(502, "Laya Desk returned invalid JSON.") from exc
    if (
        not isinstance(result, dict)
        or not isinstance(result.get("script"), dict)
        or not isinstance(result.get("report"), dict)
        or result.get("requires_user_review") is not True
        or result["report"].get("label") != "VALIDATED_PLAN_ONLY"
        or result["report"].get("execution") != "NOT_STARTED"
    ):
        raise LayaBridgeError(502, "Laya Desk response did not satisfy the draft-only contract.")
    return result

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
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; connect-src 'self'; img-src 'self' data:; "
            "style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; "
            "base-uri 'none'; frame-ancestors 'none'; form-action 'none'",
        )
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status: int, payload: Any) -> None:
        self.send_bytes(status, encode(payload))

    def read_json(self) -> dict[str, Any]:
        if self.headers.get_content_type() != "application/json":
            raise ValueError("JSON API endpoints require Content-Type: application/json.")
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
                "local_laya_bridge_configured": bool(getattr(self.server, "laya_url", None)),
                "ai_task_drafts_only": True,
                "ai_task_execution_enabled": False,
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
        if not is_local_same_origin(
            self.headers.get("Host", ""),
            self.headers.get("Origin"),
            self.server.server_address[1],
        ):
            self.send_json(403, {"error": "same-origin loopback request required."})
            return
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
            elif path == "/api/ai/draft":
                transcript = data.get("transcript")
                media_context = data.get("media_context")
                result = call_laya_draft(
                    self.server.laya_url,
                    transcript,
                    media_context,
                )
                self.send_json(200, result)
            elif path == "/api/memory/summarize":
                text = data.get("text", "")
                if not isinstance(text, str) or len(text) > MAX_SUMMARY_CHARS:
                    raise ValueError("Selected text must be a string up to 100,000 characters.")
                self.send_json(200, summarize_selected_text(text, str(data.get("source_label", "selected-text"))))
            else:
                self.send_json(404, {"error": "Not found."})
        except LayaBridgeError as exc:
            self.send_json(exc.status_code, {"error": str(exc)})
        except (ValueError, KeyError, InvalidOperation) as exc:
            self.send_json(400, {"error": str(exc)})
        except Exception:
            self.send_json(500, {"error": "Internal preview error."})

def main() -> None:
    parser = argparse.ArgumentParser(description="Run the local Krypton Connect pilot preview.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument(
        "--laya-url",
        default=os.environ.get("KRYPTON_LAYA_URL", "http://127.0.0.1:8765"),
        help="existing Laya Desk loopback origin; no remote URLs are accepted",
    )
    args = parser.parse_args()
    try:
        laya_url = validate_laya_base_url(args.laya_url)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    try:
        address = ipaddress.ip_address(args.host)
    except ValueError as exc:
        raise SystemExit("--host must be a loopback IP address.") from exc
    if not address.is_loopback:
        raise SystemExit("Refusing to bind outside loopback; public deployment is not implemented.")
    if not 1024 <= args.port <= 65535:
        raise SystemExit("--port must be between 1024 and 65535.")
    server = ThreadingHTTPServer((str(address), args.port), Handler)
    server.laya_url = laya_url
    print("Krypton Connect local preview: http://%s:%s" % (address, args.port))
    print("Laya Desk draft bridge: %s (loopback only; plan drafts, no task execution)." % laya_url)
    print("No real eSIM, payments, external AI provider, wallet, or chain execution.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping preview.")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
