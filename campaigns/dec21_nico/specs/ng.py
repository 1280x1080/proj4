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
    dict(s0=r(1048.40), s1=r(1049.80), cams=[(190.400, (900, 467, 935), 0)]),
    dict(s0=r(1055.30), s1=r(1058.70), cams=[(197.300, (960, 467, 935), 0), (198.067, (470, 140, 262), 0)]),
    dict(s0=r(130.20), s1=r(138.30), cams=[(2.200, (980, 512, 846), 0), (4.033, (1054, 467, 935), 0), (5.167, (960, 467, 935), 0), (6.133, (955, 670, 255), 0), (8.333, (960, 467, 935), 0)]),
    dict(s0=r(139.70), s1=r(149.55), cams=[(11.700, (1050, 501, 867), 0), (12.367, (1003, 476, 918), 0), (14.367, (960, 503, 864), 0), (15.467, (960, 467, 935), 0), (16.900, (890, 503, 863), 0), (18.033, (960, 502, 865), 0), (19.333, (952, 140, 262), 0), (20.433, (960, 467, 935), 0)]),
    dict(s0=r(151.90), s1=r(152.25), cams=[(23.900, (960, 503, 864), 0)]),
    dict(s0=r(887.65), s1=r(890.95), cams=[(29.650, (1000, 470, 935), 0), (30.983, (960, 516, 838), 0), (31.883, (960, 467, 935), 0)]),
    dict(s0=r(891.90), s1=r(894.55), cams=[(33.900, (676, 470, 935), 0), (36.133, (890, 515, 839), 0)]),
    dict(s0=r(896.55), s1=r(902.75), cams=[(38.550, (960, 467, 935), 0), (39.850, (960, 467, 935), 0), (40.850, (1000, 470, 935), 0), (41.950, (1240, 470, 935), 0), (44.017, (960, 509, 851), 0)]),
    dict(s0=r(918.00), s1=r(924.35), cams=[(60.000, (476, 138, 258), 0), (62.600, (1054, 467, 935), 0), (64.400, (1011, 467, 935), 0), (65.867, (960, 512, 845), 0)]),
    dict(s0=r(948.90), s1=r(954.10), cams=[(90.900, (960, 516, 838), 0), (91.567, (893, 513, 843), 0), (92.067, (1050, 467, 935), 0), (94.233, (1052, 513, 843), 0), (94.567, (960, 516, 837), 0)]),
    dict(s0=r(982.10), s1=r(983.15), cams=[(124.100, (834, 503, 864), 0)]),
    dict(s0=r(1039.35), s1=r(1042.35), cams=[(181.350, (957, 467, 935), 0), (182.883, (1051, 514, 842), 0), (183.917, (893, 509, 851), 0)]),
    dict(s0=r(1073.40), s1=r(1076.50), cams=[(215.400, (960, 467, 935), 0), (216.733, (960, 514, 842), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(1057.78), 1)),
        dict(k='cflash', t=et(r(130.22), 2)),
        dict(k='flash', c='green', t=et(r(138.03), 2)),
        dict(k='flash', c='red', t=et(r(146.81), 3)),
        dict(k='sfx', f='money sfx.mp3', t=et(r(152.1), 4), db=-11, start=True),
        dict(k='cflash', t=et(r(887.67), 5)),
        dict(k='flash', c='green', t=et(r(891.94), 6)),
        dict(k='flash', c='red', t=et(r(896.88), 7)),
        dict(k='sfx', f='studio-audience-awwww-sound-fx.mp3', t=et(r(922.7), 8), db=-11, start=True),
        dict(k='sfx', f='shock sfx.mp3', t=et(r(953.02), 9), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(982.72), 10)),
        dict(k='flash', c='green', t=et(r(1076.37), 12)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(1076.37), 12), db=-11, start=True),
    ]
