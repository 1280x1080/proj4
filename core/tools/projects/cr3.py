"""Jason finally gets Thor's hammer, flies over the map with lightning: 'I got the hammer... I'm bloodthirsty'. VOD ~2:37:48-2:38:45."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cr_common import *
globals().update(BASE_JX)
NAME = 'cr3'
SRC = 'footage/core/c3.mp4'
SRC_STATIC = 'xs/cr3_g/00.mp4'
STEMS = [('footage/core/c3_stem.wav', 0.0, 57.0)]
WORDS = [('footage/core/c3.words.json', 0.0)]
FIX = {'DO HERE\'S A SHOTGUN.': "HERE'S A SHOTGUN.", "I'M HERE'S A HAMMER.": "HERE'S A HAMMER.", 'DO HERE\'S': "HERE'S", "IT'S OVER FOR THIS": "IT'S OVER FOR THIS SERVER", 'YOU WAIT.': ''}
BREAK_BEFORE = ["HERE'S A HAMMER", 'RIGHT IN', 'I GOT', "IT'S OVER", "I'M BLOOD"]
SP = crsplit()
def T(a, b, fx=None, sp=None, **kw): return jseg(a, b, sp or SP, fx, **kw)
SEGS = [
    T(9.62, 11.80, fx=[slider('JASON FINALLY GOT|THORS HAMMER', ('1f525', '1f633'), size=58)]),   # "Here's a shotgun... here's a hammer. Here's a hammer."
    T(14.60, 18.90, fx=[popup(3.00, 0.90, '1f525', size=220, y=1500)]),                         # takes off with the hammer: "Oh, right in my hands, yeah, that's right"
    T(25.62, 27.74, nocaps=True, fx=[action(0.0, 2.10, '*FLYING WITH THE HAMMER*', size=48)]), # "I got the hammer, it's over for this..."
    T(28.72, 29.90, nocaps=True, fx=[action(0.0, 1.20, '*LIGHTNING STRIKE*', size=52)]),       # the hammer's lightning slam
    T(30.16, 31.16),                                                                            # "I'm bloodthirsty"
    T(32.64, 33.70, fx=[popup(0.30, 0.80, '1f525', size=220, y=1500)]),                         # "I'm bloodthirsty"
    jending(33.70, ('1f525', '1f480'), '*BLOODTHIRSTY*', cx=1650, cy=610),
]
SFX = [sfx(SWOOSH, 0, 0.0, 0.34), sfx(TYPING, 2, 0.0, 0.30, 1.2), sfx(TYPING, 3, 0.0, 0.30, 1.0), sfx(POP, 5, 0.30, 0.40), sfx(POP, 1, 3.00, 0.40)]
finalize(globals())
