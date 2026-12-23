"""BYB redemption, hook type a (straight start, the deal as hook): '$20,000 ... what is it now?' -> '$500' -> why redeem -> 'So they just don't have it yet' -> collectors dislike it, 'Oh really?' -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
CAP_STYLE = dict(BASE_BZ["CAP_STYLE"], colorBounce=True)   # user 2026-12-19: CapCut Color Bounce captions, same size as before
NAME = 'bz24'
SRC_STATIC = 'xs/bz24_g/00.mp4'
SRC = "footage/byb/redeem.mp4"
STEMS = [("footage/byb/redeem_stem.wav", 0.0, 34.0)]
WORDS = [("footage/byb/redeem.words.json", 0.0)]
FIX = {"IS IT A, WHY": "WHY", "$20 ,000.": "$20,000"}
BREAK_BEFORE = ["WHAT IS", "OH REALLY", "HAD YOUR", "I GOT", "THEY HAVEN", "YOU FEEL"]
TR = (965, 520); A = (560, 520); B = (1150, 540)
SEGS = [
    F(0.00, 2.82, [(*TR, 0.85, None)], zoom=0.20, fx=[slider("THE TRUTH ABOUT|REDEMPTION CARDS", ('1f633', '1f4b0'), size=56), GF(1.20), action(0.0, 1.15, '*BUSINESS TALK*', size=52)] + intro(1.25, 1.55, color='#ffd23c')),  # 0 "$20,000. What is it now?"
    F(4.95, 5.90, [(900, 540, 0.75, None)], fx=[RF(0.10), img(0.10, 0.85, 'skull', size=280)]),                                   # 1 "$500, maybe."
    F(6.95, 13.25, [(*B, 0.85, 2.65), (*TR, 1.0, None)], fx=[WF(2.62, 0.30)]),                                                    # 2 "So why do you have to redeem it ..."
    F(17.10, 21.98, [(*A, 0.9, 3.3), (*TR, 1.15, None)], fx=[GF(3.35)]),                                                          # 3 "if they don't finish on time ... I got it. So they just don't have it yet."
    F(24.10, 27.52, [(*A, 0.9, 2.9), (*TR, 1.15, None)], fx=[RF(2.95), img(2.95, 0.6, 'crying_sob', size=260)]),                 # 4 "people very much dislike that in the hobby. Oh really?"
    bend(27.52, ('1f914', '1f480'), '*COMMENT IF YOU KNEW*', cx=965, cy=470),
]
SFX = [sfx(B_TYPE, 0, 0.0, 0.30, 1.1), sfx(B_MONEY, 0, 1.20, 0.38)] + intro_sfx(0, 1.25) + [sfx(B_AWK, 0, 2.10, 0.40),
    sfx(B_FAHH, 1, 0.10, 0.40), sfx(B_SUS, 2, 0.0, 0.34), sfx(B_DING, 3, 3.35, 0.34),
    sfx(B_HUH, 4, 2.95, 0.38), sfx(B_SHOCK, 4, 2.95, 0.34),
]
finalize(globals())
byb_music(globals(), 'alquimia.mp3', 20.0)
