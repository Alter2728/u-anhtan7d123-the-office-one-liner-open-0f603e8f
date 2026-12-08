# Judge filter notes — The Office One-Liner Open

- Judge: local pre-submit filter, `~/workspace/makefun/judge/judge_text.py`
  (Ollama qwen2.5:7b), criteria = the bounty's own judge criteria verbatim,
  in order, with `--pairwise`.
- 5 candidates in `~/workspace/makefun/judge/candidates_office_20261208.txt`.
- Full output: `judge_office_20261208.json` (also
  `~/workspace/makefun/judge/judge_office_20261208.txt`).

| # | Candidate (short) | Score | Source |
|---|-------------------|-------|--------|
| 3 | coffee machine broke Monday, union/rota/black market by Tuesday | 80 | ollama |
| 1 | "quick question" subject line → invite + deck + pre-read | 68 | ollama |
| 2 | team-building trust falls; HR rebuilding trust | 68 | ollama |
| 0 | new guy asks what the meeting is about; three different answers | 65 | heuristic (Ollama timed out on this one) |
| 4 | out-of-office on holiday, laptop came along | 58 | ollama |

- Pairwise duel (top two): winner A — the coffee-machine line.
- Verdict: submit. Top score 80 ≥ 60, no revision round needed.
- Winner (116 chars, within the 1–280 gate):

  The coffee machine broke on Monday, and by Tuesday we'd formed a union, a rota, and a black market for the last pod.
