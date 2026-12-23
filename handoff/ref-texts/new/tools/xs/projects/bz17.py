"""BYB NBA GOAT, hook type b (flash-forward): 'Who is your NBA goat?' first -> white-flash rewind -> real order -> legends pop-up -> think hold -> Delly (red flash, meme) -> tension -> quote."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz17'
SRC_STATIC = 'xs/bz17_g/00.mp4'
SRC = 'footage/byb/goat.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); WIDE = (990, 540, 0.75)
SEGS = [
    F(2.24, 3.62, [(*TR, 1.0, None)], fx=[slider("TREVOR GOT ASKED|THE HARDEST QUESTION", ('1f914', '1f480'), size=54), action(0.0, 1.38, '*DEEPEST QUESTION ON EARTH*', size=50)]),  # 0 hook: "Who is your NBA goat?"
    F(0.42, 1.78, [(*WIDE, None)], fx=[WF(0.0)]),                                                                                   # 1 rewind: "I wanna ask you the question before."
    F(2.24, 3.62, [(*TR, 0.9, None)], zoom=0.20, fx=[GF(0.05)] + intro(0.05, 1.9)),                                                  # 2 "Who is your NBA goat?" (real place, Trevor first shot)
    F(4.40, 7.30, [(*TR, 1.0, 1.6), (*TR, 1.25, None)], fx=[WF(1.30, 0.30), GF(1.60), img(1.60, 1.25, 'goats_no_bg', size=440)]),   # 3 "NBA goat? Greatest of all time, NBA player."
    F(7.30, 11.00, [(*TR, 1.0, None)], nocaps=True, zoom=0.30, fx=[action(0.10, 3.5, '*BROS THINKING HARD*', size=56), dict(kind='loading', at=0.4, dur=3.1, y=1130, size=140)]),  # 4 thinking hold
    F(13.12, 15.65, [(*TR, 1.1, 1.85), (*WIDE, None)], fx=[RF(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#28ebe1', size=50), img(0.72, 1.7, 'delly_no_bg', size=420)]),  # 5 "Gotta be Matthew Dellavedova. Oh no."
    F(17.08, 18.75, [(*WIDE, None)], fx=[GF(0.0)]),                                                                                 # 6 "I can feel the tension."
    bend(18.2, ('1f914', '1f480'), '*COMMENT YOUR NBA GOAT*', cy=470),
]
SFX = [sfx(B_AWK, 0, 0.0, 0.45), sfx(B_TYPE, 0, 0.0, 0.30, 1.2), sfx(B_SWOOSH, 1, 0.0, 0.30), sfx(B_AWK, 2, 0.0, 0.42)] + intro_sfx(2, 0.05) + [
    sfx(B_DING, 3, 1.60, 0.36), sfx(B_SWOOSH, 3, 1.55, 0.28),
    sfx(B_LOAD, 4, 0.4, 0.34, 3.1), sfx(B_TYPE, 4, 0.10, 0.30, 1.1), sfx(B_SUS, 4, 2.2, 0.30),
    sfx(B_TYPE, 5, 0.72, 0.30, 1.4), sfx(B_FAHH, 5, 0.72, 0.42), sfx(B_SHOCK, 5, 1.85, 0.36),
]
finalize(globals())
byb_music(globals(), 'tspmo.mp3', 0.0)
