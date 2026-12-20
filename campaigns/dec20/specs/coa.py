S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/car.mkv'; WORDS = S + '/camp10/clips/car_ly.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['Road trips hit different when', '^CoCo ^Jones takes the aux {1f697}{1f3a4}']
CAP_Y = 1330; CAP_HOLD = True
SEED = 7; SPD, PITCH = 1.0, 1.0; SWOOSH = True
GRADE = dict(c=1.04, s=1.08, warm=0.01)
MUSIC = None
TOP = (540, 490, 980); BOT = (540, 1478, 884)
SEGS = [
    dict(s0=17.85, s1=28.05, cams=[(0, BOT, 0), (23.9, TOP, 0)]),
    dict(s0=50.95, s1=58.60, cams=[(0, TOP, 0), (55.0, BOT, 0)]),
    dict(s0=62.85, s1=69.10, cams=[(0, TOP, 0), (66.4, BOT, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(50.95, 1), db=0),
        dict(k='cflash', t=et(62.85, 2), db=0),
        dict(k='flash', c='green', t=et(57.80, 1)),
    ]
