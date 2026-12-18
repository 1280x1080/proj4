"""BYB redemption (Trevor learns): why do you have to redeem it -> players sign late -> they haven't packed yet -> collectors hate it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz12'
SRC_STATIC = 'xs/bz12_g/00.mp4'
SRC = 'footage/byb/redeem.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY', '$20 ,000.': '$20,000'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN', 'YOU FEEL']
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(6.95, 9.62, [(*TR, 0.85, None)], zoom=0.22, fx=[slider("TREVOR FOUND OUT|HOW REDEMPTIONS WORK", ('1f440', '1f62d'), size=54)] + intro(0.30, 2.3, color='#ff6ec8')),  # 0 "So why do you have to redeem it and get it here?"
    F(9.62, 13.25, [(*B, 0.85, None)]),                                                                                             # 1 "Because sometimes the players ... sign like on time?"
    F(14.00, 14.45, [(*TR, 1.15, None)]),                                                                                           # 2 "I see."
    F(14.80, 17.02, [(*B, 0.9, None)], fx=[img(0.3, 1.2, 'think', size=260, y=1400)]),                                            # 3 "You feel me? On time."
    F(17.10, 20.45, [(*A, 0.9, None)]),                                                                                             # 4 "So if they don't finish on time ... a product releases."
    F(20.40, 24.00, [(*TR, 1.1, None)], fx=[img(2.6, 1.2, 'bandage_heart', size=260, y=1400)]),                                   # 5 "I got it. So they just don't have it yet ... They haven't packed yet."
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[SH(2.95)]),                                                           # 6 "So then people actually very much dislike that in the hobby. Oh really?"
    bend(27.52, ('1f633', '1f480'), '*COLLECTORS HATE IT*', cx=965, cy=470),
]
SFX = [sfx(B_AWK, 0, 0.0, 0.42)] + intro_sfx(0, 0.30) + [
    sfx(B_HUH, 2, 0.0, 0.36), sfx(B_AWK, 3, 0.0, 0.40), sfx(B_POP, 3, 0.3, 0.34), sfx(B_DING, 5, 0.1, 0.34),
    sfx(B_AWW, 5, 2.6, 0.32, 1.2), sfx(B_AWK, 6, 2.95, 0.42), sfx(B_SHOCK, 6, 2.95, 0.38),
]
finalize(globals())
byb_music(globals(), 'wtf.mp3', 0.0)
