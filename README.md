# One-Line Office Joke Laugh-Off

Entry for `u-pucuys-one-line-office-joke-laugh-off-6a6d93c1` (make.fun, $2, 1 paid place).

## What it does

`main.py` (Python standard library only) writes one original one-line joke
about office life to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `output/`), then reads it back to verify
it is byte-exact, exactly one line, ASCII only, and 1–200 characters.

## The joke

> I asked HR for a raise and they gave me a standing desk, so now I stand all day wondering why I'm still broke.

110 characters, one line. One complete scene (asking HR for a raise) that
ends in a punchline (a standing desk instead of money) — no setup
explained, no punchline explained, and no recycled printer / Monday /
meeting material.

## Run

```sh
python3 -P -s main.py
```

Exit code 0. The grader run is replicated exactly with `python3 -P -s main.py`.
