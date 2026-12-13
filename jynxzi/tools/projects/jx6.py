"""Jynxzi meets a pet hamster ("Lil' Shmuck") in First Person Battle Royale, Post Malone skin on. VOD ~3:43:55-3:44:30."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx6'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx6_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {}
BREAK_BEFORE = ['YO CHILL', 'WHO IS', "THAT'S LIL'", 'YO SHOUT', 'WHY WOULD', 'SORRY BRO', 'WE GOT']
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(195.85, 198.95, fx=[slider('JYNXZI MET A HAMSTER|IN FIRST PERSON', ('1f633', '1f480'), size=60)]),  # 0 "Yo do you have a hamster?"
    T(200.95, 202.00),                                                                                # 1 "Yo chill on him bro."
    T(202.95, 203.75),                                                                                # 2 "Who is this?"
    T(205.10, 206.10, fx=[popup(0.30, 0.80, '1f633', size=220, y=1500)]),                             # 3 "That's Lil' Shmuck."
    T(213.50, 215.60),                                                                                # 4 "Sorry sorry sorry."
    T(216.15, 217.25, fx=[action(0.05, 1.05, '*SHOUT OUT LIL SHMUCK*', size=52)]),                    # 5 "Yo shout out Lil' Shmuck."
    T(223.65, 227.05),                                                                                # 6 "Why would you do that?"
    T(227.50, 229.70, fx=[popup(1.40, 0.80, '1f480', size=220, y=1500)]),                             # 7 "Sorry bro I said sorry. We got him. We got him."
    jending(229.70, ('1f62d', '1f480'), '*WE GOT HIM*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 0, 0.05, 0.30, 1.0),            # "do you have a hamster?"
    sfx(AKWARD, 2, 0.05, 0.30, 0.8),            # "who is this?"
    sfx(POP, 3, 0.30, 0.40),
    sfx(TYPING, 5, 0.05, 0.30, 1.0),
    sfx(AKWARD, 6, 0.05, 0.30, 1.0),            # "why would you do that?"
    sfx(POP, 7, 1.40, 0.40),
]
finalize(globals())
