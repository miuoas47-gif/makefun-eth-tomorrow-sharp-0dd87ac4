#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes the single sharpest one-to-two-sentence ETH call for the next
trading day to /output/entry.txt. The call is a fixed constant, so every
run writes byte-identical output: no clock, no randomness, no network.
"""

import os
import sys

CALL = (
    "ETH falls tomorrow: a hot November CPI print at 8:30 ET reprices "
    "January rate-cut odds and extends spot ETH ETFs' 14-session outflow "
    "streak. Wrong if ETH closes above $1,467."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
MAX_CHARS = 240


def validate(call):
    """The sealed gate accepts only UTF-8 text of 1 to 240 characters."""
    if not 1 <= len(call) <= MAX_CHARS:
        raise ValueError(
            "call is %d characters, outside the 1-%d gate" % (len(call), MAX_CHARS)
        )
    if not call.strip():
        raise ValueError("call is only white space")


def main():
    validate(CALL)
    out_dir = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
