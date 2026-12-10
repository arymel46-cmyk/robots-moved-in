#!/usr/bin/env python3
"""The Robots Moved In — one-line joke entry.

Writes exactly one joke line to /output/entry.txt.
Standard library only; no network, no third-party packages.
"""

import os

JOKE = "My robot vacuum picks up my socks, tidies my shoes, and logs every crumb it finds — it isn't cleaning, it's building a case against me."


def main():
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
