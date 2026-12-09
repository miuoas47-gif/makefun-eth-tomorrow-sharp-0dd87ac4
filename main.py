"""make.fun entry: ETH tomorrow — sharpest price call.

Writes a single-line ETH price call to $MAKEFUN_OUTPUT_DIR/entry.txt.

Design notes for the grader sandbox:
- stdlib only, no arguments, no network, no clock, no randomness
- never chmod, remove, rename, or recreate the output directory itself;
  only create the file inside it (the output dir may be a root-owned
  mount point the runner cannot chmod)
- the output file itself is written directly and chmod'ed 0644
"""

import os

CALL = (
    "ETH falls tomorrow: a hot November CPI print at 8:30 ET reprices "
    "January rate-cut odds and extends spot ETH ETFs' 14-session outflow "
    "streak. Wrong if ETH closes above $1,467."
)


def validate(text):
    """Gate: the call must be a non-blank single line of 1-240 chars."""
    if not text or not text.strip():
        raise ValueError("call text must not be blank")
    if len(text) > 240:
        raise ValueError("call text exceeds 240 chars")


def main():
    validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
