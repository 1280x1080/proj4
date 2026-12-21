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
MUSIC = None   # user 2026-12-21: no added bg music, the source already has music
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(1524.25), s1=r(1528.95), cams=[(126.250, (960, 467, 935), 0), (127.650, (914, 491, 887), 0), (128.917, (916, 467, 935), 0)]),
    dict(s0=r(1401.90), s1=r(1404.25), cams=[(3.900, (920, 488, 893), 0)]),
    dict(s0=r(1458.25), s1=r(1460.75), cams=[(60.250, (960, 470, 935), 0), (60.400, (1267, 193, 340), 0), (61.683, (913, 491, 887), 0)]),
    dict(s0=r(1496.55), s1=r(1499.60), cams=[(98.550, (915, 491, 888), 0)]),
    dict(s0=r(1500.85), s1=r(1505.60), cams=[(102.850, (920, 467, 935), 0), (103.617, (1267, 193, 340), 0), (104.450, (915, 490, 889), 0)]),
    dict(s0=r(1505.70), s1=r(1509.25), cams=[(107.700, (1001, 491, 888), 0), (109.667, (960, 467, 935), 0)]),
    dict(s0=r(1518.10), s1=r(1520.50), cams=[(120.100, (1310, 190, 340), 0), (120.400, (915, 492, 886), 0)]),
    dict(s0=r(1566.75), s1=r(1569.75), cams=[(168.750, (960, 467, 935), 0), (169.417, (914, 492, 885), 0), (171.083, (1265, 540, 345), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(1527.62), 0)),
        dict(k='cflash', t=et(r(1401.92), 1)),
        dict(k='flash', c='red', t=et(r(1498.72), 3)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(1508.00), 5), db=-11, start=True),
        dict(k='flash', c='green', t=et(r(1519.76), 6)),
        dict(k='flash', c='red', t=et(r(1568.44), 7)),
    ]
