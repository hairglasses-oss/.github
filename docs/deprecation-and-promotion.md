# Deprecation and Promotion Policy

Healthy open-source organizations shrink active sprawl as capabilities mature and promote only verified, self-contained modules into public repositories.

## 1. Four-Part Sunset & Deprecation Protocol

When a repository or standalone satellite tool is superseded by a core binary or no longer maintained, follow all four steps before archiving (`archived: true`). Star count or past adoption never exempts an unmaintained repository from archival.

1. **Update metadata first.**
   - Change the GitHub topic from `tier-stable` or `tier-beta` to `tier-deprecated` (and `tier-archived` once archived).
   - Rewrite the GitHub repository description with an explicit prefix and successor URL, for example `[DEPRECATED] Replaced by https://github.com/hairglasses-oss/<repo>`.
2. **Place a top-of-README sunset banner.**
   - Add a `> [!WARNING]` or `> [!IMPORTANT]` block above the project overview stating the exact sunset date, read-only status, and why the repository was retired.
3. **Provide an executable migration path.**
   - Link directly to the successor repository, migration guide, or deterministic CLI export command so existing users can move off the retired tool without guesswork.
4. **State license and fork posture explicitly.**
   - Confirm that the existing OSI-approved license remains unrestricted and that community forks are welcome under the terms of `LICENSE`.

## 2. Clean-Room Promotion & Zero-Dead-Shim Rules

Code promoted from internal or incubating workspaces into `hairglasses-oss` must arrive as a clean, cohesive unit rather than a historical bundle of compatibility layers:

- **Declare scope in `PROMOTION_MANIFEST.json`.** Every incubating or promotion-target repository maintains a root `PROMOTION_MANIFEST.json` conforming to [the promotion manifest schema](../templates/PROMOTION_MANIFEST.schema.json), naming planned domains, decoupling prerequisites, hard exclusions, and anti-bloat rules.
- **Zero dead shims or legacy wrappers.** Consolidate duplicate scripts, parallel forks, and thin shell launchers into one canonical package or binary before promotion. Do not carry forward dated staging copies, deprecated compatibility shims, or zero-usage helper scripts.
- **Explicit decoupling before promotion.** Strip host-local filesystem assumptions, private network topology, proprietary workflow glue, and ambient credential lookups; inject configuration via standard environment variables, XDG paths, or mockable interfaces.
- **Offline proof before merge.** Every promoted domain must include deterministic offline tests and negative controls wired into `./bin/gate` so reviewers can verify behavior from a clean checkout without live services.
- **Audit continuously.** Run [the org audit CLI](../bin/oss-org-audit) (`./bin/oss-org-audit check <repo> --json`) during incubation and `--public-cutover` before publishing. See [the ideal repository standard](ideal-repo-standard.md) and [the public cutover checklist](public-cutover-checklist.md).
