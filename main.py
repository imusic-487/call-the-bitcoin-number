"""Call the Bitcoin number: one Bitcoin price call for 00:00 UTC, 8 Dec 2026.

Writes a single definite price plus one sentence of causal reasoning to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib
only, no network.
"""

import os

ENTRY = (
    "Bitcoin: $46,000 at 00:00 UTC on 8 December 2026. "
    "After the denied OpenAI rumour triggered $3.8B of liquidations and $9B "
    "of realised losses into the $40,833 low, spent sellers and the "
    "nine-developer post-quantum plan let price retrace toward the $45,500 "
    "Dec 4 close."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry length {len(text)} outside 1-280 chars")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count("at 00:00 UTC on 8 December 2026") != 1:
        raise ValueError("entry must name the target moment exactly once")
    if text.count("$46,000") != 1:
        raise ValueError("entry must state one price call")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
