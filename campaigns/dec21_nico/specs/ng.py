S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/ng.mkv'; WORDS = S + '/nico/clips/ng.json'
MAP = [[128, 155, 0.0], [885, 1080, 27.0]]   # source windows packed back to back in ng.mkv
def r(t):
    for a, b, o in MAP:
        if a <= t <= b: return round(t - a + o, 3)
    raise ValueError(t)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He won *$10K* and refused', 'to split it with them {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # user 2026-12-21: no added bg music, the source already has music
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(1048.35), s1=r(1050.35), cams=[(190.350, (900, 467, 935), 0)]),
    dict(s0=r(129.90), s1=r(131.60), cams=[(1.900, (980, 512, 846), 0)]),
    dict(s0=r(136.25), s1=r(138.70), cams=[(8.250, (960, 467, 935), 0)]),
    dict(s0=r(144.00), s1=r(147.15), cams=[(16.000, (960, 467, 935), 0), (16.900, (890, 503, 863), 0), (18.033, (960, 502, 865), 0)]),
    dict(s0=r(151.85), s1=r(152.50), cams=[(23.850, (960, 503, 864), 0)]),
    dict(s0=r(891.85), s1=r(892.40), cams=[(33.850, (676, 470, 935), 0)]),
    dict(s0=r(896.50), s1=r(899.30), cams=[(38.500, (960, 467, 935), 0), (39.833, (960, 467, 935), 0), (40.833, (1000, 470, 935), 0)]),
    dict(s0=r(917.95), s1=r(920.95), cams=[(59.950, (476, 138, 258), 0), (62.617, (1054, 467, 935), 0)]),
    dict(s0=r(952.45), s1=r(954.50), cams=[(94.450, (960, 516, 837), 0)]),
    dict(s0=r(982.05), s1=r(983.65), cams=[(124.050, (834, 503, 864), 0), (125.650, (692, 467, 935), 0)]),
    dict(s0=r(1039.35), s1=r(1040.75), cams=[(181.350, (957, 467, 935), 0)]),
    dict(s0=r(1055.30), s1=r(1058.15), cams=[(197.300, (960, 467, 935), 0), (198.067, (470, 140, 262), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(1049.70), 0)),
        dict(k='cflash', t=et(r(129.92), 1)),
        dict(k='flash', c='green', t=et(r(146.81), 3)),
        dict(k='sfx', f='money sfx.mp3', t=et(r(152.10), 4), db=-12, start=True),
        dict(k='cflash', t=et(r(891.87), 5)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(953.40), 8), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(982.72), 9)),
        dict(k='flash', c='green', t=et(r(1039.62), 10)),
        dict(k='sfx', f='bell-miss.mp3', t=et(r(1057.20), 11), db=-11, start=True),
    ]
