"""
One-Liner Laughs: A Beginner's Joke Bounty — entry builder notes.

Three candidate variants, each from a different angle:

1. Excuse / multitasking angle:
   "I'm great at multitasking: I can procrastinate, overthink, and feel
   guilty about both at the same time."
   Relatable, but procrastinate-and-overthink is a well-worn pairing, so
   the laugh arrives a beat late because the reader has seen it before.

2. Wry observation / adulting angle (CHOSEN):
   "My fridge and my bank account have the same problem: I keep opening
   them hoping something new has magically appeared."
   Two everyday objects nobody connects, linked by one identical habit.
   The parallel structure makes the punchline land instantly — the reader
   pictures themselves doing both before the sentence even ends. Light,
   self-deprecating, nobody is the butt of the joke except the teller.

3. Responsibility / plant-parent angle:
   "I bought a plant to prove I can keep things alive, and now we both
   pretend the brown leaves are a style choice."
   A sweet visual, but it needs the brown-leaves image to build, so it
   is slower than variant 2 in a pairwise speed-of-laugh comparison.

Choice: variant 2. It sticks closest to the brief (a true one-liner,
light humour, wry observation), it is the most original of the three
(the fridge/bank-account pairing is not a stock joke frame), and its
punchline is the fastest because the setup already contains the habit
the twist names.
"""

import os

# Sharpened after drafting: "exact same" sells the parallel harder, and
# ending on "by magic" snaps shut faster than "has magically appeared".
LINE = (
    "My fridge and my bank account have the exact same problem: "
    "I keep opening them hoping something new appeared by magic."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
