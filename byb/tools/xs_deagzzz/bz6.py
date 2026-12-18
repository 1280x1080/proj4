"""BYB: Grant pitches the T-Law packs: every card in the pack is Trevor Lawrence. Trevor: like every card?"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz6'
SRC = 'footage/byb/packs.mp4'
SRC_STATIC = 'xs/bz6_g/00.mp4'
STEMS = [('footage/byb/packs_stem.wav', 0.0, 29.2)]
WORDS = [('footage/byb/packs.words.json', 0.0)]
FIX = {'T -LAW': 'T-LAW', 'BACKYARDPACKS .COM': 'BACKYARDPACKS.COM'}
BREAK_BEFORE = ['WHERE YOU', 'SO YOU', 'SO EVERY', 'WOULD BE YOU']
TR = (960, 500); L = (430, 560)
SEGS = [
    F(2.62, 7.95, [(*TR, 0.85, 2.7), (*L, 1.0, None)], zoom=0.22, fx=[slider("THIS PACK HAS ONLY|ONE PLAYER IN IT", ('1f440', '1f62d'), size=56)] + intro(0.15, 2.45)),  # 0 "we have a digital repacks called backyardpacks.com where you can just rip these, essentially,"
    F(8.34, 10.95, [(*L, 1.0, None)]),                                                                                         # 1 "but get them shipped to your house. So you don't have to rip the wax box."
    F(15.56, 17.08, [(*L, 1.05, None)]),                                                                                       # 2 "I think the T-law pack should be live."
    F(17.32, 22.10, [(*L, 1.0, 2.5), (*TR, 1.1, None)], fx=[img(3.4, 1.4, 'card1', size=360, y=1380)]),                     # 3 "We made like T-law packs. So every pack you open would be a Trevor Lawrence. Would be you."
    F(22.62, 24.98, [(*TR, 1.15, None)], fx=[img(1.0, 1.3, 'think', size=280, y=1400)]),                                     # 4 "It's kind of weird. Like every card? Like every card?"
    F(25.44, 27.20, [(*L, 1.05, None)]),                                                                                       # 5 "Every card would be a sports card."
    F(28.10, 29.22, [(960, 540, 0.75, None)], fx=[SH(0.05)]),                                                                  # 6 "So we were ripping it with him."
    bend(28.95, ('1f92f', '1f480'), '*EVERY CARD IS TREVOR*', cx=960, cy=470),
]
SFX = intro_sfx(0, 0.15) + [sfx(B_SWOOSH, 0, 0.0, 0.30), sfx(B_DING, 2, 0.3, 0.32), sfx(B_POP, 3, 3.4, 0.38),
    sfx(B_AWK, 4, 0.62, 0.42), sfx(B_HUH, 4, 1.6, 0.38), sfx(B_WOW, 6, 0.05, 0.34),
]
finalize(globals())
byb_music(globals(), 'wtf.mp3', 0.0)
