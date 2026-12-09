#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH call for the next trading day to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call commits to one direction, names one checkable catalyst
(spot ETF outflows) and gives one exact invalidation price.

After writing, the program reads the file back and proves the
written bytes are exactly the call plus one trailing newline:
it compares the text and checks the file's sha256 against the
expected digest computed from the call itself.
"""

import hashlib
import os

CALL = (
    "ETH falls tomorrow as spot ETF outflows continue after "
    "$365 million left last week. "
    "Wrong if ETH trades above $1,476."
)

# sha256 of (CALL + "\n") encoded as UTF-8, computed at build time.
EXPECTED_SHA256 = "6d4fc37b0c6d6253cf800a9467f14730dfa9ef05a73407946649e9a28fe04d75"


def _check_gate(text: str) -> None:
    if not text:
        raise SystemExit("call must not be empty")
    if len(text.splitlines()) != 1:
        raise SystemExit("call must be a single line")
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"call is {len(text)} chars, must be 1-240")
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise SystemExit("call must be 1-2 sentences")


def main() -> None:
    text = CALL.strip()
    _check_gate(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    # Read back and self-check: exact bytes, gate re-checked, hash match.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != (text + "\n").encode("utf-8"):
        raise SystemExit("entry.txt bytes do not match the call")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: {digest}")
    _check_gate(raw.decode("utf-8").rstrip("\n"))
    print(f"wrote {len(text)} chars to {path} sha256={digest}")


if __name__ == "__main__":
    main()
