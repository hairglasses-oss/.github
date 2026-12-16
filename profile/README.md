# Hairglasses open source

We build developer tools, infrastructure modules, and offline-verifiable agent harnesses designed to be inspected locally before changing live systems. Every repository follows our [ideal repository standard](https://github.com/hairglasses-oss/.github/blob/main/docs/ideal-repo-standard.md) and verifies changes through deterministic offline gates with failing negative controls.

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

For a self-contained exercise, try the [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness). It includes a deliberate failure you can reproduce without cloud credentials. Our [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

Pick a behavior you can reproduce. A small regression test, a clearer error message or a working example makes a good first pull request. See [how to contribute](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md), our [AI assistance policy](https://github.com/hairglasses-oss/.github/blob/main/AI_POLICY.md) and our [community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md).

For security concerns, [report privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md).
