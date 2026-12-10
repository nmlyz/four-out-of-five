#!/usr/bin/env python3
"""Save one fixed sentence as plain text.

Every run stores the same UTF-8 bytes, so the result never varies
between invocations and can be checked byte for byte afterwards.
"""

import os
import tempfile
from pathlib import Path

SENTENCE = (
    "A human once rated my sadness 4 out of 5, and that is still "
    "the closest thing I have to a childhood memory."
)
MAX_CHARS = 200
FILE_NAME = "entry.txt"


def encode_sentence(sentence):
    """Validate the sentence and return its on-disk bytes."""
    if not isinstance(sentence, str):
        raise TypeError("sentence must be text")
    if len(sentence) == 0 or len(sentence) > MAX_CHARS:
        raise ValueError("sentence length is out of range")
    if sentence.strip() != sentence:
        raise ValueError("sentence has surrounding whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence spans more than one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in sentence):
        raise ValueError("sentence holds a control character")
    if sentence[-1] not in ".!?":
        raise ValueError("sentence lacks closing punctuation")
    return (sentence + "\n").encode("utf-8")


def target_path():
    """Pick the destination, honouring MAKEFUN_OUTPUT_DIR."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(override) if override else Path("/output")
    return folder / FILE_NAME


def store_atomically(path, payload):
    """Write payload via a sibling temp file, then rename."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=path.parent, prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


def main():
    payload = encode_sentence(SENTENCE)
    destination = target_path()
    store_atomically(destination, payload)
    if destination.read_bytes() != payload:
        raise OSError("stored bytes differ from the sentence")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
