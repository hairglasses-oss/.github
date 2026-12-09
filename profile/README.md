# Hairglasses open source

We build tools that let developers try infrastructure changes and agent workflows locally. Start with a small example, inspect what it would change, and test the failure case before relying on it.

| Project | What to try |
| --- | --- |
| [Platform skills](https://github.com/hairglasses-oss/platform-skills) | Explore self-service workflows for infrastructure requests, Kubernetes, service alerts and CI. |
| [OpenTofu modules](https://github.com/hairglasses-oss/tofu-modules) | See how mock plans test EKS and GKE configuration without creating a cluster. |
| [Agent harness lab](https://github.com/hairglasses-oss/.github/tree/main/docs/agent-harness) | Test whether an agent changed only the requested record. The example runs offline with Python. |

## Make a first contribution

For a self-contained exercise, try the [offline harness starter](https://github.com/hairglasses-oss/.github/tree/main/examples/offline-harness). It includes a deliberate failure you can reproduce without cloud credentials. Our [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

Pick a behavior you can reproduce. A small regression test, a clearer error message or a working example makes a good first pull request. See [how to contribute](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md) and our [community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md).

For security concerns, [report privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md).
