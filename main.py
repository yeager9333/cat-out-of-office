#!/usr/bin/env python3
"""Copy the cat's out-of-office line into the harness output directory."""

import os
import sys
from pathlib import Path


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        fail(f"missing entry file: {source}")
    payload = source.read_bytes()
    if not payload.strip():
        fail("entry.txt is empty")

    raw_out = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw_out:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    out_dir = Path(raw_out)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(payload)

    copied = target.read_bytes()
    if copied != payload:
        fail("copied entry.txt is not byte-identical to the source")
    print(f"wrote {target} ({len(copied)} bytes)")


if __name__ == "__main__":
    main()
