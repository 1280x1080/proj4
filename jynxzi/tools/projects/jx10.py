"""How Jynxzi's first-person game ended: squad wiped at #17, 'Jonesy got him', back to the lobby in the Posty 88 skin. VOD ~3:45:41-3:46:03."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx10'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx10_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {}
BREAK_BEFORE = ['YOUR AIM', 'NAH BRO', 'THIS IS', 'WE CAN', 'BRO NO', 'OH MY', 'YEAH JONESY', 'I THINK']
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(301.20, 303.04, fx=[slider("HOW JYNXZI'S FIRST|PERSON GAME ENDED", ('1f62d', '1f480'), size=58)]),  # 0 "Bro are you? Your aim is warm."
    T(303.76, 304.48),                                                                               # 1 "Nah bro stop."
    T(305.66, 307.84, fx=[popup(1.40, 0.80, '1f631', size=220, y=1500)]),                           # 2 "This is Fortnite. This is Fortnite. We can't die here."
    T(310.32, 312.74, fx=[popup(1.70, 0.70, '1f62d', size=220, y=1500)]),                           # 3 "Bro no no no bro. Oh my god."
    T(317.50, 318.74, fx=[action(0.05, 1.15, '*JONESY GOT HIM*', size=56)]),                         # 4 "Yeah Jonesy got him."
    T(321.62, 322.84),                                                                               # 5 "I think that was kind of funny."
    jending(322.84, ('1f923', '1f480'), '*KIND OF FUNNY*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 1, 0.05, 0.30, 0.6),
    sfx(POP, 2, 1.40, 0.40),
    sfx(POP, 3, 1.70, 0.40),
    sfx(TYPING, 4, 0.05, 0.30, 1.0),
]
finalize(globals())
