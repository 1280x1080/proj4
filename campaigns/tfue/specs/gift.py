S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/gift.mkv'; WORDS = S + '/tfue/gift.json'
LAYOUT = 'split'; SPLIT_T = 0; FT = 840; SPLIT_B = 1920; FACE = (90, 36, 326, 254); TITLE_STYLE = 'stroke'; TITLE_SIZE = 62; TITLE_UP = 150; CAP_Y = 1120
TITLE = ['NEVER let %Ron near', 'the ^gift ^button {1f62d}{1f64f}']
SEED = 402; SPD, PITCH = 1.05, 1.06; SWOOSH = True
GRADE = dict(c=1.05, s=1.08, warm=0.0)
MUSIC = ('fat little chud song.mp3', 0.0, -15)
G = (1000, 610, 900); G2 = (760, 560, 700)
SEGS = [
    dict(s0=8.20, s1=13.45, cams=[(0, G, 0), (11.55, G2, 0.25)]),
    dict(s0=13.60, s1=17.20, cams=[(0, G, 0)]),
    dict(s0=17.95, s1=20.90, cams=[(0, G, 0), (19.02, (1000, 560, 760), 0.3)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(11.20, 0)),
        dict(k='flash', c='green', t=et(15.80, 1), sfx='money sfx.mp3'),
        dict(k='flash', c='red', t=et(19.30, 2)),
    ]
