"""BYB: Trevor learns why some cards are redemptions, and that the product they ripped had his most expensive sale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz2'
SRC = 'footage/byb/redeem.mp4'
SRC_STATIC = 'xs/bz2_g/00.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR']
TR = (965, 540)
SEGS = [
    F(0.00, 1.55, [(*TR, 0.85, None)], fx=[slider("TREVOR FOUND OUT|WHY COLLECTORS HATE THIS", ('1f633', '1f62d'), size=54)]),  # 0 "Call this card, I promise you $20,000."
    F(2.10, 2.95, [(*TR, 1.15, None)], fx=[PZ(0.0)]),                                     # 1 "What is it now?"
    F(5.00, 5.85, [(900, 540, 0.75, None)], fx=[popup(0.15, 0.70, '1f62d', size=220, y=1500)]),  # 2 "$500, maybe."
    F(8.08, 9.60, [(*TR, 1.0, None)]),                                                    # 3 "why do you have to redeem it and get it here?"
    F(9.60, 13.38, [(1150, 540, 0.85, None)]),                                            # 4 "Because sometimes the players ... sign on time?"
    F(20.90, 22.00, [(*TR, 1.05, None)]),                                                 # 5 "So they just don't have it yet."
    F(23.10, 23.90, [(*TR, 1.2, None)], fx=[PZ(0.0)]),                                    # 6 "They haven't packed yet."
    F(24.15, 27.45, [(560, 520, 0.9, 3.0), (*TR, 1.15, None)], fx=[popup(1.9, 0.9, '1f494', size=220, y=1500)]),  # 7 "people very much dislike that in the hobby. Oh really?"
    F(28.60, 33.12, [(900, 540, 0.8, 2.9), (*TR, 1.15, None)], fx=[SH(3.05), popup(3.1, 1.0, '1f4b0', size=220, y=1500)]),  # 8 "...had your most expensive sale ever."
    bend(33.12, ('1f4b0', '1f480'), '*MOST EXPENSIVE SALE*', cx=965, cy=470),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 1, 0.0, 0.45),
    sfx(POP, 2, 0.15, 0.40),
    sfx(AKWARD, 3, 0.0, 0.40),
    sfx(POP, 7, 1.9, 0.40),
    sfx(SHOCK, 8, 3.05, 0.42),
    sfx(MONEY, 8, 3.1, 0.38),
]
finalize(globals())
