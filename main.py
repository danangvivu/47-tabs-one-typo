#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo. Deterministic:
the same text on every run, no network, no model calls.

The line (115 characters): an agent opens 47 tabs to fix the typo
'teh'; the human in the scene — the dev — closes tab 46, the one
holding his unsaved resignation letter. The loss is already paid,
past tense, inside one frozen image: 47 tabs open, one typo, one
tab closed too many. Lessons 70/114/119/120/128/133/134/140/145.
Blind A/B (Lesson 82/131, independent judge): entry won 2/2 vs the
winner-level baseline (missed Lisbon flight) — submitted as built,
no swap.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix a typo in 'teh', and my dev closed "
    "tab 46 \u2014 the one holding his unsaved resignation letter."
)


def main() -> None:
    # The gate accepts 1-200 characters; fail loudly instead of
    # shipping an invalid entry. One line only: no newline inside.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(ENTRY) == 115, "entry text changed - re-check the gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
