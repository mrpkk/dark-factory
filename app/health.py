"""Minimal HTTP service exposing GET /health, using only the standard library."""

import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8080"))
HEALTH_BODY = b'{"status":"ok"}\n'


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/health":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(HEALTH_BODY)))
        self.end_headers()
        self.wfile.write(HEALTH_BODY)


def main():
    with ThreadingHTTPServer(("0.0.0.0", PORT), HealthHandler) as server:
        server.serve_forever()


if __name__ == "__main__":
    main()
