# Funniest Programmer Joke

One-line entry for make.fun bounty
`u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802`
— "The One-Liner Room: Funniest Programmer Joke".

## The joke

> The PM asked for an estimate. I said two weeks. That was six sprints ago.

75 characters, one line, no explanation needed.

## How it works

`main.py` writes the joke above to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness sets it).
No network, no input files, no secrets.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/joke-out python3 main.py
cat /tmp/joke-out/entry.txt
```

## License

MIT — see `LICENSE`.
