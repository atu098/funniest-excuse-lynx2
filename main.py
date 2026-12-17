#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late to work."""

import os
import sys

# Draft notes for this specific excuse:
# - The culprit should not quite be the speaker, so blame
#   lands somewhere ridiculous but familiar: dream-me.
# - Everyone has woken from a dream where the morning
#   already went perfectly; that recognition is the setup.
# - Got ready, commuted, and nailed the standup makes
#   dream-me annoyingly competent, sharpening the contrast
#   with actual-me still in bed, and standup is exactly
#   the meeting a late person has just missed for real.
# - The punchline is a tiny admin failure, forgetting to
#   wake the real person, not a huge invented disaster.
# - That smallness makes it sayable to a manager: it
#   admits lateness instead of claiming a catastrophe.
# - Rejected: a cat on the work clothes (pet excuses are
#   everyone's first reach) and an alarm clock in couples
#   therapy (funny, but needs more setup than one line).
# - Rejected: a train arriving in yesterday's schedule,
#   clever wordplay yet colder and less relatable at 9 a.m.
# - Hyphenated actual-me mirrors dream-me as a matched
#   pair, and ending on the handoff leaves no trailing tail.
LINE = (
    "Sorry I'm late — in my dream I got ready, commuted, and "
    "nailed the standup; dream-me just forgot to wake actual-me."
)


def main() -> int:
    # Gate self-check: 1-140 characters, single line, not blank.
    if not 1 <= len(LINE) <= 140:
        print(f"gate fail: {len(LINE)} chars", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("gate fail: not a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
