"""BYB: the guys gift Trevor a game-worn Tiger Woods patch auto + a whole care package (he's a golfer)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz3'
SRC = 'footage/byb/tiger.mp4'
SRC_STATIC = 'xs/bz3_g/00.mp4'
STEMS = [('footage/byb/tiger_stem.wav', 0.0, 32.5)]
WORDS = [('footage/byb/tiger.words.json', 0.0)]
FIX = {'PC': 'PC'}
BREAK_BEFORE = ['NINE FIVE', 'LAUNDRY TAG', 'WOW', "THAT'S FOR", 'YEAH, IT', "THAT'S AWESOME"]
TR = (990, 520)
SEGS = [
    F(2.65, 4.30, [(560, 540, 0.9, None)], fx=[slider("THEY GAVE TREVOR|A CRAZY GIFT", ('1f633', '1f525'), size=58)]),  # 0 "I've had this in my PC for four years."
    F(4.50, 7.10, [(800, 560, 0.8, None)], fx=[popup(2.0, 0.9, '1f633', size=220, y=1500)]),  # 1 "This is exquisite, Tiger,"
    F(8.05, 11.20, [(700, 560, 0.9, None)]),                                              # 2 "game worn, patch auto, nine five on a booklet too."
    F(17.85, 23.30, [(650, 560, 0.85, 4.9), (*TR, 1.25, None)], fx=[PZ(4.9), popup(5.0, 0.6, '1f62e', size=220, y=1500)]),  # 3 "...glove and cap. Wow."
    F(24.10, 27.20, [(800, 560, 0.8, 1.85), (*TR, 1.1, None)], fx=[popup(2.0, 0.9, '1f64f', size=220, y=1500)]),  # 4 "care package for you. That's for me? Yeah, it's for you."
    F(27.80, 29.26, [(*TR, 1.0, None)], fx=[popup(0.9, 0.6, '1f525', size=220, y=1500)]),  # 5 "Because you're a golfer. That's awesome."
    bend(29.26, ('1f3c6', '1f525'), '*GOATED GIFT*', cx=990, cy=470),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(POP, 1, 2.0, 0.40),
    sfx(SHOCK, 3, 4.9, 0.40),
    sfx(AKWARD, 4, 1.85, 0.40),
    sfx(DING, 5, 0.9, 0.36),
]
finalize(globals())
