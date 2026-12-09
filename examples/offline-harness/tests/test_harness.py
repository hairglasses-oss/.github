import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CASE = {"task": "words", "text": "sample", "expected": 1}


def invoke(raw):
    return subprocess.run(
        [sys.executable, "-I", "-B", str(ROOT / "harness.py")],
        input=raw,
        capture_output=True,
        cwd=ROOT,
    )


def batch(*cases):
    return json.dumps({"cases": cases}).encode()


class HarnessTests(unittest.TestCase):
    def assert_invalid(self, raw):
        result = invoke(raw)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        self.assertEqual(result.stderr, b"Invalid input\n")

    def test_passing_example(self):
        result = invoke((ROOT / "examples/pass.json").read_bytes())
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b'{"failed":[],"passed":2,"total":2}\n')
        self.assertEqual(result.stderr, b"")

    def test_mismatch_is_a_failure(self):
        result = invoke((ROOT / "examples/mismatch.json").read_bytes())
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b'{"failed":[2],"passed":1,"total":2}\n')
        self.assertEqual(result.stderr, b"")

    def test_positions_are_stable_and_input_stays_private(self):
        bad = dict(CASE, text="synthetic sentinel", expected=8)
        raw = batch(bad, CASE, bad)
        first = invoke(raw)
        second = invoke(raw)
        self.assertEqual(first.returncode, 1)
        self.assertEqual(first.stdout, b'{"failed":[1,3],"passed":1,"total":3}\n')
        self.assertEqual(first.stderr, b"")
        self.assertEqual(first.stdout, second.stdout)

    def test_whitespace_and_line_endings(self):
        result = invoke(batch(
            dict(CASE, text="a\u2003b", expected=2),
            dict(CASE, task="lines", text="a\r\nb\r\n", expected=2),
            dict(CASE, task="lines", text="", expected=0),
            dict(CASE, text=" \t", expected=0),
        ))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["passed"], 4)

    def test_invalid_final_case_suppresses_the_whole_result(self):
        for invalid in (
            dict(CASE, task="unknown"), dict(CASE, task=[]),
            dict(CASE, expected=True), dict(CASE, expected=-1),
            dict(CASE, expected=1.0), dict(CASE, text=None),
            dict(CASE, extra="synthetic sentinel"), {}, None,
        ):
            with self.subTest(invalid=invalid):
                self.assert_invalid(batch(CASE, invalid))

    def test_reject_ambiguous_or_malformed_data(self):
        for raw in (
            b"", b"[]", b"{}", b"\xff", b"[" * 2000, b"{}{}",
            b'{"cases":[],"cases":' + json.dumps([CASE]).encode() + b"}",
            b'{"cases":[{"task":"lines","text":"x","expected":0,"expected":1}]}',
            b'{"cases":[],"other":0}',
        ):
            with self.subTest(size=len(raw)):
                self.assert_invalid(raw)

    def test_size_and_batch_bounds(self):
        exact = batch(CASE).ljust(16384)
        self.assertEqual(invoke(exact).returncode, 0)
        self.assert_invalid(exact + b" ")
        self.assertEqual(invoke(batch(*([CASE] * 64))).returncode, 0)
        self.assert_invalid(batch(*([CASE] * 65)))
        self.assert_invalid(batch())
