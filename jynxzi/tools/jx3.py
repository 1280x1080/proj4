"""Jynxzi builds his own Post Malone fit ("should I go shirtless?" -> "I look swagged out"). VOD 3:09:15-3:10:00."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx3'
SRC = 'footage/jynx/v3.mp4'
SRC_STATIC = 'xs/jx3_g/00.mp4'
STEMS = [('footage/jynx/v3_stem.wav', 0.0, 45.0)]
WORDS = [('footage/jynx/v3.words.json', 0.0)]
FIX = {'SWAGGY': 'SWAGGY'}
BREAK_BEFORE = ['WHAT SKIN', 'SHOULD I GO', 'BACKWARDS', 'DENIM', 'NOT YELLOW', 'YO, THAT', 'I LOOK', 'OH MY']
SP = jsplit(game=(150, 180, 1230, 900))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(3.15, 4.85, fx=[slider('JYNXZI MADE HIS OWN|POST MALONE FIT', ('1f525',), size=60)]),   # 0 "wait wait I want to swap this, hold up"
    T(6.00, 8.10),                                                                            # 1 "what skin should I rock, should I go shirtless?"
    T(20.30, 22.60, fx=[action(0.05, 1.50, '*BACKWARDS HAT*')]),                              # 2 "backwards hat, shirtless bro"
    T(27.90, 30.20),                                                                          # 3 "Denim. Not yellow looks the best"
    T(33.50, 38.50, fx=[popup(3.30, 1.20, '1f525', size=220, y=1500)]),                       # 4 "Yo that looks swaggy bro, I look swagged out, oh my god"
    jending(38.50, ('1f525', '1f60e'), '*SWAGGED OUT*', cx=780, cy=380, z=1.35),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 1, 0.0, 0.32, 1.0),             # "what skin should I rock?"
    sfx(TYPING, 2, 0.05, 0.30, 1.4),
    sfx(CORRECT, 3, 0.60, 0.30),
    sfx(MONEY, 4, 3.30, 0.34),
]
finalize(globals())
