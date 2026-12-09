# Going public

Use this list each time a repository becomes public. On a free organization plan, rulesets, branch protection and secret scanning are not available on private repositories, so they cannot be prepared in advance: the first minutes after the change are when a repository is least protected. Do the steps in order and record who did them.

## Before the change

1. The repository meets the `experimental` evidence in the [project lifecycle](lifecycle.md).
2. The history is new. It was created from a reviewed snapshot, and every commit uses a project email address, not a personal one. Create the repository empty: an automatic first commit takes the creator's account email.
3. Scan the full history and the tree one more time on the exact commit that will be published. Use two secret scanners pinned to a version, because each finds things the other misses. Rotate any credential that ever appeared, even if it was later removed.
4. Read the tree for internal names: private repositories, hosts, addresses, home-directory paths, ticket numbers, people. Check fixtures, logs, screenshots, workflow files and commit messages as well as code.
5. Confirm the licence of every copied or vendored file and keep third-party code in its own directory with its licence.
6. Check that the name does not collide with an existing project or package, and that the description is one plain sentence.
7. Workflows use a read-only token by default, pin actions by commit, and do not run pull request code with write access or secrets.
8. The repository has no earlier workflow runs, artifacts, releases, issues or wiki pages from private work. Run logs and artifacts become public with the repository.

## Immediately after the change

1. Turn on secret scanning and push protection.
2. Turn on private vulnerability reporting.
3. Turn on Dependabot alerts and security updates.
4. Import the [repository rulesets](../rulesets/README.md) for the default branch.
5. Set topics and the description, and add the repository to the organization profile if it is one a newcomer should see.
6. Read the settings back: list the active rulesets and the security settings and compare them with this list. A setting that failed to apply fails silently.
7. Run the community audit described in the [repository README](../README.md) and resolve anything that is not a pass.

## If something private was published

Treat it as disclosed. Rotate the credential or change the exposed detail first, then remove it. Removing a commit does not remove forks, clones or cached views. Tell the other maintainer and write down what was exposed and for how long.
