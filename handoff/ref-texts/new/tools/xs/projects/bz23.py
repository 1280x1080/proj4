"""BYB redemption, hook type b (flash-forward on the price drop): '$500, maybe.' -> white-flash rewind -> $20,000 card -> $500 again -> why redeem -> not packed yet -> collectors dislike it, 'Oh really?' -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
CAP_STYLE = dict(BASE_BZ["CAP_STYLE"], colorBounce=True)   # user 2026-12-19: CapCut Color Bounce captions, same size as before
NAME = 'bz23'
SRC_STATIC = 'xs/bz23_g/00.mp4'
SRC = "footage/byb/redeem.mp4"
STEMS = [("footage/byb/redeem_stem.wav", 0.0, 34.0)]
WORDS = [("footage/byb/redeem.words.json", 0.0)]
FIX = {"IS IT A, WHY": "WHY", "$20 ,000.": "$20,000"}
BREAK_BEFORE = ["WHAT IS", "OH REALLY", "HAD YOUR", "I GOT", "THEY HAVEN", "YOU FEEL"]
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[slider("FROM $20000 TO|$500 IN ONE QUESTION", ('1f62d', '1f940'), size=54), RF(0.10), img(0.10, 0.85, 'crying_sob', size=300)]),  # 0 hook: "$500, maybe."
    F(0.00, 2.82, [(*TR, 0.85, None)], zoom=0.20, fx=[WF(0.0), GF(1.20)] + intro(0.30, 2.3, color='#28ebe1')),                    # 1 rewind: "Call this card, I promise you $20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[RF(0.10)]),                                                                        # 2 "$500, maybe." in its real place
    F(6.95, 13.25, [(*TR, 1.0, 2.65), (*B, 0.85, None)], fx=[WF(2.62, 0.30)]),                                                    # 3 "So why do you have to redeem it ..."
    F(20.40, 23.98, [(*TR, 1.15, None)], fx=[GF(0.05), img(1.6, 1.3, 'think', size=280)]),                                         # 4 "I got it ... They haven't packed yet."
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[RF(2.95), img(2.95, 0.6, 'skull', size=260)]),                       # 5 "people very much dislike that in the hobby. Oh really?"
    bend(27.52, ('1f4b0', '1f62d'), '*WOULD YOU REDEEM IT*', cx=965, cy=470),
]
SFX = [sfx(B_TYPE, 0, 0.0, 0.30, 1.1), sfx(B_FAHH, 0, 0.10, 0.40), sfx(B_SWOOSH, 1, 0.0, 0.30), sfx(B_MONEY, 1, 1.20, 0.38)] + intro_sfx(1, 0.30) + [
    sfx(B_AWK, 2, 0.10, 0.40), sfx(B_AWK, 3, 0.0, 0.40), sfx(B_DING, 4, 0.05, 0.34), sfx(B_POP, 4, 1.6, 0.32),
    sfx(B_AWW, 5, 2.95, 0.34), sfx(B_SHOCK, 5, 2.95, 0.36),
]
finalize(globals())
byb_music(globals(), 'tspmo.mp3', 0.0)
