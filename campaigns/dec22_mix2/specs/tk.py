S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatK.mkv'; WORDS = S + '/set7/tk.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (0, 405, 475, 205)
TITLE_STYLE = 'stroke'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['He told %Tim "you just', '*KILLED my ^BROTHER" {1f480}']
CAP_Y = 1090; CAP_CANVAS = True
WORDFIX = {}
SEED = 413; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('sinking tung.mp3', 0.0, -17)
G = (1200, 540, 813); L = (1000, 540, 813); L2 = (950, 420, 560)
SEGS = [
    dict(s0=18.72, s1=20.50, cams=[(0, L, 0)]),
    dict(s0=7.20, s1=13.60, cams=[(0, G, 0)]),
    dict(s0=18.72, s1=22.20, cams=[(0, L, 0), (20.5, L2, 0.25)]),
    dict(s0=22.80, s1=25.20, cams=[(0, L, 0)]),
    dict(s0=26.30, s1=29.00, cams=[(0, L2, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(7.20, 1)),
        dict(k='flash', c='green', t=et(11.6, 1)),
        dict(k='cflash', t=et(18.72, 2)),
        dict(k='flash', c='red', t=et(19.55, 2)),
        dict(k='flash', c='red', t=et(24.35, 3)),
        dict(k='flash', c='green', t=et(28.2, 4), sfx='bell-miss.mp3'),
    ]
