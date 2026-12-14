# Hairglasses open source

We build tools for running AI coding agents and infrastructure changes safely: try them locally, inspect what they would change, and test the failure case before relying on them.

## Start here

| Project | What it does |
| --- | --- |
| [fleet-control-rpc](https://github.com/hairglasses-oss/fleet-control-rpc) | Decides which machine in a small fleet may run the next long-running AI coding agent session, launches it there and keeps a ledger of what ran. A host is eligible only on fresh evidence. Go. |
| [Operator Emulator](https://github.com/hairglasses-oss/operator-emulator) | Runs unattended code review between two independent AI agent teams, with a separate grader and a decision history you can replay and audit. Python standard library. |
| [deep-research-atlas](https://github.com/hairglasses-oss/deep-research-atlas) | A research library agents can search without flooding their context: a four-tier index, a CLI and a stdio MCP server whose every answer fits in 5,800 bytes, with redaction that fails closed. Python and JavaScript, standard library only. |

## About

I'm Mitch. I run Claude Code, Codex and Gemini CLI sessions unattended across several Linux and macOS workstations, and these three projects are what make that safe to leave running. One decides where a session may run, one lets agent teams review each other's changes without me coordinating every step, and one gives the fleet a shared research memory that is cheap to query and safe to share.

They follow the same rule: when a check cannot run, the answer is no. Each one runs locally from a fresh checkout and ships a demo or test that shows the failure it is meant to catch.

## More to try

| Project | What to try |
| --- | --- |
| [Platform skills](https://github.com/hairglasses-oss/platform-skills) | Explore self-service workflows for infrastructure requests, Kubernetes, service alerts and CI. |
| [OpenTofu modules](https://github.com/hairglasses-oss/tofu-modules) | See how mock plans test EKS and GKE configuration without creating a cluster. |
| [Agent harness lab](https://github.com/hairglasses-oss/.github/tree/main/docs/agent-harness) | Test whether an agent changed only the requested record. The example runs offline with Python. |

## Make a first contribution

For a self-contained exercise, try the [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness). It includes a deliberate failure you can reproduce without cloud credentials. Our [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

Pick a behavior you can reproduce. A small regression test, a clearer error message or a working example makes a good first pull request. See [how to contribute](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md) and our [community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md).

For security concerns, [report privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md).
