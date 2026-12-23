"""BYB NBA GOAT, hook type a (straight start, title as hook): 'Bring it up, but I wanna ask you the question before' -> question -> legends -> think -> Delly (green flash, good pic) -> tension -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz18'
SRC_STATIC = 'xs/bz18_g/00.mp4'
SRC = 'footage/byb/goat.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); WIDE = (990, 540, 0.75)
SEGS = [
    F(0.00, 1.78, [(*WIDE, None)], fx=[slider("THIS ANSWER BROKE|THE WHOLE TABLE", ('1f633', '1f480'), size=56), action(0.05, 1.7, '*GENERATIONAL QUESTION*', size=52)]),  # 0 "Bring it up, but I wanna ask you the question before."
    F(2.24, 3.62, [(*TR, 0.9, None)], zoom=0.20, fx=[GF(0.05)] + intro(0.05, 1.9, color='#46b4ff')),                                 # 1 "Who is your NBA goat?"
    F(4.40, 7.30, [(*TR, 1.0, 1.55), (*TR, 1.25, None)], fx=[WF(0.20, 0.30), GF(1.55), img(1.55, 1.3, 'goat22_no_bg', size=440)]),  # 2 "NBA goat? Greatest of all time, NBA player."
    F(7.60, 11.10, [(*TR, 1.05, None)], nocaps=True, zoom=0.30, fx=[action(0.10, 3.3, '*TREVOR THINKING*', size=56)]),              # 3 thinking hold
    F(13.12, 15.65, [(*TR, 1.1, 1.85), (*WIDE, None)], fx=[GF(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#3cf03c', size=50), img(0.72, 1.7, 'delly_2_no_bg', size=420)]),  # 4 the answer
    F(17.08, 18.75, [(*WIDE, None)], fx=[RF(0.0)]),                                                                                 # 5 "I can feel the tension."
    bend(18.2, ('1f62d', '1f480'), '*IS THIS TAKE VALID*', cy=470),
]
SFX = [sfx(B_TYPE, 0, 0.05, 0.30, 1.2), sfx(B_AWK, 1, 0.0, 0.45)] + intro_sfx(1, 0.05) + [
    sfx(B_MONEY, 2, 1.55, 0.36), sfx(B_SWOOSH, 2, 1.50, 0.28),
    sfx(B_SUS, 3, 0.3, 0.32), sfx(B_TYPE, 3, 0.10, 0.30, 1.0), sfx(B_LOAD, 3, 1.4, 0.30, 2.0),
    sfx(B_TYPE, 4, 0.72, 0.30, 1.4), sfx(B_DING, 4, 0.72, 0.38), sfx(B_CORRECT, 4, 0.80, 0.34), sfx(B_SHOCK, 5, 0.0, 0.36),
]
finalize(globals())
byb_music(globals(), 'kai.mp3', 0.0)
