S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/lmt.mkv'; WORDS = S + '/camp10/clips/lmt.json'
LAYOUT = 'win'; WIN = (330, 1920); TITLE_STYLE = 'plain'; TITLE_SIZE = 56
TITLE = ['Watch the church behind ^CoCo', '^Jones when she hits this note {1f62d}{1f64f}']
SEED = 9; SPD, PITCH = 1.0, 1.0; SWOOSH = True
GRADE = dict(c=1.05, s=1.08, warm=0.01)
MUSIC = None
CL = (510, 1150, 780); MD = (560, 1220, 1200); WD = (620, 1250, 1500)
SEGS = [
    dict(s0=23.60, s1=32.40, cams=[(0, CL, 0), (25.8, WD, 1.2), (30.2, MD, 1.4)]),
    dict(s0=32.95, s1=47.30, cams=[(0, CL, 0), (36.4, WD, 1.2), (41.2, MD, 1.5), (44.5, CL, 1.6)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-12, start=True),
        dict(k='cflash', t=et(32.95, 1), db=-8),
    ]
