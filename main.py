#!/usr/bin/env python3
"""Write the Christmas tree's one-line complaint to entry.txt.

The bounty asks for a single judged line, at most 200 characters, in the
voice of the tree itself on Christmas morning. The program validates the
line strictly before writing it, so a malformed edit fails loudly instead
of producing an entry the gate would reject.
"""

import os
import sys
import tempfile
import unicodedata

LINE = (
    "Good morning \u2014 I held your crooked star, forty ornaments, and "
    "blinking lights all night while you slept, and my water bowl's "
    "been dry since Tuesday."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless *line* is a clean single line."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, limit is {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must not contain a newline or tab")
    if "  " in line:
        raise ValueError("line must not contain doubled spaces")
    if not line.strip(" ."):
        raise ValueError("line must contain actual words, not just punctuation")
    if "#" in line:
        raise ValueError("line must not contain a hashtag")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("line must not contain a URL")
    for char in line:
        if unicodedata.category(char).startswith("C"):
            raise ValueError(f"line contains a control character: {char!r}")


def output_path() -> str:
    """Return /output/entry.txt when /output exists, else ./entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_atomic(path: str, text: str) -> None:
    """Write *text* to *path* atomically with mode 644.

    The text goes to a temporary file in the same directory first and is
    then renamed over the target, so a reader never sees a half-written
    entry and a crash mid-write leaves the previous file untouched. The
    temporary file is removed again if anything fails before the rename.
    """
    directory = os.path.dirname(path) or "."
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    path = output_path()
    write_atomic(path, LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
