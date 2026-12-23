"""Jynxzi equips and tries the Post Malone emotes (Rock Star, Congratulations) on the Posty 88 skin. VOD ~2:48:07-2:49:47."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx11'
SRC = 'footage/jynx/v5.mp4'
SRC_STATIC = 'xs/jx11_g/00.mp4'
STEMS = [('footage/jynx/v5_stem.wav', 0.0, 115.0)]
WORDS = [('footage/jynx/v5.words.json', 0.0)]
FIX = {'POST ONE': 'POSTY', 'WANT MY': 'I WANT MY'}
BREAK_BEFORE = ['I WANT', 'THERE IT', 'SLAY', 'I WANT TO']
SP = jsplit(game=(100, 130, 940, 690), cam=(80, 620, 620, 980))
SPL = jsplit(game=(600, 130, 1680, 850), cam=(80, 620, 620, 980))
def T(a, b, fx=None, sp=None, **kw): return jseg(a, b, sp or SP, fx, **kw)
SEGS = [
    T(2.68, 4.50, fx=[slider('JYNXZI TRIED THE|POST MALONE EMOTES', ('1f525', '1f480'), size=58)], sp=SPL),   # 0 "Come on Posty on you cutie pie"
    T(19.04, 21.74, fx=[popup(1.90, 0.80, '1f60e', size=220, y=1500)], sp=SPL),                              # 1 "(I) want my emote to be the rock star"
    T(40.04, 44.30, fx=[popup(1.20, 0.90, '1f633', size=220, y=1500)]),                              # 2 "Wait, hold up, there it is. There it is."
    T(50.82, 53.36, fx=[popup(0.40, 0.90, '1f525', size=220, y=1500)]),                              # 3 "Slay, okay, slay."
    T(59.00, 61.78, nocaps=True, fx=[action(0.10, 2.60, '*CONGRATULATIONS EMOTE*', size=48)]),      # 4 the Congratulations emote with flames
    T(100.78, 102.00),                                                                               # 5 "I want to use all the emotes I just got"
    jending(102.00, ('1f525', '1f480'), '*ALL THE EMOTES*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(POP, 1, 1.90, 0.40),
    sfx(POP, 2, 1.20, 0.40),
    sfx(POP, 3, 0.40, 0.40),
    sfx(TYPING, 4, 0.10, 0.30, 1.2),
]
finalize(globals())
