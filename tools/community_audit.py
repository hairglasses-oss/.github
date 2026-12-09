import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone


NAME = re.compile(r"[A-Za-z0-9._-]{1,100}")
IDENTITY = "id,name,owner:.owner.login,private,visibility,archived,fork"
PROJECT = "{" + IDENTITY + """,scanning:.security_and_analysis.secret_scanning.status,
protection:.security_and_analysis.secret_scanning_push_protection.status}"""
PROFILE = '.files | with_entries(.value |= if .==null then false elif type=="object" then true else null end)'
DOCUMENTS = ("readme", "contributing", "code_of_conduct_file", "pull_request_template", "license")
SHARED = ("profile/README.md", "SUPPORT.md", "SECURITY.md", ".github/ISSUE_TEMPLATE/bug.yml",
          ".github/ISSUE_TEMPLATE/feature.yml")
TREE = '{truncated,paths:[.tree[] | select(.type=="blob" and .size>0) | .path | select(' + " or ".join(
    '.=="' + path + '"' for path in SHARED) + ")]}"
LABELS = ("needs-repro", "needs-design")


def read(endpoint, projection):
    try:
        proc = subprocess.run(["gh", "api", "--hostname", "github.com", "--method", "GET", endpoint,
                               "--jq", projection], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL)
        if not proc.returncode and len(proc.stdout) <= 512000:
            return json.loads(proc.stdout)
    except (OSError, ValueError, RecursionError):
        pass
    return None


def pages(fetch, path, projection):
    rows = []
    separator = "&" if "?" in path else "?"
    for page in range(1, 101):
        data = fetch(f"{path}{separator}per_page=100&page={page}", projection)
        if not isinstance(data, list) or len(data) > 100:
            return rows, False
        rows.extend(data)
        if len(data) < 100:
            return rows, True
    return rows, False


def check(value):
    return "PASS" if value is True else "DRIFT" if value is False else "UNKNOWN"


def status(values):
    return "UNKNOWN" if "UNKNOWN" in values else "DRIFT" if "DRIFT" in values else "PASS"


def public(row, org):
    return (isinstance(row, dict) and row.get("private") is False and row.get("visibility") == "public"
            and isinstance(row.get("owner"), str) and row["owner"].lower() == org.lower()
            and type(row.get("id")) is int and row["id"] > 0
            and isinstance(row.get("name"), str) and NAME.fullmatch(row["name"]) and row["name"] not in (".", "..")
            and type(row.get("archived")) is bool and type(row.get("fork")) is bool)


def audit_project(fetch, org, repo):
    prefix = f"repos/{org}/{repo['name']}"
    current = fetch(prefix, PROJECT)
    if (not public(current, org) or current["archived"] or current["fork"]
            or repo["id"] != current["id"] or repo["name"] != current["name"]):
        return None
    flags = {"enabled": True, "disabled": False}
    checks = {"visibility": "PASS"}
    for key in ("scanning", "protection"):
        checks[key] = check(flags.get(str(current.get(key))))
    checks["private_reporting"] = check(fetch(prefix + "/private-vulnerability-reporting", ".enabled"))
    profile = fetch(prefix + "/community/profile", PROFILE)
    for key in DOCUMENTS:
        checks[key] = check(profile.get(key) if isinstance(profile, dict) else None)
    labels, complete = pages(fetch, prefix + "/labels", "map(.name)")
    complete = complete and all(isinstance(label, str) for label in labels)
    for label in LABELS:
        checks[label] = check(label in labels if complete else None)
    if repo["name"] == ".github":
        tree = fetch(prefix + "/git/trees/HEAD?recursive=1", TREE)
        paths = tree.get("paths") if isinstance(tree, dict) and tree.get("truncated") is False else None
        for path in SHARED:
            checks[path] = check(path in paths if isinstance(paths, list) else None)
    return {"project": repo["name"], "status": status(checks.values()), "checks": checks}


def audit(org, fetch=read):
    count = fetch("orgs/" + org, ".public_repos")
    rows, complete = pages(fetch, f"orgs/{org}/repos?type=public&sort=full_name", "map({" + IDENTITY + "})")
    complete = complete and type(count) is int and count == len(rows)
    projects = []
    seen = set()
    skipped = 0
    for repo in rows:
        if not public(repo, org) or repo["id"] in seen:
            complete = False
            continue
        seen.add(repo["id"])
        if repo["archived"] or repo["fork"]:
            skipped += 1
            continue
        record = audit_project(fetch, org, repo)
        if record is None:
            complete = False
        else:
            projects.append(record)
    projects.sort(key=lambda item: item["project"])
    coverage = "PASS" if complete and projects else "UNKNOWN"
    shared = check(any(row["project"] == ".github" for row in projects) if coverage == "PASS" else None)
    result = status([coverage, shared] + [p["status"] for p in projects])
    return {"observed_at": datetime.now(timezone.utc).isoformat(), "organization": org, "status": result,
            "coverage": coverage, "shared_defaults": shared, "audited": len(projects),
            "excluded_forks_and_archives": skipped, "projects": projects}


def main():
    parser = argparse.ArgumentParser(description="Check active public source projects. Exit 0 pass, 1 drift, 2 unknown.")
    parser.add_argument("--org", default="hairglasses-oss")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}", args.org):
        parser.error("invalid organization name")
    report = audit(args.org)
    print(json.dumps(report, sort_keys=True))
    return {"PASS": 0, "DRIFT": 1, "UNKNOWN": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
