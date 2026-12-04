#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case (make.fun).

Writes a single 280-character forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt): one specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus the reasoning behind it.

The call: $54,800. Built 4 Dec 2026 from that morning's market facts:
BTC had just flushed -12% to an intraday low near $50,900 on the US
NSA quantum-encryption warning, with about $2.6B of liquidations, after
opening the day near $59,500. The forecast is a relief bounce retracing
roughly 45% of that $8,600 drop ($50,900 + 0.45 x $8,600 = $54,770,
rounded to $54,800), capped below the breakdown level; a daily close
under $50,900 would void it. The program is fully deterministic: the
text is fixed, no clock, no randomness, no network, no input files.
"""

import os
import sys

FORECAST = (
    "BTC: $54,800 at 21:00 WIB, 5 Dec 2026. Thursday's -12% flush to "
    "$50,900 on the NSA quantum warning liquidated $2.6B and spent the "
    "forced sellers. Retracing ~45% of the $8,600 drop from the $59,500 "
    "breakdown level lands at $54,800; a daily close below $50,900 "
    "voids the call."
)


def main() -> int:
    text = FORECAST
    if not (1 <= len(text) <= 280):
        print(f"entry must be 1-280 chars, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify: the file on disk must be byte-identical to
    # the forecast, with no trailing newline or encoding surprise.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("entry.txt does not match the forecast", file=sys.stderr)
        return 1
    if "$54,800" not in text:
        print("forecast must state the called price", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
