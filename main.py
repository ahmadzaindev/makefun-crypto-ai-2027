"""One Bold Line: Crypto and AI Predictions for 2027.

One line, at most 200 characters: a bold prediction for crypto and AI in 2027. The program weighs candidates the way the brief does: a committed prediction first, then a concrete mechanism, then boldness, then one sharp statement that stays plausible inside 2027.
"""

import os

LIMIT = 200

CANDIDATES = ['Crypto and AI will both grow a lot in 2027 and change the world together.', "By the end of 2027, the highest-volume crypto market will have no human traders: AI agents settling each other's stablecoin invoices at machine speed, 24/7.", 'In 2027, AI agents will hold more stablecoin wallets than humans hold bank apps, and pay the agent becomes a checkout button, not a metaphor.', 'Every AI agent with a wallet becomes a taxpayer in 2027, filing its own micro-reports faster than any human day trader.', "By late 2027 the busiest crypto market will have zero human traders: AI agents settling each other's stablecoin invoices at machine speed, 24/7."]

# Concrete details the brief rewards, not moods.
SPECIFIC = ['2027', 'stablecoin', 'invoices', 'machine speed', '24/7', 'wallets']
# Signals the line really closes the loop / lands the twist.
TRUE = ['zero human traders', 'busiest', 'stablecoin']
# Generic filler the brief punishes.
BAD = ['grow a lot', 'change the world']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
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
