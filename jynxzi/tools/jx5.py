"""Jynxzi finds a Jonesy statue in First Person Battle Royale. VOD ~3:45:12-3:45:42."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx5'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx5_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {'WELL WHO': 'WAIT WHO'}
BREAK_BEFORE = ['WAIT WHAT', 'WHY THEY', 'THAT\'S NOT', 'NO THAT', 'WHY DO', 'WAIT THEY', 'WHY ARE', 'THIS IS']
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(271.55, 272.65, fx=[slider('JYNXZI FOUND A JONESY|STATUE IN FIRST PERSON', ('1f633', '1f480'), size=56)]),  # 0 "Yo is that Jonesy?"
    T(273.95, 276.00, fx=[action(0.60, 1.40, '*SEES THE STATUE*')]),                                         # 1 "Wait what happened to Jonesy? Why they got a statue of Jonesy?"
    T(278.35, 280.45),                                                                                      # 2 "Wait who is that? That's not Jonesy."
    T(280.95, 283.98, fx=[popup(1.40, 1.20, '1f62d', size=220, y=1500)]),                                   # 3 "No that is. That's Jonesy. Why do they got a tattoo or a statue of Jonesy?"
    T(288.75, 290.15),                                                                                      # 4 "Wait, they got him on his cover."
    T(295.55, 297.00),                                                                                      # 5 "Bro I was drinking a drink."
    T(299.00, 301.30, fx=[popup(1.10, 0.95, '1f480', size=220, y=1500)]),                                   # 6 "Why are you drinking a drink? This is Fortnite."
    jending(301.30, ('1f62d', '1f480'), '*THIS IS FORTNITE*', cx=275, cy=840),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 0, 0.05, 0.30, 1.0),            # question "is that Jonesy?"
    sfx(TYPING, 1, 0.60, 0.30, 1.4),
    sfx(AKWARD, 2, 0.0, 0.30, 1.0),             # "who is that?"
    sfx(POP, 3, 1.40, 0.40),
    sfx(AKWARD, 6, 0.0, 0.30, 1.0),             # "why are you drinking a drink?"
    sfx(POP, 6, 1.10, 0.40),
]
finalize(globals())
