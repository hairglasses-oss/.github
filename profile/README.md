![Hairglasses Open Source](assets/banner.png)

# Hairglasses Open Source

We build developer tools, infrastructure modules, and offline-verifiable agent harnesses designed to be inspected locally before changing live systems. Every repository follows our [ideal repository standard](https://github.com/hairglasses-oss/.github/blob/main/docs/ideal-repo-standard.md) and verifies changes through deterministic offline gates with failing negative controls.

Try a local infrastructure change or give an agent a small task with a result you can check. Our examples use synthetic inputs so you can see what happens when a request succeeds and when it fails.

## Pick an experiment

| Project | What to try |
| --- | --- |
| [Platform Skills](https://github.com/hairglasses-oss/platform-skills) | Turn a cluster request into a reviewable change. Inspect the files the skill produces and the checks that guard the request. |
| [OpenTofu modules](https://github.com/hairglasses-oss/tofu-modules) | Compare how a small set of inputs shapes EKS and GKE configurations. Run a mock plan without creating a cluster. |
| [Agent harness lab](https://github.com/hairglasses-oss/.github/tree/main/docs/agent-harness) | Give an agent two synthetic tickets and ask it to close just one. The grader catches changes to the other ticket. |

## Run a check offline

The [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness) uses Python 3.11 or newer and the standard library. From the starter directory, try both inputs.

```sh
python3 -I -B harness.py < examples/pass.json
python3 -I -B harness.py < examples/mismatch.json
```

The first run passes both cases. The second exits with status 1 and flags case 2. Change the expected word count in your local copy and run it again to see what the check measures.

## Public catalog

| Project | Maturity | Purpose | What to try |
| :--- | :--- | :--- | :--- |
| [.github](https://github.com/hairglasses-oss/.github) | `stable` | Org governance, schemas, audit CLI, and harness lab | Run `./bin/gate` or `./bin/oss-org-audit check <repo> --json` offline. |
| [platform-skills](https://github.com/hairglasses-oss/platform-skills) | `beta` | Self-service operational workflows | Explore infrastructure request, Kubernetes, alert, and CI skill templates. |
| [tofu-modules](https://github.com/hairglasses-oss/tofu-modules) | `beta` | Offline-tested OpenTofu modules | Run mocked EKS and GKE plans without creating live cloud clusters. |

## Maturity tiers

Every repository carries one lifecycle topic from our [topic taxonomy](https://github.com/hairglasses-oss/.github/blob/main/templates/repo-taxonomy.json): `tier-incubating`, `tier-beta`, `tier-stable`, `tier-deprecated`, or `tier-archived`. Superseded repositories follow our [4-part deprecation and promotion protocol](https://github.com/hairglasses-oss/.github/blob/main/docs/deprecation-and-promotion.md).

## Discovery and audit tooling

- **LLM discovery:** [llms.txt](https://github.com/hairglasses-oss/.github/blob/main/llms.txt) and [llms-full.txt](https://github.com/hairglasses-oss/.github/blob/main/llms-full.txt)
- **Repository auditor:** [oss-org-audit](https://github.com/hairglasses-oss/.github/blob/main/bin/oss-org-audit) validates governance files, `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` parity, `llms.txt`, `server.json` (`<= 8` tools, `<= 128 KiB`), attribution rules, and `--public-cutover` leak boundaries
- **Pre-public hygiene:** [public cutover checklist](https://github.com/hairglasses-oss/.github/blob/main/docs/public-cutover-checklist.md) and [security-insights.yml](https://github.com/hairglasses-oss/.github/blob/main/security-insights.yml)

## Make a first contribution

For a self-contained exercise, try the [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness). It includes a deliberate failure you can reproduce without cloud credentials.

A small failing test, a clearer error message or a reproducible example makes a useful first pull request. Include the tool version, input and expected result. The [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

Pick a behavior you can reproduce. See [how to contribute](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md), our [AI assistance policy](https://github.com/hairglasses-oss/.github/blob/main/AI_POLICY.md) and our [community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md).

For security concerns, [report privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md).

[Contributing](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md) · [Community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md) · [Report a security concern privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md) · [Transparent logo](assets/mark.png)
