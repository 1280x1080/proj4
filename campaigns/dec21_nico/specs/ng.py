S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/ng.mkv'; WORDS = S + '/nico/clips/ng.json'
O = 125.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He won *$10K* and refused', 'to split it with them {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('Let Me Know Meme - Best Part Looped (Slowed).mp3', 0.0, -13)
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(1048.40), s1=r(1049.80), cams=[(0, C(960), 0)]),
    dict(s0=r(1055.30), s1=r(1058.70), cams=[(0, C(960), 0)]),
    dict(s0=r(130.20), s1=r(138.30), cams=[(0, C(960), 0)]),
    dict(s0=r(139.70), s1=r(147.20), cams=[(0, C(960), 0)]),
    dict(s0=r(151.90), s1=r(152.25), cams=[(0, C(960), 0)]),
    dict(s0=r(887.65), s1=r(890.95), cams=[(0, C(960), 0)]),
    dict(s0=r(891.90), s1=r(894.55), cams=[(0, C(960), 0)]),
    dict(s0=r(896.55), s1=r(901.60), cams=[(0, C(960), 0)]),
    dict(s0=r(918.00), s1=r(924.35), cams=[(0, C(960), 0)]),
    dict(s0=r(948.90), s1=r(954.10), cams=[(0, C(960), 0)]),
    dict(s0=r(982.10), s1=r(983.15), cams=[(0, C(960), 0)]),
    dict(s0=r(1039.35), s1=r(1042.35), cams=[(0, C(960), 0)]),
    dict(s0=r(1073.40), s1=r(1076.50), cams=[(0, C(960), 0)]),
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
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(1041.86), 11), db=-11, start=True),
        dict(k='flash', c='green', t=et(r(1076.37), 12)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(1076.37), 12), db=-11, start=True),
    ]
