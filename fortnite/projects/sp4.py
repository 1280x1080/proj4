"""Speed Edit -> sp4: Caedrel's nonstop bubble callouts (shield bubble, "inside inside", "on top of the hill")."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sp_common import *
globals().update(BASE)
NAME = 'sp4'
SRC = 'footage/gaming/bubble.mp4'
SRC_STATIC = 'xs/sp4_g/00.mp4'
UNIQUE = 'bubble counter pop-ups + full-screen freeze on the actual Shield Bubble with arrow'
STEMS = [('footage/gaming/bubble_stem.wav', 0.0, 32.35)]
WORDS = [('footage/gaming/bubble.words.json', 0.0)]
MAX_WORDS = 5
BREAK_BEFORE = ['COME IN', "I'M GETTING", 'NICE,', 'I HAVE', 'INSIDE,', "HE'S INSIDE", 'COME HERE', 'ON TOP', "I'M DOWN", 'WHERE']
SP = split(game=(610, 120, 2290, 1240))


def T(a, b, fx=None, **kw): return seg(a, b, SP, fx, **kw)


def CNT(at, dur, items):
    return dict(kind='count', at=at, dur=dur, x=835, y=385, size=62, items=items)


SEGS = [
    T(7.20, 8.55, fx=[slider('HIS BUBBLE CALLOUTS|WERE UNREAL', ('1f62d', '1f480'))]),   # 0 "come in my bubble, come in my bubble"
    dict(aud=[], tail=2.00, v=[(3.40, 1780, 720, Z_FULL_GAME, None, 1780)], slowmo=45.0, nocaps=True,   # 1 freeze on the bubble
         float=False, zoom=0.04, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.14),
             arrow(0.14, 1.84, 470, 1190, -125, size=300),
             action(0.16, 1.80, '*THE BUBBLE*')]),
    T(8.70, 11.72, fx=[CNT(1.10, 1.90, [[0.0, 'BUBBLE #1', 'deagzzz_money_lime']])]),   # 2 "I'm getting shot. Come in my bubble. Nice, one more bubble"
    T(11.98, 14.25, fx=[meme(0.10, 1.10, POPI + 'Shield_Bubble_Jr_.png', size=560)]),   # 3 "Come on the loot now, we're gonna heal up" 
    T(15.00, 17.18, fx=[CNT(0.08, 2.08, [[0.00, 'INSIDE #1', 'deagzzz_pink_italic'], [0.46, 'INSIDE #2', 'deagzzz_cyan_italic'],
                                         [1.34, 'INSIDE #3', 'deagzzz_yellow_shine']])]),   # 4 "inside, inside"
    T(17.38, 19.25, fx=[meme(0.35, 1.00, MEME + 'genuinely_shocked.png', mode='boom', size=640)]),                               # 5 "I'm down the hill" x3
    T(24.50, 25.95),                                                                    # 6 "Are you alive? Where, where?"
    T(26.15, 27.30, fx=[CNT(0.09, 1.04, [[0.0, 'ON TOP #1', 'deagzzz_money_lime']])]),  # 7 "on top, on top"
    T(29.08, 30.98, fx=[CNT(0.08, 1.90, [[0.0, 'ON TOP #2', 'deagzzz_yellow_shine']]), PZ(0.6)]),  # 8 "on top of the hill" x2
    ending(31.12, 152, 615, ('1f62d', '1f480'), '*BUBBLE MASTER*', wash='#24ff18'),   # gen-z guide: funny / unbelievable
]
SFX = [
    sfx(FLASH, 1, 0.0, 0.26, 0.5), sfx(SWOOSH, 1, 0.14, 0.38), sfx(TYPING, 1, 0.16, 0.28, 1.6),
    sfx(POP, 2, 1.10, 0.40),
    sfx(POP, 4, 0.08, 0.36), sfx(POP, 4, 0.54, 0.36), sfx(POP, 4, 1.42, 0.38),
    sfx(SWOOSH, 3, 0.10, 0.38), sfx(SHOCK, 5, 0.35, 0.34),
    sfx(AKWARD, 6, 0.0, 0.32, 1.2),          # "are you alive? where?"
    sfx(POP, 7, 0.09, 0.38),
    sfx(MONEY, 8, 0.08, 0.28, 1.2),
]
finalize(globals())
