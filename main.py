#!/usr/bin/env python3
"""Print the one-line entry for the Quick Fix Three Days Later bounty."""
import os

ENTRY = (
    "Day 3: the five-minute fix is live. The typo is fixed, billing now "
    "charges everyone $0.00, and I have emailed 1,847 receipts saying "
    "'You're welcome.'"
)


def main() -> None:
    # Deliverable: one line, written verbatim to entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
