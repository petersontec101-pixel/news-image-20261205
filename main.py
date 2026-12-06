"""Writes the entry image to /output/entry.png.

The finished 1024x1024 PNG is kept in this repository as entry.png. This
program reads it and writes the same bytes unchanged, so every run produces
identical output. Python standard library only; no network.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    with open(os.path.join(HERE, "entry.png"), "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG file")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
