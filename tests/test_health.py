"""Coverage for the health endpoint over a real loopback HTTP request."""

import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import urlopen

from app.health import HealthHandler


class HealthTest(unittest.TestCase):
    def test_health_returns_200_with_non_empty_body(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), HealthHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urlopen(f"http://127.0.0.1:{server.server_port}/health", timeout=5) as response:
                self.assertEqual(response.status, 200)
                self.assertTrue(response.read())
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == "__main__":
    unittest.main()
