import importlib.util
import io
import json
import subprocess
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("audit", Path(__file__).resolve().parents[1] / "tools/community_audit.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def project(name, number, **changes):
    return dict({"id": number, "owner": "sample", "name": name, "private": False, "visibility": "public",
                 "archived": False, "fork": False, "scanning": "enabled", "protection": "enabled"}, **changes)


class Audit(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.repos = [project(".github", 1), project("demo", 2), project("past", 3, archived=True),
                      project("mirror", 4, fork=True)]
        self.overrides = {}

    def fetch(self, endpoint, projection):
        self.calls.append(endpoint)
        if endpoint in self.overrides:
            return self.overrides[endpoint]
        if endpoint == "orgs/sample":
            return len(self.repos)
        if endpoint == "orgs/sample/repos?type=public&sort=full_name&per_page=100&page=1":
            return self.repos
        if endpoint in ("repos/sample/.github", "repos/sample/demo"):
            return next(r for r in self.repos if endpoint.endswith("/" + r["name"]))
        if endpoint.endswith("/community/profile"):
            return dict.fromkeys(audit.DOCUMENTS, True)
        if endpoint.endswith("/private-vulnerability-reporting"):
            return True
        if endpoint.endswith("/labels?per_page=100&page=1"):
            return ["bug", "needs-design", "needs-repro"]
        if endpoint == "repos/sample/.github/git/trees/HEAD?recursive=1":
            return {"truncated": False, "paths": list(audit.SHARED)}
        self.fail("Unexpected endpoint")

    def report(self, expected):
        result = audit.audit("sample", self.fetch)
        self.assertEqual(result["status"], expected)
        return result

    def test_only_public_source_repos(self):
        result = self.report("PASS")
        self.assertEqual(result["audited"], 2)
        self.assertEqual(result["excluded_forks_and_archives"], 2)
        self.assertFalse(any("past" in path or "mirror" in path for path in self.calls))

    def test_private_or_malformed_item_never_echoed_or_fetched(self):
        for change in ({"private": True}, {"visibility": "internal"}, {"owner": "wrong"},
                       {"archived": None}, {"id": 1}):
            self.repos = self.repos[:2] + [project("private-sentinel", 5, **change)]
            self.assertNotIn("private-sentinel", json.dumps(self.report("UNKNOWN")))
        self.assertFalse(any("private-sentinel" in path for path in self.calls))

    def test_visibility_or_identity_changed(self):
        for change in ({"private": True}, {"id": 12}, {"archived": True}, {"name": "other"}):
            self.overrides["repos/sample/demo"] = dict(self.repos[1], **change)
            result = self.report("UNKNOWN")
            self.assertEqual(result["audited"], 1)
            self.assertFalse(any("/demo/" in path for path in self.calls))

    def test_drift_and_unknown_are_distinct(self):
        self.repos[1]["protection"] = "disabled"
        self.overrides["repos/sample/demo/private-vulnerability-reporting"] = False
        self.overrides["repos/sample/demo/labels?per_page=100&page=1"] = ["needs-design"]
        flags = self.report("DRIFT")["projects"][1]["checks"]
        self.assertEqual({k for k, v in flags.items() if v == "DRIFT"},
                         {"protection", "private_reporting", "needs-repro"})
        self.repos[1].pop("scanning")
        flags = self.report("UNKNOWN")["projects"][1]["checks"]
        self.assertEqual(flags["scanning"], "UNKNOWN")
        self.assertEqual(flags["protection"], "DRIFT")

    def test_pagination_and_missing_sources(self):
        labels = "repos/sample/demo/labels?per_page=100&page="
        self.overrides[labels + "1"] = ["other"] * 100
        self.overrides[labels + "2"] = list(audit.LABELS)
        self.report("PASS")
        self.overrides[labels + "2"] = None
        self.report("UNKNOWN")
        self.overrides = {"orgs/sample": 10}
        self.assertEqual(self.report("UNKNOWN")["coverage"], "UNKNOWN")
        self.overrides.clear()
        self.repos = []
        self.report("UNKNOWN")

    def test_shared_profile_and_missing_docs(self):
        tree = "repos/sample/.github/git/trees/HEAD?recursive=1"
        self.overrides[tree] = {"truncated": True, "paths": []}
        self.report("UNKNOWN")
        self.overrides[tree]["truncated"] = False
        self.report("DRIFT")
        self.overrides.clear()
        self.repos = self.repos[1:]
        self.assertEqual(self.report("DRIFT")["shared_defaults"], "DRIFT")

    def test_gh_is_read_only_and_failures_are_silent(self):
        for response in (subprocess.CompletedProcess([], 1, b"private-sentinel"),
                         subprocess.CompletedProcess([], 0, b"malformed"), FileNotFoundError()):
            with patch.object(audit.subprocess, "run") as run:
                if isinstance(response, Exception):
                    run.side_effect = response
                else:
                    run.return_value = response
                self.assertIsNone(audit.read("example", "."))
                self.assertEqual(run.call_args.args[0][:6], ["gh", "api", "--hostname", "github.com", "--method", "GET"])
                self.assertEqual(run.call_args.kwargs["stderr"], subprocess.DEVNULL)

    def test_exit_codes_and_json(self):
        for state, expected in (("PASS", 0), ("DRIFT", 1), ("UNKNOWN", 2)):
            with patch.object(audit, "audit", return_value={"status": state}), patch.object(audit.sys, "argv", ["tool"]):
                with redirect_stdout(io.StringIO()) as out:
                    self.assertEqual(audit.main(), expected)
                self.assertEqual(json.loads(out.getvalue())["status"], state)


if __name__ == "__main__":
    unittest.main()
