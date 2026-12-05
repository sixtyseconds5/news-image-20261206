#!/usr/bin/env python3
"""Entry runner for the make.fun bounty
"Today's News in One Image: sum up Sunday 6 December 2026 in a single page".

Standard library only. Copies entry.png next to this file to the output
directory (default /output, overridable with MAKEFUN_OUTPUT_DIR), verifies
the copy byte-for-byte with SHA-256, prints both hashes, and exits non-zero
on any mismatch. If entry.png is missing, gen_poster.py is run first to
regenerate it.
"""

import hashlib
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
GENERATOR = os.path.join(HERE, "gen_poster.py")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.exists(SOURCE):
        print("entry.png missing - regenerating with gen_poster.py ...")
        result = subprocess.run(
            [sys.executable, GENERATOR],
            cwd=HERE,
            capture_output=True,
            text=True,
        )
        print(result.stdout, end="")
        if result.returncode != 0:
            print(result.stderr, file=sys.stderr)
            print("ERROR: gen_poster.py failed", file=sys.stderr)
            return 1
        if not os.path.exists(SOURCE):
            print("ERROR: gen_poster.py did not produce entry.png",
                  file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    shutil.copyfile(SOURCE, dest)

    src_hash = sha256_of(SOURCE)
    dst_hash = sha256_of(dest)
    print("source:      %s  sha256=%s" % (SOURCE, src_hash))
    print("destination: %s  sha256=%s" % (dest, dst_hash))

    if src_hash != dst_hash:
        print("ERROR: SHA-256 mismatch - copy is not byte-identical",
              file=sys.stderr)
        return 1

    print("OK: entry.png copied byte-for-byte (%d bytes)"
          % os.path.getsize(dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
