"""Minimal stdlib HTTP server used to validate the Python runtime."""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

RESPONSE = Path(__file__).with_name("response.txt").read_bytes()


class Handler(BaseHTTPRequestHandler):
    """Serve the fixed response body for every request."""

    def do_GET(self):  # noqa: N802 - http.server API
        """Write the response body with a 200 OK status."""
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(RESPONSE)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
