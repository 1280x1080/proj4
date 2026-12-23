"""BYB NBA GOAT (tension hook): 'I can feel the tension' first, then the question, the think, and the reveal as the last line."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz13'
SRC_STATIC = 'xs/bz13_g/00.mp4'
SRC = 'footage/byb/goat.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); WIDE = (990, 540, 0.75)
SEGS = [
    F(17.08, 18.75, [(*WIDE, None)], fx=[slider("THE TABLE WENT SILENT|AFTER TREVOR SAID THIS", ('1f62c' if False else '1f633', '1f480'), size=52)]),  # 0 "I can feel the tension."
    F(0.42, 1.78, [(*WIDE, None)]),                                                                                                 # 1 "I wanna ask you the question before."
    F(2.24, 3.62, [(*TR, 1.0, None)]),                                                                                              # 2 "Who is your NBA goat?"
    F(4.40, 7.30, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.10, 2.6, color='#ff6ec8')),                                           # 3 "NBA goat? Greatest of all time, NBA player."
    F(8.00, 12.00, [(*TR, 1.1, 2.0), (*TR, 1.4, None)], nocaps=True, zoom=0.28, fx=[action(0.10, 3.7, '*LOADING GOAT*', size=56), dict(kind='loading', at=0.3, dur=3.5, y=1130, size=140)]),  # 4 the think
    F(13.12, 15.65, [(*TR, 1.1, 1.8), (*WIDE, None)], fx=[SH(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#3cf03c', size=50), img(0.75, 1.6, 'delly_3_no_bg', size=420)]),  # 5 "Gotta be Matthew Dellavedova. Oh no."
    bend(15.30, ('1f62d', '1f480'), '*DELLY OVER LEBRON*', cy=470),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.30), sfx(B_AWK, 2, 0.0, 0.45)] + intro_sfx(3, 0.10) + [
    sfx(B_LOAD, 4, 0.30, 0.34, 3.5), sfx(B_TYPE, 4, 0.10, 0.30, 1.0), sfx(B_SUS, 4, 2.6, 0.30),
    sfx(B_TYPE, 5, 0.72, 0.32, 1.4), sfx(B_SHOCK, 5, 0.75, 0.42), sfx(B_HUH, 5, 1.85, 0.38),
]
finalize(globals())
byb_music(globals(), 'wtf.mp3', 0.0)
