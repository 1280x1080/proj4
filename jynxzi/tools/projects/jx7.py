"""Jynxzi's random teammate tricks him into thinking Tilted Towers is back while skydiving (Post Malone skin). VOD ~3:41:58-3:42:30."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx7'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx7_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {}
BREAK_BEFORE = ['BRO SAID', 'TILT IT HAS', 'BUDDY LOOK', 'YEAH LOOK', 'OH MY', 'OKAY YOU', 'DID YOU']
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(78.68, 81.92, fx=[slider('HIS TEAMMATE SAID|TILTED IS BACK', ('1f633', '1f480'), size=60)]),   # 0 "You want to like square up and tilt it or something buddy or what?"
    T(82.80, 83.66),                                                                                # 1 "Bro said tilt it."
    T(85.26, 86.92, fx=[popup(0.30, 0.90, '1f923', size=220, y=1500)]),                             # 2 "tilt it has been gone for years buddy."
    T(88.36, 91.44, fx=[popup(1.30, 0.90, '1f440', size=220, y=1500)]),                             # 3 "Buddy look down right there buddy look down buddy."
    T(94.34, 96.28),                                                                                # 4 "Yeah look at you. Major look."
    T(97.25, 98.95, fx=[popup(0.20, 0.90, '1f631', size=220, y=1500)]),                             # 5 "Oh my god I thought that was tilted for a second."
    T(99.52, 101.88),                                                                               # 6 "Okay you got me low key I'm gonna give you that you got me man."
    T(108.98, 110.36, fx=[action(0.05, 1.30, '*HIGH FIVE*', size=56)]),                             # 7 "Did you high five me?"
    jending(110.36, ('1f62d', '1f480'), '*HE GOT ME*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(POP, 2, 0.30, 0.40),
    sfx(POP, 3, 1.30, 0.40),
    sfx(AKWARD, 4, 0.05, 0.30, 1.0),
    sfx(POP, 5, 0.20, 0.40),
    sfx(TYPING, 7, 0.05, 0.30, 1.0),
]
finalize(globals())
