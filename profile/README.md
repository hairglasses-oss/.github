![Hairglasses Open Source](assets/banner.png)

# Hairglasses open source

We build infrastructure for long-running AI agents, and tools that let developers try infrastructure changes and agent workflows locally. Start with a small example, inspect what it would change, and test the failure case before relying on it.

## Start here

| Project | What it is |
| --- | --- |
| [fleet-control-rpc](https://github.com/hairglasses-oss/fleet-control-rpc) | A typed Go control plane for a fleet of agent hosts: controller RPC service, mesh discovery, relay and a probe suite. |
| [Operator Emulator](https://github.com/hairglasses-oss/operator-emulator) | Runs unattended code review between two independent AI agent teams, with a separate grader and a decision history you can replay and audit. Python standard library. |
| [deep-research-atlas](https://github.com/hairglasses-oss/deep-research-atlas) | A research library agents can search without flooding their context: a four-tier index, a CLI and a stdio MCP server whose every answer fits in 5,800 bytes, with redaction that fails closed. Python and JavaScript, standard library only. |
| [agent-eval-bench](https://github.com/hairglasses-oss/agent-eval-bench) | Scores a change to an agent harness against a fixed task set with exact paired statistics and red controls that fail closed. Includes [one real-model result](https://github.com/hairglasses-oss/agent-eval-bench/blob/main/docs/real-model-ab-results.md): dropping old turns against compacting them. |
| [agent-sdk-harness](https://github.com/hairglasses-oss/agent-sdk-harness) | A planner, workers and reviewer harness on the Claude Agent SDK in TypeScript, with a default-deny tool gate, a budget guard and tests that run offline. |
| [sandbox-run](https://github.com/hairglasses-oss/sandbox-run) | A rootless Linux sandbox runner for untrusted commands: namespaces, seccomp and fail-closed profiles, with an escape test suite. |
| [agent-resilience-go](https://github.com/hairglasses-oss/agent-resilience-go) | Go circuit breakers, cancellable retries and coordinated service shutdown. |
| [agent-latency-go](https://github.com/hairglasses-oss/agent-latency-go) | Concurrent bounded latency windows with `time.Duration` and nanosecond adapters. |

## About

I'm Mitch. I run Claude Code, Codex and Gemini CLI sessions unattended across several Linux and macOS workstations, and these three projects are what make that safe to leave running. One decides where a session may run, one lets agent teams review each other's changes without me coordinating every step, and one gives the fleet a shared research memory that is cheap to query and safe to share.

They follow the same rule: when a check cannot run, the answer is no. Each one runs locally from a fresh checkout and ships a demo or test that shows the failure it is meant to catch.

## More to try

| Project | What to try |
| --- | --- |
| [Platform skills](https://github.com/hairglasses-oss/platform-skills) | Explore self-service workflows for infrastructure requests, Kubernetes, service alerts and CI. Built with a collaborator; see the repository's contributors. |
| [OpenTofu modules](https://github.com/hairglasses-oss/tofu-modules) | See how mock plans test EKS and GKE configuration without creating a cluster. Built with a collaborator; see the repository's contributors. |
| [Agent harness lab](https://github.com/hairglasses-oss/.github/tree/main/docs/agent-harness) | Test whether an agent changed only the requested record. The example runs offline with Python. |

## Run a check offline

The [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness) uses Python 3.11 or newer and the standard library. From the starter directory, try both inputs.

```sh
python3 -I -B harness.py < examples/pass.json
python3 -I -B harness.py < examples/mismatch.json
```

The first run passes both cases. The second exits with status 1 and flags case 2. Change the expected word count in your local copy and run it again to see what the check measures.

## Discovery and audit tooling

- **LLM discovery:** [llms.txt](https://github.com/hairglasses-oss/.github/blob/main/llms.txt) and [llms-full.txt](https://github.com/hairglasses-oss/.github/blob/main/llms-full.txt)
- **Repository auditor:** [oss-org-audit](https://github.com/hairglasses-oss/.github/blob/main/bin/oss-org-audit) validates governance files, `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` parity, `llms.txt`, `server.json` (`<= 8` tools, `<= 128 KiB`), attribution rules, and `--public-cutover` leak boundaries
- **Pre-public hygiene:** [public cutover checklist](https://github.com/hairglasses-oss/.github/blob/main/docs/public-cutover-checklist.md) and [security-insights.yml](https://github.com/hairglasses-oss/.github/blob/main/security-insights.yml)

## Make a first contribution

For a self-contained exercise, try the [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness). It includes a deliberate failure you can reproduce without cloud credentials. Our [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

Pick a behavior you can reproduce. A small regression test, a clearer error message or a working example makes a good first pull request. See [how to contribute](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md), our [AI assistance policy](https://github.com/hairglasses-oss/.github/blob/main/AI_POLICY.md) and our [community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md).

For security concerns, [report privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md).

[Contributing](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md) · [Community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md) · [Report a security concern privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md) · [Transparent logo](assets/mark.png)
