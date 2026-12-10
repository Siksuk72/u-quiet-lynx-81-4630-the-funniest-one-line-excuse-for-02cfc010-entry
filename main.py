#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest excuse for being late."""

import os

EXCUSE = "My toaster caught fire, I threw the cat's water bowl on it, and now the cat won't speak to me."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

# Output gate: this script writes its single excuse line to /output/entry.txt only.
