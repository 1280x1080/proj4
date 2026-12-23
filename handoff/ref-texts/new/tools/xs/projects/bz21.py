"""BYB NBA GOAT, hook type b (flash-forward on the answer): 'Gotta be Matthew Dellavedova. Oh no.' -> white-flash rewind -> question -> legends -> think -> answer in its real place -> tension -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
CAP_STYLE = dict(BASE_BZ["CAP_STYLE"], colorBounce=True)   # user 2026-12-19: CapCut Color Bounce captions, same size as before
NAME = 'bz21'
SRC_STATIC = 'xs/bz21_g/00.mp4'
SRC = "footage/byb/goat.mp4"
STEMS = [("footage/byb/goat_stem.wav", 0.0, 18.8)]
WORDS = [("footage/byb/goat.words.json", 0.0)]
FIX = {"DEL VADOVA": "DELLAVEDOVA"}
BREAK_BEFORE = ["NBA PLAYER", "OH NO", "NBA GOAT?"]
TR = (990, 500); WIDE = (990, 540, 0.75)
SEGS = [
    F(13.12, 15.65, [(*TR, 1.1, 1.85), (*WIDE, None)], fx=[slider("NOBODY EXPECTED|THIS NBA GOAT", ('1f633', '1f62d'), size=56), RF(0.72), img(0.72, 1.6, 'delly_3_no_bg', size=420)]),  # 0 hook: the answer first
    F(0.42, 1.78, [(*WIDE, None)], fx=[WF(0.0)]),                                                                                   # 1 rewind: "I wanna ask you the question before."
    F(2.24, 3.62, [(*TR, 0.9, None)], zoom=0.20, fx=[GF(0.05)] + intro(0.05, 1.9, color='#b9f528')),                                 # 2 "Who is your NBA goat?"
    F(4.40, 7.30, [(*TR, 1.0, 1.6), (*TR, 1.25, None)], fx=[WF(1.30, 0.30), GF(1.60), img(1.60, 1.25, 'goats3_nobg', size=440)]),   # 3 "Greatest of all time, NBA player."
    F(7.30, 10.60, [(*TR, 1.0, None)], nocaps=True, zoom=0.30, fx=[action(0.10, 3.1, '*LOADING THE ANSWER*', size=56), dict(kind='loading', at=0.4, dur=2.8, y=1130, size=140)]),  # 4 thinking hold
    F(13.12, 15.65, [(*TR, 1.1, 1.85), (*WIDE, None)], fx=[GF(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#ffd23c', size=50)]),  # 5 the answer in its real place
    F(17.08, 18.75, [(*WIDE, None)], fx=[RF(0.0)]),                                                                                 # 6 "I can feel the tension."
    bend(18.2, ('1f914', '1f62d'), '*WHO IS YOURS*', cy=470),
]
SFX = [sfx(B_TYPE, 0, 0.0, 0.30, 1.2), sfx(B_FAHH, 0, 0.72, 0.40), sfx(B_SWOOSH, 1, 0.0, 0.30), sfx(B_AWK, 2, 0.0, 0.42)] + intro_sfx(2, 0.05) + [
    sfx(B_DING, 3, 1.60, 0.36), sfx(B_SWOOSH, 3, 1.55, 0.28),
    sfx(B_LOAD, 4, 0.4, 0.34, 2.8), sfx(B_TYPE, 4, 0.10, 0.30, 1.1),
    sfx(B_TYPE, 5, 0.72, 0.30, 1.4), sfx(B_CORRECT, 5, 0.80, 0.34), sfx(B_SHOCK, 6, 0.0, 0.36),
]
finalize(globals())
byb_music(globals(), 'saygoodbye.mp3', 0.0, rel_db=-11.0)
