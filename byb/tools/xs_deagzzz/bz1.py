"""BYB: who is Trevor's NBA GOAT? Long think, then Matthew Dellavedova and the table loses it (name only near the end)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz1'
SRC = 'footage/byb/goat.mp4'
SRC_STATIC = 'xs/bz1_g/00.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
FIX = {'DEL VADOVA': 'DELLAVEDOVA'}
BREAK_BEFORE = ['NBA PLAYER', 'OH NO', 'NBA GOAT?']
TR = (990, 500); L = (430, 560)
SEGS = [
    F(0.42, 2.22, [(990, 540, 0.75, None)], fx=[slider("WE ASKED TREVOR|HIS NBA GOAT", ('1f440', '1f480'), size=58)]),  # 0 "I wanna ask you the question before."
    F(2.24, 7.28, [(*TR, 0.95, None)], zoom=0.22, fx=intro(0.10, 2.6)),                                  # 1 "Who is your NBA goat? NBA goat? Greatest of all time, NBA player."
    F(7.30, 10.80, [(*TR, 1.15, 1.8), (*TR, 1.35, None)], nocaps=True,
      fx=[action(0.10, 3.30, '*TREVOR THINKING*', size=56), img(1.0, 2.3, 'think', size=320, y=1400)]),  # 2 the long think
    F(13.12, 18.75, [(*TR, 1.0, 1.75), (*L, 1.0, 1.7), (990, 540, 0.75, None)],
      fx=[SH(0.75), img(0.95, 1.4, 'delly_no_bg', size=420, y=1330), img(3.9, 1.5, 'skull', size=260, y=1400)]),  # 3 "Gotta be Matthew Dellavedova. Oh no. ... I can feel the tension."
    bend(17.45, ('1f9e0', '1f480'), '*ELITE BALL KNOWLEDGE*', dur=3.20),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.32), sfx(B_AWK, 1, 0.0, 0.45)] + intro_sfx(1, 0.10) + [
    sfx(B_LOAD, 2, 0.20, 0.34, 3.0), sfx(B_TYPE, 2, 0.10, 0.30, 1.2),
    sfx(B_SHOCK, 3, 0.75, 0.42), sfx(B_HUH, 3, 1.80, 0.40), sfx(B_POP, 3, 3.9, 0.38),
]
finalize(globals())
byb_music(globals(), 'wtf.mp3', 0.0)
