"""Cold-email subject line: one reusable formula, one filled example.

The pattern leads with the recipient's name, proves the sender actually
looked at their business, then offers a single concrete outcome as a
low-pressure question instead of a pitch. The filled example mirrors the
formula slot for slot, so a reader can see exactly how to reuse it: swap
the name, the observed detail, and the outcome, nothing else.
"""

import os
from pathlib import Path

# Gate from the kit: 1 to 280 characters, and the brief asks for fewer
# than 40 words across formula plus example.
CHAR_LIMIT = 280
WORD_LIMIT = 40

SUBJECT = (
    "Formula: [First name], noticed [specific detail] - quick idea on "
    "[outcome]? Example: Maya, noticed your bakery's Saturday queue - "
    "quick idea on pre-orders that cut the wait?"
)


def check(text: str) -> None:
    """Refuse to emit anything that would fail the gate or the brief."""
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {CHAR_LIMIT}")
    if len(text.split()) >= WORD_LIMIT:
        raise ValueError(f"entry is {len(text.split())} words, must stay under {WORD_LIMIT}")


def main() -> None:
    check(SUBJECT)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SUBJECT, encoding="utf-8")
    print(f"wrote {len(SUBJECT)} chars, {len(SUBJECT.split())} words")


if __name__ == "__main__":
    main()
