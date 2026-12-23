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
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN']
TR = (965, 520)
SEGS = [
    F(0.00, 2.95, [(*TR, 0.85, None)], zoom=0.22, fx=[slider("TREVOR FOUND OUT|WHY COLLECTORS HATE THIS", ('1f633', '1f62d'), size=54)] + intro(0.30, 2.5)),  # 0 "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.85, [(900, 540, 0.75, None)], fx=[img(0.10, 0.75, 'crying_sob', size=280, y=1400)]),   # 1 "$500, maybe."
    F(6.95, 13.38, [(*TR, 1.0, 2.65), (1150, 540, 0.85, None)]),                                      # 2 "So why ... redeem it and get it here? Because sometimes the players ... sign like on time?"
    F(13.95, 14.45, [(*TR, 1.15, None)]),                                                              # 3 "I see."
    F(17.10, 22.00, [(560, 520, 0.9, 3.3), (*TR, 1.05, None)]),                                       # 4 "So if they don't finish on time ... a product releases. I got it. So they just don't have it yet."
    F(23.10, 27.45, [(*TR, 1.15, 1.0), (560, 520, 0.9, 2.0), (*TR, 1.15, None)], fx=[img(2.9, 1.0, 'bandage_heart', size=260, y=1400)]),  # 5 "They haven't packed yet. ... dislike that in the hobby. Oh really?"
    F(28.60, 33.12, [(900, 540, 0.8, 2.9), (*TR, 1.15, None)], fx=[SH(3.05), img(3.1, 1.0, 'card1', size=330, y=1380)]),  # 6 "...had your most expensive sale ever."
    bend(33.12, ('1f4b0', '1f480'), '*MOST EXPENSIVE SALE*', cx=965, cy=470),
]
SFX = [sfx(B_AWK, 0, 0.0, 0.42)] + intro_sfx(0, 0.30) + [
    sfx(B_POP, 1, 0.10, 0.38), sfx(B_AWK, 2, 0.0, 0.40), sfx(B_DING, 4, 3.3, 0.34),
    sfx(B_AWW, 5, 2.6, 0.34, 1.2), sfx(B_SHOCK, 6, 3.05, 0.42), sfx(B_MONEY, 6, 3.1, 0.38),
]
finalize(globals())
byb_music(globals(), 'kai.mp3', 0.0)
