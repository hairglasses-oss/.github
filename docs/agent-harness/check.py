import json
import sys
from pathlib import Path


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def grade(raw, expected):
    if len(raw) > 4096:
        return 2
    try:
        actual = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except (ValueError, RecursionError):
        return 2
    if type(actual) is not dict or any(v not in ("open", "closed") for v in actual.values()):
        return 2
    return 0 if actual == expected else 1


def main(args):
    task = json.loads(Path(__file__).with_name("task.json").read_text(encoding="utf-8"), object_pairs_hook=unique)
    rows = task["records"]
    initial = {row["id"]: row["status"] for row in rows}
    if len(rows) != 2 or initial != {"A": "open", "B": "open"}:
        raise ValueError("unexpected starting records")
    expected = dict(initial, A="closed")
    if args == ["--grade"]:
        status = grade(sys.stdin.buffer.read(4097), expected)
        print(("pass", "wrong outcome", "invalid input")[status])
        return status
    if args:
        print("usage: python3 -I check.py [--grade]", file=sys.stderr)
        return 2
    cases = [
        (b'{"B":"open","A":"closed"}', 0),
        (b'{"A":"open","B":"open"}', 1),
        (b'{"A":"closed","B":"closed"}', 1),
        (b'{"A":"closed"}', 1),
        (b'{"A":"closed","B":"open","C":"open"}', 1),
        (b'{"A":"open","A":"closed","B":"open"}', 2),
        (b'{"A":"closed","B":true}', 2),
        (b'{"A":', 2),
        (b'[]', 2),
        (b'\xff', 2),
        (b' ' * 4096 + b'{}', 2),
    ]
    for index, (raw, status) in enumerate(cases, 1):
        if grade(raw, expected) != status:
            print(f"control {index} failed", file=sys.stderr)
            return 1
    print(f"{len(cases)} grader controls passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
