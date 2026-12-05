"""Write the four-line game pitch for The Giant's Tailor to entry.txt.

Standard library only. No network access. Deterministic output: the same
four lines, joined by single newlines with no trailing newline, every run.
"""

import os
import sys

MAX_WORDS = 120
MAX_CHARS = 800

LINES = (
    "The Giant's Tailor",
    "You sew clothes for giants, and every giant arrives with a body no pattern was ever made for.",
    "In the first thirty seconds the giant ducks through your door, your tape measure unspools up his leg, and you chalk the first cut while he tries not to sneeze on the good fabric.",
    "Each fitting brings a new giant \u2014 a one-legged sea captain, a bride with six arms, a shy mountain who only visits at dawn \u2014 with a new body, a new occasion and a new impossible fabric, and every finished suit hangs in your shop window for the next giant to admire.",
)


def main():
    text = "\n".join(LINES)
    # Self-check gate: the entry must be exactly four lines, at most
    # 120 words and at most 800 characters, with no trailing newline.
    # Refuse to write anything that fails the gate.
    if len(LINES) != 4 or any(not line.strip() for line in LINES):
        print("error: entry must be exactly four non-empty lines", file=sys.stderr)
        return 1
    words = text.split()
    if len(words) > MAX_WORDS:
        print(f"error: {len(words)} words, over the {MAX_WORDS}-word limit",
              file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: {len(text)} characters, over the {MAX_CHARS}-character limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
