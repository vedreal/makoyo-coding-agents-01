#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Entry program for the make.fun bounty
u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets the hallucinated-API failure mode:
coding agents inventing functions, flags, and config keys that do not
exist in the real library.
"""

import os

SENTENCE = (
    "Never invent an API, flag, or config key: check it against the "
    "installed library first, and if you cannot verify it, say so and stop."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
