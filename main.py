#!/usr/bin/env python3
"""Best AI Shorts Formula entry: emit the formula text to the output dir.

Reads entry.txt shipped beside this script and writes it verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then verifies the copy
byte-for-byte with sha256.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_NAME = "entry.txt"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / ENTRY_NAME
    payload = source.read_bytes()
    text = payload.decode("utf-8")
    if not 1 <= len(text) <= 280 or not text.strip():
        print(
            f"gate failed: entry is {len(text)} chars, must be 1-280 non-blank",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / ENTRY_NAME
    target.write_bytes(payload)

    written = target.read_bytes()
    if written != payload:
        print("mismatch: output differs from entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(payload)} bytes) sha256={digest(payload)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
