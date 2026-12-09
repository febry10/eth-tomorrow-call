"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one call: ETH falls tomorrow, driven by continuing spot ETF
outflows, invalidated if ETH trades above $1,476, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The call commits to one direction (down), names one specific,
checkable catalyst (spot ETH ETF outflows continuing after $365
million left last week), and pins invalidation to one exact price
($1,476 — the 24-hour high, just above the ~$1,442.5 market checked
2026-12-09 02:10 WIB). No hedging, no range, no vague theme.

Python standard library only, deterministic, no network access.
"""

import os
import sys

CALL = (
    "ETH falls tomorrow as spot ETF outflows continue after "
    "$365 million left last week. "
    "Wrong if ETH trades above $1,476."
)


def sentence_count(text: str) -> int:
    """Count sentences by terminal punctuation (. ! ?)."""
    return sum(1 for ch in text if ch in ".!?")


def main() -> int:
    # Validate the call before writing anything.
    if not CALL or not CALL.strip():
        print("error: call is empty", file=sys.stderr)
        return 1
    if "\n" in CALL or "\r" in CALL:
        print("error: call must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(CALL) <= 240:
        print(
            "error: call must be 1-240 characters, got %d" % len(CALL),
            file=sys.stderr,
        )
        return 1
    sentences = sentence_count(CALL)
    if not 1 <= sentences <= 2:
        print(
            "error: call must be 1-2 sentences, got %d" % sentences,
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the call (plus the single trailing newline), so a silent write
    # failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != CALL + "\n":
        print("error: entry.txt does not match the call", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 240:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1
    if not 1 <= sentence_count(written.rstrip("\n")) <= 2:
        print("error: verified entry sentence count out of range", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(CALL), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
