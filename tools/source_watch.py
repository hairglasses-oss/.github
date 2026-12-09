import argparse
import hashlib
import http.client
import json
import re
import ssl
import sys
import time
from datetime import datetime, timezone


HOST = "raw.githubusercontent.com"
SOURCES = {
    "action-security": "github/docs/main/content/actions/reference/security/secure-use.md",
    "community-defaults": "github/docs/main/content/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file.md",
    "plugin-layout": "openai/plugins/main/README.md",
    "skill-evaluation": "anthropics/skills/main/skills/skill-creator/SKILL.md",
    "mcp-conformance": "modelcontextprotocol/conformance/main/README.md",
    "module-development": "opentofu/opentofu/main/contributing/DEVELOPING.md",
    "cli-contributions": "cli/cli/trunk/.github/CONTRIBUTING.md",
    "bug-report": "astral-sh/uv/main/.github/ISSUE_TEMPLATE/1_bug_report.yaml",
}
MAX_DOCUMENT = 512 * 1024
MAX_REPORT = 32768
TIMEOUT = 8


def url(name):
    return "https://" + HOST + "/" + SOURCES[name]


def digest(name):
    path = "/" + SOURCES[name]
    deadline = time.monotonic() + TIMEOUT
    conn = http.client.HTTPSConnection(HOST, timeout=TIMEOUT, context=ssl.create_default_context())
    try:
        conn.request("GET", path, headers={"Accept-Encoding": "identity"})
        response = conn.getresponse()
        size = response.getheader("Content-Length", "")
        if (response.status != 200 or not re.fullmatch(r"[0-9]{1,7}", size)
                or not 0 < int(size) <= MAX_DOCUMENT or response.getheader("Transfer-Encoding")
                or response.getheader("Content-Encoding", "identity") != "identity"
                or response.getheader("Content-Type", "").split(";")[0].strip() != "text/plain"):
            raise ValueError
        remaining = int(size)
        result = hashlib.sha256()
        while remaining:
            if time.monotonic() >= deadline:
                raise TimeoutError
            block = response.read1(min(remaining, 16384))
            if not block or len(block) > remaining or time.monotonic() >= deadline:
                raise ValueError
            result.update(block)
            remaining -= len(block)
        return result.hexdigest()
    finally:
        conn.close()


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError
    return obj


def baseline(stream):
    raw = stream.read(MAX_REPORT + 1)
    if len(raw) > MAX_REPORT:
        raise ValueError
    report = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    if (type(report) is not dict or set(report) != {"schema", "observed_at", "sources"}
            or type(report["schema"]) is not int or report["schema"] != 1
            or type(report["sources"]) is not dict or report["sources"].keys() != SOURCES.keys()):
        raise ValueError
    datetime.strptime(report["observed_at"], "%Y-%m-%dT%H:%M:%SZ")
    previous = {}
    for name, row in report["sources"].items():
        if (type(row) is not dict or set(row) != {"url", "sha256", "status"}
                or row["url"] != url(name) or row["status"] not in ("BASELINE", "UNCHANGED", "REVIEW")
                or not re.fullmatch("[a-f0-9]{64}", row["sha256"])):
            raise ValueError
        previous[name] = row["sha256"]
    return previous


def watch(previous, fetch):
    rows = {}
    code = 0
    for name in SOURCES:
        try:
            sha = fetch(name)
            if previous is None:
                status = "BASELINE"
            elif sha == previous[name]:
                status = "UNCHANGED"
            else:
                status = "REVIEW"
                code = max(code, 1)
        except (OSError, ValueError, http.client.HTTPException):
            sha = None
            status = "UNKNOWN"
            code = 2
        rows[name] = {"url": url(name), "sha256": sha, "status": status}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"schema": 1, "observed_at": now, "sources": rows}, code


def main(args):
    parser = argparse.ArgumentParser(description="Check fixed public guidance for changes.")
    parser.add_argument("--compare", action="store_true", help="read a previous report from stdin")
    options = parser.parse_args(args)
    try:
        previous = baseline(sys.stdin.buffer) if options.compare else None
    except (ValueError, TypeError, RecursionError, OSError):
        print("Invalid or incomplete baseline. No sources checked.", file=sys.stderr)
        return 2
    report, code = watch(previous, digest)
    print(json.dumps(report, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
