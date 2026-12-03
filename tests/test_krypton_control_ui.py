from __future__ import annotations

from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.error import HTTPError
from urllib.request import urlopen

import pytest

from inference_factory.laya.desk import LayaDeskHandler


def test_krypton_control_center_assets_are_served_with_local_security_headers():
    ui_root = Path(__file__).resolve().parents[1] / "tools" / "laya_desk"
    server = ThreadingHTTPServer(("127.0.0.1", 0), LayaDeskHandler)
    server.ui_root = ui_root.resolve()
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base_url = "http://127.0.0.1:" + str(server.server_address[1])

    try:
        for path, content_type in (
            ("/krypton.html", "text/html"),
            ("/krypton.js", "javascript"),
            ("/krypton.css", "text/css"),
        ):
            with urlopen(base_url + path, timeout=3) as response:
                body = response.read()
                assert response.status == 200
                assert response.headers["Content-Type"].startswith(content_type)
                assert response.headers["Cache-Control"] == "no-store"
                assert response.headers["X-Content-Type-Options"] == "nosniff"
                assert "default-src 'self'" in response.headers["Content-Security-Policy"]
                assert body

        with pytest.raises(HTTPError) as error:
            urlopen(base_url + "/not-allowlisted.js", timeout=3)
        assert error.value.code == 404
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
