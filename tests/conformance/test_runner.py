import json, sys, threading, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "conformance"))
import runner as R  # noqa: E402
import mock_service as M  # noqa: E402


class Runner(unittest.TestCase):
    def test_runner_passes_against_the_mock(self):
        srv, url = M.serve()
        self.addCleanup(srv.shutdown)
        self.assertEqual(R.run(url + M.PREFIX, "MOCK", True), 0)

    def test_without_mock_control_the_run_is_incomplete_not_a_pass(self):
        srv, url = M.serve()
        self.addCleanup(srv.shutdown)
        self.assertEqual(R.run(url + M.PREFIX, "URL", False), 4)

    def test_every_mock_response_is_labelled(self):
        srv, url = M.serve()
        self.addCleanup(srv.shutdown)
        import urllib.request
        with self.assertRaises(Exception) as cm:
            urllib.request.urlopen(url + M.PREFIX + "/jobs/x")
        self.assertEqual(cm.exception.headers.get("X-Kritva-Mock"), "true")

    def test_a_non_conforming_service_fails(self):
        class Bad(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                self.send_response(200); self.send_header("Content-Length", "2"); self.end_headers(); self.wfile.write(b"{}")

            do_POST = do_GET

        srv = ThreadingHTTPServer(("127.0.0.1", 0), Bad)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.shutdown)
        self.assertEqual(R.run(f"http://127.0.0.1:{srv.server_address[1]}/v0.1", "BAD", False), 1)


if __name__ == "__main__":
    unittest.main()
