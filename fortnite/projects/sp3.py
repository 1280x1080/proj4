"""Speed Edit -> sp3: OhnePixel x Caedrel grenade -> cannon -> last enemy on top -> team wiped ("casual teamwork").
Hook = open question (where is the last guy?), answered by the team wipe."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sp_common import *
globals().update(BASE)
NAME = 'sp3'
SRC = 'footage/gaming/granade.mp4'
SRC_STATIC = 'xs/sp3_g/00.mp4'
UNIQUE = 'typed *FIRES HIMSELF UP* on the cannon, tracked red ring on the last guy on top, *INSTANT REPLAY* of the wipe'
STEMS = [('footage/gaming/granade_stem.wav', 0.0, 49.1)]
WORDS = [('footage/gaming/granade_v2.words.json', 0.0)]
BREAK_BEFORE = ['WHAT DO', 'WE HAVE', "WE'RE GONNA", 'FINE', 'WHAT THE', 'HIS TEAMMATE', 'MAYBE', 'TEAMWORK', 'HEAL', 'YOU HAVE', "I'M", 'I HAVE', 'BUT', 'HIS', 'WE ONLY', 'HERE', 'NICE', 'TEAMWORK', 'WE NEED', 'I CAN']
SP = split()
FIX = {'THIRTY NINE CASUAL TEAMWORK': 'NICE CAEDREL! TEAMWORK!', 'NINE.': 'FINE.', 'THEY COME DOWN.': 'CALM DOWN.', 'ON SHOT. HE IS! ONE': 'ON TOP. HERE HE IS!',
       "HE'LL HE'LL WE NEED HE'LL WE NEED I'LL": 'HEAL HEAL WE NEED HEALS WE NEED HEALS'}
OKEYS = [[0.0, 96.9, 1265.1], [0.017, 86.2, 1256.8], [0.033, 75.4, 1247.9], [0.05, 64.7, 1232.4], [0.067, 52.7, 1205.6], [0.083, 42.6, 1178.8], [0.1, 30.0, 1146.7], [0.117, 16.3, 1126.4], [0.133, 12.0, 1124.6], [0.15, 15.6, 1126.4], [0.167, 36.9, 1135.3], [0.183, 80.4, 1150.7], [0.2, 171.4, 1180.5], [0.217, 226.2, 1200.1], [0.233, 332.7, 1246.6], [0.25, 401.8, 1287.1], [0.267, 450.7, 1325.2], [0.283, 475.1, 1358.0], [0.3, 475.1, 1384.8], [0.317, 460.2, 1406.2], [0.333, 454.8, 1415.2], [0.35, 456.6, 1422.3], [0.367, 465.5, 1427.7], [0.383, 479.8, 1430.1], [0.4, 495.3, 1430.7], [0.417, 503.0, 1428.3], [0.433, 503.0, 1428.3], [0.45, 510.2, 1418.8], [0.467, 513.8, 1411.7], [0.483, 517.3, 1406.3], [0.5, 518.5, 1392.6], [0.517, 510.2, 1376.5], [0.533, 485.1, 1356.2], [0.55, 429.1, 1335.9]]


def T(a, b, fx=None, **kw): return seg(a, b, SP, fx, **kw)


SEGS = [
    T(0.80, 4.55, fx=[slider('THE LAST TEAM THOUGHT THEY WERE SAFE', '1f440.png', size=50)]),   # 0 "what do we do? You have a grenade? I'm gonna fire us up"
    T(6.30, 8.70),                                                                    # 1 "We can't go up there"
    T(9.10, 16.90, fx=[popup(1.30, 0.80, '1f633.png')]),                              # 2 launch -> knock "Nice, he's dead"
    T(23.50, 24.35),                                                                  # 3 "Where's the other guy?"
    T(25.55, 26.65),                                                                  # 4 "We only killed one, right?"
    T(31.90, 32.85),                                                                  # 5 "Let's find the other guy, bro."
    T(34.10, 38.05, fx=[action(0.0, 1.00, '*FIRES HIMSELF UP*'),                      # 6 "Maybe he's still on top" -> cannon -> "here he is"
                        dict(kind='circle', at=1.067, dur=0.61, okeys=OKEYS, rx=70, ry=90, color='#ff1f1f')]),
    T(38.05, 39.90, fx=[PZ(0.30), dict(kind='wash', at=0.30, dur=0.50, color='#24ff18', intensity=0.70)]),   # 7 wipe "Nice! Teamwork!"
    dict(aud=[], tail=2.00, v=[(37.70, 1280, 720, Z_FULL_GAME, None)], slowmo=2.0, split=SP, float=False, zoom=0.0,
         nocaps=True, fx=[action(0.0, 2.00, '*INSTANT REPLAY*')]),                   # 8 replay, half speed
    T(40.95, 44.45, fx=[popup(0.40, 0.90, '1f923.png')]),                             # 9 "Heal heal heal! We need heals!"
    ending(44.45, 252, 626, '1f480.png', '*TEAMWORK*', wash='#24ff18'),
]
SFX = [
    sfx(AKWARD, 0, 0.70, 0.30, 1.0),          # "you have a grenade?"
    sfx(TWITCH, 2, 1.30, 0.34),
    sfx(AKWARD, 3, 0.0, 0.32, 0.85),          # "where's the other guy?"
    sfx(AKWARD, 4, 0.0, 0.28, 1.0),           # "we only killed one, right?"
    sfx(TYPING, 6, 0.0, 0.30, 1.0),
    sfx(DING, 6, 1.067, 0.32, 1.0),
    sfx(CORRECT, 7, 0.30, 0.34),
    sfx(TYPING, 8, 0.0, 0.26, 1.2), sfx(RISER, 8, 0.2, 0.22, 1.8),
    sfx(POP, 9, 0.40, 0.40),
]
finalize(globals())
