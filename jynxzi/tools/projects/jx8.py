"""Jynxzi's first fight in First Person Battle Royale (Post Malone skin): enemies gliding in, 'I kind of like this'. VOD ~3:44:31-3:45:03."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx8'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx8_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {}
BREAK_BEFORE = ["HE'S ONE", 'HOLD UP', 'WAIT WHAT', "THEY'RE GLIDING", 'YO CHAT', 'WE SHOULD']
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(231.20, 233.55, fx=[slider("JYNXZI'S FIRST FIGHT|IN FIRST PERSON", ('1f525', '1f480'), size=60)]),  # 0 "I'm pulling up. I'm pulling up. I mean them."
    T(235.70, 236.45, fx=[popup(0.15, 0.60, '1f525', size=220, y=1500)]),                                 # 1 "He's one shot."
    T(245.30, 246.40),                                                                                     # 2 "He's one shot at doc."
    T(252.55, 253.70, fx=[popup(0.30, 0.80, '1f440', size=220, y=1500)]),                                 # 3 "Hold up twin they're gliding."
    T(255.40, 257.50),                                                                                     # 4 "Wait what are they? They're gliding on us."
    T(257.85, 259.95, fx=[action(0.10, 1.80, '*LOVES FIRST PERSON*', size=52)]),                          # 5 "Yo chat I kind of like this. I kind of like this."
    T(260.95, 262.95, fx=[popup(0.80, 0.90, '1f64f', size=220, y=1500)]),                                 # 6 "We should get our teammates." x3
    jending(262.95, ('1f525', '1f480'), '*GET OUR TEAMMATES*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(POP, 1, 0.15, 0.40),
    sfx(POP, 3, 0.30, 0.40),
    sfx(AKWARD, 4, 0.05, 0.30, 1.0),
    sfx(TYPING, 5, 0.10, 0.30, 1.0),
    sfx(POP, 6, 0.80, 0.40),
]
finalize(globals())
