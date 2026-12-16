# Ideal Repository Standard

Every repository published under `hairglasses-oss` follows a deterministic, verifiable engineering contract modeled on peer open-source organizations (`astral-sh`, `bufbuild`, `cli`, `chainguard-dev`, `ghostty-org`, `hashicorp`, `modelcontextprotocol`, `ossf`, `PrefectHQ`, `pydantic`).

## 1. Maturity Tiers

Assign every repository exactly one lifecycle tier via its GitHub topics (`tier-*`) and root `README.md` status badge. See [the topic taxonomy](../templates/repo-taxonomy.json).

| Tier | Topic | Stability Contract | Expectations |
| :--- | :--- | :--- | :--- |
| **Incubating** | `tier-incubating` | Breaking changes allowed between minor versions | Clean-room scope, `PROMOTION_MANIFEST.json`, hermetic `./bin/gate`, zero dead shims |
| **Beta** | `tier-beta` | Schema and CLI flags stabilizing; changes noted in release notes | Offline integration tests, negative controls, `llms.txt`, `security-insights.yml` |
| **Stable** | `tier-stable` | Strict SemVer (`v1.0.0+`); deprecation notice before removal | Independent review, immutable releases, provenance attestations, pinned Actions |
| **Deprecated** | `tier-deprecated` | Maintenance-only security fixes; successor named | Top-of-README warning banner and migration command |
| **Archived** | `tier-archived` | Read-only (`archived: true`); no new issues or PRs | Full 4-part sunset protocol complete |

Prefer opt-in in-repo experiment flags over creating throwaway experimental repositories.

## 2. Repository Topology & DAG / Linter Boundaries

Split repositories by release cadence, ABI boundary, or dependency weight rather than convenience:

- **Product workspaces** keep coupled binaries, parsers, schemas, and SDKs together so versions never skew.
- **Standalone primitive libraries** are split only when they serve external consumers with zero or minimal direct dependencies (`<= 2` direct dependencies where practical).
- **Acyclic package DAGs** are enforced by linters rather than convention alone:
  - Go layout: `cmd/<binary>` (`main` only) -> `internal/<repo>/` (repo-private) -> `internal/pkg/` (reusable, splittable), reserving `pkg/` strictly for SemVer-stable public APIs.
  - Ban unsafe or non-portable APIs in static linters (`depguard` and `forbidigo` in Go; `clippy.toml` `disallowed-types` and `disallowed-methods` in Rust), including cross-filesystem `os.Rename`, unguarded subprocess execution, unredacted URL/credential logging, and ambient stdout printing in libraries.

## 3. MCP Server & Interactive App Standards

Repositories exposing Model Context Protocol (MCP) servers must optimize for context-window economy and wire safety:

- **Verb-dispatched tool budget:** Expose at most **`8` tools per MCP server** using structured verb/action dispatch instead of sprawling single-purpose endpoints. When a catalog must index more capabilities, expose search/call transforms or lazy `skill://` resources so initial `tools/list` overhead stays small.
- **Registry manifest (`server.json`):** Publish a root `server.json` matching [the MCP server schema](../templates/server.schema.json) (`https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json`), reverse-DNS identity `io.github.hairglasses-oss/<repo>`, compact size **`<= 128 KiB`** (`131,072` bytes), and publisher `_meta` under `<= 4 KiB`.
- **Stdio FD-1 isolation & dual framing:** Isolate JSON-RPC framing on file descriptor `1`, redirect all logging to `stderr`, support both newline-delimited JSON and `Content-Length` headers, and bound per-call payloads under `6 KB` with progressive-disclosure drilldowns.
- **Interactive MCP Apps (SEP-1865):** Predeclare interactive UI resources using the `ui://` URI scheme with `text/html;profile=mcp-app`, bind tools via `_meta.ui.resourceUri`, and enforce fail-closed `_meta.ui.csp` origin allowlists with restrictive defaults.

## 4. CLI & SDK Contract Discipline

Every user-facing CLI in `hairglasses-oss` adheres to one uniform contract:

- **Structured `--json` output:** Emit machine-readable JSON to `stdout` and human diagnostics to `stderr`. Commit a root `<tool>.schema.json` and maintain an anti-drift test asserting exact output field names independently of production structs.
- **Semantic exit codes:**
  - `0`: Success / clean audit
  - `1`: Unexpected runtime or system error
  - `2`: Invalid CLI usage, malformed input, or cancelled operation
  - `100`: User-parsable policy, lint, breaking-change, or audit findings
- **Preview-before-mutate & single-shot `.bak` backups:** Mutating commands default to or expose `--dry-run` / `--check` / `--diff`. File mutations write to a sibling temporary file, call `fsync`, atomically replace the target, and preserve at most one pre-session `.bak` snapshot guarded against overwrite on repeated runs.
- **Non-interactive execution:** Commands must never block on `stdin` or pagers (`< /dev/null` safe, pagination disabled by default in non-TTY streams).

## 5. Agent Instructions & LLM Discovery

- **Aligned instruction mirrors:** Maintain root `AGENTS.md` as the canonical engineering guide and keep `CLAUDE.md` and `GEMINI.md` aligned with it (via symlink, exact mirror, or thin `@AGENTS.md` import). Keep deep design rules in `docs/` rather than bloating root instruction files.
- **LLM discovery (`llms.txt`):** Publish a concise root `llms.txt` (recommended `< 6 KB`, hard cap `<= 16 KiB`) using [the llms.txt template](../templates/llms.txt.tmpl), and optionally `llms-full.txt` for larger documentation sets.
- **Portable skills:** Store agent skills under `.agents/skills/<name>/SKILL.md` following the open [Agent Skills specification](https://agentskills.io/specification) so one skill tree serves multiple harnesses without duplication.

## 6. Hermetic `bin/gate` & Negative Controls

Every repository provides an executable `./bin/gate` (supporting `--json`) that runs fully offline from a fresh checkout with `< /dev/null`:

- Zero required network calls, paid model APIs, cloud accounts, or live desktop state.
- At least one **positive control** proving valid inputs pass and **negative (red) controls** proving malformed inputs, boundary violations, mirror drift, and leak patterns are actively rejected.
- Run [the org audit CLI](../bin/oss-org-audit) (`./bin/oss-org-audit check <repo> [--public-cutover] --json`) as part of local verification.

## 7. Governance & Supply-Chain Baseline

- Keep non-inherited governance files local to every repository: `LICENSE` (OSI-approved), `.github/CODEOWNERS`, `README.md`, `SECURITY.md`, `AI_POLICY.md`, `CONTRIBUTING.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `llms.txt`, and `security-insights.yml` (OSPS Baseline v2.2.0).
- Pin GitHub Actions to full 40-character commit SHAs, declare top-level `permissions: {}` with minimal per-job grants, and set `persist-credentials: false` on checkout steps.
- See [AI policy](../AI_POLICY.md), [security policy](../SECURITY.md), [deprecation and promotion](deprecation-and-promotion.md), and [public cutover checklist](public-cutover-checklist.md).
