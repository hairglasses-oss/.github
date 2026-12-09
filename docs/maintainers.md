# A review routine for two maintainers

Keep the main branch easy to use from a fresh checkout. Choose the next contribution from a reproducible issue. The author explains the outcome and shows a failing case. The other maintainer checks the result from a clean branch and reviews permission changes. Alternate who drives and who reviews as the work changes.

## Before a merge

- Compare the latest commit with the reviewed commit. A green result on an earlier head is stale. Check that required jobs ran for this path and event, including a documentation-only change.
- Use read-only workflow permissions by default. Pin third-party actions to full commit IDs. Keep untrusted issue and PR data out of shell expressions. Avoid workflows that run fork code with privileged tokens. See [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use).
- For a new tool, document accepted inputs, allowed paths, network access, time and size limits, recovery after partial failure and how to disable it. Validate arguments in code. Instructions are guidance, not access controls.
- For infrastructure, use mock plans and a separately authorized deployment. For an agent harness, run the [offline evaluation](agent-harness/README.md) and compare a known failure with a positive control.
- Inspect the checks on the merged commit. If a regression escapes, add a synthetic reproduction before repairing it. Record the smallest rollback that preserves user data.

## When adding a repository

1. Choose visibility explicitly. Confirm rights to publish code, examples and history before making anything public. Choose a project-specific license. Include setup, a working example, a test command, support and maintenance status in the README.
2. Check which [community defaults](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file) apply. Maintain local owners, automation and security contacts where the project needs them. Verify that both reviewers can access the repository.
3. Enable private vulnerability reporting on public projects, dependency alerts and security updates where supported. Verify secret scanning and push protection. Keep the default workflow token read-only.
4. Confirm that CI reports stable check names before requiring them. Protect the default branch from deletion and force pushes. Require pull requests and independent review where the team can sustain it. Keep at least one eligible reviewer other than the author.
5. Use immutable releases and publish provenance when distributing artifacts. Document supported versions, breaking changes, verification and recovery. Track dependency upgrades in small sets, then test representative consumer projects.

For an existing repository, verify each setting independently. A missing permission or unsupported plan leaves that control unknown. Never count a skipped scanner as a passed one.
