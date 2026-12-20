S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/car.mkv'; WORDS = S + '/camp10/clips/car.json'
LAYOUT = 'full'; TITLE_STYLE = 'box_black'; TITLE_SIZE = 60; TITLE_Y = 120
TITLE = ['Road trips hit different when', '^CoCo ^Jones takes the aux {1f697}{1f3a4}']
SEED = 7; SPD, PITCH = 1.0, 1.0; SWOOSH = True
GRADE = dict(c=1.04, s=1.08, warm=0.01)
MUSIC = None
F = (540, 960, 1920)
SEGS = [
    dict(s0=17.85, s1=28.05, cams=[(0, F, 0)]),
    dict(s0=50.95, s1=58.60, cams=[(0, F, 0), (55.6, (540, 900, 1720), 1.2)]),
    dict(s0=62.85, s1=69.10, cams=[(0, F, 0), (66.2, (540, 980, 1760), 0.8)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(50.95, 1), db=-6),
        dict(k='cflash', t=et(62.85, 2), db=-6),
    ]
