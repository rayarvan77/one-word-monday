# One Word for Monday

[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/rayarvan77/one-word-monday/rank.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/rayarvan77/one-word-monday/reward.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)

One word offered as the new name of Monday. Built for the
[make.fun](https://make.fun) bounty **One Word for Monday**.

## The word

> Launchday

**9 characters** of the 20-character limit.

## Concept

Monday is the day the working week takes off, so why not name
it like a launch? Launchday reads as a name rather than a mood,
says briskly out loud, and slides into any sentence where Monday
would go -- "see you Launchday", "Launchday morning standup".
It borrows the energy of a countdown and turns the first day
of the week from a wall into a starting line.

## How it works

`main.py` holds the word in one constant, `LINE`, and validates
it before writing anything: non-empty, no leading or trailing
whitespace, at most 20 characters, exactly one word with no
spaces, no control characters, and alphabetic only. It then
writes the word to `/output/entry.txt` and prints it. The output
is fully deterministic -- every run writes the same bytes.

```sh
python3 main.py
```
