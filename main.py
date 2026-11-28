#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — entry builder (v3).

Writes one deterministic, original one-line review to /output/entry.txt
and validates the competition gate locally:

  * UTF-8 text
  * 1 to 200 characters
  * not only whitespace
  * exactly one line (no newline characters inside the text)

Stdlib only. No network, no randomness, no files outside this repo.
"""

import hashlib
import os
import sys

ENTRY = (
    "Five stars for confidence, one star for evidence: he sent the error "
    "as a screenshot of a screenshot, then at 3:04 a.m. asked why I "
    "hadn't 'just fixed it' yet."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> list[str]:
    """Return a list of gate violations (empty means the entry is valid)."""
    problems: list[str] = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            f"length {len(text)} chars outside [{MIN_CHARS}, {MAX_CHARS}]"
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover - defensive
        problems.append(f"not encodable as UTF-8: {exc}")
    return problems


def round_trip_check(path: str, expected: bytes) -> list[str]:
    """Read the file back and confirm it is byte-identical to what we
    wrote, decodes as UTF-8, and still passes the gate. Edge cases this
    catches: a stray trailing newline, a partial write, or an encoding
    change between the in-memory text and the bytes on disk."""
    problems: list[str] = []
    try:
        actual = open(path, "rb").read()
    except OSError as exc:
        return [f"cannot read back {path}: {exc}"]
    if actual != expected:
        problems.append(
            f"round-trip mismatch: wrote {len(expected)} bytes, "
            f"read back {len(actual)} bytes"
        )
        return problems
    try:
        text = actual.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [f"written file is not valid UTF-8: {exc}"]
    problems.extend(validate(text))
    if actual.endswith(b"\n") or actual.endswith(b"\r"):
        problems.append("file ends with a newline byte; entry must be one line")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"GATE FAIL: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)

    problems = round_trip_check(OUTPUT_PATH, data)
    if problems:
        for problem in problems:
            print(f"ROUND-TRIP FAIL: {problem}", file=sys.stderr)
        return 1

    digest = hashlib.sha256(data).hexdigest()
    print(f"entry: {ENTRY}")
    print(f"chars: {len(ENTRY)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {digest}")
    print(f"wrote: {OUTPUT_PATH}")
    print("round-trip: OK (read-back bytes identical, gate re-passed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
