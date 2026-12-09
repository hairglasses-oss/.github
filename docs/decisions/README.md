# Decision records

A decision that changes policy for every repository gets a short record here, so the reason survives. A decision about one project belongs in that project's `docs/decisions/`.

Name each file `NNNN-short-title.md`, numbered in order. Keep it under a page:

```markdown
# NNNN: Title

Status: proposed | accepted | superseded by NNNN
Date: YYYY-MM-DD

## Context

What prompted the decision, and the constraint that matters.

## Decision

What we will do, in one or two sentences.

## Consequences

What becomes easier, what becomes harder, and what would make us revisit it.
```

A record is proposed in a pull request and accepted when the other maintainer approves it. Do not edit an accepted record to change its meaning: add a new one that supersedes it.

## Open decisions

These are not settled. Each needs a record before the first outside contribution is merged.

- Licence per project family: one permissive licence everywhere, or a patent-granting licence for libraries and modules that others import.
- Whether contributors certify origin with a sign-off line on each commit.
- Whether dependency updates stay with the built-in updater per repository or move to one shared preset.
- Where the list of repositories, owners and stages lives, and which check reads it.
- Whether outside pull requests are accepted from the start, or issues only for the first year.
- A contact address for conduct reports that reaches more than one person.
