# Project lifecycle

Every repository in the organization is in one of four stages. The stage says what a user can expect and what a maintainer owes. Moving between stages is a checklist with evidence, not a vote.

| Stage | Meaning | Visibility |
| --- | --- | --- |
| `staging` | Reviewed content is being assembled, or the repository is a placeholder. Nothing is promised. | Private |
| `experimental` | Usable and documented, interfaces may change without notice. | Public or private |
| `maintained` | Has a release process, an owner and a second reviewer. Breaking changes are announced. | Public |
| `archived` | Read-only. Kept for reference, not recommended for new use. | Unchanged |

## Declare the stage

State the stage in the first screen of the README as a status line, for example `Status: experimental`. Where the organization has a `lifecycle` repository property, set it to the same value. The README line and the property must agree, and the community audit should report a repository where they differ or where either is missing.

## Evidence for each move

**Into `staging`.** A named owner, a one-sentence purpose, and a reason this is not already covered by an existing repository. If two repositories serve one purpose, merge them before either moves on.

**`staging` to `experimental`.**

- `LICENSE` and a README with purpose, quick start, status line and the exact commands to build and test.
- Content arrived as a reviewed snapshot with a new history. A private repository is never switched to public.
- A full-history scan for credentials and a tree scan for personal data, internal names, addresses and home-directory paths are both clean, and the reports are kept by the maintainers.
- A provenance record names the source, the source revision, the date and the reviewer.
- Tests run from a fresh clone with no private account, paid call or local machine state.
- No binaries or generated bundles in the tree.
- For a move to public, every item in [going public](going-public.md) is done.

**`experimental` to `maintained`.**

- Continuous integration is required on the default branch and green.
- A documented release process, with a changelog or release notes.
- Two owners in `CODEOWNERS`.
- At least 90 days of activity since it became experimental, or a stated reason to skip the wait.
- A security policy that names a private reporting route that someone reads.

**Into `archived`.** No commit or release for 12 months, or an owner says it is finished or replaced. Add a README banner with the reason and any successor, close or transfer open issues, set the stage, then archive the repository. Archiving is reversible; deletion is a separate decision for the organization owners.

## Hard stops

Any one of these blocks a move out of `staging`, whatever else is ready:

- A credential anywhere in the history that will be published.
- Personal data, or names of private systems, in the tree or the history.
- Code whose origin or licence is unknown, or that someone else may have rights to.
- No named owner.

## Retiring a maintained project

Say so first. Mark the project deprecated in its README with the reason and any successor, wait 90 days, then archive it. A project that was never `maintained` can be archived without the wait.

## Who decides

The repository owner proposes a move in a pull request that updates the status line and links the evidence. The other maintainer approves it. Decisions that change policy for every repository are written down in [decision records](decisions/README.md).
