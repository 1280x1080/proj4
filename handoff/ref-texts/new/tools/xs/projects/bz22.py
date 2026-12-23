"""BYB NBA GOAT, hook type a (straight start, question as hook): 'Who is your NBA goat?' -> legends -> think -> Delly (green flash) -> 'Oh no' -> tension -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
CAP_STYLE = dict(BASE_BZ["CAP_STYLE"], colorBounce=True)   # user 2026-12-19: CapCut Color Bounce captions, same size as before
NAME = 'bz22'
SRC_STATIC = 'xs/bz22_g/00.mp4'
SRC = "footage/byb/goat.mp4"
STEMS = [("footage/byb/goat_stem.wav", 0.0, 18.8)]
WORDS = [("footage/byb/goat.words.json", 0.0)]
FIX = {"DEL VADOVA": "DELLAVEDOVA"}
BREAK_BEFORE = ["NBA PLAYER", "OH NO", "NBA GOAT?"]
TR = (990, 500); WIDE = (990, 540, 0.75)
SEGS = [
    F(2.24, 3.62, [(*TR, 0.95, None)], zoom=0.25, fx=[slider("TREVOR PICKED THE|WILDEST NBA GOAT", ('1f480', '1f62d'), size=56), GF(0.05), action(0.05, 1.3, '*HARDEST QUESTION*', size=50)]),  # 0 "Who is your NBA goat?"
    F(4.40, 7.30, [(*WIDE, 1.55), (*TR, 1.25, None)], fx=[WF(0.0), GF(1.55), img(1.55, 1.3, 'goat_funny_no_bg', size=440)] + intro(0.05, 1.45, color='#ff6ec8')),  # 1 "Greatest of all time, NBA player."
    F(7.30, 11.40, [(*TR, 1.05, None)], nocaps=True, zoom=0.30, fx=[action(0.10, 3.9, '*THINKING SO HARD*', size=56)]),              # 2 thinking hold
    F(13.12, 15.65, [(*TR, 1.1, 1.85), (*WIDE, None)], fx=[GF(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#46b4ff', size=50), img(0.72, 1.7, 'delly_4_no_bg', size=420)]),  # 3 the answer
    F(17.08, 18.75, [(*WIDE, None)], fx=[RF(0.0)]),                                                                                 # 4 "I can feel the tension."
    bend(18.2, ('1f633', '1f480'), '*RATE THIS PICK 1-10*', cy=470),
]
SFX = [sfx(B_TYPE, 0, 0.05, 0.30, 1.2), sfx(B_DING, 0, 0.05, 0.34)] + intro_sfx(1, 0.05) + [
    sfx(B_MONEY, 1, 1.55, 0.34), sfx(B_SWOOSH, 1, 1.50, 0.28),
    sfx(B_SUS, 2, 0.3, 0.32), sfx(B_TYPE, 2, 0.10, 0.30, 1.0), sfx(B_HUH, 2, 2.6, 0.34),
    sfx(B_TYPE, 3, 0.72, 0.30, 1.4), sfx(B_WOW, 3, 0.72, 0.34), sfx(B_SHOCK, 4, 0.0, 0.36),
]
finalize(globals())
byb_music(globals(), 'empire.mp3', 0.0)
