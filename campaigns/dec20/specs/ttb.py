S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatB.mkv'; WORDS = S + '/camp10/clips/tatB.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (120, 445, 350, 152)
TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['Post Malone walked in with *AURA*', 'and ^TimTheTatman had ONE bullet {1f480}']
CAP_Y = 890; CAP_CANVAS = True
WORDFIX = {16.52: None, 43.52: None, 7.92: '70,', 8.28: '71'}
SEED = 302; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 0.0, -17)
G = (1200, 540, 813); Z = (1100, 540, 700)
SEGS = [
    dict(s0=7.80, s1=9.50, voff=33.4, cams=[(0, Z, 0)]),
    dict(s0=14.30, s1=18.60, voff=4.3, cams=[(0, G, 0)]),
    dict(s0=39.60, s1=44.00, cams=[(0, G, 0), (40.6, Z, 0.3)]),
    dict(s0=44.70, s1=49.40, cams=[(0, Z, 0), (46.2, G, 0.25)]),
    dict(s0=50.60, s1=52.50, cams=[(0, G, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(39.60, 2)),
        dict(k='flash', c='green', t=et(47.20, 3)),
        dict(k='cflash', t=et(50.60, 4)),
    ]
