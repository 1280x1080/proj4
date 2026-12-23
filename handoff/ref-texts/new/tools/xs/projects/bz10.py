"""BYB NBA GOAT (think hook): open on Trevor's long silent think, then the question, more thinking, the Dellavedova reveal."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz10'
SRC_STATIC = 'xs/bz10_g/00.mp4'
SRC = 'footage/byb/goat.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); WIDE = (990, 540, 0.75)
LOAD = dict(kind='loading', at=0.3, dur=3.4, y=1250, size=150)
SEGS = [
    F(7.30, 10.30, [(*TR, 1.0, None)], nocaps=True, zoom=0.30, fx=[slider("TREVOR TOOK FOREVER|TO NAME HIS GOAT", ('1f914', '1f480'), size=54), dict(LOAD, at=0.2, dur=2.7)]),  # 0 silent think
    F(2.24, 3.62, [(*WIDE, None)]),                                                                                                # 1 "Who is your NBA goat?"
    F(4.40, 7.30, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.10, 2.6, color='#b9f528')),                                          # 2 "NBA goat? Greatest of all time, NBA player."
    F(10.30, 13.10, [(*TR, 1.35, None)], nocaps=True, zoom=0.25, fx=[action(0.10, 2.6, '*STILL THINKING*', size=56), img(0.9, 1.6, 'think', size=300, y=1400)]),  # 3 more thinking
    F(13.12, 15.65, [(*TR, 1.1, 1.8), (*WIDE, None)], fx=[SH(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#46b4ff', size=50), img(0.75, 1.6, 'delly_2_no_bg', size=420, y=1330)]),  # 4 the reveal
    F(17.08, 18.75, [(*WIDE, None)], fx=[img(0.2, 1.4, 'goat_funny_no_bg', size=420, y=1330)]),                                   # 5 "I can feel the tension."
    bend(18.0, ('1f92f', '1f480'), '*NOT LEBRON NOT JORDAN*', cy=470),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.30), sfx(B_LOAD, 0, 0.2, 0.34, 2.7), sfx(B_AWK, 1, 0.0, 0.45)] + intro_sfx(2, 0.10) + [
    sfx(B_TYPE, 3, 0.10, 0.30, 1.0), sfx(B_POP, 3, 0.9, 0.34), sfx(B_SUS, 3, 1.6, 0.32),
    sfx(B_TYPE, 4, 0.72, 0.32, 1.4), sfx(B_SHOCK, 4, 0.75, 0.42), sfx(B_HUH, 5, 0.2, 0.38),
]
finalize(globals())
byb_music(globals(), 'alquimia.mp3', 20.0)
