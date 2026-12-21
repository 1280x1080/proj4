S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/nj.mkv'; WORDS = S + '/nico/clips/nj.json'
O = 1398.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He brought his *DEAD* *DOG*', 'to a vegan cooking class {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -13)
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(1524.30), s1=r(1528.25), cams=[(0, C(960), 0)]),
    dict(s0=r(1401.95), s1=r(1405.75), cams=[(0, C(960), 0)]),
    dict(s0=r(1409.85), s1=r(1411.30), cams=[(0, C(960), 0)]),
    dict(s0=r(1450.10), s1=r(1454.15), cams=[(0, C(960), 0)]),
    dict(s0=r(1456.80), s1=r(1460.60), cams=[(0, C(960), 0)]),
    dict(s0=r(1463.00), s1=r(1464.30), cams=[(0, C(960), 0)]),
    dict(s0=r(1468.55), s1=r(1469.95), cams=[(0, C(960), 0)]),
    dict(s0=r(1488.85), s1=r(1489.45), cams=[(0, C(960), 0)]),
    dict(s0=r(1495.55), s1=r(1499.45), cams=[(0, C(960), 0)]),
    dict(s0=r(1500.90), s1=r(1505.20), cams=[(0, C(960), 0)]),
    dict(s0=r(1505.75), s1=r(1508.50), cams=[(0, C(960), 0)]),
    dict(s0=r(1513.80), s1=r(1517.80), cams=[(0, C(960), 0)]),
    dict(s0=r(1566.80), s1=r(1568.60), cams=[(0, C(960), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(1527.62), 0)),
        dict(k='cflash', t=et(r(1401.97), 1)),
        dict(k='sfx', f='shock sfx.mp3', t=et(r(1405.32), 1), db=-11, start=True),
        dict(k='flash', c='green', t=et(r(1453.68), 3)),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(1469.58), 6), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(1498.72), 8)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(1498.72), 8), db=-11, start=True),
        dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(r(1507.68), 10), db=-11, start=True),
        dict(k='flash', c='green', t=et(r(1515.72), 11)),
        dict(k='flash', c='red', t=et(r(1568.44), 12)),
        dict(k='sfx', f='bell-miss.mp3', t=et(r(1568.44), 12), db=-11, start=True),
    ]
