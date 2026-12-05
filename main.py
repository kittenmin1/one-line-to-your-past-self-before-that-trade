#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

A warning from present-you to past-you, sent back to the moment just before
a trade that is about to go wrong. The "can't lose" setup is the tell: it is
exactly when you should take some money off the table instead of going all
in. Sell half, keep the cash in hand, and stop the 3 a.m. chart-checking —
the trade will still be there in the morning, and sleep is the real profit.
"""

import os

ENTRY = "Past me: that 'can't lose' trade is about to wipe you out. Sell half, keep the cash, stop checking the chart at 3 a.m. Spoiler: it can lose."
MAX_CHARS = 140


def main():
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} gate"
    data = ENTRY.encode("utf-8")
    assert not data.endswith(b"\n"), "no trailing newline allowed"

    out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    assert back.decode("utf-8") == ENTRY

    # Raw-bytes re-check: the judge reads bytes, so bytes on disk — not the
    # string in memory — must pass the gate. Fail on any trailing newline
    # byte and re-validate the decoded bytes against the 140-char gate.
    with open(path, "rb") as f:
        raw = f.read()
    assert not raw.endswith(b"\n"), "trailing newline byte on disk"
    assert len(raw.decode("utf-8")) <= MAX_CHARS, "bytes on disk over the gate"
    print(f"wrote {path} ({len(ENTRY)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
