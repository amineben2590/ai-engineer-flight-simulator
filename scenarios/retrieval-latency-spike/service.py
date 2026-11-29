"""Synthetic HTTP services for the retrieval latency scenario."""

import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError
from urllib.request import urlopen

ROLE = sys.argv[1] if len(sys.argv) > 1 else "model-gateway"
DELAY_MS = int(os.environ.get("RETRIEVAL_DELAY_MS", "0"))


class ScenarioHandler(BaseHTTPRequestHandler):
    """Serve a fixed passage and report upstream retrieval time."""

    def do_GET(self) -> None:
        """Route synthetic health and retrieval requests."""
        if self.path == "/health":
            self.send_json(200, {"status": "ok"})
            return

        if ROLE == "vector-store" and self.path == "/retrieve":
            time.sleep(DELAY_MS / 1000)
            self.send_json(200, {"passage": "La serre ouvre à 9 h."})
        elif ROLE == "model-gateway" and self.path == "/ask":
            started = time.monotonic()
            try:
                url = "http://vector-store:8080/retrieve"
                with urlopen(url, timeout=5) as upstream:
                    data = json.load(upstream)
            except (URLError, TimeoutError):
                self.send_json(502, {"error": "retrieval unavailable"})
                return
            elapsed_ms = round((time.monotonic() - started) * 1000)
            self.send_json(200, {"answer": data["passage"], "retrieval_ms": elapsed_ms})
        else:
            self.send_json(404, {"error": "not found"})

    def send_json(self, status: int, payload: dict[str, object]) -> None:
        """Return a JSON body with an explicit status and length."""
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("", 8080), ScenarioHandler) as server:
        server.serve_forever()
