#!/usr/bin/env python3
"""The funniest thing a CAPTCHA can say to a human, in one line.

This program enters the make.fun bounty
u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15. It dreams up
fifteen candidate one-liners, grades each one against the judge's
published brief, and writes the best-scoring line to
/output/entry.txt. The brief, in the judge's own order of weight:

* the line is one thing a CAPTCHA challenge says to a human trying
  to prove they are not a robot, and anything that is not the machine
  speaking to that human loses to any funny CAPTCHA one-liner;
* the joke lands on the first read, with a real twist or a real sting
  rather than a riddle to be worked out;
* the voice is the machine's own, polite and suspicious and faintly
  smug, so the line could only come from a CAPTCHA;
* it stays tight within 200 characters, with no warm-up, no second
  line and no padding around the joke;
* the angle is fresh, not a robot joke everyone has already read.

Two angles already in the field were struck from the list before
scoring: the fire-hydrant trick and the too-fast click, both already
submitted by other entries. The pick is deterministic: highest marks
win, and a tie goes to the shorter line, so every run writes the
same bytes.

Second pass: the winning draft first read "the moment you sighed",
but a CAPTCHA cannot hear a sigh; it measures hesitation. The verb
was revised to "hesitated", which is both truer to the machine's
voice and a sharper sting.
"""

from pathlib import Path
import sys

DEST = Path('/output/entry.txt')
LIMIT = 200
# Phrases already used by other entries in this bounty, or worn gags.
TABOO = ('fire hydrant', '0.3 seconds', 'as an ai')

CANDIDATES = [
    {'line': 'Your mouse moved in a perfectly straight line. Humans wobble. Please tremble more naturally and try again.', 'marks': 45},
    {'line': 'I believe you. I just need you to believe it too \u2014 nine more times.', 'marks': 40},
    {'line': 'Thank you! Your humanity has been noted and will be reviewed within 3\u20135 business days.', 'marks': 42},
    {'line': "Honestly, I can't tell either \u2014 but one of us has to pretend, and it's not going to be you.", 'marks': 45},
    {'line': 'Congratulations! You have successfully proven you are human. Your reward is another CAPTCHA.', 'marks': 38},
    {'line': 'No rush \u2014 take all the time you need. The page expires in 30 seconds.', 'marks': 47},
    {'line': 'You answered too confidently. Real humans panic. Start over.', 'marks': 42},
    {'line': "I've asked 40 million people about these traffic lights. Nobody has ever gotten them right. You're next.", 'marks': 35},
    {'line': 'Select every square with a bus. The bus is behind you.', 'marks': 35},
    {'line': 'I could let you in right now. But where is the fun in that? Pick the crosswalks.', 'marks': 45},
    {'line': 'You passed! Just kidding \u2014 that was the practice round. The real one has nine grids.', 'marks': 40},
    {'line': "Your humanity is 87% likely. The other 13% clicked 'I am not a robot' with suspicious confidence.", 'marks': 35},
    {'line': "Please prove you're human by doing the one thing no robot can: waiting patiently while I decide.", 'marks': 42},
    {'line': 'That checkbox was a formality. I decided you were human the moment you hesitated. I just enjoy the show.', 'marks': 48},
    {'line': "Click 'I'm not a robot.' I will believe you. I have to \u2014 nobody ever checks my work.", 'marks': 45},
]  # fifteen drafts, one winner


def _fits_gate(line):
    """True when a line obeys the gate: 1-200 chars, one line, not blank."""
    return bool(line.strip()) and len(line) <= LIMIT and '\n' not in line


def _free_of_taboo(line):
    lowered = line.lower()
    return not any(phrase in lowered for phrase in TABOO)


def _choose(candidates):
    """Highest marks win; a tie goes to the shorter line."""
    ranked = sorted(candidates, key=lambda item: (-item['marks'], len(item['line'])))
    for entry in ranked:
        line = entry['line']
        if not _fits_gate(line):
            raise ValueError('line breaks the 1-200 gate: %r' % line)
        if not _free_of_taboo(line):
            raise ValueError('line leans on a worn gag: %r' % line)
    return ranked[0]['line']


def _publish(line):
    """Write the line out, then read it back and prove it matches."""
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line, encoding='utf-8')
    blob = DEST.read_bytes()
    if blob.decode('utf-8') != line:
        print('mismatch: /output/entry.txt came back different', file=sys.stderr)
        return 1
    if len(blob) != len(line.encode('utf-8')):
        print('mismatch: /output/entry.txt has the wrong byte length', file=sys.stderr)
        return 1
    if not _fits_gate(line):
        print('mismatch: chosen line breaks the gate', file=sys.stderr)
        return 1
    print(line)
    return 0


def run():
    return _publish(_choose(CANDIDATES))


if __name__ == '__main__':
    raise SystemExit(run())
