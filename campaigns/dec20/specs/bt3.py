S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bt3.mkv'; WORDS = S + '/camp10/clips/bt3.json'
O = 140.0
def r(t): return round(t - O, 3)
CAP_Y = 960
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 62
TITLE = ['She had the *SALT* bomb and', 'got ZERO votes {1f62d}{1f64f}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
WORDFIX = {r(334.33): 'Chetna', r(334.57): None, r(334.75): None, r(232.47): 'focaccia?', r(353.51): None}
SEED = 303; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('joyful - chess (slowed).mp3', 0.0, -13)
def C(cx, h=1080, cy=540): return (cx, cy, h)
SEGS = [
    dict(s0=r(168.00), s1=r(174.30), cams=[(0, C(960), 0)]),
    dict(s0=r(145.62), s1=r(151.95), cams=[(0, C(960), 0)]),
    dict(s0=r(230.85), s1=r(234.85), cams=[(0, C(960), 0)]),
    dict(s0=r(327.30), s1=r(331.90), cams=[(0, C(960), 0)]),
    dict(s0=r(333.80), s1=r(335.70), cams=[(0, C(960), 0)]),
    dict(s0=r(341.55), s1=r(346.40), cams=[(0, C(960), 0)]),
    dict(s0=r(350.90), s1=r(356.20), cams=[(0, C(960), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(147.56), 1)),
        dict(k='cflash', t=et(r(230.85), 2)),
        dict(k='sfx', f='akward sfx.mp3', t=et(r(333.90), 4), db=-9, start=True),
        dict(k='cflash', t=et(r(350.90), 6)),
        dict(k='flash', c='green', t=et(r(352.10), 6)),
    ]
