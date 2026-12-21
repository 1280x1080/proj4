S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bk.mkv'; WORDS = S + '/nico/clips/bk.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro said where he was *REALLY*', 'calling in ^FROM {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(25.75), s1=r(27.45), cams=[(25.750, (733, 288, 256), 0), (26.550, (968, 440, 860), 0)]),
    dict(s0=r(4.15), s1=r(8.70), cams=[(4.150, (960, 220, 300), 0), (4.417, (960, 440, 860), 0), (5.050, (960, 440, 860), 0), (5.683, (960, 440, 860), 0), (6.850, (960, 440, 860), 0), (7.250, (960, 440, 860), 0), (7.983, (960, 440, 860), 0), (8.650, (988, 440, 860), 0)]),
    dict(s0=r(10.55), s1=r(11.95), cams=[(10.550, (733, 285, 250), 0), (10.950, (960, 440, 860), 0), (11.450, (960, 440, 860), 0)]),
    dict(s0=r(25.75), s1=r(27.45), cams=[(25.750, (733, 288, 256), 0), (26.550, (968, 440, 860), 0)]),
    dict(s0=r(29.15), s1=r(35.95), cams=[(29.150, (960, 440, 860), 0), (30.483, (960, 440, 860), 0), (31.117, (960, 440, 860), 0), (31.717, (722, 270, 256), 0), (33.583, (735, 282, 245), 0), (34.217, (960, 440, 860), 0), (35.217, (960, 440, 860), 0)]),
    dict(s0=r(40.25), s1=r(44.25), cams=[(40.250, (960, 440, 860), 0), (41.450, (960, 440, 860), 0), (42.917, (960, 440, 860), 0), (43.483, (960, 440, 860), 0)]),
    dict(s0=r(44.28), s1=r(47.30), cams=[(44.280, (960, 440, 860), 0), (44.813, (1000, 440, 860), 0), (45.813, (968, 440, 860), 0), (46.413, (960, 440, 860), 0)]),
    dict(s0=r(49.30), s1=r(51.95), cams=[(49.300, (960, 440, 860), 0), (50.700, (707, 268, 256), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(r(4.17), 1)),
        dict(k='flash', c='red', t=et(r(8.02), 1)),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(11.51), 2), sfx='shock sfx.mp3'),
        dict(k='flash', c='red', t=et(r(32.86), 4)),
        dict(k='flash', c='red', t=et(r(43.38), 5)),
        dict(k='flash', c='green', t=et(r(46.96), 6)),
        dict(k='ipop', img='absolute cinema.jpeg', t=et(r(50.95), 7), sfx='vine-boom.mp3'),
    ]
