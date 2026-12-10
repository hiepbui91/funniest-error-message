"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the text is a literal.

Gate: UTF-8 text, 1-180 characters, not only whitespace; one sentence
of at most 25 words, with a realistic error code. The joke: every
printer owner knows the machine works perfectly until the one page
that matters, then gaslights you with a flawless test page.
"""

import os

ENTRY_TEXT = (
    "ERR_PRINTER_JAMMED: Your printer jammed on page one, then printed "
    "a flawless test page just to prove it was never broken."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
