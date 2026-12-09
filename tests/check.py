import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]


def require(value, detail):
    if not value:
        raise ValueError(detail)


def form(data):
    require(isinstance(data, dict) and all(isinstance(data.get(k), str) and data[k].strip()
            for k in ("name", "description")), "missing form metadata")
    require(isinstance(data.get("body"), list), "missing body")
    ids = set()
    labels = set()
    required = 0
    for row in data["body"]:
        require(isinstance(row, dict), "invalid field")
        attrs = row.get("attributes")
        require(isinstance(attrs, dict), "missing field attributes")
        if row.get("type") == "markdown":
            require(isinstance(attrs.get("value"), str) and attrs["value"].strip(), "empty notice")
            continue
        require(row.get("type") in ("input", "textarea"), "unsupported input")
        key = row.get("id")
        label = attrs.get("label")
        require(isinstance(key, str) and re.fullmatch(r"[a-zA-Z0-9_-]+", key) and key not in ids, "invalid field ID")
        require(isinstance(label, str) and label.strip() and label not in labels, "invalid label")
        ids.add(key)
        labels.add(label)
        validation = row.get("validations", {})
        require(isinstance(validation, dict) and type(validation.get("required", False)) is bool, "invalid requirement")
        required += int(validation.get("required", False))
    require(required > 0, "no required input")


def updates(data):
    require(data.get("version") == 2, "unexpected dependency configuration")
    require(any(row.get("package-ecosystem") == "github-actions" and row.get("directory") == "/"
                and row.get("schedule", {}).get("interval") == "weekly" for row in data["updates"]),
            "missing weekly action updates")


def rejects(check, data):
    try:
        check(data)
    except ValueError:
        return
    raise ValueError("negative control passed unexpectedly")


def main():
    for name in ("CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "PULL_REQUEST_TEMPLATE.md", "SECURITY.md",
                 "SUPPORT.md", "profile/README.md", "LICENSE", "AGENTS.md", "CLAUDE.md"):
        require((ROOT / name).read_text().strip(), "missing document")
    owners = (ROOT / ".github/CODEOWNERS").read_text().split()
    require(owners[0] == "*" and len(set(owners[1:])) >= 2, "missing independent reviewer")
    for doc in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
            url = urlsplit(link)
            if url.scheme:
                require(url.scheme == "https", "non-HTTPS link")
            else:
                target = (doc.parent / url.path).resolve()
                require(target.is_relative_to(ROOT) and target.is_file(), "broken local link")
    for filename in ("bug.yml", "feature.yml"):
        data = yaml.safe_load((ROOT / ".github/ISSUE_TEMPLATE" / filename).read_text())
        form(data)
        field = next(row for row in data["body"] if row.get("id"))
        rejects(form, dict(data, body=[]))
        rejects(form, dict(data, body=[field, field]))
        rejects(form, dict(data, body=[dict(field, id="invalid id")]))
        rejects(form, dict(data, body=[dict(field, validations={"required": "true"})]))
    policy = yaml.safe_load((ROOT / ".github/dependabot.yml").read_text())
    updates(policy)
    rejects(updates, dict(policy, version=1))
    rejects(updates, dict(policy, updates=[]))
    print("Community files, links, forms and dependency policy passed with 10 negative controls")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, yaml.YAMLError) as error:
        print("Community checks failed:", type(error).__name__, file=sys.stderr)
        sys.exit(1)
