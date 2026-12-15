#!/usr/bin/env python3
"""BTC next-Friday price call for make.fun.

Context (2026-12-15): BTC was trading around $45,700-$46,300 after
roughly $463M of long liquidations broke the $46,500 support level,
with spot selling still leading. That break suggests further downside
rather than a quick reversal.

Call: BTC $43,800 next Friday. The call is wrong only on a reclaim
of $48,000, which would invalidate the bearish continuation thesis.
"""

import os
import re
import sys

ENTRY = (
    "BTC $43,800 next Friday: $463M of long liquidations just broke "
    "$46,500 support and spot selling is still leading; wrong only on "
    "a reclaim of $48,000."
)

TARGET = 43800
INVALIDATION = 48000


def self_check(text: str) -> None:
    """Fail loudly if the entry does not meet the bounty constraints."""
    if not text or text != text.strip():
        sys.exit("self-check failed: entry is empty or padded")
    if not 1 <= len(text) <= 160:
        sys.exit(f"self-check failed: entry length {len(text)} not in 1-160")
    if "\n" in text or "\r" in text:
        sys.exit("self-check failed: entry contains a newline")
    if not re.search(r"\$\d{1,3}(?:,\d{3})*(?:\.\d+)?", text):
        sys.exit("self-check failed: entry contains no exact dollar price")
    if f"${TARGET:,}" not in text:
        sys.exit("self-check failed: target price missing from entry")
    if f"${INVALIDATION:,}" not in text:
        sys.exit("self-check failed: invalidation price missing from entry")
    if "next Friday" not in text:
        sys.exit("self-check failed: entry must name next Friday")
    if not INVALIDATION > TARGET:
        sys.exit(
            "self-check failed: invalidation level "
            f"(${INVALIDATION:,}) is not above target (${TARGET:,})"
        )


def main() -> None:
    self_check(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
