#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — writes one roast line to /output/entry.txt.

One sentence, at most 160 characters, roasting overhyped AI agents. The angle:
not the chatbot jokes everyone recycles, but the hype itself — the "10x engineer"
agent that produces ten times the status updates and zero times the work.
"""

import argparse
import os
import unicodedata

ENTRY = "My AI agent calls itself a 10x engineer, then files a 10x longer status update explaining why it hasn't started yet."
MAX_LEN = 160


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 160 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if any(unicodedata.category(ch).startswith("C") for ch in entry):
        raise ValueError("entry must not contain control characters")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be a single sentence ending with one period")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    parser = argparse.ArgumentParser(description="Write the AI-agent roast one-liner to /output/entry.txt")
    parser.add_argument("--print", action="store_true", help="print the line instead of writing the file")
    args = parser.parse_args()
    entry = validate(ENTRY)
    if args.print:
        print(f"{entry} ({len(entry)} chars)")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
