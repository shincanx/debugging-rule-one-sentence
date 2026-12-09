#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — entry 1.

Writes one debugging rule (200 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

RULE = (
    "Never debug on your laptop what fails in CI: reproduce it in the exact "
    "image first \u2014 'works on my machine' is a location, not a result."
)


def main() -> None:
    # Gate check: the bounty requires one sentence of 1-200 characters.
    rule = RULE.strip()
    assert 1 <= len(rule) <= 200, f"rule is {len(rule)} characters"
    assert rule.count(".") == 1 and rule.endswith("."), "rule must be one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(rule)
    print(f"wrote {len(rule)} characters to {path}")


if __name__ == "__main__":
    main()
