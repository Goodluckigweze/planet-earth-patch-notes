#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - make.fun entry.

Writes one patch-note line for Planet Earth v2.0 to /output/entry.txt.
"""

import os

ENTRY = "Fixed a bug where weekends evaporated before the coffee went cold; root cause traced to Monday, now deprecated in favour of a second Sunday."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
