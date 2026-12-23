"""BYB: Grant pulls Davis Mills... 'Ew!' ... 'He's got a longer neck than Mike Glennon' and Trevor can't hold it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz8'
SRC = 'footage/byb/mills.mp4'
SRC_STATIC = 'xs/bz8_g/00.mp4'
STEMS = [('footage/byb/mills_stem.wav', 0.0, 16.8)]
WORDS = [('footage/byb/mills.words.json', 0.0)]
FIX = {'CRAZY, BILL.': 'CRAZY.'}
BREAK_BEFORE = ['DAVIS', 'EW', 'THAN MIKE', 'YOU KNOW']
TR = (990, 540); G = (700, 460)
SEGS = [
    F(1.40, 2.80, [(*TR, 0.85, None)], zoom=0.22, fx=[slider("HE ROASTED THIS QB|IN FRONT OF TREVOR", ('1f633', '1f480'), size=56)] + intro(0.10, 2.2)),  # 0 "All right, here we go."
    F(3.46, 5.50, [(*G, 0.9, None)]),                                                                                        # 1 "Red Wave, Nashaun, Adam."
    F(5.84, 7.70, [(*G, 0.9, 1.1), (*TR, 1.05, None)], fx=[name(0.0, 1.30, 'DAVIS MILLS', '#46b4ff', y=1240)]),           # 2 "Davis Mills. Ew!"
    F(8.86, 11.92, [(960, 500, 0.8, 1.7), (*TR, 1.15, None)], fx=[name(1.5, 1.4, 'MIKE GLENNON', '#3cf03c', y=1240)]),   # 3 "He's got a longer neck than Mike Glennon. You know it, Trevor."
    bend(10.70, ('1f923', '1f480'), '*LONGER NECK THAN GLENNON*', cx=990, cy=500),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.30)] + intro_sfx(0, 0.10) + [sfx(B_TYPE, 2, 0.0, 0.32, 1.0), sfx(B_FAHH, 2, 1.36, 0.42),
    sfx(B_TYPE, 3, 1.5, 0.32, 1.0), sfx(B_HUH, 3, 2.2, 0.38),
]
finalize(globals())
byb_music(globals(), 'kai.mp3', 0.0)
