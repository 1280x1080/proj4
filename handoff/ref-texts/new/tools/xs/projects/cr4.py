"""Laser eyes chaos: 'I'm about to laser him to death' -> 'You lasered my builds!'. VOD ~3:22:43-3:24:08."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cr_common import *
globals().update(BASE_JX)
NAME = 'cr4'
SRC = 'footage/core/c4.mp4'
SRC_STATIC = 'xs/cr4_g/00.mp4'
STEMS = [('footage/core/c4_stem.wav', 0.0, 85.0)]
WORDS = [('footage/core/c4.words.json', 0.0)]
FIX = {'BUILDS!': 'BUILDS!', 'SUKI': 'SILKY'}
BREAK_BEFORE = ['SHOOT YOU', "I'M ABOUT", 'HOLD ON', 'I GOT', "YOU'RE", 'YOU LASERED', 'YOU ACTUALLY', 'WHAT JUST']
SP = crsplit()
def T(a, b, fx=None, sp=None, **kw): return jseg(a, b, sp or SP, fx, **kw)
SEGS = [
    T(10.36, 12.40, fx=[slider('THEY GOT LASER EYES|IN THE NEW CHAPTER', ('1f440', '1f525'), size=58)]),  # "You shoot the lasers behind you, shoot you forward"
    T(21.30, 22.40),                                                                                     # "I'm about to laser him to death"
    T(33.94, 35.70, fx=[popup(0.80, 0.90, '1f633', size=220, y=1500)]),                                 # "I lasered him. Oh my god."
    T(50.66, 51.98, nocaps=True, fx=[action(0.0, 1.30, '*LASER EYES*', size=58)]),                     # "Don't worry, I got laser eyes, I got laser eyes"
    T(54.20, 55.40),                                                                                     # "You're lasering me"
    T(59.44, 61.16, fx=[popup(0.40, 0.90, '1f631', size=220, y=1500)]),                                 # "Oh my god, you lasered my builds!"
    T(64.58, 65.60),                                                                                     # "you actually lasered my builds"
    T(73.78, 74.60),                                                                                     # "What just happened to my team?"
    jending(74.60, ('1f62d', '1f480'), '*LASERED MY BUILDS*', cx=1650, cy=610),
]
SFX = [sfx(SWOOSH, 0, 0.0, 0.34), sfx(POP, 2, 0.80, 0.40), sfx(TYPING, 3, 0.0, 0.30, 1.2), sfx(POP, 5, 0.40, 0.40)]
finalize(globals())
