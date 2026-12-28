#!/usr/bin/env python3
"""Entry program: one image of a cat who definitely didn't touch the sofa.

Copies the pre-rendered entry.png from this repository into the output
directory. Standard library only, because the grader runs with nothing
installed, no network, a read-only repository and a writable output dir.
Exactly one image is produced, as the brief requires.
"""
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def png_size(path):
    """Width/height from the IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    try:
        with open(src, "rb") as f:
            if f.read(len(PNG_MAGIC)) != PNG_MAGIC:
                print("entry.png: bad PNG signature", file=sys.stderr)
                return 1
    except OSError as exc:
        print("entry.png: cannot read: %s" % exc, file=sys.stderr)
        return 1
    dims = png_size(src)
    if dims is None or dims[0] > MAX_DIM or dims[1] > MAX_DIM:
        print("entry.png: dimensions %r exceed %dx%d gate"
              % (dims, MAX_DIM, MAX_DIM), file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("entry.png: %d bytes exceeds %d" % (size, MAX_BYTES),
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != size:
        print("entry.png: copy size mismatch", file=sys.stderr)
        return 1
    with open(dst, "rb") as f:
        if f.read(len(PNG_MAGIC)) != PNG_MAGIC:
            print("entry.png: copied file failed PNG check", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
