"""BYB: who is Trevor's NBA GOAT? Long think, then Matthew Dellavedova, the table loses it (name only near the end)."""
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
BREAK_BEFORE = ['NBA PLAYER', 'OH NO']
TR = (990, 520); L = (430, 560)
SEGS = [
    F(0.40, 1.40, [(990, 540, 0.75, None)], fx=[slider("WE ASKED TREVOR|HIS NBA GOAT", ('1f440', '1f480'), size=58)]),  # 0 "I wanna ask you the question before"
    F(2.26, 3.45, [(*TR, 1.0, None)]),                                                    # 1 "Who is your NBA goat?"
    F(4.40, 4.95, [(*TR, 1.25, None)], fx=[PZ(0.0)]),                                     # 2 "NBA goat?"
    F(5.68, 7.25, [(990, 540, 0.85, None)]),                                              # 3 "Greatest of all time, NBA player."
    F(7.30, 11.80, [(*TR, 1.05, 2.2), (*TR, 1.3, None)], nocaps=True,
      fx=[action(0.10, 4.30, '*TREVOR THINKING*', size=56), popup(2.3, 1.2, '1f914', size=220, y=1500)]),  # 4 long think
    F(13.12, 15.70, [(*TR, 1.0, 1.75), (*L, 1.0, None)], fx=[SH(0.75), popup(1.80, 0.75, '1f633', size=220, y=1500)]),  # 5 "Gotta be Matthew Dellavedova. Oh no."
    F(17.00, 18.75, [(990, 540, 0.75, None)], fx=[popup(0.6, 1.0, '1f480', size=220, y=1500)]),  # 6 "I can feel the tension."
    bend(17.45, ('1f9e0', '1f480'), '*ELITE BALL KNOWLEDGE*', dur=3.20),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(AKWARD, 1, 0.0, 0.45),
    sfx(LOADING, 4, 0.20, 0.35, 3.0),
    sfx(TYPING, 4, 0.10, 0.30, 1.2),
    sfx(SHOCK, 5, 0.72, 0.42),
    sfx(POP, 5, 1.80, 0.40),
    sfx(POP, 6, 0.6, 0.40),
]
finalize(globals())
