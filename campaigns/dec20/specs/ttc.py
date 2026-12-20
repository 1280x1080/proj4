S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatC.mkv'; WORDS = S + '/camp10/clips/tatC.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (120, 445, 350, 152)
TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['How ^TimTheTatman kept his', '^34 WIN STREAK alive {1f525}']
CAP_Y = 890; CAP_CANVAS = True
WORDFIX = {27.54: None, 34.38: None}
SEED = 304; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 0.0, -17)
G = (1200, 540, 813); Z = (1100, 540, 700)
SEGS = [
    dict(s0=61.15, s1=62.50, voff=-34.65, cams=[(0, G, 0)]),
    dict(s0=4.40, s1=10.70, cams=[(0, G, 0)]),
    dict(s0=11.70, s1=13.90, cams=[(0, G, 0)]),
    dict(s0=21.60, s1=28.25, cams=[(0, G, 0)]),
    dict(s0=29.20, s1=34.95, cams=[(0, G, 0), (32.9, Z, 0.25)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(4.40, 1)),
        dict(k='cflash', t=et(21.60, 3)),
        dict(k='flash', c='green', t=et(26.00, 3)),
    ]

