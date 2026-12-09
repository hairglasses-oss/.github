# Repository rulesets

Two rulesets for the default branch, kept as files so a change to them is reviewed like code.

| File | Effect |
| --- | --- |
| [block-force-push.json](block-force-push.json) | Blocks force pushes to, and deletion of, the default branch. No bypass. |
| [require-pull-request.json](require-pull-request.json) | Changes reach the default branch through a pull request with one approval. Repository administrators can bypass it for an urgent fix. |

## Apply

In a public repository open Settings, Rules, Rulesets, choose New ruleset, then Import a ruleset, and select the file. Review the summary before saving. Do this as part of [going public](../docs/going-public.md).

From a terminal, an administrator can create the same ruleset with the REST API:

```sh
gh api --method POST repos/OWNER/REPO/rulesets --input rulesets/block-force-push.json
```

List what is active with `gh api repos/OWNER/REPO/rulesets`. On a free organization plan, rulesets are available on public repositories only, and organization-wide rulesets need a paid plan. Until then, import both files into each public repository.

## Change

Edit the file in a pull request, then re-import it in every repository that uses it. The community audit reports a public repository whose default branch has no active ruleset.
