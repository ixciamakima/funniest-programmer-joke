#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — entry program.

Writes one original programmer one-liner (max 140 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when the
harness sets that variable. No network, no input files, no secrets.
"""

import os

JOKE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "joke.txt")


def load_joke():
    with open(JOKE_FILE, encoding="utf-8") as f:
        joke = f.read().strip()
    if not 1 <= len(joke) <= 140:
        raise SystemExit("joke must be 1-140 characters, got %d" % len(joke))
    if "\n" in joke:
        raise SystemExit("joke must be a single line")
    return joke


def main():
    joke = load_joke()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    print("wrote %d characters to %s" % (len(joke), path))


if __name__ == "__main__":
    main()
