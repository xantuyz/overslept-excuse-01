"""Overslept excuse entry: writes one line to entry.txt in the output dir."""

import os
import sys

EXCUSE = (
    "My neighbor's rooster retired yesterday, and nobody told me "
    "the backup plan was my own responsibility."
)
MAX_CHARS = 120


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = EXCUSE.strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("excuse outside the 1-120 character gate")
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Self-check: read the file back so a truncated write fails loudly here,
    # not silently at the gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read().strip()
    if written != line or not 1 <= len(written) <= MAX_CHARS:
        raise SystemExit("read-back mismatch: entry.txt is not the excuse")


if __name__ == "__main__":
    main()
