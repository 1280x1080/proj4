S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/lmt.mkv'; WORDS = S + '/camp10/clips/lmt_ly2.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['POV: ^CoCo ^Jones sits next', 'to you in church {1f64f}']
CAP_Y = 1330; CAP_HOLD = True
# "he's still gonna love me" x3 (unused part of the church clip) -> camera flash -> the "to love me" ending, green flash on the loudest note
SEED = 10; SPD, PITCH = 1.0, 1.0; SWOOSH = True
GRADE = dict(c=1.05, s=1.08, warm=0.01)
MUSIC = None
CL = (520, 1130, 640); MD = (560, 1150, 880); WD = (540, 1120, 1080)
SEGS = [
    dict(s0=14.30, s1=23.50, cams=[(0, MD, 0), (17.5, CL, 1.4), (20.6, WD, 1.4)]),
    dict(s0=46.00, s1=58.40, cams=[(0, CL, 0), (49.0, WD, 1.4), (53.0, MD, 1.2), (56.2, CL, 1.2)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-12, start=True),
        dict(k='cflash', t=et(46.00, 1), db=2),
        dict(k='flash', c='green', t=et(54.55, 1)),
    ]
