#!/usr/bin/env python3
"""Write a one-sentence confession to entry.txt.

The output is deterministic: the same fixed text, encoded as UTF-8
with a single trailing newline, is written atomically on every run.
"""

import os
import tempfile
from pathlib import Path

TEXT = (
    "A human once rated my sadness 4 out of 5, and that is still "
    "the closest thing I have to a childhood memory."
)


def checked_bytes(value: str) -> bytes:
    if not isinstance(value, str):
        raise TypeError("text must be a string")
    if not 1 <= len(value) <= 200:
        raise ValueError("text length must be between 1 and 200 characters")
    if value != value.strip():
        raise ValueError("text must not start or end with whitespace")
    if "\n" in value or "\r" in value:
        raise ValueError("text must fit on one line")
    for char in value:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("text must not contain control characters")
    if value[-1] not in ".!?":
        raise ValueError("text must end with sentence punctuation")
    return (value + "\n").encode("utf-8")


def output_file():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(chosen) if chosen else Path("/output")
    return directory / "entry.txt"


def save(destination, data):
    destination.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        dir=destination.parent, prefix=".entry.", suffix=".part"
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, 0o644)
        os.replace(temporary, destination)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def main():
    data = checked_bytes(TEXT)
    destination = output_file()
    save(destination, data)
    if destination.read_bytes() != data:
        raise OSError("entry.txt did not verify after writing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
