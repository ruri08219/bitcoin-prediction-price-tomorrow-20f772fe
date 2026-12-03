"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 Dec 2026
(the day after entries close) to /output/entry.txt.

Forecast (chosen from two candidates; see CANDIDATES.md):
  Bitcoin closes 6 Dec at $55,000. Today's flush swept $50,823 on 4x
  volume, then reclaimed $53k — a capitulation wick, not a trend break.
  Expect a bounce toward the $55k midpoint of the wick and the broken
  $58.7k floor. Wrong if $50,823 closes below it: then $48k.

Grounding (live data, 3 Dec 2026 ~21:31 WIB, Hyperliquid public API):
  BTC $53,221; daily candles 26 Nov-2 Dec held a $58.7k-$62k range;
  3 Dec flushed to a $50,823 low on ~4x average volume, then recovered
  to $53,221. The $55,000 target is the midpoint of the $50,823 wick
  low and the broken $58,700 range floor ($54,761, rounded to $55,000).
"""

import os

ENTRY = (
    "Bitcoin closes 6 Dec at $55,000. Today's flush swept $50,823 on 4x "
    "volume, then reclaimed $53k \u2014 a capitulation wick, not a trend "
    "break. Expect a bounce toward the $55k midpoint of the wick and the "
    "broken $58.7k floor. Wrong if $50,823 closes below it: then $48k."
)


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    # Output dir is overridable (ENTRY_OUT_DIR) so a harness can redirect
    # the entry file without editing the code; default stays /output.
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
