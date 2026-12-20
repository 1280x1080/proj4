S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bt3.mkv'; WORDS = S + '/camp10/clips/bt3.json'
O = 140.0
def r(t): return round(t - O, 3)
CAP_Y = 960
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 62
TITLE = ['She had the *SALT* bomb and', 'got ZERO votes {1f62d}{1f64f}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
WORDFIX = {r(334.33): 'Chetna', r(334.57): None, r(334.75): None, r(232.47): 'focaccia?', r(353.51): None}
SEED = 403; SPD, PITCH = 1.05, 1.07; SWOOSH = True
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
# color-flash-sfx skill test (2026-12-20): flashes on keywords ~1 per 5 s, camera flash on scene jumps, SFX-only hits between
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='green', t=et(29.396, 0)),
        dict(k='flash', c='red', t=et(7.594, 1)),
        dict(k='cflash', t=et(90.852, 2)),
        dict(k='sfx', f='correct sfx.mp3', t=et(94.747, 2), db=-12, start=True),
        dict(k='flash', c='red', t=et(195.166, 4)),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(201.552, 5), db=-12, start=True),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(203.967, 5), db=-12, start=True),
        dict(k='cflash', t=et(210.903, 6)),
        dict(k='flash', c='green', t=et(213.906, 6)),
        dict(k='sfx', f='vine-boom.mp3', t=et(215.733, 6), db=-10, start=True),
    ]
