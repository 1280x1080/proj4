"""BYB NBA GOAT (censored hook): 'Gotta be...' cut before the name + pixelated pop-up, then the whole question, the think, the reveal."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz9'
SRC_STATIC = 'xs/bz9_g/00.mp4'
SRC = 'footage/byb/goat.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); WIDE = (990, 540, 0.75)
LOAD = dict(kind='loading', at=0.3, dur=3.4, y=1250, size=150)
SEGS = [
    F(13.10, 13.80, [(*TR, 1.05, None)], fx=[slider("NOBODY EXPECTED|THIS NBA GOAT", ('1f633', '1f480'), size=58), img(0.0, 0.75, 'delly_pix', size=420, y=1330)]),  # 0 "Gotta be ..." (name cut)
    F(14.96, 15.62, [(*WIDE, None)], fx=[SH(0.0), img(0.0, 0.66, 'delly_pix', size=420, y=1330)]),                                # 1 "Oh no."
    F(0.42, 1.78, [(*WIDE, None)]),                                                                                                # 2 "I wanna ask you the question before."
    F(2.24, 3.62, [(*TR, 0.95, None)]),                                                                                            # 3 "Who is your NBA goat?"
    F(4.40, 7.30, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.10, 2.6)),                                                            # 4 "NBA goat? Greatest of all time, NBA player."
    F(7.30, 11.30, [(*TR, 1.05, 2.0), (*TR, 1.3, None)], nocaps=True, zoom=0.30, fx=[action(0.10, 3.8, '*TREVOR THINKING*', size=56), LOAD]),  # 5 the long think
    F(13.12, 15.65, [(*TR, 1.05, 1.8), (*WIDE, None)], fx=[SH(0.72), name(0.72, 1.7, 'MATTHEW DELLAVEDOVA', '#28ebe1', size=50), img(0.75, 1.6, 'delly_no_bg', size=420, y=1330)]),  # 6 "Gotta be Matthew Dellavedova. Oh no."
    F(17.08, 18.75, [(*WIDE, None)], fx=[img(0.3, 1.3, 'skull', size=260, y=1400)]),                                             # 7 "I can feel the tension."
    bend(18.0, ('1f62d', '1f480'), '*DELLY IS HIS GOAT*', cy=470),
]
SFX = [sfx(B_HUH, 0, 0.0, 0.40), sfx(B_SWOOSH, 0, 0.0, 0.30), sfx(B_SHOCK, 1, 0.0, 0.40), sfx(B_AWK, 3, 0.0, 0.45)] + intro_sfx(4, 0.10) + [
    sfx(B_LOAD, 5, 0.30, 0.34, 3.4), sfx(B_TYPE, 5, 0.10, 0.30, 1.2), sfx(B_SUS, 5, 2.4, 0.30),
    sfx(B_TYPE, 6, 0.72, 0.32, 1.4), sfx(B_SHOCK, 6, 0.75, 0.42), sfx(B_POP, 7, 0.3, 0.36),
]
finalize(globals())
