#!/usr/bin/env python3
"""Friday Ship Lie-Off entry runner (Python 3.13, standard library only).

Reads the shipped one-line entry from ``entry.txt`` next to this script
(or under ``MAKEFUN_BOT_DIR`` when the harness sets it), validates it
against the bounty gate, and copies it byte-for-byte to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

Gate (from the bounty rules): the output must be UTF-8 text of 1 to 140
characters, not only whitespace.
"""

import os
import sys

MAX_CHARS = 140


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if not bot_dir:
        bot_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(bot_dir, "entry.txt")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")

    try:
        with open(source, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        return fail("cannot read %s: %s" % (source, exc))

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return fail("entry.txt is not valid UTF-8: %s" % exc)

    body = text.strip()
    if not body:
        return fail("entry.txt is empty or only whitespace")
    if len(body) > MAX_CHARS:
        return fail(
            "entry is %d characters, over the 140-character limit" % len(body)
        )
    if "\n" in body:
        return fail("entry must be a single line")

    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    payload = body.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)

    # Post-write verification: the shipped output must be byte-identical
    # to the validated entry, so a partial or mangled write fails loudly
    # instead of silently submitting a wrong line.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        return fail("verification failed: output differs from validated entry")

    print("wrote %s (%d characters, verified)" % (target, len(body)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
