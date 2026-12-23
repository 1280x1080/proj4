"""BYB redemption, hook type a: '$20,000 ... what is it now?' (green flash on the dollar amount) -> '$500 maybe' (red flash) -> why redemptions -> not packed yet -> collectors hate it, 'Oh really?' -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz19'
SRC_STATIC = 'xs/bz19_g/00.mp4'
SRC = 'footage/byb/redeem.mp4'
STEMS = [('footage/byb/redeem_stem.wav', 0.0, 34.0)]
WORDS = [('footage/byb/redeem.words.json', 0.0)]
FIX = {'IS IT A, WHY': 'WHY', '$20 ,000.': '$20,000'}
BREAK_BEFORE = ['WHAT IS', 'OH REALLY', 'HAD YOUR', 'I GOT', 'THEY HAVEN', 'YOU FEEL']
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(0.00, 2.82, [(*TR, 0.85, None)], zoom=0.20, fx=[slider("HE THOUGHT THIS CARD|WAS WORTH $20000", ('1f4b0', '1f62d'), size=54), GF(1.20), action(0.0, 1.15, '*TALKING BUSINESS*', size=52)] + intro(1.25, 1.55, color='#b9f528')),  # 0 "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[RF(0.10), img(0.10, 0.85, 'crying_sob', size=300)]),                              # 1 "$500, maybe."
    F(6.95, 13.25, [(*TR, 1.0, 2.65), (*B, 0.85, None)], fx=[WF(2.62, 0.30)]),                                                    # 2 "So why do you have to redeem it ... sign like on time?"
    F(17.10, 20.45, [(*A, 0.9, None)]),                                                                                             # 3 "So if they don't finish on time ... a product releases."
    F(20.40, 21.98, [(*TR, 1.15, None)], fx=[GF(0.05)]),                                                                            # 4 "I got it. So they just don't have it yet."
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[RF(2.95), img(2.95, 0.6, 'skull', size=260)]),                       # 5 "So then people actually very much dislike that in the hobby. Oh really?"
    bend(27.52, ('1f914', '1f480'), '*DID YOU KNOW THIS*', cx=965, cy=470),
]
SFX = [sfx(B_TYPE, 0, 0.0, 0.30, 1.1), sfx(B_MONEY, 0, 1.20, 0.38)] + intro_sfx(0, 1.25) + [sfx(B_AWK, 0, 2.10, 0.40),
    sfx(B_FAHH, 1, 0.10, 0.40), sfx(B_AWK, 2, 0.0, 0.42), sfx(B_DING, 4, 0.05, 0.34),
    sfx(B_AWK, 5, 2.95, 0.40), sfx(B_SHOCK, 5, 2.95, 0.38),
]
finalize(globals())
byb_music(globals(), 'joyful.mp3', 2.0)
