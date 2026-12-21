S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bd.mkv'; WORDS = S + '/nico/clips/bd.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro joined a ^SPIRITUAL circle', 'and said *THIS {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(93.70), s1=r(95.60), cams=[(93.700, (233, 258, 279), 0), (94.000, (960, 467, 935), 0), (94.667, (960, 467, 935), 0), (95.400, (736, 285, 248), 0)]),
    dict(s0=r(68.00), s1=r(71.55), cams=[(68.000, (284, 285, 248), 0), (68.533, (960, 467, 935), 0), (70.400, (284, 285, 248), 0)]),
    dict(s0=r(73.00), s1=r(80.85), cams=[(73.000, (736, 285, 248), 0), (73.567, (960, 467, 935), 0), (76.700, (736, 285, 248), 0), (78.033, (960, 467, 935), 0), (79.133, (960, 467, 935), 0)]),
    dict(s0=r(83.60), s1=r(88.05), cams=[(83.600, (960, 467, 935), 0), (83.867, (960, 467, 935), 0), (84.400, (284, 285, 248), 0), (86.600, (960, 467, 935), 0)]),
    dict(s0=r(97.90), s1=r(101.95), cams=[(97.900, (960, 467, 935), 0), (98.767, (960, 467, 935), 0), (99.833, (960, 467, 935), 0), (100.600, (736, 285, 248), 0), (101.300, (960, 467, 935), 0), (101.933, (960, 467, 935), 0)]),
    dict(s0=r(104.05), s1=r(106.75), cams=[(104.050, (960, 467, 935), 0), (106.050, (736, 285, 248), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(94.97), 0)),
        dict(k='cflash', t=et(r(68.02), 1)),
        dict(k='flash', c='green', t=et(r(75.23), 2)),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(80.15), 2), db=-12, start=True),
        dict(k='flash', c='red', t=et(r(98.95), 4)),
        dict(k='sfx', f='shock sfx.mp3', t=et(r(105.35), 5), db=-11, start=True),
    ]
