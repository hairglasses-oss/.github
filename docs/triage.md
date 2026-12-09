# Triage for two maintainers

At the start of a review session, one maintainer checks new reports and the other reviews ready changes. Swap roles next time. Start with a regression that blocks existing users, then a pull request waiting on you. Leave each item with one concrete next step, a named owner or a clear reason for closing it.

## Decide what happens next

Choose a type such as `bug`, `documentation`, `enhancement` or `question`. Add a waiting label only when someone needs to act, and remove it as soon as they do. These examples use synthetic issues.

| Report | Triage action | Ready when |
| --- | --- | --- |
| “The tool times out.” | Add `bug` and `needs-repro`. Ask for the version, platform, smallest invented input, expected result and observed exit code. Never request a complete session log. | A maintainer can reproduce the failure or explain what evidence would distinguish the remaining causes. |
| “Retry every failed write.” | Add `enhancement` and `needs-design`. Ask what happens when a write succeeds but its response is lost. | The issue describes retry limits, duplicate prevention and a test for partial failure. |
| “The example uses an old flag.” | Add `documentation`. Confirm the supported version and provide a command that checks the corrected example. | A contributor can make and verify the edit offline. |
| “The mock plan accepts duplicate subnets.” | Find the earliest report. Link any `duplicate` to it and carry over new evidence before closing the duplicate. | The original issue has a failing mock plan and a valid comparison case. |

Route suspected vulnerabilities through the affected project's security policy. Keep the details out of public triage. If a request falls outside the project's purpose, explain the boundary and close it promptly. When evidence is missing, state what would justify reopening. Age alone does not resolve a bug.

## Grow contributors through small, reviewable steps

1. **Reproduce.** Confirm a report on a supported version. Post a minimal synthetic example and the relevant command.
2. **Contribute.** Offer `help wanted` when the desired behavior, scope, test command and available reviewer are clear. Add `good first issue` when a newcomer can also work without special access or prior design knowledge. Small corrections can go straight to review.
3. **Review.** Invite a returning contributor to verify someone else's reproduction or test a proposed fix. Ask for the commit tested, the result and one remaining risk.
4. **Maintain.** Agree on a narrow area, a backup reviewer and how to hand off releases before granting new permissions. Review access separately from contribution volume.

An invitation can be as short as “Fix the example for the current CLI. Run the documented command with the sample input and show that it exits successfully. Leave the parser unchanged. I can review the patch.”

## Retire work deliberately

**Deprecate a feature** when a safer replacement covers the supported use cases or the team can no longer support it responsibly. List known callers, check downstream examples and ask about unobserved use. Publish the replacement, migration steps, compatibility window and last supported version. Test the migration and retain a rollback path. If usage is unknown, record that uncertainty before agreeing on removal.

**Archive a repository** when both maintainers confirm support has ended, no successor maintainer has taken ownership, and active consumers have a migration path or an explicit end-of-support notice. Resolve or transfer pending issues and pull requests, address outstanding security reports privately, preserve release references and update the description and README before archiving. Record who can reopen the project and why. [GitHub makes archived repositories read-only](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories).

## Practices behind this guide

- [Astral's uv bug form](https://github.com/astral-sh/uv/blob/bb710c9be5cf80211b8d19065534bbc437471993/.github/ISSUE_TEMPLATE/1_bug_report.yaml) pairs a minimal reproduction with platform information. For agent tools, keep the example synthetic and the output short.
- [GitHub CLI's contribution guide](https://github.com/cli/cli/blob/2006248664a76fafebb5a2914f81fcd4013b0200/.github/CONTRIBUTING.md) ties contributor invitations to explicit acceptance criteria. Use that standard when inviting help and leave room for small unsolicited fixes.
- [Homebrew's guidance on avoiding burnout](https://github.com/Homebrew/brew/blob/c9cb86472b7afa10635f1e2373ad5b1a83cfaa2c/docs/Maintainers-Avoiding-Burnout.md) recommends declining work early when maintainers know they cannot take it on. Give the reporter a decision they can use.
