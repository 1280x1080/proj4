"""BYB redemption (sale hook): 'this product had your most expensive sale ever' first, then the $20,000 card, redemptions explained, collectors hate it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz16'
SRC_STATIC = 'xs/bz16_g/00.mp4'
SRC = 'footage/byb/redeem.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY', '$20 ,000.': '$20,000'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN', 'YOU FEEL']
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(28.60, 33.10, [(900, 540, 0.8, 2.9), (*TR, 1.15, None)], fx=[slider("THIS BOX HIT TREVOR|MOST EXPENSIVE SALE", ('1f4b0', '1f633'), size=54), SH(3.05), img(3.1, 1.3, 'card1', size=340)]),  # 0 "...had your most expensive sale ever."
    F(0.00, 2.82, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.25, 2.45, color='#b9f528')),                                         # 1 "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[img(0.10, 0.80, 'crying_sob', size=300)]),                                        # 2 "$500, maybe."
    F(6.95, 9.62, [(*TR, 1.05, None)]),                                                                                             # 3 "So why do you have to redeem it and get it here?"
    F(9.62, 13.25, [(*B, 0.85, None)]),                                                                                             # 4 "Because sometimes the players ... sign like on time?"
    F(20.40, 23.98, [(*TR, 1.1, None)], fx=[img(2.6, 1.2, 'bandage_heart', size=260)]),                                           # 5 "I got it. So they just don't have it yet ... They haven't packed yet."
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[SH(2.95)]),                                                           # 6 "So then people actually very much dislike that in the hobby. Oh really?"
    bend(27.52, ('1f633', '1f62d'), '*COLLECTORS HATE WAITING*', cx=965, cy=470),
]
SFX = [sfx(B_SHOCK, 0, 3.05, 0.42), sfx(B_MONEY, 0, 3.1, 0.38)] + intro_sfx(1, 0.25) + [
    sfx(B_AWK, 1, 2.10, 0.40), sfx(B_FAHH, 2, 0.10, 0.38), sfx(B_AWK, 3, 0.0, 0.42), sfx(B_DING, 5, 0.1, 0.34),
    sfx(B_AWW, 5, 2.6, 0.32, 1.2), sfx(B_AWK, 6, 2.95, 0.42),
]
finalize(globals())
byb_music(globals(), 'kai.mp3', 0.0)
