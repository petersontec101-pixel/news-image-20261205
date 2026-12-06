"""Writes the entry image to /output/entry.png.

The finished 1024x1024 PNG is stored in this repository as base64 text
(entry.png.b64). This program decodes it and writes the bytes unchanged, so
every run produces identical output. Python standard library only; no network.
"""
import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    with open(os.path.join(HERE, "entry.png.b64"), "r", encoding="ascii") as f:
        data = base64.b64decode("".join(f.read().split()))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
