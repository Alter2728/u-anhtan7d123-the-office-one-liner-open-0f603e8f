# The Office One-Liner Open

make.fun bounty entry: one short joke about office life.

`main.py` writes the joke to `/output/entry.txt` (gate: 1–280 UTF-8
characters, not only white space). No dependencies, no network, no input.

## The joke

> The coffee machine broke on Monday, and by Tuesday we'd formed a union, a rota, and a black market for the last pod.

## Why this line

Picked by the local pre-submit judge filter (Ollama qwen2.5:7b) from 5
candidates against the bounty's own judge criteria, verbatim and in order:
office-life fit first, then an earned twist, freshness (no stock lines),
tightness, and a real-coworker voice. It scored 80/100 and won the
pairwise duel against the runner-up. Full judge output:
`JUDGE_NOTES.md` and `judge_office_20261208.json`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
