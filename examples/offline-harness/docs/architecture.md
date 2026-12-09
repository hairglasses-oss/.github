# Architecture and decisions

The executable reads one batch from standard input. The parser checks every case, the evaluator calls a named local function and the CLI prints one result. Tests run the executable as a child process so output and exit codes are part of the contract.

## Decision 1 — Start offline

The example uses two deterministic functions and a small registry. Adding an operation means adding code and tests to the repository. Inputs cannot supply a command, import name or file path for execution. This keeps the example reproducible with the standard library and limits what an untrusted fixture can do.

A future provider adapter should sit behind an explicit opt-in. Give it its own test double, permission boundary, request budget and failure behavior. Preserve a way to run the full default suite without connecting to that provider.

## Decision 2 — Validate before evaluation

The parser reads at most one byte beyond the documented limit. It rejects duplicate keys at every level and checks the entire batch before dispatch. Rejecting a malformed final case avoids a misleading partial score. Reading one batch at a time limits throughput, which is acceptable for small regression fixtures.

## Decision 3 — Keep evidence small

Results expose counts and one-based failing positions. A caller can find those positions in its own fixture. The runner has no need to persist the source text or include it in diagnostics. Exit codes distinguish a valid mismatch from an unusable input. Tests assert both channels and the status code.

## Changing a decision

Record the problem, alternatives, selected behavior and trade-offs here. Link the relevant tests and describe any migration for callers. Keep superseded decisions identifiable when older releases still rely on them.
