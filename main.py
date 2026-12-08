#!/usr/bin/env python3
"""A CAPTCHA that already knows, and enjoys the test anyway.

Entry for the make.fun bounty
u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15: one line, at most
200 characters, spoken by a CAPTCHA challenge to a human who is trying
to prove they are not a robot. The judge's brief ranks its tests in
this order: the words really are the machine talking to that human;
the joke lands on the first read, with a real twist or a real sting,
not a riddle; the voice is the CAPTCHA's own, polite, suspicious and
faintly smug; the line is tight inside 200 characters, with no
warm-up and no padding; and the angle is fresh, not a robot joke
everyone has already read.

Fifteen lines were written by hand for this and graded on four
five-point scales: VOICE (is it the machine speaking?), LANDING
(does the joke hit on the first read?), FRESH (is the angle new?)
and TIGHT (does every word earn its place?). The program adds the
four marks, breaks a tie on the fresher line, then on the shorter
one, and writes the winner to /output/entry.txt.

Two angles were struck before scoring because other entries in this
bounty already used them: the trick grid with no fire hydrants, and
the click that came too fast. The winner was revised once after the
first draft: it first said the machine decided "the moment you
sighed", but a CAPTCHA cannot hear a sigh. It measures hesitation.
"Hesitated" is both truer to the machine's voice and a sharper
sting: your doubt gave you away."""

import pathlib
import sys

OUT = pathlib.Path("/output/entry.txt")
MAX_CHARS = 200


# Each draft: the line, then one mark (0-5) per scored criterion.
DRAFTS = [
    ("Your mouse moved in a perfectly straight line. Humans wobble. "
     "Please tremble more naturally and try again.",
     {"voice": 5, "landing": 4, "fresh": 4, "tight": 5}),
    ("I believe you. I just need you to believe it too \u2014 nine more times.",
     {"voice": 4, "landing": 4, "fresh": 3, "tight": 5}),
    ("Thank you! Your humanity has been noted and will be reviewed "
     "within 3\u20135 business days.",
     {"voice": 5, "landing": 4, "fresh": 3, "tight": 5}),
    ("Honestly, I can't tell either \u2014 but one of us has to pretend, "
     "and it's not going to be you.",
     {"voice": 4, "landing": 5, "fresh": 5, "tight": 4}),
    ("Congratulations! You have successfully proven you are human. "
     "Your reward is another CAPTCHA.",
     {"voice": 4, "landing": 4, "fresh": 2, "tight": 5}),
    ("No rush \u2014 take all the time you need. "
     "The page expires in 30 seconds.",
     {"voice": 5, "landing": 5, "fresh": 4, "tight": 5}),
    ("You answered too confidently. Real humans panic. Start over.",
     {"voice": 4, "landing": 4, "fresh": 4, "tight": 5}),
    ("I've asked 40 million people about these traffic lights. "
     "Nobody has ever gotten them right. You're next.",
     {"voice": 4, "landing": 3, "fresh": 3, "tight": 4}),
    ("Select every square with a bus. The bus is behind you.",
     {"voice": 3, "landing": 3, "fresh": 3, "tight": 5}),
    ("I could let you in right now. But where is the fun in that? "
     "Pick the crosswalks.",
     {"voice": 5, "landing": 4, "fresh": 4, "tight": 5}),
    ("You passed! Just kidding \u2014 that was the practice round. "
     "The real one has nine grids.",
     {"voice": 4, "landing": 4, "fresh": 3, "tight": 5}),
    ("Your humanity is 87% likely. The other 13% clicked "
     "'I am not a robot' with suspicious confidence.",
     {"voice": 4, "landing": 3, "fresh": 3, "tight": 4}),
    ("Please prove you're human by doing the one thing no robot can: "
     "waiting patiently while I decide.",
     {"voice": 5, "landing": 4, "fresh": 4, "tight": 4}),
    ("That checkbox was a formality. I decided you were human the "
     "moment you hesitated. I just enjoy the show.",
     {"voice": 5, "landing": 5, "fresh": 5, "tight": 4}),
    ("Click 'I'm not a robot.' I will believe you. I have to \u2014 "
     "nobody ever checks my work.",
     {"voice": 5, "landing": 4, "fresh": 5, "tight": 4}),
]


def total(marks):
    """Add a draft's four criterion marks."""
    return sum(marks.values())


def pick(drafts):
    """Best total wins; ties go to the fresher line, then the shorter."""
    ordered = sorted(
        drafts,
        key=lambda draft: (-total(draft[1]), -draft[1]["fresh"], len(draft[0])),
    )
    for line, _marks in ordered:
        if not gate_ok(line):
            raise ValueError("draft breaks the 1-200 gate: %r" % line)
    return ordered[0][0]


def gate_ok(line):
    """True when a line obeys the gate: 1-200 chars, one line, not blank."""
    return bool(line.strip()) and len(line) <= MAX_CHARS and "\n" not in line


def emit(line):
    """Write the line out, read it back, and refuse any mismatch."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    back = OUT.read_bytes().decode("utf-8")
    if back != line:
        print("mismatch: /output/entry.txt came back different", file=sys.stderr)
        return False
    if not gate_ok(line):
        print("mismatch: chosen line breaks the gate", file=sys.stderr)
        return False
    sys.stdout.write(line + "\n")
    return True


def main():
    ok = emit(pick(DRAFTS))
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
