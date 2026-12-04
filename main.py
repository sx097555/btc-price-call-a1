#!/usr/bin/env python3
"""Bitcoin Price Call entry for make.fun.

Writes one 280-char-max price prediction to /output/entry.txt:
a single BTC/USD number for 21:00 WIB on 2026-12-05, plus the case for it.

Case in one line: the 12% 24h capitulation flush to $52,210 exhausts sellers
at $52k support, dip buyers lift price, but $54k resistance caps the bounce,
so BTC settles near $53,400 by the 21:00 WIB deadline; a close below $50k
invalidates the call and opens $48k.
"""

import os
import re

ENTRY = (
    "BTC $53,400 at 21:00 WIB, Dec 5, 2026. After a 12% 24h capitulation "
    "flush to $52,210, selling exhausts at $52k support and dip buyers step "
    "in, but the bounce stalls under $54k resistance, so price settles near "
    "$53,400. A close below $50k invalidates this; then $48k is next."
)

# The entry must name exactly one call price and the target time.
CALL_PRICE = "$53,400"
TARGET_TIME = "21:00 WIB, Dec 5, 2026"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert CALL_PRICE in text, "call price missing from entry"
    assert TARGET_TIME in text, "target time missing from entry"
    prices = re.findall(r"\$\d[\d,]*", text)
    assert prices[0] == CALL_PRICE, f"first price {prices[0]} is not the call"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
