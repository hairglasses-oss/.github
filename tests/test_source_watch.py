import hashlib
import http.client
import io
import json
import ssl
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import source_watch as watch


KEY = next(iter(watch.SOURCES))
FIRST = "1" * 64
SECOND = "2" * 64


class Reply:
    def __init__(self, body=b"public-fixture", status=200, **headers):
        self.status = status
        self.headers = {"Content-Length": str(len(body)), "Content-Type": "text/plain; charset=utf-8", **headers}
        self.stream = io.BytesIO(body)

    def getheader(self, name, default=None):
        return self.headers.get(name, default)

    def read1(self, size):
        return self.stream.read(min(3, size))


class SourceWatch(unittest.TestCase):
    def setUp(self):
        client = patch.object(http.client, "HTTPSConnection")
        self.client = client.start()
        self.addCleanup(client.stop)
        self.conn = self.client.return_value
        self.report, _ = watch.watch(None, lambda name: FIRST)

    def prior(self):
        return watch.baseline(io.BytesIO(json.dumps(self.report).encode()))

    def test_fixed_verified_get_and_streaming(self):
        self.conn.getresponse.return_value = Reply()
        self.assertEqual(watch.digest(KEY), hashlib.sha256(b"public-fixture").hexdigest())
        args, options = self.client.call_args
        self.assertEqual(args, ("raw.githubusercontent.com",))
        self.assertTrue(options["context"].check_hostname)
        self.assertEqual(options["context"].verify_mode, ssl.CERT_REQUIRED)
        self.assertEqual(options["timeout"], watch.TIMEOUT)
        self.conn.request.assert_called_once_with("GET", "/" + watch.SOURCES[KEY],
                                                  headers={"Accept-Encoding": "identity"})
        self.conn.close.assert_called_once()
        with self.assertRaises(KeyError):
            watch.digest("https://example.invalid")
        self.assertEqual(self.client.call_count, 1)

    def test_fail_closed_fetch(self):
        for reply in [Reply(status=302, Location="https://example.invalid"), Reply(status=404),
                      Reply(status=429), Reply(b""), Reply(**{"Content-Length": ""}),
                      Reply(**{"Content-Length": str(watch.MAX_DOCUMENT + 1)}),
                      Reply(**{"Content-Length": "300"}), Reply(**{"Content-Type": "text/html"}),
                      Reply(**{"Content-Encoding": "gzip"}), Reply(**{"Transfer-Encoding": "chunked"})]:
            self.conn.getresponse.return_value = reply
            self.conn.reset_mock()
            with self.assertRaises(ValueError):
                watch.digest(KEY)
            self.conn.close.assert_called_once()
            self.assertEqual(self.conn.request.call_count, 1)
        with patch.object(watch.time, "monotonic", side_effect=[0, watch.TIMEOUT + 1]):
            self.conn.getresponse.return_value = Reply()
            with self.assertRaises(TimeoutError):
                watch.digest(KEY)

    def test_mixed_results_and_redaction(self):
        prior = self.prior()
        self.assertEqual(watch.watch(prior, lambda name: FIRST)[1], 0)
        changed, code = watch.watch(prior, lambda name: SECOND if name == KEY else FIRST)
        self.assertEqual(code, 1)
        self.assertEqual(changed["sources"][KEY]["status"], "REVIEW")
        self.assertEqual(prior[KEY], FIRST)
        for fault in (ssl.SSLError, TimeoutError, http.client.HTTPException):
            def fetch(name):
                if name == KEY:
                    raise fault("private-marker")
                return SECOND
            result, code = watch.watch(prior, fetch)
            self.assertEqual(code, 2)
            self.assertNotIn("private-marker", json.dumps(result))
            self.assertEqual(result["sources"][KEY]["status"], "UNKNOWN")
            self.assertIsNone(result["sources"][KEY]["sha256"])
            self.assertTrue(any(row["status"] == "REVIEW" for row in result["sources"].values()))
            self.report = result
            with self.assertRaises(ValueError):
                self.prior()

    def test_baseline_rejects_untrusted_fields(self):
        for key, value in (("url", "https://example.invalid"), ("sha256", "invalid"), ("status", "UNKNOWN")):
            with patch.dict(self.report["sources"][KEY], {key: value}):
                with self.assertRaises(ValueError):
                    self.prior()
        for data in (b"{}", b'{"schema":1,"schema":1}', b"x" * (watch.MAX_REPORT + 1)):
            with self.assertRaises(ValueError):
                watch.baseline(io.BytesIO(data))
        self.report["sources"].pop(KEY)
        with self.assertRaises(ValueError):
            self.prior()
        self.client.assert_not_called()


if __name__ == "__main__":
    unittest.main()
