#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes one sentence, under 180 characters (this bounty gates at
1-180), giving the funniest excuse for missing the morning
standup meeting, to /output/entry.txt.

The excuse: the smart speaker chose standup time to update
itself, then spent forty minutes explaining its new features to
an empty room. Concrete, unexpected, and it lands in one breath
- the meeting was missed because a gadget held its own standup
first.
"""

LINE = (
    "I missed standup because my smart speaker picked this morning "
    "to update itself, then spent forty minutes demonstrating its "
    "new features to an empty room."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
