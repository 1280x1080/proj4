S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/btb.mkv'; WORDS = S + '/camp10/clips/btb.json'
O = 1020.0
def r(t): return round(t - O, 3)
CAP_Y = 960
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 60
TITLE = ['She ate a ~600,000 scoville cake', 'and didn\'t even ^SWEAT {1f975}{1f62d}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
WORDFIX = {r(1276.05): 'calm', r(1276.35): 'collected.', r(1029.36): '600,000', r(1029.68): None}
SEED = 202; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -13)
def C(cx, h=1080, cy=540): return (cx, cy, h)
SEGS = [
    dict(s0=r(1029.02), s1=r(1031.60), cams=[(0, C(900), 0)]),
    dict(s0=r(1270.93), s1=r(1276.82), cams=[(0, C(960, 880, 640), 0)]),
    dict(s0=r(1286.69), s1=r(1291.28), cams=[(0, C(900), 0)]),
    dict(s0=r(1296.73), s1=r(1299.12), cams=[(0, C(960), 0)]),
    dict(s0=r(1304.13), s1=r(1304.92), cams=[(0, C(960, 900, 450), 0)]),
    dict(s0=r(1341.35), s1=r(1348.78), cams=[(0, C(1000), 0)]),
    dict(s0=r(1354.99), s1=r(1356.72), cams=[(0, C(840, 900, 630), 0)]),
    dict(s0=r(1360.10), s1=r(1361.85), cams=[(0, C(900), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(1029.45), 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(r(1304.20), 4), db=-9, start=True),
        dict(k='cflash', t=et(r(1341.35), 5)),
        dict(k='flash', c='green', t=et(r(1346.90), 5)),
    ]
