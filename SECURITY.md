# Reporting a vulnerability

Keep vulnerability details out of public issues, discussions and pull requests. This includes credentials, private data, exploit steps and links to sensitive logs.

## Find a private channel

1. Follow the affected repository's own reporting instructions if it provides them.
2. Where GitHub offers **Report a vulnerability**, use it from the repository's security tab. See [GitHub's private reporting guide](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately).
3. If no private route is listed and issues are enabled, open an issue asking only “How can I contact the maintainers privately about a security concern?” Wait for a private channel before sharing details. If issues are disabled, use a contact method the project publishes to ask the same question.

## What to expect

These projects are maintained by a small team. We aim to acknowledge a private report within seven days and will tell you whether we can reproduce it. Unless a project says otherwise, fixes go to the default branch and the latest release only.

## What to send privately

Include the affected version or commit, the required access, the impact and a minimal reproduction using synthetic data. For an agent or automation, describe the permissions granted, the action you expected to be blocked and the action you observed.

Test only on systems you control or have permission to test. If a credential you control was exposed, revoke or rotate it promptly. Never include the credential in the report.
