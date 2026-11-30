#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — entry program.

Writes one original programmer one-liner (max 140 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when the
harness sets that variable. No network, no input files, no secrets.
"""

import os

JOKE = "The PM asked for an estimate. I said two weeks. That was six sprints ago."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print("wrote %d characters to %s" % (len(JOKE), path))


if __name__ == "__main__":
    main()
