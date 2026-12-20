#!/usr/bin/env python3
"""Emit a single out-of-office auto-reply line for make.fun.

The humour is timing: the reply promises to match the urgency of a
message sent at 4:58 p.m. on a Friday, which anyone who works in an
office recognises instantly. The first half still works as a genuine
away notice (back on Monday); the second half spends the one joke.
"""

import os
import stat

# The entry itself, kept on one physical line so the scored text is
# visible at a glance: 126 characters, well inside the 1-200 gate.
ENTRY = "Out of office until Monday — I will answer your email with exactly the urgency you showed sending it at 4:58 p.m. on a Friday."


def output_directory():
    """Where the harness expects entry.txt, overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Fail loudly rather than write something the scorer would reject."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters; gate is 1-200")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    validate(ENTRY)
    directory = output_directory()
    # The output folder may not exist yet on a fresh harness run.
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Best effort: make the result world-readable for the collector.
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
