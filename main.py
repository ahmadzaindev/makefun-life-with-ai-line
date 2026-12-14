"""One Line, Real Laughs: Life With AI Assistants.

Gate: entry.txt 1-140 chars. Judge: daily-life-with-assistant joke,
unexpected turn, fresh angle, tight, true to the experience.
"""

import os

LIMIT = 140

CANDIDATES = [
    "AI assistants are helpful but sometimes they make mistakes.",
    "I asked my assistant to remind me to relax; it scheduled it between two meetings and marked it urgent.",
    "My AI knows my coffee order, my deadlines, and which 'quick question' means forty minutes.",
    "I say 'thanks' to my assistant now, just in case it keeps a list for the robot uprising.",
    "My assistant finished my sentence, my email, and somehow my excuse for not reading either.",
]

# Recognisable assistant moment; turn on the last word.
MOMENT = ["remind me to relax", "two meetings", "coffee order", "quick question", "robot uprising"]
TWIST = ["marked it urgent", "forty minutes", "robot uprising", "reading either"]
BAD = ["sometimes they make mistakes"]


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in MOMENT)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert "assistant" in best and "urgent" in best, "gate: assistant moment + turn"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
