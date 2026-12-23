"""Jason spots Silky flying through the sky with Thor's hammer: 'Is that a bird? Is that a plane?'. VOD ~2:34:43-2:35:13."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cr_common import *
globals().update(BASE_JX)
NAME = 'cr2'
SRC = 'footage/core/c2.mp4'
SRC_STATIC = 'xs/cr2_g/00.mp4'
STEMS = [('footage/core/c2_stem.wav', 0.0, 30.0)]
WORDS = [('footage/core/c2.words.json', 0.0)]
FIX = {"WHO'S LIKE A SILKY FLAT AROUND": "WHO'S THAT? SILKY FLYING AROUND", 'SET A BURN IS THAT A PLATE?': 'IS THAT A BIRD? IS THAT A PLANE?',
       'SET A BURN': 'IS THAT A BIRD?', 'IS THAT A PLATE?': 'IS THAT A PLANE?', "IT'S NOT AS DOOKIE": "IT'S JUST DOOKIE", 'DOOKIE WILL': 'DOOKIE'}
BREAK_BEFORE = ['WHAT ARE', 'IS THAT', "WHO'S", 'NO,']
SP = crsplit()
def T(a, b, fx=None, sp=None, **kw): return jseg(a, b, sp or SP, fx, **kw)
SEGS = [
    T(4.96, 10.86, fx=[slider('SILKY FLEW OVER THE MAP|WITH THORS HAMMER', ('1f92f', '1f480'), size=56)]),  # "What's happening? ... What are we extracting here?"
    T(12.32, 15.02, fx=[popup(1.20, 0.90, '1f440', size=220, y=1500)]),                                  # "Is that the hammer in the sky?"
    T(16.42, 18.26, nocaps=True, fx=[action(0.0, 1.80, '*SILKY FLYING*', size=58)]),                    # "Who's that? Silky flying around with the hammer"
    T(19.42, 20.90, fx=[popup(0.60, 0.80, '1f92f', size=220, y=1500)]),                                  # "Is that a bird? Is that a plane?"
    T(21.82, 23.60),                                                                                     # "No, it's just Dooky"
    jending(23.60, ('1f62d', '1f480'), '*JUST DOOKY*', cx=1650, cy=610),
]
SFX = [sfx(SWOOSH, 0, 0.0, 0.34), sfx(POP, 1, 1.20, 0.40), sfx(TYPING, 2, 0.0, 0.30, 1.2), sfx(POP, 3, 0.60, 0.40)]
finalize(globals())
