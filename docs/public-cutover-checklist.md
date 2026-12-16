# Public Cutover Checklist

Promoting a repository from private incubation to public open source is irreversible: deleted files remain reachable in git history, packfiles, and cached pull requests. Complete all six gates in order before publishing any repository under `hairglasses-oss`.

## Gate 1: Isolated Mirror Clone

- Never scrub an active development working tree. Create a disposable bare mirror clone (`git clone --mirror <source-url> prep.git`) so every branch, tag, and ref is inspected uniformly.
- Confirm copyright ownership, third-party license compatibility, and upstream provenance (`Reclaimed-From`, SPDX headers, notices) before proceeding.

## Gate 2: Dual-Pass Full-History Secret Scanning

- **Pass 1 (Pattern and entropy):** Run [gitleaks](https://github.com/gitleaks/gitleaks) across the full repository history with zero findings permitted.
- **Pass 2 (Live credential verification):** Run [trufflehog](https://github.com/trufflesecurity/trufflehog) against the full mirror with `--fail`.
- **Mandatory rotation rule:** Any verified or suspected live credential discovered during scanning must be **revoked and rotated immediately**. History rewriting reduces accidental exposure but never replaces revocation.

## Gate 3: Topology, Hostname & Path Scrubbing

- Audit all commits, trees, fixtures, and comments for:
  - Private IPv4 address ranges (RFC 1918 `10/8`, `172.16/12`, `192.168/16`, and CGNAT `100.64/10`)
  - Private DNS suffixes (`.internal`, `.local`, `.lan`, `.corp`, `.home.arpa`, `.ts.net`, `.tailscale.net`) and internal host inventories
  - Absolute user home directory paths (`<home-root>/<user>/`)
  - Private PEM key blocks, session identifiers, internal ticket URLs, or AI attribution footers
- Strip disallowed history entries via [git-filter-repo](https://github.com/newren/git-filter-repo) on the disposable mirror clone.
- Run [the org audit CLI](../bin/oss-org-audit) in strict cutover mode and confirm exit code `0`:

```sh
./bin/oss-org-audit check /path/to/candidate --public-cutover --json < /dev/null
```

## Gate 4: Hermetic Offline Verification

- Remove all internal runner labels, private container registries, live cloud account IDs, and live desktop assumptions.
- Run `./bin/gate --json < /dev/null` from a fresh checkout with no network access, no provider credentials, and a disposable fixture directory.
- Verify that every positive and negative control passes and that skipped checks are explicitly reported (never treat a skipped check as passed).

## Gate 5: Governance, Discovery & Licensing Completeness

Confirm every required per-repository file is present (remembering GitHub does not inherit `LICENSE` or `.github/CODEOWNERS`):

- `LICENSE` (OSI-approved, matching `security-insights.yml`)
- `.github/CODEOWNERS` (at least two independent reviewers where sustained)
- `README.md` (maturity badge, quickstart, offline test command, support and security pointers)
- `SECURITY.md`, `AI_POLICY.md`, `CONTRIBUTING.md`, `SUPPORT.md`
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` (verified aligned mirrors)
- `llms.txt` (`< 6 KB` recommended, public `https://` links only)
- `server.json` (required for MCP servers: `<= 128 KiB`, `<= 8` tools, conforming to [the MCP server schema](../templates/server.schema.json))
- `security-insights.yml` (OSPS Baseline v2.2.0)

## Gate 6: Fresh Public Repository Push & Post-Publish Backstops

- Create a **new empty public repository** and push only the verified clean refs rather than flipping visibility on an existing private repository (preventing leaked PR caches, stale refs, or prior forks).
- Re-run `gitleaks`, `trufflehog`, `./bin/oss-org-audit check . --public-cutover --json < /dev/null`, and `./bin/gate --json < /dev/null` against a fresh clone of the public repository.
- Before announcing, enable GitHub Secret Scanning, Push Protection, Private Vulnerability Reporting, Dependabot alerts and security updates, read-only default `GITHUB_TOKEN`, branch protection rulesets, and required topics from [the topic taxonomy](../templates/repo-taxonomy.json).
- See [the maintainer checklist](maintainers.md) and [the ideal repository standard](ideal-repo-standard.md).
