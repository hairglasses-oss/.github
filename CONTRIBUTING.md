# Contributing

Start with the project's README and local contribution guide. They describe the supported versions, setup and checks for that repository. A small correction to an example, a failing test for a bug or a clearer error message makes a useful first contribution.

## Before you start

Search open issues and pull requests for related work. For a change to a public interface, default permissions or stored data, describe the problem and a concrete example before investing in a large implementation. For a suspected vulnerability, follow the project's security policy.

These projects are maintained by a small team, so a review can take a week or more. A contribution you submit is licensed under the licence of the repository you submit it to.

## Make the change easy to review

1. Create a branch from the default branch, using a fork if needed. Keep the change focused on one outcome.
2. Reproduce the problem with synthetic data. For a bug fix, show the failing case before the fix and the passing case afterward. For a documentation change, check the links and try the example.
3. Run the project's documented checks. Use a disposable workspace for commands that write files or change infrastructure. For agent tools, stub external services and check what happens when a tool fails or a permission is denied.
4. Review the diff for unrelated edits, credentials, personal details and machine-specific state. Include only material you have permission to share.
5. Open a pull request. Explain the user-visible change, list the checks and their results, and flag anything you could not verify. Say which AI tool you used, if any, and how much it did: see the [AI assistance policy](AI_POLICY.md). Include migration or rollback steps when existing users need them.

Reviewers should be able to reproduce your result without a private account, paid API call or access to your machine. When a live integration is essential, provide the offline test and identify the remaining live check separately.
