#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Writes one short, ultra-polite rule to /output/entry.txt for the
make.fun competition u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.

Gate: UTF-8 text, 1 to 160 characters, not only white space.
Deterministic: the same rule is written on every run.
"""

import os

RULE = (
    "Please wipe the microwave when you're done \u2014 "
    "it works hard, asks for so little, and remembers every splatter."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(RULE) <= 160, f"rule is {len(RULE)} chars, must be 1-160"
    assert RULE.strip(), "rule must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RULE)
    # Read back and confirm the file holds exactly the rule before
    # setting its mode, so a partial write can never pass silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == RULE, "written output does not match the rule"
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
