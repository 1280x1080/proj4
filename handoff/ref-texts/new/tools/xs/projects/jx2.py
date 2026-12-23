"""Jynxzi goes through the Post Malone skin's styles ("this is so customizable"). VOD 2:46:45-2:48:12."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx2'
SRC = 'footage/jynx/v2.mp4'
SRC_STATIC = 'xs/jx2_g/00.mp4'
STEMS = [('footage/jynx/v2_stem.wav', 0.0, 87.0)]
WORDS = [('footage/jynx/v2.words.json', 0.0)]
FIX = {'T': 'TEE', 'CD': 'CEEDEE', 'LAMB': 'LAMB', 'POSTY': 'POSTY'}
BREAK_BEFORE = ["THERE'S A", 'THIS IS', 'HE HAS', 'YOU CAN', 'COWBOY', 'OH IT', 'IT SAYS', 'COME ON']
SP = jsplit(game=(150, 180, 1230, 900))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(10.55, 14.40, fx=[slider('THE POST MALONE SKIN|IS SO CUSTOMIZABLE', ('1f92f',), size=60)]),   # 0 "there's a lot of these bro, there's a lot bro"
    T(28.80, 31.25, fx=[popup(1.10, 1.00, '1f525', size=220, y=1500)]),                        # 1 "this is really customizable, oh my god"
    T(39.00, 40.70),                                                                             # 2 "he has so many bro"
    T(43.20, 45.50, fx=[action(0.10, 1.40, '*CHANGES THE NUMBER*')]),                           # 3 "you can change the number on the tee bro"
    T(50.00, 52.40, fx=[]),                                                        # 4 "this is so customizable"
    T(67.60, 70.75, fx=[popup(2.00, 1.10, '1f92f', size=220, y=1500)]),                               # 5 "cowboy hat, CeeDee Lamb jersey, oh it says Posty"
    jending(70.75, ('1f62d', '1f525'), '*SO CUSTOMIZABLE*'),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(POP, 1, 1.10, 0.40),
    sfx(TYPING, 3, 0.10, 0.30, 1.4),
    sfx(SHOCK, 4, 1.85, 0.26, 0.8),
    sfx(POP, 5, 2.00, 0.40),
]
finalize(globals())
