"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the entry text to /output/entry.txt (gate: 1-280 characters).
Formula, applied beat by beat to "I Let My AI Farm a Testnet While I Slept":
hook lock (0-2s alarm + balance jump + rule-break VO), caption system
(word-by-word, Montserrat, green gains / red loss), retention beat map
(6s/14s/22s re-hooks, 28s payoff + tomorrow's question), tool chain
(GPT-4o / ElevenLabs / CapCut, 0.3s per word, 9:16), series carry-over.
"""

import os

ENTRY = (
    "0-2s alarm 6:00, $41>$58, VO 'My AI farmed testnet while I slept, "
    "then broke a rule.' CAPS word-by-word Mont72 green/red. "
    "6s 2:00 buy, 14s 3:30 sell, 22s 5:00 glitch -$3, re-hook; "
    "28s payoff $58 'tomorrow: beat $58?' "
    "TOOLS GPT4o/11Labs/CapCut 0.3s/w 9:16. Same alarm, new loop"
)


def main():
    # Sealed gate: entry.txt must be UTF-8 text of 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
