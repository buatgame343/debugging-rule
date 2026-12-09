# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/buatgame343/debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/buatgame343/debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the make.fun bounty
[u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
($2 prize, 8 paid places, free entry).

## The rule

> Never trust a green test you have never watched go red: break the code on purpose, run the test, and only ship once you have seen it fail.

138 characters, one sentence.

## Why this rule

It names a real, costly trap: a passing test that has never been seen to
fail may be testing nothing at all — a wrong assertion, a skipped branch,
a mock that swallows the real behaviour — and it silently certifies broken
code. The move is concrete and takes a minute, the same day: deliberately
break the code the test is supposed to catch, run the test, and only trust
(and ship) it once you have watched it go red. It is easy to recall
mid-debug, and it changes what a developer does next in a way that saves
real time: one red test now beats hours chasing a bug the suite claimed
was impossible.

## How it runs

`main.py` writes the rule to `entry.txt` in the output directory. It
honours the `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` environment
variables (defaults `/input` and `/output`). The rule needs no input data.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — writes `entry.txt`
- `README.md` — this file
- `LICENSE` — MIT licence
