"""Jynxzi finds the shirtless Post Malone skin in the shop. VOD 2:44:20-2:45:05."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx1'
SRC = 'footage/jynx/v1.mp4'
SRC_STATIC = 'xs/jx1_g/00.mp4'
STEMS = [('footage/jynx/v1_stem.wav', 0.0, 45.0)]
WORDS = [('footage/jynx/v1.words.json', 0.0)]
FIX = {'SHATTER?': 'CHAT?', 'WE SHOT,': 'WAIT,'}
BREAK_BEFORE = ['SHIRTLESS', 'ARE THOSE', 'LOOK AT', 'CAN YOU', 'VERY CUTE']
SP = jsplit(game=(780, 140, 1860, 860))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(9.20, 10.20, fx=[slider('JYNXZI FOUND THE|SHIRTLESS POST MALONE', ('1f62d', '1f480'), size=56)]),   # 0 "where's Post Malone at?"
    T(15.70, 19.45, fx=[popup(2.50, 0.95, '1f633', size=220, y=1500)]),                                    # 1 "Oh my God. Shirtless Post Malone?"
    T(21.80, 26.45, fx=[]),                                       # 2 "Are those his nipples? ... look at his nipples"
    T(27.00, 29.85, fx=[]),                                                                 # 3 "can you tattoo your nipples? Chat? No."
    T(35.75, 38.30, fx=[popup(1.00, 1.30, '1f525', size=220, y=1500)]),                                            # 4 "Whoa. Okay. Very cute outfit."
    jending(38.30, ('1f62d', '1f480'), '*SHIRTLESS POSTY*'),
]
SFX = [
    sfx(AKWARD, 0, 0.0, 0.32, 1.0),            # question "where's Post Malone at?"
    sfx(POP, 1, 2.50, 0.40), sfx(SHOCK, 1, 2.44, 0.28, 0.9),
    sfx(AKWARD, 2, 0.10, 0.32, 1.0),           # "are those his nipples?"
    sfx(AKWARD, 3, 0.65, 0.30, 1.0),           # "can you tattoo your nipples?"
    sfx(TWITCH, 4, 1.00, 0.34),
]
finalize(globals())
