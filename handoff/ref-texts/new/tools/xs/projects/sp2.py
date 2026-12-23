"""Speed Edit -> sp2: Caedrel's first look at the new Chapter's Infinite weapons (infinity tower -> Infinite Last Gasp Pistol)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sp_common import *
globals().update(BASE)
NAME = 'sp2'
SRC = 'footage/gaming/pistol.mp4'
SRC_STATIC = 'xs/sp2_g/00.mp4'
UNIQUE = 'idle loading circle on "Infinity?" then red circle + arrow on the Infinite pistol'
STEMS = [('footage/gaming/pistol_stem.wav', 0.0, 33.0)]
WORDS = [('footage/gaming/pistol_hand.words.json', 0.0)]
BREAK_BEFORE = ['BANG', 'OH MY', 'WE NEED', 'HEY', 'CLIP', "THAT'S", 'WAIT', 'GOLD', "I'VE", 'POWERFUL', 'CAN I', 'USE']
SP = split(cam=(2, 416, 600, 815))


def T(a, b, fx=None, **kw): return seg(a, b, SP, fx, **kw)


SEGS = [
    T(0.00, 2.45, fx=[slider('THE NEW CHAPTER HAS INFINITE WEAPONS', '1f480.png', size=46),
                      PZ(0.78), SH(0.78)]),                                              # 0 "Stomp the ground! BANG! Ooh my god!"
    T(3.10, 4.55, fx=[popup(0.30, 0.90, '1f633.png')]),                                 # 1 "Oh my god! We need to use that!"
    T(7.25, 8.50, fx=[action(0.0, 1.25, '*CLIP THAT*')]),                               # 2 "Hey Twitch! Clip that!"
    T(9.40, 10.40),                                                                     # 3 "That's a feature now, no?"
    T(11.55, 12.95, fx=[PZ(0.95)]),                                                     # 4 "Wait, I'm in the infinity tower!"
    T(15.60, 19.00, fx=[popup(1.25, 0.85, '1f440.png')]),                               # 5 "Gold gold gold! Oh my god! Wait, purple? I've never seen that!"
    T(19.70, 20.55, zoom=0.06, fx=[dict(kind='loading', at=0.05, dur=0.80, y=1250, size=150)]),  # 6 idle "Infinity?"
    T(21.95, 22.85, fx=[circle(0.0, 0.85, 360, 1335, 120, 80), arrow(0.05, 0.80, 560, 1180, 150),
                       PZ(0.05)]),                                                      # 7 "Powerful revolver!"
    T(23.20, 24.90),                                                                    # 8 "Oh my god! Can I have it?"
    T(26.05, 27.20, fx=[popup(0.25, 0.90, '1f923.png')]),                               # 9 "Yeah yeah yeah... use it!"
    ending(27.20, 250, 615, 'exploding-head_1f92f.png', '*INFINITE PISTOL*', wash='#24ff18'),
]
SFX = [
    sfx(SHOCK, 0, 0.76, 0.30, 0.9),
    sfx(POP, 1, 0.30, 0.42),
    sfx(TYPING, 2, 0.0, 0.30, 1.25),
    sfx(AKWARD, 3, 0.0, 0.32, 1.2),                  # question
    sfx(SWOOSH, 4, 0.90, 0.40),
    sfx(AKWARD, 5, 2.00, 0.30, 1.0),                 # "wait, purple?"
    sfx(TWITCH, 5, 1.25, 0.36),
    sfx(LOADING, 6, 0.0, 0.30, 0.85), sfx(SUSPENSE, 6, 0.0, 0.24, 0.85),
    sfx(DING, 7, 0.0, 0.32, 1.0), sfx(SWOOSH, 7, 0.05, 0.36),
    sfx(AKWARD, 8, 1.20, 0.30, 0.9),                 # "can I have it?"
    sfx(MONEY, 9, 0.25, 0.30, 0.9),
]
finalize(globals())
