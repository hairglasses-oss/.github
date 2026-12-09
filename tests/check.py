import json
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


def contacts(data):
    require(data.get("blank_issues_enabled") is False, "blank issues bypass the forms")
    links = data.get("contact_links")
    require(isinstance(links, list) and links, "missing contact links")
    for row in links:
        require(all(isinstance(row.get(k), str) and row[k].strip() for k in ("name", "url", "about")),
                "incomplete contact link")
        require(urlsplit(row["url"]).scheme == "https", "non-HTTPS contact link")


def ruleset(data):
    require(data.get("target") == "branch" and data.get("enforcement") == "active", "inactive ruleset")
    require(data.get("conditions", {}).get("ref_name", {}).get("include") == ["~DEFAULT_BRANCH"],
            "ruleset misses the default branch")
    kinds = [row.get("type") for row in data.get("rules", [])]
    require(kinds and len(set(kinds)) == len(kinds), "missing or repeated rule")
    return set(kinds)


def protects(data):
    require({"non_fast_forward", "deletion"} <= ruleset(data), "history can be rewritten")
    require(data.get("bypass_actors") == [], "history protection can be bypassed")


def reviews(data):
    require("pull_request" in ruleset(data), "missing pull request rule")
    rule = next(row for row in data["rules"] if row["type"] == "pull_request")
    count = rule.get("parameters", {}).get("required_approving_review_count")
    require(type(count) is int and count >= 1, "no approval required")


def rejects(check, data):
    try:
        check(data)
    except ValueError:
        return
    raise ValueError("negative control passed unexpectedly")


def main():
    for name in ("CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "PULL_REQUEST_TEMPLATE.md", "SECURITY.md",
                 "SUPPORT.md", "profile/README.md", "LICENSE", "AGENTS.md", "CLAUDE.md", "AI_POLICY.md",
                 "docs/lifecycle.md", "docs/going-public.md"):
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
    links = yaml.safe_load((ROOT / ".github/ISSUE_TEMPLATE/config.yml").read_text())
    contacts(links)
    rejects(contacts, dict(links, blank_issues_enabled=True))
    rejects(contacts, dict(links, contact_links=[dict(links["contact_links"][0], url="http://example.com")]))
    force = json.loads((ROOT / "rulesets/block-force-push.json").read_text())
    protects(force)
    rejects(protects, dict(force, enforcement="disabled"))
    rejects(protects, dict(force, rules=[{"type": "deletion"}]))
    rejects(protects, dict(force, bypass_actors=[{"actor_id": 5, "actor_type": "RepositoryRole"}]))
    review = json.loads((ROOT / "rulesets/require-pull-request.json").read_text())
    reviews(review)
    rejects(reviews, dict(review, conditions={"ref_name": {"include": ["refs/heads/dev"]}}))
    rejects(reviews, dict(review, rules=[{"type": "pull_request",
                                          "parameters": {"required_approving_review_count": 0}}]))
    print("Community files, links, forms, rulesets and dependency policy passed with 17 negative controls")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, StopIteration, yaml.YAMLError) as error:
        print("Community checks failed:", type(error).__name__, file=sys.stderr)
        sys.exit(1)
