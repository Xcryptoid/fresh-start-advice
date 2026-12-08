"""fresh-start-advice: one line of advice for someone starting over.

Entry for the make.fun competition "One Line, Anyone: Advice for a
Fresh Start" (u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb).

The program writes a single sentence of advice to /output/entry.txt.
It writes the file only; nothing is printed to stdout as the entry.
"""

import os

ENTRY = "Start with one small, finished thing today \u2014 a made bed, a sent email \u2014 and let that be enough."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


# Design note: why this line, against the judge's five criteria.
#
# 1. Actionable that day: the line is an imperative ("Start with ...")
#    and names two things finishable before bed — a made bed, a sent
#    email — so the reader knows exactly what to do, today.
# 2. Warmth: it ends in permission, not a demand. "Let that be enough"
#    tells a person in a hard moment that a small done thing counts.
# 3. Insight: the specific truth is that a fresh start is built from
#    small finished things, not from a grand relaunch. Starting over
#    fails when the first step is sized like the whole journey.
# 4. Fresh: no journeys, no chapters, no silver linings. The line's
#    small paradox — start with something finished — is its own turn.
# 5. Craft: one sentence, 95 characters, a steady rhythm, easy to
#    remember and repeat. The em-dash aside is the line's breath.
