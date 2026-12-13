"""Jynxzi tries Battle Royale First Person (First-Person Friday) with the Post Malone skin. VOD 3:40:40-3:46:12."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jx_common import *
globals().update(BASE_JX)
NAME = 'jx4'
SRC = 'footage/jynx/v4.mp4'
SRC_STATIC = 'xs/jx4_g/00.mp4'
STEMS = [('footage/jynx/v4_stem.wav', 0.0, 332.0)]
WORDS = [('footage/jynx/v4.words.json', 0.0)]
FIX = {'KD': 'K/D', 'FPS.': 'FPS.'}
BREAK_BEFORE = ['I THOUGHT', 'IF YOU', 'OH REALLY', 'LIKE DON', 'I KIND', 'WE CAN', 'OH MY', "IT'S A"]
SP = jsplit(game=(600, 130, 1680, 850), cam=(0, 560, 600, 960))
def T(a, b, fx=None, **kw): return jseg(a, b, SP, fx, **kw)
SEGS = [
    T(2.65, 3.95, fx=[slider('JYNXZI TRIED FIRST|PERSON FORTNITE', ('1f633', '1f525'), size=58)]),   # 0 "Alright, first person time."
    T(97.25, 98.85, fx=[popup(0.15, 0.90, '1f62d', size=220, y=1500)]),                                     # 1 "Oh my god I thought that was tilted for a second"
    T(120.95, 123.45),                                                                              # 2 "first person Fortnite's good if you're a Rainbow Six Siege pro"
    T(124.70, 125.85, fx=[]),                                                               # 3 "Oh I'm a pro in Siege."
    T(126.90, 127.95),                                                                              # 4 "Oh really, you're a pro in Siege?"
    T(155.60, 159.15, fx=[action(0.80, 1.40, '*FLEXES HIS K/D*')]),                                # 5 "I have a 1.9 KD champ. Like don't play with me bro."
    T(257.85, 259.95, fx=[popup(0.30, 1.10, '1f525', size=220, y=1500)]),                                    # 6 "Yo chat I kind of like this. I kind of like this."
    T(305.60, 307.70),                                                                              # 7 "This is Fortnite. This is Fortnite. We can't die here."
    T(310.25, 312.45, fx=[]),                                              # 8 "Bro no no no bro. Oh my god." (eliminated, #17)
    T(325.55, 327.95),                                                                              # 9 "Yo I kind of like the FPS. It's a good little change of pace."
    jending(327.95, ('1f525', '1f60e'), '*CHANGE OF PACE*', cx=900, cy=520, z=1.35),
]
SFX = [
    sfx(SWOOSH, 0, 0.0, 0.34),
    sfx(POP, 1, 0.15, 0.40),
    sfx(AKWARD, 4, 0.0, 0.32, 1.0),             # question "you're a pro in Siege?"
    sfx(TYPING, 5, 0.80, 0.30, 1.4),
    sfx(DING, 6, 0.30, 0.30, 1.0),
    sfx(SHOCK, 8, 1.75, 0.28, 0.9),
]
finalize(globals())
