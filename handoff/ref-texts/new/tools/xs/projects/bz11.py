"""BYB redemption (hook = 'people very much dislike that in the hobby'): $20,000 card worth $500, why redemptions exist, then his most expensive sale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz11'
SRC_STATIC = 'xs/bz11_g/00.mp4'
SRC = 'footage/byb/redeem.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY', '$20 ,000.': '$20,000'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN', 'YOU FEEL']
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[slider("COLLECTORS HATE|WHEN THIS HAPPENS", ('1f633', '1f62d'), size=58)]),  # 0 "So then people actually very much dislike that in the hobby. Oh really?"
    F(0.00, 2.82, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.25, 2.45, color='#3cf03c')),                                         # 1 "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[img(0.10, 0.80, 'crying_sob', size=280, y=1400)]),                               # 2 "$500, maybe."
    F(6.95, 13.25, [(*TR, 1.0, 2.65), (*B, 0.85, None)]),                                                                          # 3 "So why do you have to redeem it ... sign like on time?"
    F(17.10, 22.75, [(*A, 0.9, 3.3), (*TR, 1.05, None)], fx=[img(3.4, 1.2, 'think', size=260, y=1400)]),                         # 4 "So if they don't finish on time ... They don't have it yet."
    F(28.60, 33.10, [(900, 540, 0.8, 2.9), (*TR, 1.15, None)], fx=[SH(3.05), img(3.1, 1.3, 'card1', size=340, y=1380)]),         # 5 "...had your most expensive sale ever."
    bend(33.12, ('1f4b0', '1f480'), '*HIS MOST EXPENSIVE SALE*', cx=965, cy=470),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.30), sfx(B_AWK, 0, 3.10, 0.42)] + intro_sfx(1, 0.25) + [
    sfx(B_AWK, 1, 2.10, 0.40), sfx(B_FAHH, 2, 0.10, 0.38), sfx(B_AWK, 3, 0.0, 0.40), sfx(B_POP, 4, 3.4, 0.34),
    sfx(B_SHOCK, 5, 3.05, 0.42), sfx(B_MONEY, 5, 3.1, 0.38),
]
finalize(globals())
byb_music(globals(), 'empire.mp3', 0.0)
