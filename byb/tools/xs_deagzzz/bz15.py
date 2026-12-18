"""BYB redemption (price hook): '$20,000 ... what is it now? $500 maybe' -> why redemptions exist -> not packed yet -> his most expensive sale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz15'
SRC_STATIC = 'xs/bz15_g/00.mp4'
SRC = 'footage/byb/redeem.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY', '$20 ,000.': '$20,000'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN', 'YOU FEEL']
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(0.00, 2.82, [(*TR, 1.0, None)], fx=[slider("THIS CARD WENT FROM|$20000 TO $500", ('1f62d', '1f480'), size=56), img(1.2, 1.4, 'card1', size=360)]),  # 0 "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[SH(0.05), img(0.10, 0.80, 'crying_sob', size=300)]),                              # 1 "$500, maybe."
    F(6.95, 13.25, [(*TR, 0.85, 2.65), (*B, 0.85, None)], zoom=0.20, fx=intro(0.10, 2.45, color='#28ebe1')),                    # 2 "So why do you have to redeem it ... sign like on time?"
    F(14.00, 14.45, [(*TR, 1.2, None)]),                                                                                            # 3 "I see."
    F(17.10, 22.75, [(*A, 0.9, 3.3), (*TR, 1.05, None)]),                                                                          # 4 "So if they don't finish on time ... They don't have it yet."
    F(23.10, 23.98, [(*TR, 1.15, None)], fx=[img(0.1, 0.8, 'think', size=260)]),                                                  # 5 "They haven't packed yet."
    F(28.60, 33.10, [(900, 540, 0.8, 2.9), (*TR, 1.2, None)], fx=[SH(3.05), img(3.1, 1.3, 'card1', size=340)]),                 # 6 "...had your most expensive sale ever."
    bend(33.12, ('1f4b0', '1f62d'), '*MOST EXPENSIVE SALE EVER*', cx=965, cy=470),
]
SFX = [sfx(B_MONEY, 0, 1.2, 0.36), sfx(B_AWK, 0, 2.10, 0.40), sfx(B_FAHH, 1, 0.05, 0.40), sfx(B_AWK, 2, 0.0, 0.40)] + intro_sfx(2, 0.10) + [
    sfx(B_HUH, 3, 0.0, 0.34), sfx(B_DING, 5, 0.1, 0.34), sfx(B_SHOCK, 6, 3.05, 0.42), sfx(B_MONEY, 6, 3.1, 0.38),
]
finalize(globals())
byb_music(globals(), 'alquimia.mp3', 20.0)
