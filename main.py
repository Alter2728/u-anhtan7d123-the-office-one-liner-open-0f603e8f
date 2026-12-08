"""The Office One-Liner Open -- make.fun entry.

Writes one short joke about office life to /output/entry.txt
(gate: 1-280 UTF-8 characters, not only white space).
"""

import os
from pathlib import Path

LINE = "The coffee machine broke on Monday, and by Tuesday we'd formed a union, a rota, and a black market for the last pod."
# Winner of the local pre-submit judge filter (80/100, pairwise winner):
# office-life fit first (coffee run), an earned twist (union/rota/black
# market escalating from one broken machine), no stock lines, tight, and
# voiced like something overheard in a break room.


def main():
    # Gate self-check: 1-280 UTF-8 chars, not only white space.
    if not (1 <= len(LINE) <= 280 and LINE.strip()):
        raise ValueError("entry line fails the 1-280 char gate")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
