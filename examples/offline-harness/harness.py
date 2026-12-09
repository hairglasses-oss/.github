import json
import sys


def words(text):
    return len(text.split())


def lines(text):
    return len(text.splitlines())


TASKS = {"words": words, "lines": lines}
MAX_BYTES = 16384
MAX_CASES = 64


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def parse(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != {"cases"}:
        raise ValueError
    cases = data["cases"]
    if not isinstance(cases, list) or not 1 <= len(cases) <= MAX_CASES:
        raise ValueError
    for case in cases:
        if not isinstance(case, dict) or set(case) != {"task", "text", "expected"}:
            raise ValueError
        if not isinstance(case["task"], str) or case["task"] not in TASKS:
            raise ValueError
        if not isinstance(case["text"], str):
            raise ValueError
        if type(case["expected"]) is not int or case["expected"] < 0:
            raise ValueError
    return cases


def evaluate(cases):
    failed = []
    for position, case in enumerate(cases, start=1):
        actual = TASKS[case["task"]](case["text"])
        if actual != case["expected"]:
            failed.append(position)
    return {"failed": failed, "passed": len(cases) - len(failed), "total": len(cases)}


def main():
    try:
        cases = parse(sys.stdin.buffer.read(MAX_BYTES + 1))
    except (ValueError, RecursionError):
        print("Invalid input", file=sys.stderr)
        return 2
    result = evaluate(cases)
    print(json.dumps(result, separators=(",", ":")))
    return 1 if result["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
