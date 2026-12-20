S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/car.mkv'; WORDS = S + '/camp10/clips/car_ly2.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 56
TITLE = ['^CoCo ^Jones turned a car ride', 'into a Christmas concert {1f384}{1f3a4}']
CAP_Y = 1330; CAP_HOLD = True
SEED = 11; SPD, PITCH = 1.0, 1.0; SWOOSH = True
GRADE = dict(c=1.04, s=1.08, warm=0.01)
MUSIC = None
TOP = (540, 490, 980); BOT = (540, 1478, 884)
SEGS = [
    dict(s0=0.00, s1=5.30, cams=[(0, TOP, 0), (3.2, BOT, 0)]),
    dict(s0=32.90, s1=35.90, cams=[(0, TOP, 0)]),
    dict(s0=36.90, s1=50.30, cams=[(0, BOT, 0), (41.6, TOP, 0), (46.0, BOT, 0), (48.4, TOP, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(32.90, 1), db=0),
        dict(k='cflash', t=et(36.90, 2), db=0),
        dict(k='flash', c='green', t=et(45.00, 2)),
    ]
