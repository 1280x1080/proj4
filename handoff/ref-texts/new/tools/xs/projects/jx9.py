"""Jynxzi meets his random first-person teammate 'Nicholas Stewart' in the pregame lobby (Post Malone skin). VOD ~3:41:02-3:41:58."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx9'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx9_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {}
BREAK_BEFORE = ['YOU GUYS', 'WHO EVEN', 'UH MY', 'NICHOLAS WHAT', 'STEWART', 'ARE YOU', 'AM I', 'NO BUDDY', 'BUDDY YOU']
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(22.56, 24.48, fx=[slider('JYNXZI MET HIS RANDOM|TEAMMATE IN FIRST PERSON', ('1f633', '1f480'), size=56)]),  # 0 "Yo teammates what's up guys?"
    T(26.16, 27.88),                                                                                # 1 "You guys got uh microphones?"
    T(32.76, 33.94),                                                                                # 2 "Who even are you?"
    T(35.28, 37.08, fx=[popup(0.80, 0.90, '1f913', size=220, y=1500)]),                             # 3 "Uh my name is Nicholas."
    T(39.32, 41.48, fx=[action(1.60, 0.55, '*STEWART*', size=60)]),                                 # 4 "Nicholas what? Stewart."
    T(70.92, 71.60),                                                                                # 5 "Are you a noob?"
    T(72.84, 75.52, fx=[popup(1.40, 1.00, '1f525', size=220, y=1500)]),                             # 6 "Am I a Fortnite noob? No buddy I'm probably better than you."
    T(76.54, 78.18),                                                                                # 7 "Buddy you want to check that out buddy?"
    jending(78.18, ('1f633', '1f480'), '*BETTER THAN YOU*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 2, 0.05, 0.30, 1.0),
    sfx(POP, 3, 0.80, 0.40),
    sfx(TYPING, 4, 1.60, 0.30, 0.55),
    sfx(AKWARD, 5, 0.05, 0.30, 0.6),
    sfx(POP, 6, 1.40, 0.40),
]
finalize(globals())
