S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/vz.mkv'; WORDS = S + '/nico/clips/vz.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1410
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro said he lives in a city', 'that does *NOT ^EXIST {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(40.48), s1=r(42.12), cams=[(40.480, (985, 352, 362), 0)]),
    dict(s0=r(4.05), s1=r(6.92), cams=[(4.050, (1132, 435, 868), 0), (6.917, (960, 435, 868), 0)]),
    dict(s0=r(27.85), s1=r(29.95), cams=[(27.850, (1645, 352, 362), 0), (29.050, (960, 435, 868), 0)]),
    dict(s0=r(30.25), s1=r(36.90), cams=[(30.250, (960, 435, 868), 0), (31.617, (960, 435, 868), 0), (32.183, (960, 435, 868), 0), (33.317, (960, 435, 868), 0), (33.917, (1132, 435, 868), 0), (34.217, (960, 435, 868), 0), (35.283, (960, 435, 868), 0)]),
    dict(s0=r(36.90), s1=r(42.12), cams=[(36.900, (1200, 727, 356), 0), (39.300, (985, 352, 362), 0)]),
    dict(s0=r(42.12), s1=r(44.98), cams=[(42.120, (1200, 727, 356), 0), (44.820, (960, 435, 868), 0)]),
    dict(s0=r(45.10), s1=r(50.97), cams=[(45.100, (960, 435, 868), 0), (47.367, (1200, 727, 356), 0)]),
    dict(mirror=True, s0=r(50.97), s1=r(52.85), cams=[(50.967, (909, 435, 868), 0), (52.000, (920, 435, 868), 0), (52.267, (882, 435, 868), 0), (52.833, (906, 435, 868), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(r(4.07), 1)),
        dict(k='flash', c='red', t=et(r(29.46), 2)),
        dict(k='flash', c='green', t=et(r(36.42), 3)),
        dict(k='flash', c='red', t=et(r(40.95), 4)),
        dict(k='cflash', t=et(r(45.12), 6)),
        dict(k='flash', c='red', t=et(r(52.35), 7)),
    ]
