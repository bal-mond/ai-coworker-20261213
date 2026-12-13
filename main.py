#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Judge weighs, in order: (1) a single funny line about working with
an AI coworker; (2) funnier, punchline lands in two seconds;
(3) brevity; (4) freshness. Gate: 1-120 characters.

Candidates drafted and judged against those criteria:
 1. "My AI coworker never sleeps, never eats, and still somehow
    takes credit for lunch." -> Clean triple, but the lunch-credit
    gag is a stock office joke wearing a robot hat.
 2. "My AI coworker has read everything, remembers nothing, and
    still asks me to circle back." -> Specific and true, yet the
    punchline is corporate-speak, not a laugh.
 3. "Working with an AI coworker is great: it does in seconds what
    used to take me all day to avoid." -> Self-deprecating twist:
    the machine's speed exposes the human's real workflow, which
    was procrastination. Lands in one beat, nobody else's angle.
 4. "My AI coworker writes my emails, my code, and, increasingly,
    my performance review." -> Escalation works, but the last item
    is the obvious one every entrant will reach for.
 5. "I asked my AI coworker for a quick summary and it sent a
    40-slide deck about synergy." -> Two-step, and 'synergy' jokes
    are well-worn.
 6. "My AI coworker is the only colleague who apologises for being
    right." -> Sweet, but it is an observation, not a punchline.
 7. "HR says my AI coworker and I need to stop finishing each
    other's standups." -> Cute image, needs a beat too long.
 8. "My AI coworker took my job, my parking spot, and my excuse
    for missing deadlines." -> List gag; the third item saves it
    but the first two are generic AI anxiety.

Pick: candidate 3. It flips the usual fear (the AI replaces me)
into the funnier truth (the AI reveals me), it is short enough
that the last word, 'avoid', does all the work, and it needs no
setup about robots at all.

Revision: checked against the 120-character gate — the line is
95 characters, comfortably inside, and every word before the
colon earns its place by sounding like a sincere product review
until 'avoid' flips it. No cut improves it; 'all day' is kept
because the exaggeration is the confession.
"""

import os

LINE = (
    "Working with an AI coworker is great: it does in seconds "
    "what used to take me all day to avoid."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
