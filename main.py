#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix one-line commit message to entry.txt.

The entry line is a conventional-commit subject line for a Friday 5 PM
production hotfix. Every word earns its place:

- ``fix(checkout):`` -- conventional-commit prefix with scope, so the line
  reads as a real commit in a shared history, not a slogan.
- ``revert`` -- states the fix: undo the bad deploy, don't patch around it.
- ``the 4:59 PM deploy`` -- the timestamp is the wit. One minute before
  the weekend, the deploy went out; naming the hour carries the whole
  Friday-panic story without a single extra word.
- ``that broke payments`` -- names the break in two words. Payments are
  the one thing a Friday-evening hotfix cannot leave broken.

60 chars, zero filler, no ticket noise, no exclamation marks.
"""

import os
import re
import sys

LINE = "fix(checkout): revert the 4:59 PM deploy that broke payments"

MAX_CHARS = 100

# A conventional-commit subject: type(scope): description
CONVENTIONAL_RE = re.compile(r"^(fix|feat|chore|docs|refactor|revert|perf|test|build|ci|style)(\([a-z0-9-]+\))?: .+$")


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS}-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if "!" in line:
        raise ValueError("entry line must not contain an exclamation mark")
    if not CONVENTIONAL_RE.match(line):
        raise ValueError("entry line must start with a conventional-commit prefix")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)}-char entry line to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
