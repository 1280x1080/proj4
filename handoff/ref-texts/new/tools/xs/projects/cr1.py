"""Jason goes for Thor's hammer and finds out he is not worthy. VOD ~2:12:03-2:13:18."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cr_common import *
globals().update(BASE_JX)
NAME = 'cr1'
SRC = 'footage/core/c1.mp4'
SRC_STATIC = 'xs/cr1_g/00.mp4'
STEMS = [('footage/core/c1_stem.wav', 0.0, 75.0)]
WORDS = [('footage/core/c1.words.json', 0.0)]
FIX = {'DOORS HAMMER': "THOR'S HAMMER", 'FLOOR HAMMER': "THOR HAMMER", "OH, WHAT": "OH WAIT"}
BREAK_BEFORE = ["I'M GOING", 'I GOT', 'OH MY', "I'M NOT", 'NOPE', 'BUT HOW', 'IN ORDER']
SP = crsplit()
def T(a, b, fx=None, sp=None, **kw): return jseg(a, b, sp or SP, fx, **kw)
SEGS = [
    T(7.84, 10.42, fx=[slider('JASON TRIED TO GRAB|THORS HAMMER', ('1f633', '1f480'), size=58)]),  # "Oh wait I'm going for Thor's hammer"
    T(17.36, 19.06),                                                                              # "Let's go hit the hammer"
    T(35.76, 40.86, fx=[popup(3.80, 0.90, '1f633', size=220, y=1500)]),                           # "not seeing Thor's hammer anywhere. I got it. I got it. Oh my god"
    T(41.84, 43.30, nocaps=True, fx=[action(0.0, 1.40, '*NOT WORTHY*', size=58)]),               # "What, I'm not worthy"
    T(57.62, 61.40, fx=[popup(2.10, 0.90, '1f62d', size=220, y=1500)]),                           # "Wait no I think I could... nope, not worthy, but how do I get it?"
    T(64.26, 66.70),                                                                              # "Well you gotta be worthy in order to pick up the Thor hammer"
    jending(66.70, ('1f62d', '1f480'), '*NOT WORTHY*', cx=1650, cy=610),
]
SFX = [sfx(SWOOSH, 0, 0.0, 0.34), sfx(POP, 2, 3.80, 0.40), sfx(AKWARD, 3, 0.10, 0.45), sfx(POP, 4, 2.10, 0.40)]
finalize(globals())
