"""BYB redemption, hook type b (flash-forward): 'people very much dislike that in the hobby' -> white-flash rewind -> $20,000 card -> $500 -> why -> not packed yet -> the line again in its real place + 'Oh really?' -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz20'
SRC_STATIC = 'xs/bz20_g/00.mp4'
SRC = 'footage/byb/redeem.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY', '$20 ,000.': '$20,000'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN', 'YOU FEEL']
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(24.10, 26.98, [(*A, 0.9, None)], fx=[slider("WHY COLLECTORS HATE|REDEMPTION CARDS", ('1f633', '1f62d'), size=56)]),        # 0 hook: "So then people actually very much dislike that in the hobby."
    F(0.00, 2.82, [(*TR, 0.85, None)], zoom=0.20, fx=[WF(0.0), GF(1.20)] + intro(0.30, 2.3, color='#ff6ec8')),                    # 1 rewind: "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[RF(0.10), img(0.10, 0.85, 'crying_sob', size=300)]),                              # 2 "$500, maybe."
    F(6.95, 13.25, [(*TR, 1.0, 2.65), (*B, 0.85, None)]),                                                                          # 3 "So why do you have to redeem it ... sign like on time?"
    F(20.40, 23.98, [(*TR, 1.15, None)], fx=[GF(0.05), img(1.6, 1.3, 'think', size=280)]),                                         # 4 "I got it ... They haven't packed yet."
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[RF(2.95)]),                                                           # 5 the hook line in its real place + "Oh really?"
    bend(27.52, ('1f914', '1f62d'), '*WOULD YOU WAIT FOR IT*', cx=965, cy=470),
]
SFX = [sfx(B_SWOOSH, 1, 0.0, 0.30), sfx(B_MONEY, 1, 1.20, 0.38)] + intro_sfx(1, 0.30) + [sfx(B_AWK, 1, 2.10, 0.40),
    sfx(B_FAHH, 2, 0.10, 0.40), sfx(B_AWK, 3, 0.0, 0.42), sfx(B_DING, 4, 0.05, 0.34), sfx(B_POP, 4, 1.6, 0.32),
    sfx(B_AWK, 5, 2.95, 0.40), sfx(B_SHOCK, 5, 2.95, 0.36),
]
finalize(globals())
byb_music(globals(), 'wtf.mp3', 0.0)
