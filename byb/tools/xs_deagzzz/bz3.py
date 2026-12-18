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
FIX = {}
BREAK_BEFORE = ['NINE FIVE', 'LAUNDRY TAG', 'WOW', "THAT'S FOR", 'YEAH, IT', "THAT'S AWESOME", "I'VE HAD"]
TR = (990, 500)
SEGS = [
    F(0.00, 4.30, [(*TR, 0.95, 2.62), (560, 540, 0.9, None)], zoom=0.18, fx=[slider("THEY GAVE TREVOR|A CRAZY GIFT", ('1f633', '1f525'), size=58)] + intro(0.10, 2.45)),  # 0 "I want to keep you on your toes. I've had this in my PC for four years."
    F(4.50, 7.10, [(800, 560, 0.8, None)], fx=[img(2.0, 0.95, 'goat_funny_no_bg', size=360, y=1360)]),  # 1 "This is exquisite, Tiger,"
    F(8.05, 11.20, [(700, 560, 0.9, None)]),                                                          # 2 "game worn, patch auto, nine five on a booklet too."
    F(17.98, 23.30, [(650, 560, 0.85, 4.75), (*TR, 1.25, None)], fx=[PZ(4.75)]),                      # 3 "That's Tiger's auto ... glove and cap. Wow."
    F(24.10, 29.26, [(800, 560, 0.8, 1.85), (*TR, 1.1, None)], fx=[img(2.0, 1.0, 'bandage_heart', size=260, y=1400)]),  # 4 "...care package for you. That's for me? Yeah, it's for you. Because you're a golfer. That's awesome."
    bend(29.26, ('1f3c6', '1f525'), '*GOATED GIFT*', cx=990, cy=470),
]
SFX = intro_sfx(0, 0.10) + [
    sfx(B_POP, 1, 2.0, 0.38), sfx(B_WOW, 3, 4.75, 0.40), sfx(B_AWK, 4, 1.85, 0.40), sfx(B_AWW, 4, 2.0, 0.32, 1.2), sfx(B_DING, 4, 4.4, 0.34),
]
finalize(globals())
byb_music(globals(), 'empire.mp3', 0.0)
