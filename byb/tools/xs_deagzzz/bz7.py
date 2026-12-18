"""BYB: away games sound like home games for the other team... so 'Traveling Trevor' vs 'Rogers Realm' - Grant wants to box him."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz7'
SRC = 'footage/byb/rogers.mp4'
SRC_STATIC = 'xs/bz7_g/00.mp4'
STEMS = [('footage/byb/rogers_stem.wav', 0.0, 26.6)]
WORDS = [('footage/byb/rogers.words.json', 0.0)]
FIX = {'TRAVELING,': 'TRAVELING'}
BREAK_BEFORE = ['YOU HEAR', 'IT SOUNDED', 'COULD BE', 'WE SHOULD', 'I SHOULD', 'WE NEED']
TR = (980, 500); L = (430, 560)
SEGS = [
    F(0.00, 3.75, [(*L, 1.0, None)], fx=[slider("TREVOR FANS VS|ROGERS REALM", ('1f5e3-fe0f', '1f525'), size=58)]),         # 0 "The other team's cheering more than the Jags you hear the Eagles game."
    F(3.78, 4.75, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.0, 2.3)),                                                    # 1 "Yeah, it was insane"
    F(5.40, 9.30, [(*TR, 0.85, 1.4), (*L, 1.0, None)]),                                                                     # 2 "You know, that was not a home game. It sounded like we were in Philly."
    F(9.70, 12.78, [(*L, 1.05, None)], fx=[img(2.0, 1.0, 'think', size=260, y=1400)]),                                     # 3 "Listen, that Steelers game could be a little Rogers realm of traveling Trevor."
    F(12.82, 13.52, [(*TR, 1.1, None)]),                                                                                     # 4 "Oh, my god."
    F(13.58, 16.80, [(*L, 1.0, 1.4), (960, 540, 0.75, None)], fx=[SH(1.95)]),                                              # 5 "Oh, no, we should box him. I should take them out"
    F(17.24, 20.36, [(960, 520, 0.75, None)], fx=[img(1.8, 1.3, 'laugh', size=300, y=1400)]),                              # 6 "Traveling Trevor Rogers realm. We need to make that happen."
    bend(20.36, ('1f525', '1f480'), '*BOXING MATCH INCOMING*', cx=980, cy=470),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.32)] + intro_sfx(1, 0.0) + [sfx(B_HUH, 3, 2.0, 0.36), sfx(B_SHOCK, 4, 0.0, 0.40),
    sfx(B_HIT, 5, 1.95, 0.42), sfx(B_FAHH, 6, 1.8, 0.34),
]
finalize(globals())
byb_music(globals(), 'empire.mp3', 0.0)
