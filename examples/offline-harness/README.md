# Offline harness starter

This starter turns a small set of examples into a command-line regression check. It compares the output of two local text counters with expected integers and prints a compact result. It needs Python 3.11 or newer and the standard library. The example runs without a network connection, model account or package installation.

## Try it

From the directory containing harness.py, run the passing example and the test suite.

```sh
python3 -I -B harness.py < examples/pass.json
python3 -I -B -m unittest discover -s tests -v
```

The first command exits 0 and prints `{"failed":[],"passed":2,"total":2}`.

Run the deliberately wrong example separately.

```sh
python3 -I -B harness.py < examples/mismatch.json
```

It exits 1 and prints `{"failed":[2],"passed":1,"total":2}`. The second case expects three words where the input has two. This example checks that a failure reaches the caller.

## Input and output

Supply one UTF-8 JSON object on standard input, at most 16,384 bytes. The object contains only `cases`, an array of 1 to 64 objects. Each case has exactly three fields.

| Field | Meaning |
| --- | --- |
| `task` | `words` splits on whitespace. `lines` uses Python's `str.splitlines()`, so a final line break adds no empty line. |
| `text` | A string to count. Empty text is valid. |
| `expected` | A nonnegative integer. Booleans and fractions are invalid. |

The result lists one-based positions of failed cases, the passed count and the total. A valid batch exits 0 if every case passes and 1 otherwise. Invalid input exits 2, writes a fixed message to standard error and produces no partial result. Duplicate object keys, unknown tasks and extra fields are invalid.

## Make it your own

1. Pick one behavior worth protecting. Replace or extend the explicit task registry in `harness.py`. Keep the input contract small.
2. Write one passing example and one example that must fail. Add a test for the failure mode you most want to prevent.
3. Run the suite in a clean checkout. Update the interface description and [architecture notes](docs/architecture.md) together.
4. Before sharing a release, follow the [maintenance and release checklist](docs/maintenance.md). The starter includes local tests. Publishing, hosted checks and installation are separate actions.

[AGENTS.md](AGENTS.md) contains shared project instructions. [CLAUDE.md](CLAUDE.md) imports them so contributors can maintain one copy.
