#!/usr/bin/env python3
"""Entry for "The Alarm Clock's Funniest Excuse"
(make.fun bounty u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

Writes the alarm clock's one-line excuse for failing to wake its owner
to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable
is unset. Python 3.13, standard library only, no network.
"""

import os
import sys

ENTRY = "I rang at seven \u2014 but you slapped me so hard I woke up in next Tuesday."

# Usage: python3 main.py [--help]
# Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-line alarm clock excuse to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry line must be 1-100 characters. Fail loudly
# instead of silently writing an entry that cannot pass.
if not 1 <= len(ENTRY) <= 100:
    print(
        f"error: entry line must be 1-100 characters, got {len(ENTRY)}",
        file=sys.stderr,
    )
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
