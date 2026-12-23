"""BYB: Grant gifts Trevor a signed ticket from his own national championship game... signed by Trevor. Then the 1/1 price talk."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bz5'
SRC = 'footage/byb/ticket.mp4'
SRC_STATIC = 'xs/bz5_g/00.mp4'
STEMS = [('footage/byb/ticket_stem.wav', 0.0, 83.1)]
WORDS = [('footage/byb/ticket.words.json', 0.0)]
FIX = {'2 ,000': '2,000'}
BREAK_BEFORE = ['FROM YOUR', 'WITH YOUR', 'THAT\'S LIKE', 'I\'M LIKE', 'THAT\'S ONE', 'COMPARED']
TR = (965, 500); L = (440, 560)
SEGS = [
    F(9.82, 11.62, [(*L, 1.0, None)], fx=[slider("HE GAVE TREVOR|THE WEIRDEST GIFT EVER", ('1f633', '1f480'), size=54)]),   # 0 "So look I actually brought you a gift"
    F(13.94, 17.32, [(*L, 1.0, 1.4), (*TR, 1.1, None)]),                                                                      # 1 "It's kind of weird cuz it's you ... gifting you with you just to say it"
    F(21.62, 29.30, [(*L, 0.95, 2.6), (*TR, 1.15, 2.4), (*L, 1.0, None)], fx=[img(5.7, 1.4, 'card1', size=360, y=1380)]),   # 2 "this is a signed ticket From your national championship game ... into Clemson."
    F(29.48, 31.98, [(*TR, 0.85, None)], zoom=0.22, fx=intro(0.05, 2.4)),                                                     # 3 "That's sweet. So what is this for me?"
    F(37.38, 42.12, [(*L, 1.0, 2.6), (990, 540, 0.75, None)], fx=[img(3.2, 1.3, 'laugh', size=300, y=1400)]),               # 4 "cuz like I thought gifting yourself. That's like me giving someone my own ... that's kind of weird."
    F(45.72, 50.10, [(*TR, 1.05, None)], fx=[img(2.7, 1.3, 'skull', size=260, y=1400)]),                                     # 5 "I've signed a ton of these for people ... I don't think I have"
    F(72.50, 78.85, [(*L, 1.0, 3.3), (*TR, 1.15, None)]),                                                                    # 6 "That's a 1/1 NFL. That's one of one Clemson. That's probably like 2,000 bucks compared to potentially"
    F(79.62, 80.62, [(*L, 1.05, None)], fx=[SH(0.05), img(0.05, 0.95, 'card1', size=330, y=1380)]),                          # 7 "500 to a million"
    bend(80.62, ('1f4b0', '1f480'), '*GIFTED HIS OWN AUTO*', cx=965, cy=470),
]
SFX = [sfx(B_SWOOSH, 0, 0.0, 0.32), sfx(B_AWK, 1, 0.0, 0.40), sfx(B_POP, 2, 5.7, 0.38)] + intro_sfx(3, 0.05) + [
    sfx(B_AWK, 3, 0.95, 0.42), sfx(B_HUH, 4, 3.0, 0.40), sfx(B_POP, 4, 3.2, 0.34), sfx(B_FAHH, 5, 2.6, 0.36),
    sfx(B_MONEY, 6, 4.1, 0.36), sfx(B_SHOCK, 7, 0.05, 0.42),
]
finalize(globals())
