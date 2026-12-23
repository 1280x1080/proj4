"""Speed Edit -> sp1: Caedrel tries to lift Thor's hammer (Caedrel POV + OhnePixel POV of the same moment).
marvel_t = thor_t + 4.94. Audio = thor stem; the picture switches POV on every "Huss!" / "come on".
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sp_common import *
globals().update(BASE)
NAME = 'sp1'
SRC = 'footage/gaming/thor.mp4'
SRC_STATIC = 'xs/sp1_g/00.mp4'
UNIQUE = 'POV switch between Caedrel and OhnePixel on every lift attempt'
M = 'footage/gaming/marvel.mp4'
OFF = 4.94
STEMS = [('footage/gaming/thor_stem.wav', 0.0, 45.0)]
WORDS = [('footage/gaming/thor_v2.words.json', 0.0)]
FIX = {'A RENDERER.': 'A RANDOM!'}
BREAK_BEFORE = ['IT JUST', 'NAH', 'FASTER', "YOU'RE NOT", 'IT JUST', 'WATCH', 'DO IT', 'COME ON', "I CAN'T", 'ALMOST', 'HARDER']
SP_T = split()
SP_M = dict(top=dict(x0=2, y0=2, x1=346, y1=386, fit='contain', zoom=1.0, push=0.0),
            bot=dict(x0=480, y0=150, x1=2160, y1=1270, zoom=1.0, push=0.02), ratio=0.50, bar=10, barColor='#ffffff')


def T(a, b, fx=None, **kw): return seg(a, b, SP_T, fx, **kw)
def MV(a, b, fx=None, **kw): return seg(a, b, SP_M, fx, src=M, off=OFF, **kw)


SEGS = [
    T(2.88, 3.85, fx=[slider("HE TRIED TO LIFT|THOR'S HAMMER", ('1f62d', '1f480'))]),                    # 0 "Pick it up."
    T(6.05, 8.30, fx=[PZ(0.55), circle(0.50, 1.40, 470, 1300, 150, 175),               # 1 "You're not yet worthy!"
                      popup(0.55, 0.95, '1f62d', y=1080)]),
    MV(8.30, 9.45, fx=[action(0.0, 1.15, '*TRIES AGAIN*')]),                           # 2 OhnePixel POV "Watch this"
    T(10.85, 11.95, fx=[meme(0.05, 1.00, POPI + 'Thor_s_Mjolnir_Strike.png', size=560)]),  # 3 "Do it." -> Mjolnir item pops up
    T(12.05, 12.55),                                                                    # 4 Huss 1
    MV(13.25, 13.80),                                                                   # 5 Huss 2
    T(15.30, 15.92, fx=[PZ(0.10), SH(0.10)]),                                           # 6 Huss 3
    MV(15.95, 16.55), T(16.65, 17.27), MV(17.27, 17.72), T(17.72, 18.10),               # 7-10 come on x4
    MV(22.60, 23.95, fx=[meme(0.20, 1.10, MEME + 'cooked_dog.png', size=600)]),                     # 11 "I can't do it"
    T(35.05, 38.40, fx=[PZ(2.59), SH(2.59), circle(2.55, 0.80, 470, 1300, 150, 175)]), # 12 "faster, harder? ... no no no almost"
    ending(38.40, 184, 618, ('1f62d', '1f64f', '1f494'), '*NOT YET WORTHY*'),   # gen-z guide: dramatic disappointment
]
SFX = [
    sfx(DING, 1, 0.50, 0.30, 1.0), sfx(POP, 1, 0.55, 0.40),
    sfx(TYPING, 2, 0.0, 0.30, 1.15),
    sfx(HIT, 4, 0.11, 0.36, 0.5), sfx(HIT, 5, 0.11, 0.40, 0.5), sfx(SHOCK, 6, 0.08, 0.30, 0.9),
    sfx(SWOOSH, 3, 0.05, 0.40), sfx(SWOOSH, 11, 0.20, 0.40),
    sfx(AKWARD, 12, 0.62, 0.34, 1.2),           # "faster, harder?" question
    sfx(DING, 12, 2.55, 0.30, 0.9),
]
finalize(globals())
