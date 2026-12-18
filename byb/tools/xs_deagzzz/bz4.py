"""BYB: Trevor's 'goated pen' vs Anthony Richardson's tiny 'A R' auto, and Peyton Manning once told him the same."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz4'
SRC = 'footage/byb/auto.mp4'
SRC_STATIC = 'xs/bz4_g/00.mp4'
STEMS = [('footage/byb/auto_stem.wav', 0.0, 42.3)]
WORDS = [('footage/byb/auto.words.json', 0.0)]
FIX = {}
BREAK_BEFORE = ['NO DISRESPECT', 'AND AN R', "THAT'S NO", 'PEYTON', 'I APPRECIATE', "I HAVEN'T"]
TR = (990, 480); L = (470, 520)
SEGS = [
    F(3.00, 7.00, [(*TR, 0.95, None)], zoom=0.22, fx=[slider("TREVOR HAS THE|GOATED PEN", ('1f525', '1f480'), size=58)] + intro(0.15, 2.5)),  # 0 "You have a Goated pen, also. Your signature is not... I appreciate it. I mean, look at it."
    F(7.36, 11.75, [(*L, 0.95, None)]),                                                               # 1 "We always talk about it ... some hobby players have no respect."
    F(12.28, 20.40, [(*L, 0.95, 0.9), (*TR, 1.15, 2.0), (760, 540, 0.8, 1.4), (*L, 0.9, None)],
      fx=[img(1.4, 0.9, 'laugh', size=280, y=1400), PZ(2.95), img(3.0, 0.8, 'crying_sob', size=260, y=1400)]),  # 2 "Anthony Richardson's? No disrespect. I haven't. His auto looks like an ant. ... that's no respect."
    F(26.06, 29.85, [(*TR, 1.05, 1.25), (*TR, 1.25, None)], fx=[PZ(1.25)]),                         # 3 "he's got a Goated pen. You know who told me that once?"
    F(30.80, 32.25, [(*TR, 1.0, None)], fx=[SH(0.80), img(0.85, 0.6, 'goat22_no_bg', size=330, y=1380)]),  # 4 "Ironically, Peyton Manning did."
    bend(32.25, ('1f525', '1f480'), '*PEYTON APPROVED*', cx=990, cy=450),
]
SFX = intro_sfx(0, 0.15) + [
    sfx(B_AWK, 2, 0.0, 0.42), sfx(B_POP, 2, 1.4, 0.38), sfx(B_HIT, 2, 2.95, 0.40),
    sfx(B_SUS, 3, 1.3, 0.36, 1.8), sfx(B_SHOCK, 4, 0.80, 0.42),
]
finalize(globals())
byb_music(globals(), 'alquimia.mp3', 20.0)
