#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan, mock-official ruling to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, else /output). The joke is also the
mechanism: continuing the argument now carries a price -- hosting,
paying, and explaining the screenshot to Grandma -- so silence wins.

Standard library only; no network, no input files.
"""

import os
import sys

MESSAGE = (
    "Final ruling: you're all grounded. Whoever types next hosts dinner, "
    "pays for everyone, and explains this screenshot to Grandma."
)

MAX_WORDS = 25
MAX_CHARS = 280


def validate(message: str) -> None:
    """Refuse anything the competition gate would refuse."""
    if not message.strip():
        raise ValueError("message must not be blank")
    if len(message) > MAX_CHARS:
        raise ValueError(f"message is {len(message)} chars, over {MAX_CHARS}")
    words = len(message.split())
    if words > MAX_WORDS:
        raise ValueError(f"message is {words} words, over {MAX_WORDS}")
    message.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(MESSAGE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(MESSAGE + "\n")
    print(f"Wrote {len(MESSAGE.split())}-word ruling to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
