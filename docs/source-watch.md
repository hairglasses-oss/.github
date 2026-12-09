# Checking for upstream guidance changes

Before a maintenance review, compare eight public documents with the last snapshot the team accepted. This is a manual check. It never changes a project, opens an issue or schedules work.

From the repository root, run the offline tests with Python 3.9 or later. The two following commands need public HTTPS access. Save the first report once and keep subsequent reports separate.

```sh
python3 -IB tests/test_source_watch.py
python3 -IB tools/source_watch.py > ../source-baseline.json
python3 -IB tools/source_watch.py --compare < ../source-baseline.json > ../source-review.json
```

| Exit | Result | Follow-up |
| --- | --- | --- |
| 0 | All sources yielded a baseline, or all digests were unchanged | Retain the reviewed baseline. |
| 1 | One or more rows say `REVIEW` | Inspect the relevant upstream history and decide whether a local guide, test or example should change. |
| 2 | A fetch is `UNKNOWN` or the input is invalid | Preserve the prior baseline. Check any other rows marked `REVIEW`. Invalid input stops the run before network access. |

After review, choose a complete report as the next baseline. A report containing `UNKNOWN` cannot become a baseline. A change in the watched URL set requires a fresh baseline. The report contains a format version, UTC observation time and the URL, status and SHA-256 digest for each source. A matching digest establishes only that the observed file bytes match. Review changes in context, including any relevant version or release notes.

## What to revisit

| Sources | Local decision |
| --- | --- |
| [GitHub community defaults](https://github.com/github/docs/blob/main/content/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file.md) and [Actions security](https://github.com/github/docs/blob/main/content/actions/reference/security/secure-use.md) | Check inheritance, token permissions and the [maintainer checklist](maintainers.md). |
| [OpenAI plugins](https://github.com/openai/plugins/blob/main/README.md), [Anthropic skill evaluation](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) and [MCP conformance](https://github.com/modelcontextprotocol/conformance/blob/main/README.md) | Recheck [skill discovery and client compatibility](agent-tools.md). |
| [OpenTofu development](https://github.com/opentofu/opentofu/blob/main/contributing/DEVELOPING.md) | Revisit the [infrastructure review matrix](infrastructure.md). |
| [GitHub CLI contributions](https://github.com/cli/cli/blob/trunk/.github/CONTRIBUTING.md) and [uv bug reports](https://github.com/astral-sh/uv/blob/main/.github/ISSUE_TEMPLATE/1_bug_report.yaml) | Review [triage guidance](triage.md) and issue forms. |

The [watcher](../tools/source_watch.py) makes one unauthenticated GET per fixed path on `raw.githubusercontent.com`. It verifies TLS, requests plain content and hashes chunks in memory. It accepts only complete HTTP 200 text responses with a declared length of 1 to 524288 bytes. Redirects, unexpected encoding, timeout and incomplete reads yield unknowns. The socket timeout is eight seconds, with elapsed-time checks between reads. The tool stores no downloaded text and never executes it. The digest report supplies comparison values only and cannot select destinations.
