# Hairglasses contributor resources

Try a [small agent evaluation](docs/agent-harness/README.md), open a [focused contribution](CONTRIBUTING.md), or use the [maintainer checklist](docs/maintainers.md) to review a change. Our [organization profile](profile/README.md) lists public projects.

## Choose a starting point

| Task | Guide | First check |
| --- | --- | --- |
| Start an offline CLI or harness | [Runnable starter](examples/offline-harness/README.md) | Run its sample from the starter directory. Verify that the deliberate mismatch exits 1. |
| Improve a skill or MCP tool | [Tool and client compatibility](docs/agent-tools.md) | Pair a valid request with a denied request and check backend call counts. |
| Change a module or cloud-facing skill | [Infrastructure review matrix](docs/infrastructure.md) | Identify which claim a mock plan can settle and what remains unverified. |
| Triage issues or retire a stale feature | [Triage and maintenance](docs/triage.md) | Identify a reproducible next step, an owner and a reason to retain or retire the surface. |
| Move a project between stages or make it public | [Project lifecycle](docs/lifecycle.md) and [going public](docs/going-public.md) | Find the evidence each stage needs and the settings to turn on in the first minutes after a repository becomes public. |
| Start a README or record a decision | [README outline](docs/readme-template.md) and [decision records](docs/decisions/README.md) | Draft the first screen of a README and check that it states a status and a quick start. |
| Protect a default branch | [Repository rulesets](rulesets/README.md) | Import both files into a public repository and list the active rulesets. |

## What other repositories inherit

GitHub uses the contribution, conduct, support, security, issue and pull request templates here when a repository lacks the corresponding local files. A local issue template directory takes precedence over the whole default set. See [GitHub's inheritance rules](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

The dependency configuration, owners, agent instructions and license in this repository apply here only. Choose and test those settings in each project. See [security reporting](SECURITY.md) before opening an issue about a vulnerability.

## Check a change

Use Python 3.9 or later with PyYAML 6 available to the interpreter. Run both checks from the repository root. They use local examples and require no API access.

```sh
python3 -I tests/check.py
python3 -I docs/agent-harness/check.py
```

The first checks local links, issue form structure, ownership and dependency policy. The second tests an outcome grader against correct, incorrect and malformed results. See the [lab instructions](docs/agent-harness/README.md) to grade an individual result.

## Repeat the public audit

Use the [source watch guide](docs/source-watch.md) to check eight upstream references for changes. Run `python3 -IB tests/test_source_watch.py` offline before collecting a baseline. A changed digest calls for a maintainer to review the source and decide whether our guidance needs an update.

Run `python3 -IB tests/test_audit.py` for the offline audit controls. To inspect GitHub, use an authenticated GitHub CLI with read access to the project settings, then run `python3 -IB tools/community_audit.py --org hairglasses-oss`. The command makes GET requests only. It prints one JSON report with a UTC timestamp and the per-project results.

Run this after transfers and when onboarding projects. Exit 0 means all observed checks passed, 1 means a setting drifted, and 2 means coverage or permissions were incomplete. Investigate unknowns before making changes. This check counts active public source repositories and reports skipped archives and forks. It does not audit private projects, approvals or workflow execution. Check the result against the [maintainer guide](docs/maintainers.md).
