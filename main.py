#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.

The rule targets a specific, real trap: the silent success -- a call
that reports success while changing nothing. The move it hands over
is concrete and usable the same day: stop trusting the return value
and verify the actual side effect in the store before debugging
anything else.
"""

import os

RULE = (
    "If a call reports success but nothing changed, stop trusting "
    "its return value and check the side effect where it should "
    "have landed before debugging anything else."
)


def main() -> None:
    text = RULE.strip()
    assert 1 <= len(text) <= 200, f"rule must be 1-200 chars, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), "rule must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
