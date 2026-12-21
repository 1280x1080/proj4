S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bs.mkv'; WORDS = S + '/nico/clips/bs.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro got *SUED by a Satanist', 'and still went ^BACK {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(19.60), s1=r(21.35), cams=[(19.600, (1332, 433, 866), 0)]),
    dict(s0=r(78.30), s1=r(81.95), cams=[(78.300, (960, 467, 935), 0), (80.033, (479, 268, 535), 0)]),
    dict(s0=r(84.05), s1=r(86.40), cams=[(84.050, (533, 298, 478), 0)]),
    dict(s0=r(86.85), s1=r(91.30), cams=[(86.850, (960, 467, 935), 0), (87.817, (531, 700, 357), 0), (89.350, (960, 467, 935), 0), (90.117, (960, 467, 935), 0)]),
    dict(s0=r(104.85), s1=r(109.00), cams=[(104.850, (960, 467, 935), 0), (107.650, (521, 290, 493), 0)]),
    dict(s0=r(110.30), s1=r(114.35), cams=[(110.300, (960, 467, 935), 0), (110.867, (532, 700, 355), 0), (112.500, (960, 467, 935), 0), (113.400, (960, 467, 935), 0), (114.300, (960, 467, 935), 0)]),
    dict(s0=r(114.30), s1=r(117.80), cams=[(114.300, (960, 467, 935), 0), (115.000, (523, 290, 489), 0), (116.800, (960, 467, 935), 0)]),
    dict(s0=r(121.30), s1=r(123.80), cams=[(121.300, (960, 467, 935), 0), (123.767, (960, 467, 935), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(20.00), 0), db=-12, start=True),
        dict(k='flash', c='red', t=et(r(78.99), 1)),
        dict(k='cflash', t=et(r(84.07), 2)),
        dict(k='flash', c='red', t=et(r(108.53), 4)),
        dict(k='flash', c='green', t=et(r(112.72), 5)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(122.60), 7), db=-11, start=True),
    ]
