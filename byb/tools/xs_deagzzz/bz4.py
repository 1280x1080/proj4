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
FIX = {'RICHARDSON\'S?': "RICHARDSON'S?"}
BREAK_BEFORE = ['NO DISRESPECT', 'AND AN R', "THAT'S NO", 'PEYTON']
TR = (990, 500); L = (470, 520)
SEGS = [
    F(3.00, 4.75, [(*TR, 1.0, None)], fx=[slider("TREVOR HAS THE|GOATED PEN", ('1f525', '1f480'), size=58)]),  # 0 "You have a Goated pen, also."
    F(10.40, 11.75, [(*L, 0.95, None)]),                                                  # 1 "Some hobby players have no respect."
    F(12.28, 14.35, [(*L, 0.95, 0.9), (*TR, 1.15, None)], fx=[popup(1.3, 0.8, '1f923', size=220, y=1500)]),  # 2 "have you ever seen Anthony Richardson's? No disrespect."
    F(15.20, 16.45, [(760, 540, 0.8, None)], fx=[PZ(0.85), popup(0.9, 0.55, '1f62d', size=220, y=1500)]),  # 3 "His auto looks like an ant."
    F(17.08, 20.10, [(*L, 0.9, None)]),                                                   # 4 "just an A and an R ... that's no respect."
    F(26.06, 27.25, [(*TR, 1.05, None)], fx=[popup(0.5, 0.7, '1f525', size=220, y=1500)]),  # 5 "he's got a Goated pen."
    F(27.30, 29.85, [(*TR, 1.2, None)], fx=[PZ(0.0)]),                                    # 6 "You know who told me that once?"
    F(30.80, 32.25, [(*TR, 1.0, None)], fx=[SH(0.80), popup(0.85, 0.6, '1f92f', size=220, y=1500)]),  # 7 "Ironically, Peyton Manning did."
    bend(32.25, ('1f525', '1f480'), '*PEYTON APPROVED*', cx=990, cy=450),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 2, 0.0, 0.42),
    sfx(POP, 2, 1.3, 0.40),
    sfx(HIT, 3, 0.85, 0.40),
    sfx(POP, 5, 0.5, 0.40),
    sfx(SUSPENSE, 6, 0.3, 0.36, 1.8),
    sfx(SHOCK, 7, 0.80, 0.42),
]
finalize(globals())
