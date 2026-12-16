![Hairglasses Open Source](assets/banner.png)

# Hairglasses Open Source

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

## Make a first contribution

A small failing test, a clearer error message or a reproducible example makes a useful first pull request. Include the tool version, input and expected result. The [triage guide](https://github.com/hairglasses-oss/.github/blob/main/docs/triage.md) explains how maintainers choose first issues.

[Contributing](https://github.com/hairglasses-oss/.github/blob/main/CONTRIBUTING.md) · [Community expectations](https://github.com/hairglasses-oss/.github/blob/main/CODE_OF_CONDUCT.md) · [Report a security concern privately](https://github.com/hairglasses-oss/.github/blob/main/SECURITY.md) · [Transparent logo](assets/mark.png)
