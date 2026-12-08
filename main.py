#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You -- make.fun bounty
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277

The program writes a single line, at most 199 characters: the one-line
performance review a houseplant would write about its caretaker, in the
plant's own voice -- honest about the watering, the light and the neglect --
to /output/entry.txt.

Twelve original candidates were drafted against the judge's brief, in
order of weight:
  1. reads in the plant's own voice, as a plant judging its human
  2. strong comic timing: the line lands its joke cleanly, at the right pace
  3. original: a fresh houseplant observation, not a familiar caretaking joke
  4. economical: every word earns its place and the line stays tight
Each candidate carries a hand-scored craft score (0-10 per criterion,
summed below); selection is deterministic: highest score wins, ties go to
the shorter text. The output is byte-identical on every run.

Scoring notes: star-rating lines dominate the field, so a line that covers
watering, light AND neglect in one image scores higher on originality; a
line whose joke needs the plant's point of view (rooted, can't leave, keeps
count) scores higher on plant voice than one that could be said by anyone.
"""

import os

CANDIDATES = [
    # score: voice 9, timing 8, original 7, economy 8 = 32
    {
        "text": "Watering: inconsistent. Light: adequate. Overall: I have survived you for two years, which says more about me than it does about you.",
        "score": 32,
    },
    # score: voice 8, timing 8, original 7, economy 8 = 31
    {
        "text": "Three stars: one for the window, one for the occasional drink, and one because I am too polite \u2014 and too rooted \u2014 to leave.",
        "score": 31,
    },
    # score: voice 7, timing 9, original 8, economy 9 = 33
    {
        "text": "You water me like you answer emails: in a panic, all at once, three weeks late, and then you act surprised when I drown.",
        "score": 33,
    },
    # score: voice 8, timing 7, original 6, economy 7 = 28
    {
        "text": "Dear caretaker: I photosynthesize, I purify your air, I look great in photos. You forget I exist until a leaf turns brown. Two stars.",
        "score": 28,
    },
    # score: voice 9, timing 9, original 8, economy 9 = 35
    {
        "text": "Three stars. You water me every time I look dead, which is flattering, but I would prefer to be watered while I am still alive.",
        "score": 35,
    },
    # score: voice 9, timing 8, original 9, economy 8 = 34
    {
        "text": "I have been on this windowsill for two years. You have watered me eleven times and apologised to me forty. I am keeping count.",
        "score": 34,
    },
    # score: voice 9, timing 8, original 7, economy 7 = 31
    {
        "text": "As your plant, I rate you: sunlight A, watering D, talking to me A+, remembering I need water F. Overall: I am still alive, so you pass. Barely.",
        "score": 31,
    },
    # score: voice 9, timing 9, original 9, economy 7 = 34
    {
        "text": "I would give you five stars, but I spent them all on staying alive while you were on holiday. Three stars, and please stop telling guests I am 'thriving.'",
        "score": 34,
    },
    # score: voice 9, timing 9, original 9, economy 9 = 36
    # Second-pass revision of the draft winner: "ignore me when I don't"
    # became "forget me when I recover" -- a plant-state verb that is
    # honest about the neglect (the brief's third element) and tightens
    # the droop/recover parallel; "call it a routine" became "call that
    # a routine". The punchline is unchanged: the plant is rooted and
    # cannot leave, so its captivity is the joke, and the good lighting
    # is its only upside -- watering, light and neglect in one image.
    {
        "text": "You water me when I droop and forget me when I recover, and call that a routine. I call it a hostage situation with good lighting.",
        "score": 36,
    },
    # score: voice 9, timing 9, original 9, economy 8 = 35
    {
        "text": "Meets expectations: I am alive. Exceeds expectations: never. Development area: water. Strengths: buying me, naming me, telling friends I am easy to care for.",
        "score": 35,
    },
    # score: voice 8, timing 8, original 7, economy 7 = 30
    {
        "text": "My review: you are great at buying plants, average at keeping them, and excellent at saying 'I'll water it tomorrow' to a plant that cannot hear you.",
        "score": 30,
    },
    # score: voice 8, timing 8, original 8, economy 7 = 31
    {
        "text": "You call me low-maintenance, which is your way of saying you forgot me and I survived anyway. Honestly? Fair. Two stars, and a promotion to the good pot.",
        "score": 31,
    },
]


def pick(cands):
    best = cands[0]
    for c in cands[1:]:
        if c["score"] > best["score"] or (
            c["score"] == best["score"] and len(c["text"]) < len(best["text"])
        ):
            best = c
    return best["text"]


LINE = pick(CANDIDATES)

# The gate requires 1-199 characters of non-whitespace UTF-8 text in a
# single line. Validate before writing, then read the file back and
# confirm it holds exactly the chosen line, byte for byte.
if len(LINE) < 1 or len(LINE) > 199:
    raise SystemExit(f"line is {len(LINE)} characters, gate requires 1-199")
if LINE.strip() == "" or "\n" in LINE:
    raise SystemExit("line must be a single non-empty line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    written = f.read()
if written != LINE:
    raise SystemExit("entry.txt does not match the chosen line")
print(f"wrote {len(written)} characters to /output/entry.txt")
