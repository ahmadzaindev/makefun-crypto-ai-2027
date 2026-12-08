"""Crypto and AI Predictions for 2027 — entry picker.

Goal: one bold line (<=200 chars incl. newline) predicting crypto
and AI in 2027. Scored on a committed, plausible-in-2027 claim with
a concrete mechanism (AI agents settling stablecoin invoices at
machine speed, 24/7, zero human traders); vague growth talk loses.
"""

import os

LIMIT = 200

CANDIDATES = [
    "Crypto and AI will both grow a lot in 2027 and change the world together.",
    "By the end of 2027, the highest-volume crypto market will have no human traders: AI agents settling each other's stablecoin invoices at machine speed, 24/7.",
    "In 2027, AI agents will hold more stablecoin wallets than humans hold bank apps, and pay the agent becomes a checkout button, not a metaphor.",
    "Every AI agent with a wallet becomes a taxpayer in 2027, filing its own micro-reports faster than any human day trader.",
    "By late 2027 the busiest crypto market will have zero human traders: AI agents settling each other's stablecoin invoices at machine speed, 24/7.",
]

SPECIFIC = ["2027", "stablecoin", "invoices", "machine speed", "24/7", "wallets"]
TRUE = ["zero human traders", "busiest", "stablecoin"]
BAD = ["grow a lot", "change the world"]


def score(text):
    # One committed mechanism beats "both will grow" vagueness.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
