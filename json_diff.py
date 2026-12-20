#!/usr/bin/env python3
"""json-diff — deep diff between two JSON documents."""
from __future__ import annotations

import argparse
import json
import sys


def deep_diff(a, b, path="$") -> list[str]:
    lines = []
    if type(a) is not type(b):
        lines.append(f"{path}: type {type(a).__name__} -> {type(b).__name__}")
        return lines
    if isinstance(a, dict):
        for key in sorted(set(a) | set(b)):
            sub = deep_diff(a.get(key), b.get(key), f"{path}.{key}")
            lines.extend(sub)
        return lines
    if isinstance(a, list):
        if len(a) != len(b):
            lines.append(f"{path}: length {len(a)} -> {len(b)}")
        for i, (x, y) in enumerate(zip(a, b)):
            lines.extend(deep_diff(x, y, f"{path}[{i}]"))
        return lines
    if a != b:
        lines.append(f"{path}: {json.dumps(a, ensure_ascii=False)} -> "
                     f"{json.dumps(b, ensure_ascii=False)}")
    return lines


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="json-diff")
    parser.add_argument("old", help="first JSON file")
    parser.add_argument("new", help="second JSON file")
    args = parser.parse_args(argv)

    def load(path):
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)

    try:
        a, b = load(args.old), load(args.new)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    diffs = deep_diff(a, b)
    if not diffs:
        print("identical")
        return 0
    for line in diffs:
        print(line)
    print(f"\n{len(diffs)} difference(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
