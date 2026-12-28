"""One Line You Say to Your Alarm Clock.

Writes a single bargaining line for the snooze button.
"""

import os
import sys

ENTRY = "Okay, snooze once more and at 7:10 I become a morning person, legally binding this time."
MAX_LENGTH = 160


def validate(text):
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    # The bargain only lands if it names both the snooze and a wake-up time.
    if "snooze" not in text.lower() or ":" not in text:
        raise ValueError("entry must mention snoozing and a specific time")
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    output_path = argv[0] if argv else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
