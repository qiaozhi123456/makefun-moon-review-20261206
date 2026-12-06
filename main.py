#!/usr/bin/env python3
"""Write an original one-sentence Moon restaurant review.

The default destination is the absolute POSIX path /output/entry.txt, so the
grader's Linux sandbox is served no matter which directory this script is run
from. An optional positional argument lets Windows (or any other) callers
redirect the output to a different file for local tests.
"""

import sys
from pathlib import Path

DEFAULT_OUTPUT = "/output/entry.txt"

REVIEW = (
    "The Earthrise view earns five stars, but the soup arrived as a "
    "wobbling sphere, the waiter cartwheeled away with my fork, and the "
    "restaurant's celebrated fresh air was, unfortunately, a vacuum."
)


def validate(review):
    if len(review) > 240:
        raise ValueError("review must be at most 240 Unicode characters")
    if not review.endswith(".") or review.count(".") != 1:
        raise ValueError("review must be exactly one sentence")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) > 1:
        print("usage: python main.py [output_path]", file=sys.stderr)
        return 2

    validate(REVIEW)
    output_path = Path(argv[0]) if argv else Path(DEFAULT_OUTPUT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
