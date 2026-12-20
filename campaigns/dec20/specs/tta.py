S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatA.mkv'; WORDS = S + '/camp10/clips/tatA.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (120, 445, 350, 152)
TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['These kids eliminated ^TimTheTatman', 'then ran into him *AGAIN* {1f480}']
CAP_Y = 890; CAP_CANVAS = True
WORDFIX = {12.98: None, 15.24: None, 21.34: None, 65.12: None}
SEED = 301; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('Sentamento Agressivo.mp3', 0.0, -17)
G = (1200, 540, 813); Z = (1100, 540, 700)
SEGS = [
    dict(s0=11.70, s1=13.45, voff=-3.0, cams=[(0, G, 0)]),
    dict(s0=14.50, s1=18.10, cams=[(0, G, 0)]),
    dict(s0=20.50, s1=21.45, cams=[(0, G, 0)]),
    dict(s0=42.00, s1=45.80, cams=[(0, G, 0)]),
    dict(s0=47.00, s1=49.50, cams=[(0, G, 0)]),
    dict(s0=54.00, s1=60.20, cams=[(0, G, 0)]),
    dict(s0=60.80, s1=67.05, cams=[(0, G, 0)]),
    dict(s0=69.95, s1=72.45, cams=[(0, G, 0), (70.3, Z, 0.25)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(42.00, 3)),
        dict(k='flash', c='green', t=et(59.55, 5)),
        dict(k='cflash', t=et(69.95, 7)),
    ]
