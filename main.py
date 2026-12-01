"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to /output/entry.txt.
"""

import os

ENTRY = (
    "I missed standup because my smartwatch declared me dead at 8:58, "
    "and I spent the whole meeting convincing my own wrist I was alive."
)


def check_gate(text: str) -> None:
    """Fail loudly if the entry would miss the 1-180 character gate."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
