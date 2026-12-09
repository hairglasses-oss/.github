# Working on the harness

Read the contract in README.md and the design choices in docs/architecture.md before changing behavior. Keep edits focused and preserve other contributors' work.

- Run `python3 -I -B -m unittest discover -s tests -v` from the directory containing harness.py. Check both examples when changing the CLI. The mismatch example must exit 1.
- Use small synthetic inputs. Keep fixtures free of private paths, credentials, personal data and captured conversations.
- Treat input as data. Keep dispatch explicit, validate the full batch before running a task and avoid echoing input in errors.
- Keep the default test path offline. A future live adapter needs its own explicit opt-in, cost limits and failure tests.
- Report the commands run, their outcomes and any missing verification. A local result establishes only local behavior. Publishing, deployment and access changes require separate authorization.

For interface changes, update the tests, examples, README and relevant decision record. Follow docs/maintenance.md for release work.
