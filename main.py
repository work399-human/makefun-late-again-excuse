#!/usr/bin/env python3
"""make.fun entry: Late Again: Funniest One-Line Excuse.

Pure Python 3 standard library. No input, no network, no randomness.
Writes one line -- the funniest excuse for being late to work -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The gate: UTF-8 text, 1 to 159 characters, not only whitespace, a
single line. Only a valid entry goes before the judge.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

MAX_CHARS = 159


def passes_gate(line):
    """The sealed gate: 1-159 chars, UTF-8, not only whitespace, one line."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")  # raises if not encodable
    return True


# Draft lines, written in this session. Each is one line a person would
# actually say to a boss, straight-faced, stretching the truth as far
# as it will go. The program picks the best one below.
CANDIDATES = [
    # v1: the leading draft -- the smart lock revoked the speaker's own
    # residency overnight, and the morning went to proving identity to
    # a front door. Fresh premise, no alarm/traffic/dog.
    "My smart lock updated overnight, decided I no longer live here, and I spent the morning proving my identity to my own front door.",
    # v2: the bus driver quits on sight of the speaker.
    "My car would not start, so I took the bus, and the bus driver took one look at me and decided today was his day off too.",
    # v3: trapped in an elevator by trombone law.
    "My elevator got stuck between floors with a man practising his trombone, and legally I could not leave until the song ended.",
    # v4: the smart home escalates to a restraining order.
    "I was locked out by my own smart home, which has decided I am an intruder and filed a restraining order against me.",
    # v5: face unlock fails after a haircut; the speaker must prove
    # their own existence to their devices.
    "My phone face unlock stopped recognising me after my haircut, so I spent the morning proving to my own devices that I exist.",
    # v6: escorted out of your own building, employment status pending.
    "The office badge reader rejected me, security escorted me out of my own building, and HR is still deciding whether I am employed.",
]

# Premises the judge brief says the rest of the field will lean on.
# A candidate carrying one loses a point.
TIRED_PREMISES = ("alarm", "traffic", "dog")


def score(line):
    """Deterministic punch rubric, judge criteria in order.

    Reads as a real late-to-work excuse (+3 when the lateness is the
    point of the line), earns its laugh in the words themselves (+3 for
    a specific absurd twist nobody saw coming), keeps a straight face
    (+2 when it sounds like something said to a boss), finds a fresh
    premise (+2 when it avoids alarm/traffic/dog and names a modern
    device turning on its owner), stays tight (+1 when it fits well
    under the cap). A tired premise loses a point.
    """
    points = 0
    low = line.lower()
    if "morning" in low or "late" in low or "spent" in low:
        points += 3
    if any(w in low for w in ("restraining order", "proving my identity",
                              "proving to my own devices", "decided today",
                              "legally i could not leave",
                              "still deciding whether i am employed")):
        points += 3
    if "my " in low and ("i " in low or "i'm" in low):
        points += 2
    if any(w in low for w in ("smart lock", "smart home", "face unlock",
                              "badge reader", "elevator", "bus driver")):
        points += 2
    if len(line) <= 140:
        points += 1
    for word in TIRED_PREMISES:
        if word in low:
            points -= 1
    return points


def pick(candidates):
    """Pick the highest-scoring candidate that passes the gate.

    Ties break toward the leading draft (v1), then toward the shorter
    line, so the punch stays tight.
    """
    valid = [c for c in candidates if passes_gate(c)]
    if not valid:
        raise ValueError("no candidate passes the 159-char gate")
    return max(valid, key=lambda c: (score(c), c == candidates[0], -len(c)))


# The final line, chosen by the rubric above.
LINE = pick(CANDIDATES)


def main():
    """Write the chosen excuse line to entry.txt, no trailing newline."""
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))
    print(LINE)


if __name__ == "__main__":
    main()
