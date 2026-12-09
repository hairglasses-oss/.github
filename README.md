# Hairglasses contributor resources

Try a [small agent evaluation](docs/agent-harness/README.md), open a [focused contribution](CONTRIBUTING.md), or use the [maintainer checklist](docs/maintainers.md) to review a change. Our [organization profile](profile/README.md) lists public projects.

## Choose a starting point

| Task | Guide | First check |
| --- | --- | --- |
| Start an offline CLI or harness | [Runnable starter](examples/offline-harness/README.md) | Run its sample from the starter directory. Verify that the deliberate mismatch exits 1. |
| Improve a skill or MCP tool | [Tool and client compatibility](docs/agent-tools.md) | Pair a valid request with a denied request and check backend call counts. |
| Change a module or cloud-facing skill | [Infrastructure review matrix](docs/infrastructure.md) | Identify which claim a mock plan can settle and what remains unverified. |
| Triage issues or retire a stale feature | [Triage and maintenance](docs/triage.md) | Identify a reproducible next step, an owner and a reason to retain or retire the surface. |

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
