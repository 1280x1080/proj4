"""BYB NBA GOAT (guess format): GOAT pop-ups while he's asked, slow suspense zoom on the think, then Dellavedova + tension."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz14'
SRC_STATIC = 'xs/bz14_g/00.mp4'
SRC = 'footage/byb/goat.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); WIDE = (990, 540, 0.75)
SEGS = [
    F(2.24, 3.62, [(*WIDE, None)], fx=[slider("GUESS WHO TREVOR|PICKED AS HIS NBA GOAT", ('1f914', '1f480'), size=52)]),         # 0 "Who is your NBA goat?"
    F(4.40, 7.30, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.10, 2.6, color='#46b4ff') + [img(1.4, 1.4, 'goats_no_bg', size=440)]),  # 1 "NBA goat? Greatest of all time, NBA player."
    F(7.30, 12.00, [(*TR, 1.0, 2.4), (*TR, 1.35, None)], nocaps=True, zoom=0.32, fx=[action(0.10, 4.4, '*TREVOR THINKING*', size=56), img(2.6, 1.6, 'think', size=300)]),  # 2 the think
    F(13.12, 15.65, [(*TR, 1.1, 1.8), (*WIDE, None)], fx=[SH(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#b9f528', size=50), img(0.75, 1.6, 'delly_4_no_bg', size=420)]),  # 3 the reveal
    F(17.08, 18.75, [(*WIDE, None)], fx=[img(0.2, 1.4, 'goat_funny_2_no_bg', size=420)]),                                         # 4 "I can feel the tension."
    bend(18.0, ('1f92f', '1f480'), '*DELLY OVER EVERYONE*', cy=470),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.30), sfx(B_AWK, 0, 0.0, 0.42)] + intro_sfx(1, 0.10) + [sfx(B_POP, 1, 1.4, 0.34),
    sfx(B_TYPE, 2, 0.10, 0.30, 1.1), sfx(B_SUS, 2, 1.2, 0.32), sfx(B_POP, 2, 2.6, 0.32),
    sfx(B_TYPE, 3, 0.72, 0.32, 1.4), sfx(B_SHOCK, 3, 0.75, 0.42), sfx(B_AWW, 4, 0.2, 0.32, 1.3),
]
finalize(globals())
