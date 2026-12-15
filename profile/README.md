# Hairglasses open source

We build tools for running AI coding agents and infrastructure changes safely: try them locally, inspect what they would change, and test the failure case before relying on them.

## Go libraries for running agents unattended

Each library was extracted from a larger private control plane that runs Claude Code, Codex and Gemini CLI sessions across several workstations. Each is a standalone Go module with tests, an example and an MIT license.

| Library | What it does |
| --- | --- |
| [hook-runner](https://github.com/hairglasses-studio/hook-runner) | Governed hook execution for agent tool use: declarative `hooks.yaml`, typed lifecycle events, sync or async hooks with timeouts and budget gating. Speaks the Claude Code hook protocol directly. |
| [durable-recovery](https://github.com/hairglasses-studio/durable-recovery) | Crash recovery and power-loss resume for long-running agent supervisors. Pure planners, a bounded executor, and a hash-chained decision journal you can replay. |
| [worktree-isolate](https://github.com/hairglasses-studio/worktree-isolate) | Git worktree lifecycle for fleets of parallel agents, with merge-back behind an approval gate and collision-free ports, database names and temp dirs per branch. |
| [leasequeue](https://github.com/hairglasses-studio/leasequeue) | Two-phase lease protocol with fencing tokens and TTL reaping, so unreliable workers can claim work without double-processing it. |
| [agent-patterns](https://github.com/hairglasses-studio/agent-patterns) | Coordination patterns for multi-agent sessions: architect and worker roles, a durable message queue, and hot, warm and cold shared memory. |
| [provider-quota](https://github.com/hairglasses-studio/provider-quota) | Turns Anthropic, OpenAI and Gemini rate-limit headers into one `[0, 1]` headroom signal, with a sliding-window fallback. |

Smaller pieces: [agent-consensus](https://github.com/hairglasses-studio/agent-consensus) (quorum before an agent acts), [agentloop](https://github.com/hairglasses-studio/agentloop) (guarded plan, execute, evaluate, improve loop with a budget enforcer), [provider-shim](https://github.com/hairglasses-studio/provider-shim) (Claude, Codex and Gemini CLIs behind one interface) and [syspressure](https://github.com/hairglasses-studio/syspressure) (load, memory and disk pressure for multi-hour jobs).

They share one rule: when a check cannot run, the answer is no.

## Try locally

| Project | What to try |
| --- | --- |
| [Platform skills](https://github.com/hairglasses-oss/platform-skills) | Explore self-service workflows for infrastructure requests, Kubernetes, service alerts and CI. |
| [OpenTofu modules](https://github.com/hairglasses-oss/tofu-modules) | See how mock plans test EKS and GKE configuration without creating a cluster. |
| [Agent harness lab](https://github.com/hairglasses-oss/.github/tree/main/docs/agent-harness) | Test whether an agent changed only the requested record. The example runs offline with Python. |

## Make a first contribution

For a self-contained exercise, try the [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness). It includes a deliberate failure you can reproduce without cloud credentials. Our [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

Pick a behavior you can reproduce. A small regression test, a clearer error message or a working example makes a good first pull request. See [how to contribute](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md) and our [community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md).

For security concerns, [report privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md).
