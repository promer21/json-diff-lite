#!/usr/bin/env python3
"""Show recursive differences between two JSON files."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def pointer(path: list[str]) -> str:
    if not path:
        return "/"
    escaped = [part.replace("~", "~0").replace("/", "~1") for part in path]
    return "/" + "/".join(escaped)


def differences(before: Any, after: Any, path: list[str] | None = None):
    path = path or []
    if isinstance(before, dict) and isinstance(after, dict):
        for key in sorted(before.keys() | after.keys()):
            if key not in before:
                yield path + [str(key)], "<missing>", after[key]
            elif key not in after:
                yield path + [str(key)], before[key], "<missing>"
            else:
                yield from differences(before[key], after[key], path + [str(key)])
    elif isinstance(before, list) and isinstance(after, list):
        for index in range(max(len(before), len(after))):
            if index >= len(before):
                yield path + [str(index)], "<missing>", after[index]
            elif index >= len(after):
                yield path + [str(index)], before[index], "<missing>"
            else:
                yield from differences(before[index], after[index], path + [str(index)])
    elif type(before) is not type(after) or before != after:
        yield path, before, after


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        before = json.loads(args.before.read_text(encoding="utf-8"))
        after = json.loads(args.after.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    changes = list(differences(before, after))
    if not changes:
        print("No differences.")
        return 0
    for path, old, new in changes:
        print(f"{pointer(path)}")
        print(f"  - {json.dumps(old, ensure_ascii=False)}")
        print(f"  + {json.dumps(new, ensure_ascii=False)}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
