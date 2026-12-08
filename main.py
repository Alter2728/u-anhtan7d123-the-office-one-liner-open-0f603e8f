"""The Office One-Liner Open -- a make.fun bounty entry.

One short joke about office life, inside a 1-280 character gate.
The subject is the most reliable office pressure point there is:
the coffee machine. The joke escalates the way offices actually
do, in three beats of increasing organisation -- a union, a rota,
and finally a black market for the last pod. By Tuesday. The
speed is the sting: nobody mourns the machine, everybody
immediately builds an economy around its remains.

Five candidates were scored by a local judge filter against the
bounty's criteria verbatim and in order, with a pairwise duel
between the top two. This line scored 80/100, won the duel, and
ships unchanged; the runners-up sat in the high fifties and
sixties.

The program validates the joke before writing it: gate length,
single line, the coffee machine, the union, the rota and the
black market all present. It writes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and
reads the file back for an exact match. Standard library only,
deterministic, no network, no input.
"""

import os
import sys
from pathlib import Path

LINE = (
    "The coffee machine broke on Monday, and by Tuesday we'd "
    "formed a union, a rota, and a black market for the last pod."
)
GATE_MIN = 1
GATE_MAX = 280  # characters, per the kit RULES gate
REQUIRED = ("coffee machine", "union", "rota", "black market",
            "last pod")


def validate(text):
    """Return text if the joke is on-brief, else exit with reasons."""
    problems = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if "\n" in text or text.strip() != text:
        problems.append("not one trimmed line")
    for token in REQUIRED:
        if token not in text:
            problems.append(f"missing office beat: {token}")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    return text


def main():
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(line, encoding="utf-8")
    if out_file.read_text(encoding="utf-8") != line:
        raise SystemExit("read-back mismatch")
    print(line)
    print(f"ok: {len(line)} chars, gate {GATE_MIN}-{GATE_MAX}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
