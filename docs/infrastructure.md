# Reviewing infrastructure changes

For [tofu-modules](https://github.com/hairglasses-oss/tofu-modules) and the [platform skills](https://github.com/hairglasses-oss/platform-skills) that supply its inputs, start with the smallest request a contributor can reproduce. One maintainer supplies a failing example and the fix. The other reruns the example from the proposed commit and checks the change from the caller's perspective.

## Choose the evidence

| Change | Author supplies | Reviewer checks |
| --- | --- | --- |
| Request or input validation | One accepted example and one rejected example | The rejection names the intended input. A different error cannot satisfy the test. |
| Sizing, modes or security defaults | A mock plan for the default and one explicit override | Assert an observable property and an unwanted side effect that must remain absent. |
| Provider or runtime upgrade | Previous and proposed versions, the same fixture on both, and any changed defaults | Both affected modules run. Explain replacements, removals and changes to minimum versions. |
| Cloud behavior, identity or networking | A specific claim, the mock result and what remains unverified | Limit the release claim to observed behavior. A real integration needs a separately approved environment and cleanup evidence. |

For EKS, a negative case can pass the same synthetic subnet ID twice. Pair it with two distinct IDs. Validation can establish distinct strings. Confirming the subnets span different availability zones requires independent topology evidence. For GKE, check that the default Autopilot plan enables private nodes and creates no separate node pool. Pair it with Standard mode and check the expected pool size.

## Run the mock checks

Use a disposable checkout without cloud credentials. Review the test fixture, provider aliases, dependencies and any external programs before running a contributor's code. Every relevant provider must be mocked and every run must explicitly set `command = plan`. OpenTofu [defaults a test run to apply](https://opentofu.org/docs/cli/commands/test/). Disabling the backend alone does not isolate provider calls.

From the affected module directory, use the repository's supported tool versions. Initialization may download provider packages. Use an approved cache or mirror for disconnected runs.

```sh
tofu fmt -check -recursive
tofu init -backend=false -input=false
tofu validate
tofu test -filter=tests/plan.tftest.hcl
```

Record the commit, module, tool and provider versions, test count and remaining uncertainty. If a shared input or workflow changes, check both module jobs on that commit. A missing job leaves coverage unknown. Keep state, saved plans, provider logs and real account identifiers out of issues and pull requests.

## Decide whether to release

1. **Review the public contract.** Compare the previous tag with the proposed revision. List changed inputs, outputs, defaults and minimum versions. Add a before-and-after caller example for a breaking change. Follow the project's versioning policy.
2. **Separate cloud claims.** The current module practice uses mock plans. If a future claim depends on a live API, defer that claim until an authorized integration has an isolated project, a named owner, cost and time limits, a teardown plan and a check for leftovers. Keep credentials away from fork jobs.
3. **Publish from the reviewed revision.** Link the comparison and migration note in the release. Verify a consumer can resolve the new tag and reproduce the example. For a regression, document the last compatible pin, check for state migrations or irreversible changes before recommending a downgrade, and ship a corrective version. Preserve published tags.

## Practices borrowed from other projects

- [OpenTofu's contributor workflow](https://github.com/opentofu/opentofu/blob/main/contributing/DEVELOPING.md) connects focused tests with changelog updates. Its [releases](https://github.com/opentofu/opentofu/releases) link version comparisons. A small module can use the same pattern with one short release note.
- [The AWS EKS module's upgrade guide](https://github.com/terraform-aws-modules/terraform-aws-eks/blob/master/docs/UPGRADE-21.0.md) calls out changed defaults, removed features and provider requirements. Use those headings when they apply.
- [The Google Kubernetes Engine module's contributor guide](https://github.com/terraform-google-modules/terraform-google-kubernetes-engine/blob/main/CONTRIBUTING.md) tests examples and describes an isolated project for integration. Reuse the separation of concerns while keeping ordinary contributions cloud-free.
