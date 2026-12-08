#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line (max 200 chars) to /output/entry.txt.
Standard library only.
"""

import os

LINE = "I renamed every variable to data2 because the codebase had 300 variables named data, and not one of them contained data."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
